"""Pengujian unit untuk class Task dan StudentTask (Fase 3)."""

from models import StudentTask, Task


def assert_raises_value_error(fn, *args, **kwargs):
    """Memastikan pemanggilan fungsi memunculkan ValueError."""
    try:
        fn(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError(f"Harusnya memunculkan ValueError untuk {fn.__name__}")


def test_task_creation_uses_default_status():
    task = Task(
        title="Membuat API Flask",
        description="Membuat API CRUD",
        deadline="2026-11-30",
    )
    assert task.get_details() == {
        "title": "Membuat API Flask",
        "description": "Membuat API CRUD",
        "deadline": "2026-11-30",
        "status": "Belum Dikerjakan",
    }


def test_task_creation_accepts_none_description():
    task = Task(
        title="Praktik Docker",
        description=None,
        deadline="2026-12-05",
        status="Sedang Dikerjakan",
    )
    assert task.get_details()["description"] == ""
    assert task.get_details()["status"] == "Sedang Dikerjakan"


def test_task_encapsulation_hides_private_attributes():
    task = Task("Laporan Basis Data", "Bab 1", "2026-12-02")
    for attr in ("__title", "__description", "__deadline", "__status"):
        try:
            getattr(task, attr)
        except AttributeError:
            continue
        raise AssertionError(f"Atribut privat {attr} tidak boleh diakses langsung")


def test_task_rejects_invalid_initial_inputs():
    assert_raises_value_error(Task, "", "Deskripsi", "2026-11-30")
    assert_raises_value_error(Task, "Judul", 123, "2026-11-30")
    assert_raises_value_error(Task, "Judul", "Deskripsi", "2026-02-30")
    assert_raises_value_error(Task, "Judul", "Deskripsi", "2026-11-30", "Tertunda")


def test_change_status_valid_and_invalid():
    task = Task("Diagram UML", "Use case", "2026-12-04")
    task.change_status("Sedang Dikerjakan")
    assert task.get_details()["status"] == "Sedang Dikerjakan"

    task.change_status("Selesai")
    assert task.get_details()["status"] == "Selesai"

    assert_raises_value_error(task.change_status, "Batal")
    assert task.get_details()["status"] == "Selesai"


def test_update_details_preserves_status_and_validates_inputs():
    task = Task("Judul Lama", "Deskripsi Lama", "2026-12-01", "Sedang Dikerjakan")
    task.update_details("Judul Baru", "Deskripsi Baru", "2026-12-15")

    assert task.get_details() == {
        "title": "Judul Baru",
        "description": "Deskripsi Baru",
        "deadline": "2026-12-15",
        "status": "Sedang Dikerjakan",
    }

    assert_raises_value_error(task.update_details, "  ", "Deskripsi", "2026-12-15")
    assert_raises_value_error(task.update_details, "Judul", "Deskripsi", "15-12-2026")
    assert task.get_details()["title"] == "Judul Baru"
    assert task.get_details()["deadline"] == "2026-12-15"


def test_student_task_inherits_from_task_and_adds_course():
    student_task = StudentTask(
        title="Membuat API Flask",
        course="Pemrograman Web",
        description="Membuat API CRUD",
        deadline="2026-11-30",
    )
    assert isinstance(student_task, Task)
    assert issubclass(StudentTask, Task)
    assert student_task.get_details() == {
        "title": "Membuat API Flask",
        "course": "Pemrograman Web",
        "description": "Membuat API CRUD",
        "deadline": "2026-11-30",
        "status": "Belum Dikerjakan",
    }


def test_student_task_encapsulation_and_course_validation():
    student_task = StudentTask("Diagram UML", "Analisis Sistem", None, "2026-12-04")
    for attr in ("__course", "__title", "__status"):
        try:
            getattr(student_task, attr)
        except AttributeError:
            continue
        raise AssertionError(f"Atribut privat {attr} tidak boleh diakses langsung")

    assert_raises_value_error(
        StudentTask, "Judul", "", "Deskripsi", "2026-12-04"
    )
    assert_raises_value_error(
        StudentTask, "Judul", "   ", "Deskripsi", "2026-12-04"
    )
    assert_raises_value_error(
        StudentTask, "Judul", 123, "Deskripsi", "2026-12-04"
    )


def test_student_task_inherited_change_status_and_update_details():
    student_task = StudentTask(
        title="Laporan Basis Data",
        course="Basis Data",
        description="Bab 1",
        deadline="2026-12-02",
    )
    student_task.change_status("Sedang Dikerjakan")
    assert student_task.get_details()["status"] == "Sedang Dikerjakan"

    student_task.update_details(
        title="Laporan Basis Data Revisi",
        course="Basis Data Lanjut",
        description="Bab 1 dan 2",
        deadline="2026-12-08",
    )
    assert student_task.get_details() == {
        "title": "Laporan Basis Data Revisi",
        "course": "Basis Data Lanjut",
        "description": "Bab 1 dan 2",
        "deadline": "2026-12-08",
        "status": "Sedang Dikerjakan",
    }

    assert_raises_value_error(
        student_task.update_details, "Judul", "  ", "Deskripsi", "2026-12-08"
    )
    assert student_task.get_details()["course"] == "Basis Data Lanjut"


def run_all_tests():
    tests = [
        test_task_creation_uses_default_status,
        test_task_creation_accepts_none_description,
        test_task_encapsulation_hides_private_attributes,
        test_task_rejects_invalid_initial_inputs,
        test_change_status_valid_and_invalid,
        test_update_details_preserves_status_and_validates_inputs,
        test_student_task_inherits_from_task_and_adds_course,
        test_student_task_encapsulation_and_course_validation,
        test_student_task_inherited_change_status_and_update_details,
    ]
    for test_fn in tests:
        test_fn()
        print(f"PASS: {test_fn.__name__}")
    print(f"\n{len(tests)}/{len(tests)} pengujian Task & StudentTask lulus.")


if __name__ == "__main__":
    run_all_tests()
