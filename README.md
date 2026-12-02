# TugasKu

Aplikasi web lokal untuk membantu mahasiswa mencatat, mengelola, dan memantau penyelesaian tugas akademik.

- Nama: Luk Luk Ulfaturohmah
- NIM: 2371020013
- Kelas: Sistem Informasi, Semester 7, Kelas B

## Tentang proyek

TugasKu dipakai untuk mencatat tugas kuliah dan memantau progres penyelesaiannya dalam satu dashboard lokal tanpa login. Pengelolaan aturan bisnis dan status tugas ditangani di backend menggunakan OOP melalui class `Task` (Encapsulation), subclass `StudentTask` (Inheritance), dan `TaskManager`, lalu disimpan secara persisten di SQLite (`data/tasks.db`).

Status tugas dibagi menjadi tiga nilai tetap: `Belum Dikerjakan`, `Sedang Dikerjakan`, dan `Selesai`. Fitur utama mencakup tambah tugas, daftar dan detail tugas, edit detail tanpa mengubah status otomatis, ubah status, hapus tugas dengan modal konfirmasi, ringkasan jumlah tugas aktual, serta validasi JSON dan penanganan error backend (`400`, `404`, `500`). Seluruh data contoh yang dipakai di proyek ini bersifat fiktif.

## Struktur proyek

```text
TugasKu/
├── app.py                  # Server Flask & 6 endpoint REST API JSON
├── database.py             # Koneksi SQLite, skema tabel tasks, dan seeder idempoten
├── models.py               # Class OOP Task (parent) & StudentTask (child)
├── task_manager.py         # Pengelola CRUD & ringkasan status terhubung ke SQLite
├── validators.py           # Fungsi validasi judul, mata kuliah, deadline YYYY-MM-DD, status
├── task_data.py            # Contoh struktur List & Dictionary (Fase 2)
├── test_*.py               # Suite pengujian unit & integrasi (47 kasus uji)
├── requirements.txt        # Dependensi Python (Flask)
├── Dockerfile              # Konfigurasi container python:3.12-slim
├── templates/
│   └── index.html          # Dashboard satu halaman TugasKu
└── static/
    ├── style.css           # Keyframes animasi & transisi modal
    └── script.js           # Integrasi fetch() ke REST API & kontrol UI
```

## Teknologi yang dipakai

Python 3.12, Flask, SQLite, HTML, CSS, JavaScript (dengan Tailwind CSS CDN dan Iconify untuk styling UI), REST API JSON, dan Docker (tanpa Docker Compose).

## Menjalankan dengan Docker

Build image Docker:

```bash
docker build -t tugasku .
```

Jalankan container dengan bind mount agar database SQLite pada folder `data/` tetap tersimpan:

```bash
docker run -d -p 5000:5000 -v "${PWD}/data:/app/data" --name tugasku-app tugasku
```

Setelah container berjalan, buka `http://localhost:5000` untuk dashboard utama dan `http://localhost:5000/api/tasks` untuk melihat respons JSON dari API.

Jika ingin menghentikan container tanpa menghapus data lokal di folder `data/`:

```bash
docker stop tugasku-app
docker rm tugasku-app
```

## Menjalankan secara lokal (tanpa Docker)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Setelah server jalan, buka `http://127.0.0.1:5000`.

## Pengujian terverifikasi

- **Pengujian otomatis (47/47 lulus):** `test_validators.py` (12), `test_task_data.py` (8), `test_models.py` (9), `test_task_manager.py` (5), `test_database.py` (4), dan `test_api.py` (9 — mencakup `TC-01` s.d. `TC-15`, render halaman `/`, route `404`, dan simulasi error SQLite `500`).
- **Uji integrasi & Docker:** verifikasi alur CRUD end-to-end lintas restart server, tampilan dashboard di browser, `docker build -t tugasku .`, dan persistensi data `data/tasks.db` lewat bind mount setelah `docker stop` & `docker rm`.

## Tautan

- Repo GitHub: https://github.com/ulfarohma/TugasKu
- Video demo: https://drive.google.com/file/d/1hEZT9CzJSNAhnsMhZbmdDEoxsiVghXvn/view?usp=sharing

## Di luar cakupan saat ini

Hal-hal berikut tidak masuk dalam versi ini sesuai batas PRD: login/registrasi dan multi-user, notifikasi atau pengingat, kalender dan countdown deadline, prioritas tugas, fitur pencarian, grafik kompleks, integrasi API eksternal, deployment publik, serta Docker Compose.
