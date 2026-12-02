"""Pengujian struktur list dan dictionary simulasi tugas."""

from validators import ALLOWED_STATUSES
from task_data import count_tasks_by_status, tasks


TASK_FIELDS = ("title", "course", "description", "deadline", "status")


def test_tasks_is_list_with_dictionary_items():
    assert isinstance(tasks, list)
    assert len(tasks) == 2
    assert all(isinstance(task, dict) for task in tasks)


def test_task_dictionaries_have_expected_fields():
    for task in tasks:
        assert set(task.keys()) == set(TASK_FIELDS)
        for field in TASK_FIELDS:
            assert isinstance(task[field], str)
            assert task[field] != ""


def test_summary_contains_all_allowed_statuses():
    summary = count_tasks_by_status(tasks)
    assert set(summary.keys()) == set(ALLOWED_STATUSES)


def test_summary_counts_match_sample_tasks_and_keeps_zero():
    summary = count_tasks_by_status(tasks)
    assert summary == {
        "Belum Dikerjakan": 1,
        "Sedang Dikerjakan": 1,
        "Selesai": 0,
    }


def test_invalid_status_raises_value_error_without_changing_samples():
    invalid_task = tasks[0].copy()
    invalid_task["status"] = "Tertunda"

    try:
        count_tasks_by_status([invalid_task])
    except ValueError as error:
        assert str(error) != ""
    else:
        raise AssertionError("Status tidak valid seharusnya ditolak")

    assert tasks[0]["status"] == "Belum Dikerjakan"


def test_append_task_to_temporary_list():
    original_tasks = tasks.copy()
    temporary_tasks = tasks.copy()
    original_count = len(temporary_tasks)
    new_task = {
        "title": "Membuat presentasi",
        "course": "Komunikasi",
        "description": "Menyiapkan presentasi kelompok",
        "deadline": "2026-12-15",
        "status": "Belum Dikerjakan",
    }

    temporary_tasks.append(new_task)

    assert len(temporary_tasks) == original_count + 1
    assert new_task in temporary_tasks
    assert tasks == original_tasks


def test_update_attribute_in_temporary_dictionary():
    original_task = tasks[0].copy()
    temporary_task = tasks[0].copy()

    assert temporary_task["status"] == "Belum Dikerjakan"
    temporary_task["status"] = "Selesai"

    assert temporary_task["status"] == "Selesai"
    assert tasks[0] == original_task


def test_pop_task_from_temporary_list():
    original_tasks = tasks.copy()
    temporary_tasks = tasks.copy()
    original_count = len(temporary_tasks)
    expected_removed_task = temporary_tasks[-1]

    removed_task = temporary_tasks.pop()

    assert removed_task is expected_removed_task
    assert len(temporary_tasks) == original_count - 1
    assert tasks == original_tasks


def run_all_tests():
    tests = [
        test_tasks_is_list_with_dictionary_items,
        test_task_dictionaries_have_expected_fields,
        test_summary_contains_all_allowed_statuses,
        test_summary_counts_match_sample_tasks_and_keeps_zero,
        test_invalid_status_raises_value_error_without_changing_samples,
        test_append_task_to_temporary_list,
        test_update_attribute_in_temporary_dictionary,
        test_pop_task_from_temporary_list,
    ]
    failures = 0

    for test_fn in tests:
        try:
            test_fn()
        except AssertionError as error:
            failures += 1
            print(f"FAIL: {test_fn.__name__} - {error}")
        else:
            print(f"PASS: {test_fn.__name__}")

    print(f"\n{len(tests) - failures}/{len(tests)} pengujian lulus.")
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    run_all_tests()
