# design.md — TugasKu

> Dokumen desain visual untuk aplikasi web satu halaman **TugasKu** (_Pengelolaan Tugas Mahasiswa_).
> Mengadaptasi sistem visual dari referensi _EducatioBridge_ (`study-abroad-education-6`) ke dalam antarmuka dashboard manajemen tugas kuliah sesuai batasan scope di [AGENTS.md](file:///c:/Users/LENOVO/TugasKu/AGENTS.md).

---

## 1. Identitas & Batasan Scope UI

- **Nama Aplikasi:** TugasKu (_Pengelolaan Tugas Mahasiswa_)
- **Repository:** `https://github.com/ulfarohma/TugasKu.git`
- **Bentuk Aplikasi:** Aplikasi web lokal, _single-user_, **satu halaman dashboard** (`templates/index.html`) yang berkomunikasi dengan Flask REST API melalui JavaScript `fetch()`.
- **Batasan Penting (sesuai `AGENTS.md`):**
  - Tidak ada halaman landing terpisah, login/registrasi, multi-user, pencarian/filter kompleks, prioritas tugas, kalender interaktif, notifikasi/pengingat, atau grafik kompleks.
  - Seluruh data contoh bersifat fiktif.

---

## 2. Stack & Dependensi Frontend

- **Markup:** HTML5 (`templates/index.html`)
- **Styling:**
  - Tailwind CSS (CDN) _(adaptasi referensi desain atas persetujuan pengguna)_
  - Custom CSS (`static/style.css`) untuk keyframes animasi, smoothing font, dan transisi modal
- **Ikon:** Iconify `3.1.0` (`lucide:*`)
- **Interaktivitas:** Vanilla JavaScript (`static/script.js`) dengan `fetch()`
- **Google Fonts:**
  - Utama: `Inter` (`-webkit-font-smoothing: antialiased`)
  - Pendukung (referensi tipografi): `Geist`, `Plus Jakarta Sans`, `Space Grotesk`, `Geist Mono` / `Space Mono` (untuk badge kode/tanggal)

---

## 3. Global Style & Palet Warna

- **Selection Highlight:** `selection:bg-cyan-100 selection:text-blue-900`
- **Latar Utama:** Putih bersih (`bg-white`) dengan aksen area lembut `bg-slate-50/50`
- **Teks:**
  - Heading: `text-slate-900`
  - Teks utama / deskripsi: `text-slate-600`
  - Teks sekunder / label kecil: `text-slate-400` / `text-slate-500`
- **Aksen & Tombol:**
  - Primary Button / CTA: `bg-blue-900 hover:bg-blue-800 text-white` (atau `bg-blue-700` untuk aksi sekunder utama)
  - Gradient Judul/Angka: `bg-gradient-to-r from-blue-700 to-cyan-500 bg-clip-text text-transparent`
  - Aksen Status & Highlight: `cyan-500`, `blue-600`, `indigo-600`

---

## 4. Keyframe Animasi & Aturan Interaksi

Seluruh animasi mengacu pada parameter presisi referensi dan didefinisikan di `static/style.css`:

- **Floating Elements (opsional dekoratif pada kartu/ikon ringkasan):**
  - `float-slow`: `20px`, `6s` (`animate-float-slow`)
  - `float-medium`: `15px`, `5s` (`animate-float-medium`)
  - `float-fast`: `10px`, `4s` (`animate-float-fast`)
- **Background Blobs (Hero/Header Ambient):**
  - Container `absolute opacity-40 pointer-events-none` berisi elemen `animate-blob` dengan filter `blur-3xl` dan `mix-blend-multiply`
  - Delay bertahap: `0s`, `2s`, `4s`
- **Entry & Pulse:**
  - `animate-fade-in-up` untuk kemunculan kartu/daftar tugas
  - `animate-pulse` pada ikon status aktif (`Sedang Dikerjakan` menggunakan `lucide:loader`)
- **Hover Transitions:**
  - Semua transisi menggunakan `duration-300` atau `duration-500`
  - Kartu interaktif menggunakan `hover:-translate-y-1 hover:shadow-xl` dan pergeseran warna border (Blue, Cyan, Indigo)
- **Logika Modal Konfirmasi Hapus (`modal-closed` -> `modal-open`):**
  - Overlay: `fixed inset-0 z-50` dengan backdrop `bg-slate-900/40 backdrop-blur-sm`
  - Konten modal: `z-10` relatif terhadap modal
  - Membuka modal mengubah kelas container dari `modal-closed` ke `modal-open`, lalu menggunakan `setTimeout` untuk memicu animasi skala konten dari `0.95` ke `1.0` (`modal-content-closed` -> `modal-content-open`)
  - Mengisi teks dinamis ke elemen modal (`modalTitle`, `modalCourse`, `modalMessage`) sebelum ditampilkan

---

## 5. Tata Letak Dashboard Satu Halaman

### Bagian 1 — Navigation Bar (`z-40`)

- Container `fixed top-0 inset-x-0 z-40 bg-white/80 backdrop-blur-md border-b border-slate-100`
- Tinggi `h-16`, lebar maksimal `max-w-7xl mx-auto px-4 sm:px-6 lg:px-8`
- **Kiri:** Brand `"TugasKu"` (dengan penekanan `text-blue-600` pada `"Ku"` dan subtitle _"Pengelolaan Tugas Mahasiswa"_)
- **Kanan:** Tombol pill `"Tambah Tugas"` (`bg-blue-900 text-white rounded-full`) yang mengarahkan fokus ke form tambah tugas

### Bagian 2 — Header Ringkas & Ambient Background

- Judul utama bergaya clean dengan gradient `from-blue-700 to-cyan-500` + subjudul singkat pengelolaan tugas kuliah
- Latar belakang `opacity-40` dengan blob biru/cyan (`animate-blob`, `blur-3xl`, `mix-blend-multiply`)
- Indikator ringkas status aplikasi (tanpa elemen landing page promosi)

### Bagian 3 — Summary Cards (4 Kartu Statistik)

Grid 4 kolom responsif (`grid-cols-1 sm:grid-cols-2 lg:grid-cols-4`) menampilkan data aktual dari database (`GET /api/tasks`):

1. **Total Tugas** — aksen `blue`, ikon `lucide:file-check` + ghost icon `opacity-10` di kanan atas
2. **Belum Dikerjakan** — aksen `slate`/`indigo`, ikon `lucide:award`
3. **Sedang Dikerjakan** — aksen `cyan`, ikon `lucide:loader` dengan `animate-pulse`
4. **Selesai** — aksen `emerald`/`blue`, ikon `lucide:check-circle-2`

Setiap kartu memakai pola `group relative overflow-hidden rounded-2xl border bg-white p-6 transition-all duration-300 hover:-translate-y-1 hover:shadow-xl`.

### Bagian 4 — Workspace Utama (Split Layout Form + Daftar Tugas)

Layout 2 kolom di desktop (`lg:grid-cols-12`):

- **Kolom Kiri (Form Tambah / Edit Tugas):**
  - Mode dinamis: **Tambah Tugas Baru** atau **Edit Tugas** (saat tombol Edit diklik; update detail tidak mengubah status otomatis)
  - Field wajib sesuai `AGENTS.md`:
    - `title` (Judul Tugas)
    - `course` (Mata Kuliah)
    - `deadline` (`YYYY-MM-DD`, input type `date`)
    - `description` (Deskripsi, opsional)
  - Area pesan error inline yang jelas saat validasi frontend/backend gagal (`HTTP 400`)
- **Kolom Kanan (Daftar Tugas):**
  - Banner umpan balik sukses singkat mengambang di pojok kanan atas (`#listSuccess`, `fixed top-20 right-6 z-50`, `bg-slate-900 text-white` dengan ikon `text-emerald-400`) yang menampilkan pesan dari API lalu hilang otomatis setelah beberapa detik (bukan pengingat/notifikasi deadline)
  - Menampilkan setiap tugas: `title`, `course`, `description`, `deadline`, dan badge `status`
  - Kontrol per tugas:
    - Dropdown / tombol ubah status (`Belum Dikerjakan`, `Sedang Dikerjakan`, `Selesai`) -> `PATCH /api/tasks/<id>/status`
    - Tombol **Edit** -> mengisi form dengan data tugas -> `PUT /api/tasks/<id>`
    - Tombol **Hapus** -> membuka Modal Konfirmasi Hapus -> `DELETE /api/tasks/<id>`
  - **Empty State:** Tampilan bersih saat belum ada tugas tersimpan

### Bagian 5 — Modal Konfirmasi Hapus (`z-50`)

- Dipicu saat tombol **Hapus** ditekan pada item tugas
- Menampilkan nama tugas & mata kuliah yang akan dihapus
- Tombol **Batal** dan **Hapus Tugas** dengan animasi `modal-closed`/`modal-open` + `setTimeout` `modal-content-closed`/`modal-content-open`

### Bagian 6 — Footer Minimal

- `border-t border-slate-100 bg-slate-50/50`
- Teks hak cipta proyek lokal **TugasKu — Pengelolaan Tugas Mahasiswa**

---

## 6. Daftar Ikon Iconify (`lucide:*`) yang Digunakan

- Aksi & Navigasi: `lucide:arrow-right`, `lucide:x`, `lucide:check`
- Ringkasan & Status: `lucide:file-check`, `lucide:check-circle-2`, `lucide:loader`, `lucide:award`
- Metadata Tugas: `lucide:calendar` (ikon tanggal deadline pada item tugas)
