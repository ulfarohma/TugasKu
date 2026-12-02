"""Pengujian unit untuk fungsi validasi input tugas (Fase 2 Task 1)."""

import unittest
from inspect import signature

from validators import (
    ALLOWED_STATUSES,
    validate_course,
    validate_deadline,
    validate_status,
    validate_task_input,
    validate_title,
)


def test_allowed_statuses_matches_prd():
    assert ALLOWED_STATUSES == (
        "Belum Dikerjakan",
        "Sedang Dikerjakan",
        "Selesai",
    )


def test_valid_task_input():
    is_valid, errors = validate_task_input(
        title="Membuat API Flask",
        course="Pemrograman Web",
        deadline="2026-11-30",
        status="Belum Dikerjakan",
    )
    assert is_valid is True
    assert errors == {}


def test_valid_title():
    assert validate_title("Membuat API Flask") == (True, "")


def test_valid_course():
    assert validate_course("Pemrograman Web") == (True, "")


def test_validate_task_input_uses_default_status_when_omitted():
    is_valid, errors = validate_task_input(
        title="Membuat API Flask",
        course="Pemrograman Web",
        deadline="2026-11-30",
    )
    assert is_valid is True
    assert errors == {}
    assert (
        signature(validate_task_input).parameters["status"].default
        == "Belum Dikerjakan"
    )


def test_valid_all_allowed_statuses():
    for status in ("Belum Dikerjakan", "Sedang Dikerjakan", "Selesai"):
        is_valid, message = validate_status(status)
        assert is_valid is True
        assert message == ""


def test_invalid_empty_and_non_string_title():
    for bad_title in ("", "   ", None, 123):
        is_valid, message = validate_title(bad_title)
        assert is_valid is False
        assert message != ""


def test_invalid_empty_and_non_string_course():
    for bad_course in ("", "   ", None, 456):
        is_valid, message = validate_course(bad_course)
        assert is_valid is False
        assert message != ""


def test_invalid_deadline_format():
    bad_formats = (
        "30-11-2026",
        "2026/11/30",
        "2026-1-5",
        " 2026-11-30",
        "2026-11-30 ",
        "",
        "   ",
        None,
        20261130,
    )
    for bad_date in bad_formats:
        is_valid, message = validate_deadline(bad_date)
        assert is_valid is False, f"Harusnya ditolak: {bad_date!r}"
        assert message != ""


def test_invalid_calendar_date():
    impossible_dates = ("2026-02-30", "2026-13-01", "2025-02-29", "2026-04-31")
    for bad_date in impossible_dates:
        is_valid, message = validate_deadline(bad_date)
        assert is_valid is False, f"Tanggal mustahil harus ditolak: {bad_date!r}"
        assert message != ""


def test_invalid_status():
    for bad_status in ("Tertunda", "selesai", "", "   ", None, 1):
        is_valid, message = validate_status(bad_status)
        assert is_valid is False, f"Status tidak valid harus ditolak: {bad_status!r}"
        assert message != ""


def test_validate_task_input_collects_multiple_errors():
    is_valid, errors = validate_task_input(
        title=" ",
        course="",
        deadline="2026-02-30",
        status="Selesai Cepat",
    )
    assert is_valid is False
    assert set(errors.keys()) == {"title", "course", "deadline", "status"}


VALIDATOR_TESTS = [
    test_allowed_statuses_matches_prd,
    test_valid_task_input,
    test_valid_title,
    test_valid_course,
    test_validate_task_input_uses_default_status_when_omitted,
    test_valid_all_allowed_statuses,
    test_invalid_empty_and_non_string_title,
    test_invalid_empty_and_non_string_course,
    test_invalid_deadline_format,
    test_invalid_calendar_date,
    test_invalid_status,
    test_validate_task_input_collects_multiple_errors,
]


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite()
    for test_fn in VALIDATOR_TESTS:
        suite.addTest(
            unittest.FunctionTestCase(test_fn, description=test_fn.__name__)
        )
    return suite


def run_all_tests():
    for test_fn in VALIDATOR_TESTS:
        test_fn()
        print(f"PASS: {test_fn.__name__}")
    print(f"\nSemua {len(VALIDATOR_TESTS)} pengujian lulus.")


if __name__ == "__main__":
    run_all_tests()
