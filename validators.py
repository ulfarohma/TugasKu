"""Fungsi validasi input tugas untuk proyek TugasKu."""

from datetime import datetime

# === 1. Daftar Status Tugas Resmi (Aturan Bisnis PRD) ===
ALLOWED_STATUSES = (
    "Belum Dikerjakan",
    "Sedang Dikerjakan",
    "Selesai",
)


# === 2. Validasi Teks Wajib (Judul & Mata Kuliah) ===
def validate_required_text(value, field_label):
    """Memastikan input bertipe string dan tidak kosong setelah di-trim."""
    if not isinstance(value, str):
        return False, f"{field_label} harus berupa teks"

    # strip() memastikan input berisi spasi saja tetap dianggap kosong
    if value.strip() == "":
        return False, f"{field_label} wajib diisi"

    return True, ""


def validate_title(title):
    """Memvalidasi judul tugas."""
    return validate_required_text(title, "Judul tugas")


def validate_course(course):
    """Memvalidasi nama mata kuliah."""
    return validate_required_text(course, "Mata kuliah")


# === 3. Validasi Tanggal Deadline (Format Ketat YYYY-MM-DD) ===
def validate_deadline(deadline):
    """Memvalidasi deadline dalam format ketat YYYY-MM-DD dan tanggal kalender valid."""
    if not isinstance(deadline, str):
        return False, "Deadline harus berupa teks dengan format YYYY-MM-DD"

    # Panjang harus tepat 10 karakter (YYYY-MM-DD) agar format ringkas seperti 2026-1-5 ditolak
    if len(deadline) != 10:
        return False, "Deadline harus menggunakan format YYYY-MM-DD"

    try:
        # strptime otomatis menolak tanggal kalender yang mustahil seperti 2026-02-30
        parsed_date = datetime.strptime(deadline, "%Y-%m-%d")
    except ValueError:
        return False, "Deadline tidak valid atau bukan tanggal kalender yang benar"

    # Pastikan komponen tahun, bulan, hari tepat 4-2-2 digit (menolak misal 2026-1-05)
    if parsed_date.strftime("%Y-%m-%d") != deadline:
        return False, "Deadline harus menggunakan format YYYY-MM-DD"

    return True, ""


# === 4. Validasi Status Tugas & Gabungan Seluruh Input ===
def validate_status(status):
    """Memvalidasi status tugas terhadap daftar status yang diizinkan PRD."""
    if not isinstance(status, str):
        return False, "Status tugas harus berupa teks"

    if status not in ALLOWED_STATUSES:
        allowed_text = ", ".join(ALLOWED_STATUSES)
        return False, f"Status tugas harus salah satu dari: {allowed_text}"

    return True, ""


def validate_task_input(title, course, deadline, status="Belum Dikerjakan"):
    """Memvalidasi seluruh field wajib tugas dan mengembalikan (is_valid, errors)."""
    # Kumpulkan error per field agar API bisa memberi pesan spesifik sekaligus
    errors = {}

    title_valid, title_msg = validate_title(title)
    if not title_valid:
        errors["title"] = title_msg

    course_valid, course_msg = validate_course(course)
    if not course_valid:
        errors["course"] = course_msg

    deadline_valid, deadline_msg = validate_deadline(deadline)
    if not deadline_valid:
        errors["deadline"] = deadline_msg

    status_valid, status_msg = validate_status(status)
    if not status_valid:
        errors["status"] = status_msg

    return len(errors) == 0, errors
