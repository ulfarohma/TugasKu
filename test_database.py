"""Pengujian unit untuk SQLite database, seeder, dan persistensi TaskManager (Fase 4)."""

import os
import sqlite3
import tempfile

from database import SEED_TASKS, get_connection, init_db, seed_tasks
from models import StudentTask
from task_manager import TaskManager


def run_with_temp_db(test_fn):
    """Membuat database SQLite sementara untuk satu fungsi uji."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        db_path = os.path.join(tmp_dir, "tasks.db")
        test_fn(db_path)


def test_init_db_creates_tasks_table_with_expected_columns():
    def check(db_path):
        init_db(db_path)
        assert os.path.exists(db_path)

        conn = get_connection(db_path)
        try:
            rows = conn.execute("PRAGMA table_info(tasks)").fetchall()
        finally:
            conn.close()

        columns = {row["name"]: row["type"] for row in rows}
        assert columns == {
            "id": "INTEGER",
            "title": "TEXT",
            "course": "TEXT",
            "description": "TEXT",
            "deadline": "TEXT",
            "status": "TEXT",
        }

    run_with_temp_db(check)


def test_seed_tasks_inserts_fictional_data_and_is_idempotent():
    def check(db_path):
        init_db(db_path)
        first_inserted = seed_tasks(db_path)
        second_inserted = seed_tasks(db_path)

        assert first_inserted == len(SEED_TASKS)
        assert second_inserted == 0

        manager = TaskManager(db_path=db_path)
        tasks = manager.get_all_tasks()
        assert len(tasks) == len(SEED_TASKS)

        summary = manager.get_summary()
        assert summary["total"] == len(SEED_TASKS)
        assert summary["Belum Dikerjakan"] >= 1
        assert summary["Sedang Dikerjakan"] >= 1
        assert summary["Selesai"] >= 1

    run_with_temp_db(check)


def test_task_manager_persists_crud_across_instances():
    def check(db_path):
        manager1 = TaskManager(db_path=db_path)
        created = manager1.add_task(
            StudentTask(
                "Uji Persistensi",
                "Basis Data",
                "Cek simpan ke SQLite",
                "2026-12-10",
            )
        )
        task_id = created["id"]

        # Instance baru membaca file database yang sama (simulasi restart aplikasi)
        manager2 = TaskManager(db_path=db_path)
        fetched = manager2.get_task(task_id)
        assert fetched == created

        manager2.change_task_status(task_id, "Sedang Dikerjakan")
        updated = manager2.update_task(
            task_id,
            {
                "title": "Uji Persistensi Revisi",
                "course": "Basis Data Lanjut",
                "description": "Status tetap terjaga",
                "deadline": "2026-12-12",
            },
        )
        assert updated["status"] == "Sedang Dikerjakan"

        manager3 = TaskManager(db_path=db_path)
        assert manager3.get_task(task_id)["title"] == "Uji Persistensi Revisi"
        assert manager3.get_task(task_id)["status"] == "Sedang Dikerjakan"
        assert manager3.delete_task(task_id) is True
        assert manager3.get_task(task_id) is None

    run_with_temp_db(check)


def test_get_connection_handles_sqlite_error_cleanly():
    # Path berupa direktori akan memicu sqlite3.OperationalError
    with tempfile.TemporaryDirectory() as tmp_dir:
        try:
            get_connection(tmp_dir)
        except sqlite3.Error:
            return
        raise AssertionError("Harusnya memunculkan sqlite3.Error untuk path direktori")


def run_all_tests():
    tests = [
        test_init_db_creates_tasks_table_with_expected_columns,
        test_seed_tasks_inserts_fictional_data_and_is_idempotent,
        test_task_manager_persists_crud_across_instances,
        test_get_connection_handles_sqlite_error_cleanly,
    ]
    for test_fn in tests:
        test_fn()
        print(f"PASS: {test_fn.__name__}")
    print(f"\n{len(tests)}/{len(tests)} pengujian database & SQLite lulus.")


if __name__ == "__main__":
    run_all_tests()
