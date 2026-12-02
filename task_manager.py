"""Pengelola operasi CRUD dan ringkasan tugas berbasis OOP dan SQLite."""

import sqlite3

from database import DEFAULT_DB_PATH, get_connection, init_db
from models import StudentTask, Task
from validators import ALLOWED_STATUSES


# === 1. Pengelola Tugas (TaskManager): Penghubung OOP dan SQLite ===
class TaskManager:
    """Mengoordinasikan object tugas (Task/StudentTask) dengan penyimpanan SQLite."""

    def __init__(self, db_path=DEFAULT_DB_PATH):
        self.__db_path = db_path
        init_db(self.__db_path)

    # === 2. Helper Konversi Baris Database ke Object StudentTask ===
    def _row_to_task(self, row):
        """Membentuk object StudentTask dari satu baris hasil query SQLite."""
        return StudentTask(
            title=row["title"],
            course=row["course"],
            description=row["description"],
            deadline=row["deadline"],
            status=row["status"],
        )

    def _serialize(self, task_id, task):
        """Menggabungkan ID database dengan dictionary detail milik object."""
        return {"id": task_id, **task.get_details()}

    def _fetch_row_by_id(self, conn, task_id):
        """Mengambil satu baris tugas berdasarkan ID atau None jika tidak ditemukan."""
        return conn.execute(
            """
            SELECT id, title, course, description, deadline, status
            FROM tasks
            WHERE id = ?
            """,
            (task_id,),
        ).fetchone()

    # === 3. Operasi CRUD Tugas (Create, Read, Update, Delete) ===
    def add_task(self, task):
        """Menyimpan object Task/StudentTask ke SQLite dan mengembalikan data ber-ID."""
        if not isinstance(task, Task):
            raise TypeError("Objek harus merupakan instance dari Task atau StudentTask")

        details = task.get_details()
        course = details.get("course", "")

        conn = get_connection(self.__db_path)
        try:
            # Query berparameter (?) dipakai untuk mencegah SQL injection
            cursor = conn.execute(
                """
                INSERT INTO tasks (title, course, description, deadline, status)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    details["title"],
                    course,
                    details["description"],
                    details["deadline"],
                    details["status"],
                ),
            )
            conn.commit()
            # cursor.lastrowid mengambil ID unik autoincrement yang baru dibuat oleh SQLite
            return {"id": cursor.lastrowid, **details}
        except sqlite3.Error:
            conn.rollback()
            raise
        finally:
            conn.close()

    def get_all_tasks(self):
        """Mengembalikan seluruh daftar tugas dari SQLite dalam bentuk list of dict."""
        conn = get_connection(self.__db_path)
        try:
            rows = conn.execute(
                """
                SELECT id, title, course, description, deadline, status
                FROM tasks
                ORDER BY id ASC
                """
            ).fetchall()
            return [
                self._serialize(row["id"], self._row_to_task(row))
                for row in rows
            ]
        finally:
            conn.close()

    def get_task(self, task_id):
        """Mengembalikan detail satu tugas berdasarkan ID, atau None jika tidak ada."""
        conn = get_connection(self.__db_path)
        try:
            row = self._fetch_row_by_id(conn, task_id)
            if row is None:
                return None
            return self._serialize(row["id"], self._row_to_task(row))
        finally:
            conn.close()

    def update_task(self, task_id, data):
        """Memperbarui detail tugas di SQLite tanpa mengubah status saat ini."""
        conn = get_connection(self.__db_path)
        try:
            row = self._fetch_row_by_id(conn, task_id)
            if row is None:
                return None

            if not isinstance(data, dict):
                raise ValueError("Data pembaruan tugas harus berupa dictionary")

            # Bangun kembali object StudentTask agar validasi OOP tetap berjalan saat edit
            task = self._row_to_task(row)
            task.update_details(
                data.get("title"),
                data.get("course"),
                data.get("description", ""),
                data.get("deadline"),
            )
            details = task.get_details()

            conn.execute(
                """
                UPDATE tasks
                SET title = ?, course = ?, description = ?, deadline = ?
                WHERE id = ?
                """,
                (
                    details["title"],
                    details["course"],
                    details["description"],
                    details["deadline"],
                    task_id,
                ),
            )
            conn.commit()
            return {"id": task_id, **details}
        except sqlite3.Error:
            conn.rollback()
            raise
        finally:
            conn.close()

    def change_task_status(self, task_id, status):
        """Mengubah status tugas melalui method tervalidasi pada object lalu ke SQLite."""
        conn = get_connection(self.__db_path)
        try:
            row = self._fetch_row_by_id(conn, task_id)
            if row is None:
                return None

            # Perubahan status wajib melalui method change_status() milik object (Encapsulation)
            task = self._row_to_task(row)
            task.change_status(status)
            details = task.get_details()

            conn.execute(
                "UPDATE tasks SET status = ? WHERE id = ?",
                (details["status"], task_id),
            )
            conn.commit()
            return {"id": task_id, **details}
        except sqlite3.Error:
            conn.rollback()
            raise
        finally:
            conn.close()

    def delete_task(self, task_id):
        """Menghapus tugas dari SQLite berdasarkan ID; True jika terhapus."""
        conn = get_connection(self.__db_path)
        try:
            cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error:
            conn.rollback()
            raise
        finally:
            conn.close()

    # === 4. Ringkasan Jumlah Tugas Aktual dari Database ===
    def get_summary(self):
        """Menghitung total tugas dan jumlah tugas per status langsung dari SQLite."""
        # Pastikan seluruh status awal bernilai 0 walaupun belum ada datanya di database
        summary = {"total": 0}
        for status in ALLOWED_STATUSES:
            summary[status] = 0

        conn = get_connection(self.__db_path)
        try:
            rows = conn.execute(
                "SELECT status, COUNT(*) AS count FROM tasks GROUP BY status"
            ).fetchall()
            for row in rows:
                status = row["status"]
                count = row["count"]
                if status in summary:
                    summary[status] = count
                summary["total"] += count
            return summary
        finally:
            conn.close()
