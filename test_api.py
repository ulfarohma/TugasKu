"""Pengujian unit dan integrasi untuk Flask REST API TugasKu (Fase 5)."""

import os
import sqlite3
import tempfile

from app import create_app


def make_test_client(seed_on_start=True):
    """Membuat Flask test client dengan database SQLite sementara yang terisolasi."""
    tmp_dir = tempfile.TemporaryDirectory()
    db_path = os.path.join(tmp_dir.name, "tasks.db")
    app = create_app(db_path=db_path, seed_on_start=seed_on_start)
    app.config["TESTING"] = True
    return tmp_dir, app.test_client(), app


def test_index_renders_dashboard_html():
    tmp_dir, client, _ = make_test_client(seed_on_start=True)
    try:
        res = client.get("/")
        html = res.get_data(as_text=True)
        assert res.status_code == 200
        assert "Tugas" in html
        assert "style.css" in html
        assert "script.js" in html
        assert "summaryTotal" in html
        assert "listSuccess" in html
        assert "deleteModal" in html
    finally:
        tmp_dir.cleanup()


def test_tc01_get_all_tasks_and_summary():
    tmp_dir, client, _ = make_test_client(seed_on_start=True)
    try:
        res = client.get("/api/tasks")
        body = res.get_json()

        assert res.status_code == 200
        assert body["success"] is True
        assert isinstance(body["data"], list)
        assert len(body["data"]) == 5
        assert body["summary"] == {
            "total": 5,
            "Belum Dikerjakan": 2,
            "Sedang Dikerjakan": 2,
            "Selesai": 1,
        }
    finally:
        tmp_dir.cleanup()


def test_tc02_tc03_get_task_by_id_valid_and_missing():
    tmp_dir, client, _ = make_test_client(seed_on_start=True)
    try:
        res_ok = client.get("/api/tasks/1")
        body_ok = res_ok.get_json()
        assert res_ok.status_code == 200
        assert body_ok["success"] is True
        assert body_ok["data"]["id"] == 1

        res_missing = client.get("/api/tasks/999")
        body_missing = res_missing.get_json()
        assert res_missing.status_code == 404
        assert body_missing["success"] is False
        assert body_missing["errors"] is None
    finally:
        tmp_dir.cleanup()


def test_tc04_post_valid_creates_task_with_default_status():
    tmp_dir, client, _ = make_test_client(seed_on_start=False)
    try:
        res = client.post(
            "/api/tasks",
            json={
                "title": "Latihan REST API",
                "course": "Pemrograman Web",
                "description": "Mencoba endpoint POST",
                "deadline": "2026-12-15",
            },
        )
        body = res.get_json()
        assert res.status_code == 201
        assert body["success"] is True
        assert body["data"]["id"] == 1
        assert body["data"]["status"] == "Belum Dikerjakan"
    finally:
        tmp_dir.cleanup()


def test_tc05_to_tc09_post_validation_and_malformed_json():
    tmp_dir, client, _ = make_test_client(seed_on_start=False)
    try:
        # TC-05: Judul kosong
        res_title = client.post(
            "/api/tasks",
            json={"title": "   ", "course": "Web", "deadline": "2026-12-15"},
        )
        assert res_title.status_code == 400
        assert "title" in res_title.get_json()["errors"]

        # TC-06: Mata kuliah kosong
        res_course = client.post(
            "/api/tasks",
            json={"title": "Tugas 1", "course": "", "deadline": "2026-12-15"},
        )
        assert res_course.status_code == 400
        assert "course" in res_course.get_json()["errors"]

        # TC-07: Tanggal invalid (format salah & kalender tidak ada)
        for bad_date in ("15-12-2026", "2026-02-30", ""):
            res_date = client.post(
                "/api/tasks",
                json={"title": "Tugas 1", "course": "Web", "deadline": bad_date},
            )
            assert res_date.status_code == 400
            assert "deadline" in res_date.get_json()["errors"]

        # TC-08: JSON malformed & body bukan object JSON
        res_bad_json = client.post(
            "/api/tasks",
            data='{"title": "rusak"',
            content_type="application/json",
        )
        assert res_bad_json.status_code == 400
        assert res_bad_json.get_json()["success"] is False

        res_list_json = client.post("/api/tasks", json=["bukan", "object"])
        assert res_list_json.status_code == 400
        assert res_list_json.get_json()["success"] is False

        # Deskripsi non-string ditolak
        res_bad_desc = client.post(
            "/api/tasks",
            json={
                "title": "Tugas 1",
                "course": "Web",
                "description": 12345,
                "deadline": "2026-12-15",
            },
        )
        assert res_bad_desc.status_code == 400
        assert "description" in res_bad_desc.get_json()["errors"]
    finally:
        tmp_dir.cleanup()


def test_tc10_tc11_put_updates_details_preserves_status_and_404():
    tmp_dir, client, _ = make_test_client(seed_on_start=False)
    try:
        client.post(
            "/api/tasks",
            json={
                "title": "Judul Awal",
                "course": "Basis Data",
                "description": "Draft",
                "deadline": "2026-12-10",
            },
        )
        client.patch("/api/tasks/1/status", json={"status": "Sedang Dikerjakan"})

        # TC-10: PUT valid memperbarui detail tanpa mengubah status
        res_put = client.put(
            "/api/tasks/1",
            json={
                "title": "Judul Baru",
                "course": "Basis Data Lanjut",
                "description": "Final",
                "deadline": "2026-12-20",
            },
        )
        body_put = res_put.get_json()
        assert res_put.status_code == 200
        assert body_put["success"] is True
        assert body_put["data"]["title"] == "Judul Baru"
        assert body_put["data"]["status"] == "Sedang Dikerjakan"

        # TC-11: PUT ID tidak ada -> 404
        res_missing = client.put(
            "/api/tasks/999",
            json={
                "title": "Judul Baru",
                "course": "Basis Data",
                "deadline": "2026-12-20",
            },
        )
        assert res_missing.status_code == 404
        assert res_missing.get_json()["success"] is False
    finally:
        tmp_dir.cleanup()


def test_tc09_tc12_tc13_patch_status_valid_and_invalid():
    tmp_dir, client, _ = make_test_client(seed_on_start=False)
    try:
        client.post(
            "/api/tasks",
            json={
                "title": "Uji Status",
                "course": "Pemrograman",
                "deadline": "2026-12-10",
            },
        )

        # TC-12: PATCH valid
        res_ok = client.patch("/api/tasks/1/status", json={"status": "Selesai"})
        assert res_ok.status_code == 200
        assert res_ok.get_json()["data"]["status"] == "Selesai"

        # TC-09 / TC-13: PATCH status invalid -> 400
        res_bad = client.patch("/api/tasks/1/status", json={"status": "Ditunda"})
        assert res_bad.status_code == 400
        assert "status" in res_bad.get_json()["errors"]

        # PATCH ID tidak ada -> 404
        res_missing = client.patch("/api/tasks/999/status", json={"status": "Selesai"})
        assert res_missing.status_code == 404
    finally:
        tmp_dir.cleanup()


def test_tc14_tc15_delete_task_valid_and_missing():
    tmp_dir, client, _ = make_test_client(seed_on_start=False)
    try:
        client.post(
            "/api/tasks",
            json={
                "title": "Tugas Dihapus",
                "course": "Pemrograman",
                "deadline": "2026-12-10",
            },
        )

        # TC-14: DELETE ID valid -> 200 dengan respons JSON
        res_del = client.delete("/api/tasks/1")
        assert res_del.status_code == 200
        assert res_del.get_json()["success"] is True

        # TC-15: DELETE ID tidak ada -> 404
        res_missing = client.delete("/api/tasks/1")
        assert res_missing.status_code == 404
        assert res_missing.get_json()["success"] is False
    finally:
        tmp_dir.cleanup()


def test_unknown_route_and_simulated_database_error():
    tmp_dir, client, app = make_test_client(seed_on_start=False)
    try:
        res_404 = client.get("/api/tidak-ada")
        assert res_404.status_code == 404
        assert res_404.get_json()["success"] is False

        # Simulasi kegagalan database terkontrol -> 500 JSON tanpa traceback
        manager = app.extensions["task_manager"]
        def raise_db_error():
            raise sqlite3.OperationalError("database locked (simulasi)")

        manager.get_all_tasks = raise_db_error
        res_500 = client.get("/api/tasks")
        body_500 = res_500.get_json()
        assert res_500.status_code == 500
        assert body_500["success"] is False
        assert "traceback" not in str(body_500).lower()
        assert "locked" not in str(body_500).lower()
    finally:
        tmp_dir.cleanup()


def run_all_tests():
    tests = [
        test_index_renders_dashboard_html,
        test_tc01_get_all_tasks_and_summary,
        test_tc02_tc03_get_task_by_id_valid_and_missing,
        test_tc04_post_valid_creates_task_with_default_status,
        test_tc05_to_tc09_post_validation_and_malformed_json,
        test_tc10_tc11_put_updates_details_preserves_status_and_404,
        test_tc09_tc12_tc13_patch_status_valid_and_invalid,
        test_tc14_tc15_delete_task_valid_and_missing,
        test_unknown_route_and_simulated_database_error,
    ]
    for test_fn in tests:
        test_fn()
        print(f"PASS: {test_fn.__name__}")
    print(f"\n{len(tests)}/{len(tests)} pengujian Flask REST API lulus.")


if __name__ == "__main__":
    run_all_tests()
