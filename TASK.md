# TASK.md — TugasKu

> Daftar kerja proyek **TugasKu** dari persiapan hingga pengumpulan. Kerjakan berurutan, satu task individual per langkah. Centang `[x]` hanya setelah task selesai dan terverifikasi.

**Proyek:** TugasKu (Aplikasi web lokal untuk mencatat, mengelola, dan memantau penyelesaian tugas akademik)
**Repo:** `https://github.com/ulfarohma/TugasKu.git`
**Spesifikasi Utama:** [PRD_FINAL_TugasKu.md](file:///c:/Users/LENOVO/TugasKu/PRD_FINAL_TugasKu.md) dan [AGENTS.md](file:///c:/Users/LENOVO/TugasKu/AGENTS.md)
**Desain Visual:** [design.md](file:///c:/Users/LENOVO/TugasKu/design.md)
**Stack:** Python 3.12, Flask, SQLite, HTML/CSS/JavaScript (+ Tailwind CSS CDN & Iconify sesuai `design.md`), Git/GitHub, Docker (tanpa Docker Compose)

---

## Fase 0 — Persiapan Lingkungan & Dokumen

- [x] Siapkan repo GitHub publik `https://github.com/ulfarohma/TugasKu.git`
- [x] Sesuaikan `design.md` dan `TASK.md` dengan proyek **TugasKu**
- [x] Pastikan Python 3.12, Git, dan Docker terinstall dan dapat dijalankan di lokal Windows

---

## Fase 1 — Persiapan Proyek & Python Fundamentals (Commit 1)

- [x] Periksa kondisi repository lokal (`git status`, remote `origin` ke `https://github.com/ulfarohma/TugasKu.git`, inisialisasi `git init` jika belum ada)
- [x] Buat `.gitignore` (abaikan `.venv/`, `__pycache__/`, `*.pyc`, `.env`, `data/*.db`, file sementara)
- [x] Buat struktur folder proyek (`data/`, `templates/`, `static/`) dan `requirements.txt` (`Flask`)
- [x] Buat `README.md` awal (nama proyek, deskripsi singkat, stack, dan cara menjalankan di lokal)
- [x] Latihan & verifikasi Python fundamentals (variabel, tipe data, format tanggal `YYYY-MM-DD`, daftar status tugas yang diizinkan)
- [x] Review `git status` & `git diff`, lalu Commit 1: `build: initial project structure, requirements, and README`

---

## Fase 2 — Function, List, dan Dictionary (Commit 2)

- [x] Buat fungsi validasi input tugas (`title`, `course`, `deadline` format `YYYY-MM-DD`, `status` valid)
- [x] Implementasikan struktur list dan dictionary sementara untuk simulasi penyimpanan & ringkasan jumlah tugas per status
- [x] Uji fungsi validasi dan manipulasi list/dictionary lewat skrip Python di terminal
- [x] Review & Commit 2: `feat: add task validation functions and dict helpers`

---

## Fase 3 — OOP: `Task`, `StudentTask`, dan `TaskManager` (Commit 3)

- [x] Buat class parent `Task` dengan encapsulation (`__title`, `__description`, `__deadline`, `__status`), validasi status, `change_status()`, `update_details()`, dan `get_details()`
- [x] Buat class child `StudentTask(Task)` dengan `super().__init__()`, atribut privat `__course`, dan override `get_details()`
- [x] Buat class `TaskManager` untuk mengoordinasikan operasi CRUD dan perhitungan ringkasan
- [x] Uji manual OOP di Python (verifikasi encapsulation, inheritance, penolakan status tidak valid, dan `update_details()` tidak mengubah status)
- [x] Review & Commit 3: `feat: implementasi class OOP Task, StudentTask, dan TaskManager`

---

## Fase 4 — Database SQLite & Seeder (Commit 4)

- [x] Buat inisialisasi database SQLite di `data/tasks.db` dengan tabel `tasks` (`id`, `title`, `course`, `description`, `deadline`, `status`)
- [x] Implementasikan seeder data tugas fiktif yang idempoten (tidak berulang saat aplikasi restart)
- [x] Hubungkan `TaskManager` dengan SQLite untuk operasi CRUD nyata dan perhitungan ringkasan dari database
- [x] Uji persistensi CRUD dan seeder di Python / SQLite
- [x] Review & Commit 4: `feat: integrasi database SQLite dan seeder data fiktif`

---

## Fase 5 — Flask REST API & Error Handling (Commit 5)

- [x] Buat `app.py` dengan route halaman utama `/` dan 6 endpoint REST API JSON:
  - `GET /api/tasks`
  - `GET /api/tasks/<id>`
  - `POST /api/tasks`
  - `PUT /api/tasks/<id>`
  - `PATCH /api/tasks/<id>/status`
  - `DELETE /api/tasks/<id>`
- [x] Terapkan validasi backend, penolakan malformed JSON (`400`), missing task/route (`404`), penanganan error internal (`500`), dan status code konsisten (`200`, `201`, `400`, `404`, `500`)
- [x] Uji seluruh endpoint dengan `curl` / browser / Thunder Client (sukses, input invalid, ID tidak ada, JSON rusak)
- [x] Review & Commit 5: `feat: implementasi REST API Flask dan penanganan error JSON`

---

## Fase 6 — Frontend Dashboard Satu Halaman (Commit 6)

- [x] Buat `templates/index.html` sesuai [design.md](file:///c:/Users/LENOVO/TugasKu/design.md) dan batasan `AGENTS.md` §9 (Header `TugasKu`, 4 kartu ringkasan, form tambah/edit, daftar tugas, empty state, pesan error, modal konfirmasi hapus)
- [x] Buat `static/style.css` dengan keyframes (`float-slow`, `float-medium`, `float-fast`, `animate-blob`, `animate-fade-in-up`) dan class transisi modal (`modal-closed`/`modal-open`, `modal-content-closed`/`modal-content-open`)
- [x] Buat `static/script.js` menggunakan `fetch()` untuk memuat daftar tugas + ringkasan, tambah/edit tugas, ubah status, dan modal konfirmasi hapus dengan `setTimeout`
- [x] Uji seluruh interaksi UI di browser
- [x] Review & Commit 6: `feat: buat halaman dashboard satu halaman TugasKu dan integrasi API`

---

## Fase 7 — Integrasi End-to-End & GitHub Sync (Commit 7)

- [x] Jalankan verifikasi end-to-end UI ↔ Flask ↔ SQLite (CRUD lengkap, reload browser, empty state, validasi error, update detail menjaga status tetap)
- [x] Pastikan repository `https://github.com/ulfarohma/TugasKu.git` sinkron dan riwayat commit bersih tanpa file sensitif/sampah
- [x] Review & Commit 7 (jika ada perbaikan integrasi): tidak ada perbaikan kode tambahan diperlukan; progres dicatat di `TASK.md`

---

## Fase 8 — Docker (Tanpa Docker Compose) (Commit 8)

- [x] Buat `Dockerfile` menggunakan `python:3.12-slim` (tanpa Docker Compose)
- [x] Uji `docker build` image TugasKu tanpa error
- [x] Uji `docker run` dengan bind mount untuk `data/tasks.db` dan verifikasi data tetap tersimpan setelah container dihentikan/dijalankan ulang
- [x] Hentikan container setelah pengujian selesai
- [x] Review & Commit 8: `build: tambah Dockerfile TugasKu dengan persistensi bind mount SQLite`

---

## Fase 9 — Pengujian Akhir & README Final (Commit 9)

- [ ] Jalankan seluruh skenario uji akhir (validasi input, missing ID, status validation, CRUD, UI states, Docker persistence) dan catat hasilnya
- [ ] Update `README.md` final (ringkasan fitur, struktur proyek, cara jalan lokal, cara jalan Docker dengan bind mount, hasil uji, dan tempat tautan video)
- [ ] Review & Commit 9: `docs: finalize README with Docker instructions and test evidence`

---

## Fase 10 — Video Demonstrasi & Penyerahan (Commit 10)

- [ ] Rekam video demonstrasi 10–15 menit (menunjukkan arsitektur, OOP, REST API, UI, GitHub, dan Docker persistence)
- [ ] Upload video dan pastikan akses tautan terbuka bagi penilai
- [ ] Tambahkan tautan video ke `README.md`
- [ ] Review & Commit 10: `docs: add demonstration video link to README`

---

## Status Ringkas

| Fase | Status |
|---|---|
| Fase 0 — Persiapan | Selesai |
| Fase 1 — Init & Python Fundamentals | Selesai |
| Fase 2 — Function, List, Dictionary | Selesai |
| Fase 3 — OOP (`Task`, `StudentTask`, `TaskManager`) | Selesai |
| Fase 4 — SQLite & Seeder | Selesai |
| Fase 5 — Flask REST API | Selesai |
| Fase 6 — Frontend Dashboard | Selesai |
| Fase 7 — Integrasi & GitHub | Selesai |
| Fase 8 — Docker | Selesai |
| Fase 9 — Pengujian Akhir & README | Belum mulai |
| Fase 10 — Video & Penyerahan | Belum mulai |
