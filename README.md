# TugasKu

Aplikasi web lokal untuk membantu mahasiswa mencatat, mengelola, dan memantau penyelesaian tugas akademik.

- Nama: Luk Luk Ulfaturohmah
- NIM: 2371020013
- Kelas: Sistem Informasi, Semester 7, Kelas B

## Tentang proyek

TugasKu dirancang sebagai aplikasi web lokal satu halaman tanpa login untuk membantu mahasiswa mencatat, mengelola, dan memantau penyelesaian tugas akademik. Dalam rancangannya, pengelolaan aturan bisnis dan status tugas akan ditangani di backend menggunakan konsep OOP melalui class `Task`, subclass `StudentTask`, dan `TaskManager`, serta disimpan secara persisten menggunakan SQLite.

Status tugas direncanakan terdiri atas tiga nilai tetap: `Belum Dikerjakan`, `Sedang Dikerjakan`, dan `Selesai`. Seluruh data contoh yang digunakan dalam pengembangan proyek ini bersifat fiktif.

## Teknologi yang dipakai

Python 3.12, Flask, SQLite, HTML, CSS, JavaScript (dengan Tailwind CSS CDN dan Iconify untuk styling UI), REST API JSON, dan Docker (tanpa Docker Compose).

## Menjalankan dengan Docker

*(Akan aktif setelah `Dockerfile` dibuat pada Fase 8.)*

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

*(Akan aktif setelah `app.py` dibuat pada Fase 5.)*

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Setelah server jalan, buka `http://127.0.0.1:5000`.

## Tautan

- Repo GitHub: https://github.com/ulfarohma/TugasKu
- Video demo: [Tautan akan ditambahkan setelah video diunggah pada Fase 10]

## Di luar cakupan saat ini

Hal-hal berikut tidak masuk dalam versi ini sesuai batas PRD: login/registrasi dan multi-user, notifikasi atau pengingat, kalender dan countdown deadline, prioritas tugas, fitur pencarian, grafik kompleks, integrasi API eksternal, deployment publik, serta Docker Compose.
