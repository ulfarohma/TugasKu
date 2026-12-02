"""Model OOP tugas untuk proyek TugasKu."""

from validators import (
    ALLOWED_STATUSES,
    validate_course,
    validate_deadline,
    validate_status as check_valid_status,
    validate_title,
)


# === 1. Parent Class: Task (Penerapan Encapsulation & Aturan Dasar) ===
class Task:
    """Parent class untuk merepresentasikan tugas umum dengan encapsulation."""

    VALID_STATUSES = list(ALLOWED_STATUSES)

    def __init__(self, title, description, deadline, status="Belum Dikerjakan"):
        # Semua input dicek dulu lewat helper validasi; kalau ada yang salah,
        # object langsung batal dibuat sehingga tidak pernah menyimpan data yang rusak.
        clean_title, clean_desc, clean_deadline = self._validate_details(
            title, description, deadline
        )
        self.validate_status(status)

        # Pakai double underscore (__) untuk Encapsulation: atribut ini dibuat privat
        # supaya nilainya tidak bisa diubah sembarangan dari luar class tanpa validasi.
        self.__title = clean_title
        self.__description = clean_desc
        self.__deadline = clean_deadline
        self.__status = status

    def _validate_details(self, title, description, deadline):
        """Memvalidasi dan menormalkan detail dasar tugas."""
        # Validasi dipusatkan di sini agar __init__ dan update_details memakai aturan yang sama.
        title_ok, title_msg = validate_title(title)
        if not title_ok:
            raise ValueError(title_msg)

        if description is None:
            clean_desc = ""
        elif isinstance(description, str):
            clean_desc = description.strip()
        else:
            raise ValueError("Deskripsi tugas harus berupa teks")

        deadline_ok, deadline_msg = validate_deadline(deadline)
        if not deadline_ok:
            raise ValueError(deadline_msg)

        return title.strip(), clean_desc, deadline

    def validate_status(self, status):
        """Memvalidasi status tugas agar sesuai dengan daftar status yang diizinkan."""
        status_ok, status_msg = check_valid_status(status)
        if not status_ok:
            raise ValueError(status_msg)

    def change_status(self, new_status):
        """Mengubah status tugas setelah melewati validasi."""
        # Ini satu-satunya pintu resmi untuk mengubah __status agar nilainya tetap valid.
        self.validate_status(new_status)
        self.__status = new_status

    def update_details(self, title, description, deadline):
        """Memperbarui detail tugas tanpa mengubah status saat ini."""
        clean_title, clean_desc, clean_deadline = self._validate_details(
            title, description, deadline
        )
        # Sesuai aturan BR-07: saat edit detail tugas, __status sengaja tidak disentuh
        # supaya progres tugas yang sedang berjalan tidak ikut kereset.
        self.__title = clean_title
        self.__description = clean_desc
        self.__deadline = clean_deadline

    def get_details(self):
        """Mengembalikan ringkasan data tugas dalam bentuk dictionary."""
        return {
            "title": self.__title,
            "description": self.__description,
            "deadline": self.__deadline,
            "status": self.__status,
        }


# === 2. Child Class: StudentTask (Penerapan Inheritance dari Task) ===
class StudentTask(Task):
    """Child class dari Task yang menambahkan atribut mata kuliah (__course)."""

    def __init__(self, title, course, description, deadline, status="Belum Dikerjakan"):
        # Cek mata kuliah dulu sebelum menyerahkan atribut dasar ke parent class Task
        clean_course = self._validate_course(course)
        # Panggil super().__init__() supaya validasi judul, deskripsi, deadline, dan status
        # ditangani oleh Task tanpa perlu menulis ulang kode yang sama (Inheritance).
        super().__init__(title, description, deadline, status)
        self.__course = clean_course

    def _validate_course(self, course):
        """Memvalidasi dan menormalkan nama mata kuliah."""
        course_ok, course_msg = validate_course(course)
        if not course_ok:
            raise ValueError(course_msg)
        return course.strip()

    def update_details(self, title, course, description, deadline):
        """Memperbarui detail tugas mahasiswa termasuk mata kuliah tanpa mengubah status."""
        # Validasi course lebih dulu; jadi kalau course tidak valid, atribut di parent
        # tidak ikut terlanjur berubah setengah jalan.
        clean_course = self._validate_course(course)
        super().update_details(title, description, deadline)
        self.__course = clean_course

    def get_details(self):
        """Meng-override get_details() untuk menyertakan informasi mata kuliah."""
        # Ambil dictionary dasar milik parent lewat super(), lalu sisipkan field course
        data = super().get_details()
        data["course"] = self.__course
        return data
