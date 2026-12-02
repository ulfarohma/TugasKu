"""Modul koneksi, inisialisasi skema, dan seeder SQLite untuk TugasKu."""

import os
import sqlite3

from models import StudentTask

# === 1. Konfigurasi Path Database & Skema Tabel SQLite ===
DEFAULT_DB_PATH = os.path.join("data", "tasks.db")

CREATE_TASKS_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    course TEXT NOT NULL,
    description TEXT,
    deadline TEXT NOT NULL,
    status TEXT NOT NULL
)
"""

# === 2. Data Seed Fiktif Awal (Sesuai PRD Bagian 18) ===
SEED_TASKS = [
    {
        "title": "Membuat API Flask",
        "course": "Pemrograman Web",
        "description": "Membuat API CRUD untuk pengelolaan tugas",
        "deadline": "2026-11-30",
        "status": "Belum Dikerjakan",
    },
    {
        "title": "Laporan Basis Data",
        "course": "Basis Data",
        "description": "Menyusun laporan perancangan tabel SQLite",
        "deadline": "2026-12-02",
        "status": "Sedang Dikerjakan",
    },
    {
        "title": "Membuat Diagram UML",
        "course": "Analisis Sistem",
        "description": "Membuat use case dan class diagram",
        "deadline": "2026-12-04",
        "status": "Selesai",
    },
    {
        "title": "Praktik Docker",
        "course": "Pemrograman",
        "description": "Menyiapkan Dockerfile untuk aplikasi lokal",
        "deadline": "2026-12-05",
        "status": "Belum Dikerjakan",
    },
    {
        "title": "Dokumentasi GitHub",
        "course": "Pemrograman",
        "description": "Melengkapi README dan riwayat commit",
        "deadline": "2026-12-06",
        "status": "Sedang Dikerjakan",
    },
]


# === 3. Koneksi, Inisialisasi Tabel, dan Seeder Idempoten ===
def get_connection(db_path=DEFAULT_DB_PATH):
    """Membuka koneksi SQLite dengan row_factory berbasis nama kolom."""
    # Pastikan folder penyimpan database (misal data/) otomatis dibuat jika belum ada
    parent_dir = os.path.dirname(db_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    conn = sqlite3.connect(db_path)
    # sqlite3.Row membuat hasil query bisa dipanggil pakai nama kolom (row["title"]), bukan nomor urut
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path=DEFAULT_DB_PATH):
    """Membuat tabel tasks di SQLite jika belum tersedia."""
    conn = get_connection(db_path)
    try:
        conn.execute(CREATE_TASKS_TABLE_SQL)
        conn.commit()
    except sqlite3.Error:
        # Batalkan perubahan jika query gagal agar database tidak berada dalam kondisi setengah jadi
        conn.rollback()
        raise
    finally:
        # Blok finally memastikan koneksi SQLite selalu ditutup walau terjadi error
        conn.close()


def seed_tasks(db_path=DEFAULT_DB_PATH):
    """Mengisi data contoh fiktif secara idempoten (hanya saat tabel masih kosong)."""
    init_db(db_path)
    conn = get_connection(db_path)
    try:
        # Cek dulu apakah tabel sudah punya isi; kalau sudah ada data, langsung berhenti
        # supaya data contoh fiktif tidak ikut terduplikasi tiap kali server restart (idempoten).
        row = conn.execute("SELECT COUNT(*) AS total FROM tasks").fetchone()
        if row["total"] > 0:
            return 0

        rows_to_insert = []
        for item in SEED_TASKS:
            task = StudentTask(
                title=item["title"],
                course=item["course"],
                description=item["description"],
                deadline=item["deadline"],
                status=item["status"],
            )
            details = task.get_details()
            rows_to_insert.append(
                (
                    details["title"],
                    details["course"],
                    details["description"],
                    details["deadline"],
                    details["status"],
                )
            )

        conn.executemany(
            """
            INSERT INTO tasks (title, course, description, deadline, status)
            VALUES (?, ?, ?, ?, ?)
            """,
            rows_to_insert,
        )
        conn.commit()
        return len(rows_to_insert)
    except sqlite3.Error:
        conn.rollback()
        raise
    finally:
        conn.close()
