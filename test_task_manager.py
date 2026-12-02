"""Pengujian unit untuk class TaskManager dengan penyimpanan SQLite (Fase 4)."""

import os
import tempfile

from models import StudentTask
from task_manager import TaskManager


def assert_raises(exc_type, fn, *args, **kwargs):
    """Memastikan pemanggilan fungsi memunculkan exception yang diharapkan."""
    try:
        fn(*args, **kwargs)
    except exc_type:
        return
    raise AssertionError(f"Harusnya memunculkan {exc_type.__name__} untuk {fn.__name__}")


def make_temp_manager():
    """Membuat TemporaryDirectory dan TaskManager terisolasi untuk pengujian."""
    tmp_dir = tempfile.TemporaryDirectory()
    db_path = os.path.join(tmp_dir.name, "tasks.db")
    return tmp_dir, TaskManager(db_path=db_path)


def test_add_and_get_tasks_assigns_unique_ids():
    tmp_dir, manager = make_temp_manager()
    try:
        assert manager.get_all_tasks() == []

        first = manager.add_task(
            StudentTask("Membuat API Flask", "Pemrograman Web", "API CRUD", "2026-11-30")
        )
        second = manager.add_task(
            StudentTask("Laporan Basis Data", "Basis Data", "Bab 2", "2026-12-02")
        )

        assert first["id"] == 1
        assert second["id"] == 2
        assert len(manager.get_all_tasks()) == 2
        assert manager.get_task(1) == first
        assert manager.get_task(999) is None
    finally:
        tmp_dir.cleanup()


def test_add_task_rejects_non_task_object():
    tmp_dir, manager = make_temp_manager()
    try:
        assert_raises(TypeError, manager.add_task, {"title": "Bukan object Task"})
    finally:
        tmp_dir.cleanup()


def test_update_task_changes_details_without_changing_status():
    tmp_dir, manager = make_temp_manager()
    try:
        created = manager.add_task(
            StudentTask(
                "Diagram UML",
                "Analisis Sistem",
                "Draft awal",
                "2026-12-04",
                status="Sedang Dikerjakan",
            )
        )

        updated = manager.update_task(
            created["id"],
            {
                "title": "Diagram UML Final",
                "course": "Analisis & Desain Sistem",
                "description": "Revisi use case",
                "deadline": "2026-12-06",
            },
        )

        assert updated == {
            "id": 1,
            "title": "Diagram UML Final",
            "course": "Analisis & Desain Sistem",
            "description": "Revisi use case",
            "deadline": "2026-12-06",
            "status": "Sedang Dikerjakan",
        }
        assert manager.update_task(999, {"title": "X"}) is None
        assert_raises(
            ValueError,
            manager.update_task,
            1,
            {"title": "", "course": "Sistem", "deadline": "2026-12-06"},
        )
        assert manager.get_task(1)["title"] == "Diagram UML Final"
    finally:
        tmp_dir.cleanup()


def test_change_task_status_and_summary_counts():
    tmp_dir, manager = make_temp_manager()
    try:
        t1 = manager.add_task(StudentTask("T1", "MK1", "", "2026-12-01"))
        t2 = manager.add_task(StudentTask("T2", "MK2", "", "2026-12-02"))
        t3 = manager.add_task(StudentTask("T3", "MK3", "", "2026-12-03"))

        manager.change_task_status(t2["id"], "Sedang Dikerjakan")
        manager.change_task_status(t3["id"], "Selesai")

        assert manager.get_summary() == {
            "total": 3,
            "Belum Dikerjakan": 1,
            "Sedang Dikerjakan": 1,
            "Selesai": 1,
        }
        assert manager.change_task_status(999, "Selesai") is None
        assert_raises(ValueError, manager.change_task_status, t1["id"], "Status Salah")
        assert manager.get_task(t1["id"])["status"] == "Belum Dikerjakan"
    finally:
        tmp_dir.cleanup()


def test_delete_task_updates_list_and_summary():
    tmp_dir, manager = make_temp_manager()
    try:
        t1 = manager.add_task(StudentTask("Hapus Aku", "MK1", "", "2026-12-01"))
        manager.add_task(StudentTask("Tetap Ada", "MK2", "", "2026-12-02"))

        assert manager.delete_task(t1["id"]) is True
        assert manager.delete_task(t1["id"]) is False
        assert manager.get_task(t1["id"]) is None
        assert len(manager.get_all_tasks()) == 1
        assert manager.get_summary() == {
            "total": 1,
            "Belum Dikerjakan": 1,
            "Sedang Dikerjakan": 0,
            "Selesai": 0,
        }
    finally:
        tmp_dir.cleanup()


def run_all_tests():
    tests = [
        test_add_and_get_tasks_assigns_unique_ids,
        test_add_task_rejects_non_task_object,
        test_update_task_changes_details_without_changing_status,
        test_change_task_status_and_summary_counts,
        test_delete_task_updates_list_and_summary,
    ]
    for test_fn in tests:
        test_fn()
        print(f"PASS: {test_fn.__name__}")
    print(f"\n{len(tests)}/{len(tests)} pengujian TaskManager lulus.")


if __name__ == "__main__":
    run_all_tests()
