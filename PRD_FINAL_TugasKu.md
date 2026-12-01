# TugasKu
## PRD Final dan Gambaran Implementasi Sistem Pengelolaan Tugas Mahasiswa

> Dokumen ini merupakan spesifikasi final proyek TugasKu. Dokumen ini menetapkan kebutuhan, batas fitur, rancangan, aturan implementasi, dan kriteria verifikasi. `TASK.md` digunakan sebagai panduan urutan pengerjaan, sedangkan `AGENTS.md` menetapkan aturan kerja agent. Ketiganya harus konsisten dengan dokumen ini.

---

## 1. Gambaran Umum Sistem

### Identitas Produk

- **Nama sistem:** TugasKu
- **Deskripsi singkat:** aplikasi web lokal untuk membantu mahasiswa mencatat, mengelola, dan memantau penyelesaian tugas akademik.
- **Tagline (opsional):** *Atur tugas, tuntaskan langkah.*
- **Nama repository GitHub yang disarankan:** `tugasku`


**TugasKu** adalah aplikasi web lokal sederhana untuk membantu mahasiswa mengelola tugas akademik. Aplikasi dirancang sebagai proyek pembelajaran terintegrasi yang menggabungkan fundamental Python, Object-Oriented Programming (OOP), REST API, JSON, SQLite, frontend web, Git/GitHub, dan Docker.

Aplikasi bersifat single-user dan digunakan secara lokal. Data yang digunakan merupakan data contoh atau data yang dimasukkan pengguna. Aplikasi tidak ditujukan sebagai produk komersial atau sistem multi-user.

### Tujuan sistem

- Mengelola tugas akademik melalui operasi CRUD.
- Menampilkan ringkasan jumlah tugas berdasarkan status.
- Mempraktikkan fundamental pemrograman dan struktur data.
- Menerapkan Class/Object dan dua pilar OOP, yaitu Encapsulation dan Inheritance.
- Membuat REST API menggunakan Flask dengan pertukaran data JSON.
- Menyimpan data menggunakan SQLite.
- Mengelola kode dan riwayat perubahan menggunakan Git dan GitHub.
- Menjalankan aplikasi di dalam Docker.
- Menyiapkan demonstrasi proyek dalam video 10–15 menit.

---

## 2. Scope Sistem

### 2.1 Fitur yang dibangun

1. Menambah tugas.
2. Melihat daftar tugas.
3. Melihat detail satu tugas.
4. Mengedit detail tugas.
5. Mengubah status tugas.
6. Menghapus tugas dengan konfirmasi pada UI.
7. Menampilkan ringkasan jumlah tugas:
   - Total tugas.
   - Belum Dikerjakan.
   - Sedang Dikerjakan.
   - Selesai.
8. Validasi data pada backend.
9. REST API dengan JSON dan HTTP status code yang informatif.
10. Penyimpanan data menggunakan SQLite.
11. Dashboard web satu halaman.
12. GitHub repository publik dan commit bertahap.
13. Dockerfile, build image, run container, dan uji persistence.

### 2.2 Di luar scope

Fitur berikut tidak dibangun karena tidak termasuk PRD:

- Login atau registrasi.
- Multi-user.
- Notifikasi atau reminder.
- Kalender atau countdown deadline.
- Prioritas tugas.
- Pencarian.
- Grafik kompleks.
- API eksternal.
- Deployment publik.
- Docker Compose.

**Scope tidak ditambah tanpa alasan teknis yang jelas dan persetujuan.**

---

## 3. Pengguna dan Cara Mengakses

- Pengguna: satu pengguna lokal.
- Akses: browser pada komputer yang menjalankan aplikasi.
- Backend: Flask.
- Database: SQLite.
- Data: data tugas lokal.
- Autentikasi: tidak ada.

Aplikasi dijalankan secara lokal dan diakses melalui alamat localhost sesuai port yang digunakan saat menjalankan Flask atau container.

---

## 4. Gambaran Tampilan Web

Dashboard merupakan satu halaman utama yang berisi beberapa bagian.

### 4.1 Header

Menampilkan nama aplikasi:

**TugasKu**

Subtitle opsional pada header: *Pengelolaan Tugas Mahasiswa*.

Tidak ada profil, login, atau navigasi kompleks.

### 4.2 Summary Cards

Dashboard menampilkan empat ringkasan:

| Ringkasan | Isi |
|---|---|
| Total Tugas | Jumlah seluruh tugas |
| Belum Dikerjakan | Jumlah tugas dengan status Belum Dikerjakan |
| Sedang Dikerjakan | Jumlah tugas dengan status Sedang Dikerjakan |
| Selesai | Jumlah tugas dengan status Selesai |

Angka summary berasal dari data aktual di database, bukan angka statis.

### 4.3 Form Tugas

Form digunakan untuk membuat dan mengedit tugas. Field yang digunakan:

| Field | Ketentuan |
|---|---|
| Judul | Wajib diisi |
| Mata kuliah | Wajib diisi |
| Deskripsi | Opsional |
| Deadline | Wajib, tanggal valid |
| Status | Pada pembuatan awal otomatis Belum Dikerjakan |

Form edit digunakan untuk memperbarui judul, mata kuliah, deskripsi, dan deadline. Perubahan detail tidak otomatis mengubah status.

### 4.4 Daftar Tugas

Setiap tugas menampilkan informasi:

- Judul.
- Mata kuliah.
- Deskripsi.
- Deadline.
- Status.
- Kontrol edit.
- Kontrol perubahan status.
- Kontrol hapus.

Daftar menampilkan data aktual yang diperoleh dari API.

### 4.5 Empty State dan Pesan

- Jika belum ada tugas, dashboard menampilkan empty state.
- Jika input tidak valid, pengguna mendapatkan pesan error.
- Jika penghapusan dilakukan, UI meminta konfirmasi.
- Jika API gagal, UI menampilkan pesan yang sesuai dan tidak menganggap operasi berhasil.

---

## 5. Alur Pengguna di Web

### Alur A: Membuka Dashboard

1. Pengguna membuka aplikasi melalui browser.
2. Frontend memuat halaman dashboard.
3. JavaScript mengirim request `GET /api/tasks`.
4. API mengambil data tugas dari SQLite.
5. API mengirim response JSON.
6. Frontend menampilkan daftar tugas.
7. Frontend mengambil atau menerima data summary dan menampilkan jumlah berdasarkan status.

### Alur B: Menambah Tugas

1. Pengguna mengisi judul, mata kuliah, deskripsi, dan deadline.
2. Pengguna menekan tombol Tambah Tugas.
3. JavaScript membaca data form.
4. JavaScript mengirim request `POST /api/tasks` dalam format JSON.
5. Flask menerima dan memvalidasi request.
6. Backend meneruskan proses kepada `TaskManager`.
7. `TaskManager` mengatur pembentukan object `StudentTask` dan proses penyimpanan.
8. Data disimpan di SQLite.
9. API mengembalikan response JSON dan status `201`.
10. Frontend menampilkan tugas baru dan memperbarui summary.

### Alur C: Melihat Detail Tugas

1. Pengguna memilih tugas yang ingin dilihat.
2. Frontend atau proses UI meminta detail melalui `GET /api/tasks/<id>`.
3. API memeriksa ID.
4. Database mengembalikan data jika ditemukan.
5. API mengirim detail dalam JSON.
6. Jika ID tidak ditemukan, API mengembalikan `404`.

### Alur D: Mengedit Tugas

1. Pengguna memilih Edit pada tugas.
2. Form diisi dengan data tugas yang telah ada.
3. Pengguna mengubah detail.
4. JavaScript mengirim request `PUT /api/tasks/<id>`.
5. Flask memvalidasi data.
6. `TaskManager` mengatur proses pembaruan.
7. Database memperbarui data.
8. API mengirim response.
9. Frontend menampilkan data terbaru.

### Alur E: Mengubah Status

1. Pengguna memilih status baru.
2. JavaScript mengirim request `PATCH /api/tasks/<id>/status`.
3. Flask memvalidasi nilai status.
4. `TaskManager` mengelola proses perubahan.
5. Object tugas menggunakan method `change_status()` untuk memvalidasi dan mengubah status.
6. Database memperbarui status.
7. API mengirim response.
8. Frontend memperbarui status dan summary.

### Alur F: Menghapus Tugas

1. Pengguna memilih Hapus.
2. UI menampilkan konfirmasi.
3. Jika pengguna membatalkan, proses berhenti.
4. Jika pengguna menyetujui, JavaScript mengirim `DELETE /api/tasks/<id>`.
5. Flask dan `TaskManager` mengelola operasi penghapusan.
6. Database menghapus tugas.
7. API mengembalikan response yang konsisten.
8. Frontend menghapus tugas dari tampilan dan memperbarui summary.

---

## 6. Arsitektur Sistem

```mermaid
flowchart TD
    A[Pengguna melalui Browser] --> B[Frontend HTML CSS JavaScript]
    B -->|fetch HTTP JSON| C[Flask REST API]
    C --> D[Validasi Request dan Error Handling]
    D --> E[TaskManager]
    E --> F[Task dan StudentTask]
    E --> G[SQLite Database]
    F --> E
    G --> E
    E --> C
    C -->|JSON Response dan HTTP Status| B
    B --> H[Dashboard: Daftar dan Summary]
```

### Penjelasan komponen

| Komponen | Tanggung jawab |
|---|---|
| Browser | Menampilkan aplikasi dan menerima interaksi pengguna |
| HTML | Struktur halaman |
| CSS | Tampilan |
| JavaScript | Interaksi, fetch, pembaruan UI, dan penanganan response |
| Flask Routes | Menerima request, memanggil logic, dan mengembalikan response |
| Validasi | Memeriksa input dan aturan bisnis |
| TaskManager | Mengatur operasi CRUD dan mengoordinasikan object serta database |
| Task | Parent class untuk karakteristik dan perilaku umum tugas |
| StudentTask | Child class yang mewakili tugas mahasiswa |
| SQLite | Menyimpan data tugas secara persisten |

---

## 7. Penerapan OOP

OOP digunakan pada backend dan menjadi bagian dari proses pengelolaan tugas. OOP bukan sekadar contoh kode terpisah.

Target pilar OOP sesuai PRD dan tugas adalah:

1. Encapsulation.
2. Inheritance.

Abstraction dan Polymorphism tidak dijadikan target pilar terpisah.

### 7.1 Class `Task` sebagai Parent Class

Class `Task` berisi karakteristik umum tugas.

Atribut:

- `title`
- `description`
- `deadline`
- `status`

Method yang direncanakan:

- `validate_status()`
- `change_status()`
- `update_details()`
- `get_details()`

Gambaran struktur:

```python
class Task:
    VALID_STATUSES = [
        "Belum Dikerjakan",
        "Sedang Dikerjakan",
        "Selesai"
    ]

    def __init__(self, title, description, deadline, status="Belum Dikerjakan"):
        self.__title = title
        self.__description = description
        self.__deadline = deadline
        self.__status = status
        self.validate_status(status)

    def validate_status(self, status):
        if status not in self.VALID_STATUSES:
            raise ValueError("Status tugas tidak valid")

    def change_status(self, new_status):
        self.validate_status(new_status)
        self.__status = new_status

    def update_details(self, title, description, deadline):
        self.__title = title
        self.__description = description
        self.__deadline = deadline

    def get_details(self):
        return {
            "title": self.__title,
            "description": self.__description,
            "deadline": self.__deadline,
            "status": self.__status
        }
```

Kode ini merupakan gambaran rancangan. Implementasi akhir dapat disesuaikan secara teknis selama kebutuhan dan bukti OOP tetap terpenuhi.

### 7.2 Encapsulation

Encapsulation diterapkan di class `Task`.

Bukti implementasi yang ditargetkan:

- Atribut menggunakan double underscore, misalnya `__title` dan `__status`.
- Perubahan status dilakukan melalui method.
- Method `change_status()` melakukan validasi.
- Perubahan data dilakukan melalui method objek, bukan perubahan atribut tanpa kontrol.

Contoh pemanggilan konseptual:

```python
task.change_status("Selesai")
```

Jika status tidak termasuk status yang diizinkan, method menolak perubahan dengan error yang dapat ditangani oleh aplikasi.

> Catatan: double underscore pada Python menggunakan name mangling, bukan proteksi privat absolut. Dalam konteks tugas ini, mekanisme tersebut digunakan sebagai demonstrasi Encapsulation.

### 7.3 Class `StudentTask` sebagai Child Class

`StudentTask` mewarisi class `Task` dan menambahkan atribut `course`.

Gambaran kode:

```python
class StudentTask(Task):
    def __init__(self, title, course, description, deadline, status="Belum Dikerjakan"):
        super().__init__(title, description, deadline, status)
        self.__course = course

    def get_details(self):
        data = super().get_details()
        data["course"] = self.__course
        return data
```

Bukti Inheritance:

- `StudentTask` merupakan child class dari `Task`.
- Menggunakan `super().__init__()` untuk menginisialisasi parent class.
- Mewarisi method dari `Task`.
- Memiliki atribut tambahan `course`.
- Meng-override `get_details()` agar detail mencakup mata kuliah.

### 7.4 Object

Object dibuat dari class `StudentTask`.

Contoh konseptual:

```python
task = StudentTask(
    title="Membuat API Flask",
    course="Pemrograman Web",
    description="Membuat API CRUD",
    deadline="2026-11-30",
    status="Belum Dikerjakan"
)
```

`StudentTask` adalah class, sedangkan `task` pada contoh tersebut adalah object.

### 7.5 `TaskManager`

`TaskManager` mengatur operasi pengelolaan tugas dan menjadi penghubung logic aplikasi dengan proses database.

Tanggung jawab:

- Menambah tugas.
- Mengambil seluruh tugas.
- Mengambil detail tugas.
- Memperbarui detail.
- Mengubah status.
- Menghapus tugas.
- Mengkoordinasikan pembentukan atau pemanfaatan object tugas dan operasi penyimpanan.

Gambaran struktur:

```python
class TaskManager:
    def add_task(self, task):
        pass

    def get_all_tasks(self):
        pass

    def get_task(self, task_id):
        pass

    def update_task(self, task_id, data):
        pass

    def change_task_status(self, task_id, status):
        pass

    def delete_task(self, task_id):
        pass
```

Kode ini adalah gambaran tanggung jawab. Implementasi database dan validasi akan dilakukan bertahap.

---

## 8. Di Mana OOP Bekerja dalam Aktivitas Web

### Saat menambah tugas

```text
Form Web
  ↓
JavaScript fetch POST
  ↓
Flask Route
  ↓
Validasi Request
  ↓
TaskManager
  ↓
StudentTask Object
  ↓
Task (parent behavior)
  ↓
SQLite
  ↓
JSON Response
  ↓
Dashboard diperbarui
```

### Saat mengubah status

```text
Pengguna memilih status
  ↓
JavaScript fetch PATCH
  ↓
Flask Route dan validasi request
  ↓
TaskManager
  ↓
Object Task/StudentTask
  ↓
change_status() melakukan validasi status
  ↓
SQLite menyimpan status baru
  ↓
JSON Response
  ↓
UI dan summary diperbarui
```

### Saat mengedit tugas

```text
Pengguna membuka edit
  ↓
Form menampilkan data saat ini
  ↓
Pengguna mengubah detail
  ↓
fetch PUT
  ↓
Flask dan validasi
  ↓
TaskManager
  ↓
Object dan database diperbarui
  ↓
Response JSON
  ↓
UI menampilkan data baru
```

---

## 9. Hubungan Fitur Web dengan OOP

| Aktivitas pengguna | Komponen backend | Hubungan OOP |
|---|---|---|
| Menambah tugas | Route, TaskManager, StudentTask, SQLite | Membentuk dan mengelola object |
| Melihat daftar | Route, TaskManager, database | Logic mengambil dan menyajikan data |
| Melihat detail | Route, TaskManager, object/data | Mengelola representasi detail |
| Mengedit | Route, TaskManager, object, database | Memperbarui data tugas |
| Mengubah status | TaskManager, Task/StudentTask | `change_status()` dan Encapsulation |
| Menghapus | Route, TaskManager, database | Mengelola operasi delete |
| Summary | Route, database, frontend | Menghitung jumlah berdasarkan status |

---

## 10. Database

Database menggunakan SQLite.

File database target:

```text
data/tasks.db
```

Tabel utama: `tasks`.

| Kolom | Tipe | Ketentuan |
|---|---|---|
| id | INTEGER | Primary key, autoincrement |
| title | TEXT | Wajib |
| course | TEXT | Wajib |
| description | TEXT | Opsional |
| deadline | TEXT | Tanggal ISO `YYYY-MM-DD` |
| status | TEXT | Wajib, harus sesuai status yang diizinkan |

Gambaran schema:

```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    course TEXT NOT NULL,
    description TEXT,
    deadline TEXT NOT NULL,
    status TEXT NOT NULL
);
```

Database harus tetap menyimpan data ketika aplikasi berhenti dan dijalankan kembali, selama file database dipertahankan.

---

## 11. Aturan Bisnis

| ID | Aturan |
|---|---|
| BR-01 | Judul wajib diisi |
| BR-02 | Mata kuliah wajib diisi |
| BR-03 | Deadline wajib valid dan menggunakan format `YYYY-MM-DD` |
| BR-04 | Status hanya Belum Dikerjakan, Sedang Dikerjakan, atau Selesai |
| BR-05 | Tugas baru memiliki status Belum Dikerjakan |
| BR-06 | ID tugas unik dan dibuat oleh SQLite |
| BR-07 | Edit detail tidak otomatis mengubah status |
| BR-08 | ID yang tidak ditemukan menghasilkan 404 |
| BR-09 | Summary dihitung dari data aktual |
| BR-10 | Seed tidak diulang secara tidak terkendali setiap restart |

---

## 12. REST API

API menggunakan Flask dan JSON.

### 12.1 Endpoint

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/tasks` | Mengambil seluruh tugas |
| GET | `/api/tasks/<id>` | Mengambil detail tugas |
| POST | `/api/tasks` | Menambahkan tugas |
| PUT | `/api/tasks/<id>` | Mengubah detail tugas |
| PATCH | `/api/tasks/<id>/status` | Mengubah status tugas |
| DELETE | `/api/tasks/<id>` | Menghapus tugas |

### 12.2 Contoh Request POST

```json
{
  "title": "Membuat API Flask",
  "course": "Pemrograman Web",
  "description": "Membuat API CRUD",
  "deadline": "2026-11-30"
}
```

Status awal akan ditetapkan oleh backend menjadi `Belum Dikerjakan`.

### 12.3 Contoh Request PATCH

```json
{
  "status": "Sedang Dikerjakan"
}
```

### 12.4 Contoh Error JSON

```json
{
  "success": false,
  "message": "Validasi data gagal",
  "errors": {
    "title": "Judul tugas wajib diisi"
  }
}
```

Format respons error yang lebih lengkap ditetapkan pada Bagian 13.

### 12.5 HTTP Status yang direncanakan

| Kondisi | HTTP Status |
|---|---|
| GET berhasil | 200 |
| Update berhasil | 200 |
| POST berhasil | 201 |
| Input tidak valid | 400 |
| JSON malformed | 400 |
| ID tidak ditemukan | 404 |
| Route tidak tersedia | 404 |
| Error internal | 500 |

Response dan status code harus konsisten. Error yang muncul tidak boleh membuat aplikasi berhenti tanpa penanganan.

---

## 13. Error Handling dan Exception Handling

Error handling merupakan kebutuhan implementasi wajib. Penanganannya dilakukan pada backend Flask dan frontend JavaScript. Sistem harus memberikan respons yang dapat dipahami pengguna, menggunakan HTTP status code yang sesuai, serta tidak membocorkan detail teknis internal.

### 13.1 Validasi dan penanganan input

Backend wajib memvalidasi data sebelum diteruskan ke logic pengelolaan tugas atau database:

- `title` wajib berupa teks dan tidak boleh kosong setelah whitespace dibersihkan.
- `course` wajib berupa teks dan tidak boleh kosong setelah whitespace dibersihkan.
- `description` bersifat opsional dan harus diproses sebagai teks.
- `deadline` wajib dan harus mengikuti format tanggal `YYYY-MM-DD` serta merupakan tanggal yang valid.
- Status hanya boleh salah satu dari `Belum Dikerjakan`, `Sedang Dikerjakan`, atau `Selesai`.
- Request JSON harus memiliki format dan tipe data yang dapat diproses.
- ID tugas harus valid dan data tugas harus ditemukan sebelum operasi update, status, atau delete dilakukan.

Validasi frontend dapat digunakan untuk membantu pengguna, tetapi validasi backend tetap menjadi pemeriksaan utama.

### 13.2 Penggunaan `try-except` pada Python

Implementasi Python wajib menunjukkan penggunaan `try-except` pada operasi yang memang berpotensi menghasilkan exception, terutama:

- Membaca dan memproses JSON request.
- Operasi database SQLite, seperti query, insert, update, dan delete, sesuai kebutuhan implementasi.
- Operasi lain yang memiliki kemungkinan kegagalan yang perlu ditangani.

Exception harus ditangani secara spesifik jika jenisnya diketahui. Hindari penggunaan `except Exception` secara berlebihan atau blok exception yang hanya mengabaikan kesalahan. Jika terjadi kesalahan internal, detail teknis dapat dicatat pada log server untuk debugging, sementara respons kepada pengguna tetap aman dan informatif.

### 13.3 Penanganan database

- Operasi database harus menangani kegagalan SQLite secara terarah.
- Transaksi yang gagal harus ditangani dengan rollback jika diperlukan.
- Koneksi dan cursor harus dikelola dengan baik agar tidak tertinggal.
- Error database tidak boleh ditampilkan sebagai traceback kepada pengguna.
- Respons internal server harus tetap menggunakan format JSON yang konsisten.

### 13.4 Format respons API

Respons sukses dan gagal menggunakan pola yang konsisten.

Contoh respons sukses:

```json
{
  "success": true,
  "message": "Tugas berhasil ditambahkan",
  "data": {
    "id": 1,
    "title": "Membuat API Flask",
    "course": "Pemrograman Web",
    "description": "Membuat API CRUD",
    "deadline": "2026-11-30",
    "status": "Belum Dikerjakan"
  }
}
```

Contoh respons validasi:

```json
{
  "success": false,
  "message": "Validasi data gagal",
  "errors": {
    "title": "Judul tugas wajib diisi"
  }
}
```

Contoh respons error umum:

```json
{
  "success": false,
  "message": "Tugas tidak ditemukan",
  "errors": null
}
```

Struktur JSON ini merupakan konvensi internal TugasKu, bukan format yang diwajibkan Flask.

### 13.5 HTTP status code

| Kondisi | HTTP Status |
|---|---|
| GET berhasil | 200 OK |
| PUT atau PATCH berhasil | 200 OK |
| POST berhasil membuat tugas | 201 Created |
| Data, JSON, atau status tidak valid | 400 Bad Request |
| ID tugas tidak ditemukan | 404 Not Found |
| Endpoint tidak tersedia | 404 Not Found |
| Kesalahan internal yang tidak terduga | 500 Internal Server Error |
| DELETE berhasil | 200 OK dengan respons JSON |

Penggunaan status code dan format respons harus konsisten pada seluruh endpoint.

### 13.6 Error handling frontend JavaScript

JavaScript harus menggunakan `try-catch` pada operasi asynchronous yang menggunakan `fetch()` dan melakukan pemeriksaan response, termasuk HTTP status serta isi response jika dapat diproses.

Frontend harus:

- Menampilkan pesan validasi yang relevan.
- Menampilkan pesan ketika tugas tidak ditemukan.
- Menampilkan pesan ketika server memberikan error.
- Menampilkan pesan ketika server tidak dapat dijangkau atau request gagal.
- Tidak memperbarui UI seolah-olah operasi berhasil ketika request gagal.
- Memperbarui daftar dan summary setelah operasi berhasil.

### 13.7 Skenario error handling yang harus diuji

Pengujian error handling setidaknya meliputi:

- Judul kosong.
- Mata kuliah kosong.
- Deadline kosong atau tanggal invalid.
- Status tidak diizinkan.
- JSON malformed atau request tidak dapat diproses.
- ID tugas tidak ditemukan saat GET, PUT, PATCH, atau DELETE.
- Kesalahan database yang disimulasikan secara terkontrol.
- API tidak dapat diakses oleh frontend.

Pengujian dianggap berhasil hanya setelah dijalankan dan hasil aktualnya dicatat. Tidak boleh mengklaim pengujian lulus berdasarkan rancangan saja.

### 13.8 Batas implementasi

Error handling tidak dimaksudkan untuk membangun sistem logging, monitoring, alerting, atau mekanisme pemulihan yang kompleks. Implementasi cukup terarah, dapat diuji, konsisten, dan sesuai skala proyek TugasKu.

---

## 14. Struktur Folder yang Direncanakan

Struktur awal sesuai blueprint PRD:

```text
tugasku/
├── app.py
├── requirements.txt
├── Dockerfile
├── README.md
├── .gitignore
├── data/
│   └── tasks.db
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

Struktur ini dipertahankan sederhana untuk proyek skala mikro. Jika pemisahan modul tambahan diperlukan selama implementasi, perubahan harus tetap menjaga scope dan dicatat secara jelas.

---

## 15. Fundamental Pemrograman yang akan ditunjukkan

Proyek akan digunakan untuk membuktikan penggunaan:

- Variabel.
- Tipe data.
- Operator aritmatika, logika, dan perbandingan.
- Conditional (`if`, `elif`, `else`).
- Perulangan (`for`, `while`) pada konteks yang relevan.
- Function.
- List.
- Dictionary.
- Class.
- Object.
- Method.
- Encapsulation.
- Inheritance.

Fundamental tersebut akan diperlihatkan pada implementasi nyata dan/atau demonstrasi kode, bukan hanya disebutkan dalam dokumentasi.

---

## 16. Git dan GitHub

Repository akan dibuat publik.

### Format commit

```text
<type>: <deskripsi singkat>
```

Contoh:

```text
feat: add task creation model
fix: reject invalid task status
refactor: separate task management logic
docs: add project setup guide
test: verify task api validation
build: add dockerfile
```

### Prinsip Git

- Satu commit untuk satu perubahan logis yang telah diuji.
- Commit harus mencerminkan perubahan nyata.
- Tidak membuat commit kosong atau history artifisial.
- Memeriksa `git status` dan `git diff` sebelum stage.
- Stage hanya file yang relevan.
- Memeriksa staged diff sebelum commit.
- Tidak memasukkan secret, credential, cache, virtual environment, atau file sementara.
- Repository publik.
- Memeriksa remote, branch, commit yang dipush, dan akses repository.

---

## 17. Docker

Docker digunakan pada tahap akhir setelah aplikasi lokal berfungsi.

Target:

- Membuat Dockerfile.
- Build image.
- Menjalankan container.
- Mengakses aplikasi melalui browser.
- Menguji API di dalam container.
- Memeriksa log.
- Menguji data persistence dengan bind mount.
- Mengelola container dan image.

Docker Compose tidak digunakan karena tidak termasuk scope PRD.

### Gambaran proses

```text
Source Code
  ↓
Dockerfile
  ↓
docker build
  ↓
Docker Image
  ↓
docker run
  ↓
Container
  ↓
Browser localhost
```

Database SQLite akan disimpan pada lokasi yang konsisten dan dipertahankan melalui bind mount agar data tidak hilang ketika container dikelola atau dibuat ulang.

---

## 18. Data Seed

Data seed menggunakan data fiktif.

Seed awal direncanakan berisi contoh tugas sesuai PRD, misalnya:

| Judul | Mata Kuliah | Deadline | Status |
|---|---|---|---|
| Membuat API Flask | Pemrograman Web | 2026-11-30 | Belum Dikerjakan |
| Laporan Basis Data | Basis Data | 2026-12-02 | Sedang Dikerjakan |
| Membuat Diagram UML | Analisis Sistem | 2026-12-04 | Selesai |
| Praktik Docker | Pemrograman | 2026-12-05 | Belum Dikerjakan |
| Dokumentasi GitHub | Pemrograman | 2026-12-06 | Sedang Dikerjakan |

Data seed harus ditangani agar tidak menggandakan data setiap kali aplikasi dijalankan.

---

## 19. Skenario Pengujian

### API

| ID | Pengujian | Hasil yang diharapkan |
|---|---|---|
| TC-01 | GET seluruh tugas | 200, list JSON |
| TC-02 | GET ID valid | 200, detail |
| TC-03 | GET ID tidak ada | 404 |
| TC-04 | POST valid | 201, tersimpan |
| TC-05 | Judul kosong | 400 |
| TC-06 | Mata kuliah kosong | 400 |
| TC-07 | Tanggal invalid | 400 |
| TC-08 | JSON malformed | 400 |
| TC-09 | Status invalid | 400 |
| TC-10 | PUT valid | 200, detail berubah |
| TC-11 | PUT ID tidak ada | 404 |
| TC-12 | PATCH valid | 200, status berubah |
| TC-13 | PATCH status invalid | 400 |
| TC-14 | DELETE ID valid | 200 atau 204, terhapus |
| TC-15 | DELETE ID tidak ada | 404 |

### UI

| ID | Pengujian | Hasil yang diharapkan |
|---|---|---|
| UI-01 | Dashboard | Tampil tanpa error |
| UI-02 | Data kosong | Empty state |
| UI-03 | Tambah tugas | Tampil setelah API sukses |
| UI-04 | Edit tugas | Perubahan tampil |
| UI-05 | Ubah status | Status dan summary berubah |
| UI-06 | Hapus tugas | Konfirmasi dan terhapus |
| UI-07 | Input invalid | Pesan error tampil |

### Database

| ID | Pengujian | Hasil yang diharapkan |
|---|---|---|
| DB-01 | Create | Data tersimpan |
| DB-02 | Update | Data berubah |
| DB-03 | Delete | Data terhapus |
| DB-04 | Restart aplikasi | Data bertahan |

### Docker

| ID | Pengujian | Hasil yang diharapkan |
|---|---|---|
| DO-01 | Build | Image berhasil |
| DO-02 | Run | Container berjalan |
| DO-03 | Browser | Dashboard dapat diakses |
| DO-04 | API | API berfungsi di container |
| DO-05 | Logs | Log dapat diperiksa |
| DO-06 | Stop/start | Container dapat dikelola |
| DO-07 | Persistence | Data pada bind mount bertahan |
| DO-08 | Cleanup | Container/image dikelola dengan benar |

Pengujian tidak boleh dinyatakan lulus sebelum benar-benar dijalankan dan hasilnya dicatat.

---

## 20. Rencana Demonstrasi Video

Durasi target: 10–15 menit.

| Segmen | Durasi | Isi |
|---|---|---|
| Pembukaan | 1 menit | Identitas dan tujuan aplikasi |
| Demo aplikasi | 2 menit | Dashboard dan CRUD |
| Kode dan GitHub | 4–5 menit | Struktur repo, fundamental, List/Dictionary, Class/Object, Encapsulation, Inheritance |
| API dan Error Handling | 3–4 menit | Request-response, JSON, endpoint, validasi, error |
| Docker | 3–4 menit | Dockerfile, build, run, dan aplikasi di container |

Durasi dapat disesuaikan agar seluruh bagian penting terdemonstrasi dalam batas 10–15 menit yang ditetapkan tugas.

---

## 21. Alur Pengerjaan End-to-End

Pengerjaan mengikuti `TASK.md`, tidak melompati tahap.

1. Pelajari panduan tugas, rubrik, PRD, AGENTS.md, dan TASK.md.
2. Periksa Python, VS Code, Git, dan Docker yang tersedia.
3. Siapkan folder proyek, README awal, dan `.gitignore`.
4. Pelajari dan praktik variabel, tipe data, serta operator.
5. Praktik conditional dan loop.
6. Pelajari function.
7. Praktik List dan Dictionary.
8. Implementasikan class `Task`.
9. Implementasikan `StudentTask`.
10. Uji Encapsulation dan Inheritance.
11. Implementasikan `TaskManager`.
12. Implementasikan SQLite, schema, dan seed.
13. Implementasikan Flask API CRUD.
14. Tambahkan validasi, JSON, error handling, dan HTTP status.
15. Uji API secara terpisah.
16. Bangun dashboard HTML/CSS/JavaScript.
17. Integrasikan frontend dengan `fetch()`.
18. Uji CRUD dari UI.
19. Tinjau perubahan, commit, dan push ke GitHub.
20. Siapkan Dockerfile.
21. Build dan run container.
22. Uji aplikasi, API, log, dan persistence.
23. Periksa README, repository, history, dan hasil pengujian.
24. Rekam video 10–15 menit.
25. Siapkan submission.

Setiap tugas dalam `TASK.md` harus selesai dan terverifikasi sebelum melanjutkan.

---

## 22. Kesesuaian dengan Rubrik Tugas

| Ketentuan rubrik | Implementasi dalam proyek |
|---|---|
| Variabel dan tipe data | Digunakan dalam logic aplikasi |
| Operator | Digunakan dalam validasi dan logic |
| Conditional | Validasi dan kondisi aplikasi |
| Loop | Pemrosesan list dan data |
| Function | Function dan method terstruktur |
| List | Pengelolaan data sementara dan hasil |
| Dictionary | Data tugas dan JSON |
| Class/Object | `Task`, `StudentTask`, dan object |
| Encapsulation | Atribut double underscore dan method validasi/perubahan |
| Inheritance | `StudentTask(Task)` |
| GitHub | Repository publik |
| Commit bertahap | Commit bermakna dan nyata |
| REST API | Endpoint CRUD |
| JSON | Format pertukaran data |
| Error Handling | Validasi, pesan error, dan HTTP status |
| Docker | Dockerfile, build, dan run |
| Demonstrasi | Video 10–15 menit |

Kriteria yang telah dirancang belum dianggap terpenuhi sampai implementasi dan pengujian menunjukkan bukti.

---

## 23. Keputusan yang Dikunci

- Nama sistem: TugasKu.
- Deskripsi: aplikasi web lokal untuk pengelolaan tugas mahasiswa.
- Nama repository yang disarankan: `tugasku`.
- Aplikasi web satu halaman.
- Single-user dan lokal.
- Python.
- Flask.
- SQLite.
- HTML, CSS, JavaScript.
- REST API dan JSON.
- CRUD tugas.
- Summary jumlah tugas.
- OOP: Class/Object, Encapsulation, Inheritance.
- Git dan GitHub repository publik.
- Docker, tanpa Docker Compose.
- Data contoh/fiktif.
- Video demonstrasi 10–15 menit.
- Tidak menambahkan fitur di luar PRD.

---

## 24. Prinsip Pendampingan dan Implementasi

Pengerjaan dilakukan secara bertahap dan berbasis pemahaman.

Untuk setiap tugas:

1. Jelaskan konsep.
2. Jelaskan alasan konsep digunakan.
3. Berikan instruksi yang jelas.
4. Tulis kode secara bertahap.
5. Bedah bagian penting kode.
6. Praktik di VS Code.
7. Verifikasi hasil aktual.
8. Perbaiki error yang ditemukan.
9. Buat commit bermakna setelah checkpoint lulus.
10. Lanjut ke tugas berikutnya setelah checkpoint dipahami.

**Tidak melompati tugas. Tidak menambah fitur tanpa persetujuan. Tidak mengklaim pengujian lulus tanpa bukti. PRD menjadi batas kebutuhan, dan TASK.md menjadi urutan pengerjaan.**

---

## 25. Kesimpulan

Student Task Manager dirancang sebagai aplikasi web sederhana yang tetap memenuhi cakupan tugas pemrograman, OOP, API, database, GitHub, dan Docker.

Dari sisi pengguna, sistem menyediakan dashboard, form, daftar tugas, serta kontrol CRUD. Dari sisi backend, aplikasi menggunakan Flask API, logic pengelolaan tugas, object dari class `Task` dan `StudentTask`, serta SQLite.

OOP diterapkan pada bagian logic aplikasi. Encapsulation digunakan untuk mengendalikan perubahan data melalui method, sedangkan Inheritance digunakan melalui `StudentTask` yang mewarisi `Task`. `TaskManager` mengatur operasi aplikasi agar logic tidak menumpuk pada route Flask.

Implementasi akan mengikuti PRD dan `TASK.md` secara berurutan. Prioritasnya bukan memperbanyak fitur, tetapi membangun sistem yang berfungsi, menguji setiap bagian, memahami kode, dan dapat menjelaskan serta membuktikan seluruh kriteria tugas saat demonstrasi.
