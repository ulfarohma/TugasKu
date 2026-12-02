"""Simulasi penyimpanan tugas sementara menggunakan list dan dictionary."""

from validators import ALLOWED_STATUSES, validate_status

# === 1. Contoh Penyimpanan Sementara Menggunakan List dan Dictionary ===
# Sebelum masuk ke database SQLite, daftar tugas disimulasikan dulu pakai list,
# sedangkan tiap item tugasnya memakai dictionary agar setiap data punya label key masing-masing.
tasks = [
    {
        "title": "Membuat diagram ERD",
        "course": "Basis Data",
        "description": "Merancang tabel untuk tugas kelompok",
        "deadline": "2026-12-10",
        "status": "Belum Dikerjakan",
    },
    {
        "title": "Menyusun laporan praktikum",
        "course": "Pemrograman Web",
        "description": "Menyelesaikan laporan praktikum Flask",
        "deadline": "2026-12-12",
        "status": "Sedang Dikerjakan",
    },
]


# === 2. Fungsi Perulangan & Ringkasan Jumlah Tugas per Status ===
def count_tasks_by_status(task_list):
    """Menghitung tugas untuk setiap status yang diizinkan."""
    # Semua status disiapkan mulai dari angka 0 dulu, jadi status yang belum punya tugas tetap muncul
    summary = {status: 0 for status in ALLOWED_STATUSES}

    # Telusuri setiap tugas satu per satu; kalau ada status asing, hentikan dengan ValueError
    for task in task_list:
        status = task.get("status")
        is_valid, error_message = validate_status(status)
        if not is_valid:
            raise ValueError(error_message)

        summary[status] += 1

    return summary
