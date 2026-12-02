"""Pengelola operasi CRUD dan ringkasan tugas berbasis OOP untuk TugasKu."""

from models import StudentTask, Task
from validators import ALLOWED_STATUSES


class TaskManager:
    """Mengoordinasikan pengelolaan object tugas dan perhitungan ringkasan."""

    def __init__(self):
        self.__tasks = {}
        self.__next_id = 1

    def _serialize(self, task_id, task):
        """Menggabungkan ID tugas dengan dictionary detail milik object."""
        data = task.get_details()
        return {"id": task_id, **data}

    def add_task(self, task):
        """Menambahkan object Task/StudentTask dan menghasilkan ID unik."""
        if not isinstance(task, Task):
            raise TypeError("Objek harus merupakan instance dari Task atau StudentTask")

        task_id = self.__next_id
        self.__next_id += 1
        self.__tasks[task_id] = task
        return self._serialize(task_id, task)

    def get_all_tasks(self):
        """Mengembalikan seluruh daftar tugas dalam bentuk list of dictionary."""
        return [
            self._serialize(task_id, task)
            for task_id, task in self.__tasks.items()
        ]

    def get_task(self, task_id):
        """Mengembalikan detail satu tugas berdasarkan ID, atau None jika tidak ada."""
        task = self.__tasks.get(task_id)
        if task is None:
            return None
        return self._serialize(task_id, task)

    def update_task(self, task_id, data):
        """Memperbarui detail tugas tanpa mengubah status saat ini."""
        task = self.__tasks.get(task_id)
        if task is None:
            return None

        if not isinstance(data, dict):
            raise ValueError("Data pembaruan tugas harus berupa dictionary")

        if isinstance(task, StudentTask):
            task.update_details(
                data.get("title"),
                data.get("course"),
                data.get("description", ""),
                data.get("deadline"),
            )
        else:
            task.update_details(
                data.get("title"),
                data.get("description", ""),
                data.get("deadline"),
            )

        return self._serialize(task_id, task)

    def change_task_status(self, task_id, status):
        """Mengubah status tugas melalui method tervalidasi pada object tugas."""
        task = self.__tasks.get(task_id)
        if task is None:
            return None

        task.change_status(status)
        return self._serialize(task_id, task)

    def delete_task(self, task_id):
        """Menghapus tugas berdasarkan ID; mengembalikan True jika ditemukan."""
        return self.__tasks.pop(task_id, None) is not None

    def get_summary(self):
        """Menghitung total tugas dan jumlah tugas per status secara aktual."""
        summary = {"total": 0}
        for status in ALLOWED_STATUSES:
            summary[status] = 0

        for task in self.__tasks.values():
            status = task.get_details()["status"]
            summary["total"] += 1
            summary[status] += 1

        return summary
