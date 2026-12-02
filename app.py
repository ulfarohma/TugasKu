"""Aplikasi Flask REST API untuk TugasKu."""

import os
import sqlite3

from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import BadRequest

from database import DEFAULT_DB_PATH, init_db, seed_tasks
from models import StudentTask
from task_manager import TaskManager
from validators import validate_status, validate_task_input


# === 1. Helper Format Respons JSON & Validasi Request ===
def _json_success(message, data=None, status_code=200, extra=None):
    """Membentuk respons JSON sukses yang konsisten sesuai konvensi PRD."""
    payload = {
        "success": True,
        "message": message,
        "data": data,
    }
    if extra:
        payload.update(extra)
    return jsonify(payload), status_code


def _json_error(message, status_code, errors=None):
    """Membentuk respons JSON gagal yang konsisten tanpa membocorkan detail internal."""
    return (
        jsonify(
            {
                "success": False,
                "message": message,
                "errors": errors,
            }
        ),
        status_code,
    )


def _parse_json_object():
    """Membaca body JSON request dan memastikan bentuknya berupa JSON object."""
    try:
        # Tangkap BadRequest kalau klien mengirim JSON yang sintaksnya rusak (malformed),
        # supaya server tidak crash dan tetap membalas rapi dengan HTTP 400.
        payload = request.get_json(force=False, silent=False)
    except BadRequest:
        return None, _json_error("Format JSON tidak valid atau malformed", 400)

    # Tolak juga kalau body-nya valid JSON tapi bukan object (misal array [] atau angka)
    if not isinstance(payload, dict):
        return None, _json_error("Body request harus berupa JSON object", 400)

    return payload, None


def _validate_task_payload(payload):
    """Memvalidasi payload untuk pembuatan atau pembaruan detail tugas."""
    title = payload.get("title")
    course = payload.get("course")
    deadline = payload.get("deadline")
    description = payload.get("description", "")

    # Jalankan validator terpusat dulu sebelum data dikirim ke layer OOP StudentTask
    is_valid, errors = validate_task_input(title, course, deadline)

    if description is None:
        clean_description = ""
    elif isinstance(description, str):
        clean_description = description.strip()
    else:
        is_valid = False
        errors["description"] = "Deskripsi tugas harus berupa teks"
        clean_description = ""

    # Kalau ada satu saja field yang gagal validasi, langsung hentikan di sini (HTTP 400)
    if not is_valid:
        return None, _json_error("Validasi data gagal", 400, errors=errors)

    return {
        "title": title.strip(),
        "course": course.strip(),
        "description": clean_description,
        "deadline": deadline,
    }, None


# === 2. Inisialisasi Aplikasi Flask (App Factory) ===
def create_app(db_path=DEFAULT_DB_PATH, seed_on_start=True):
    """Factory untuk membuat dan mengonfigurasi instance aplikasi Flask TugasKu."""
    flask_app = Flask(__name__)

    # Pastikan tabel SQLite siap dan data awal fiktif terisi sekali saat pertama kali jalan
    init_db(db_path)
    if seed_on_start:
        seed_tasks(db_path)

    task_manager = TaskManager(db_path=db_path)
    flask_app.extensions["task_manager"] = task_manager

    # === 3. Route Halaman Utama Dashboard ===
    @flask_app.route("/", methods=["GET"])
    def index():
        template_path = os.path.join(flask_app.root_path, "templates", "index.html")
        if os.path.exists(template_path):
            return render_template("index.html")
        return (
            "<h1>TugasKu</h1><p>API Flask berjalan. Dashboard UI akan dibuat pada Fase 6.</p>",
            200,
        )

    # === 4. Endpoint REST API TugasKu (6 Endpoint Resmi PRD) ===
    # 4.1 Ambil semua tugas beserta ringkasan jumlah per status (GET -> 200)
    @flask_app.route("/api/tasks", methods=["GET"])
    def list_tasks():
        try:
            tasks = task_manager.get_all_tasks()
            summary = task_manager.get_summary()
            return _json_success(
                "Daftar tugas berhasil diambil",
                data=tasks,
                status_code=200,
                extra={"summary": summary},
            )
        except sqlite3.Error:
            # Error database asli cukup dicatat di log server untuk debugging; ke user
            # cukup kirim pesan aman (500) tanpa membocorkan traceback atau detail SQL.
            flask_app.logger.exception("Gagal mengambil daftar tugas dari SQLite")
            return _json_error("Terjadi kesalahan internal pada server", 500)

    # 4.2 Ambil detail satu tugas berdasarkan ID (GET -> 200 / 404)
    @flask_app.route("/api/tasks/<int:task_id>", methods=["GET"])
    def get_task_detail(task_id):
        try:
            task = task_manager.get_task(task_id)
            # Jika TaskManager mengembalikan None, berarti ID tersebut memang tidak ada (HTTP 404)
            if task is None:
                return _json_error("Tugas tidak ditemukan", 404)
            return _json_success("Detail tugas berhasil diambil", data=task, status_code=200)
        except sqlite3.Error:
            flask_app.logger.exception("Gagal mengambil detail tugas dari SQLite")
            return _json_error("Terjadi kesalahan internal pada server", 500)

    # 4.3 Tambah tugas baru dengan status default "Belum Dikerjakan" (POST -> 201 / 400)
    @flask_app.route("/api/tasks", methods=["POST"])
    def create_task():
        # Tahap 1: pastikan body request benar-benar JSON object yang valid
        payload, err_response = _parse_json_object()
        if err_response:
            return err_response

        # Tahap 2: validasi kelengkapan dan format input (title, course, deadline)
        cleaned, err_response = _validate_task_payload(payload)
        if err_response:
            return err_response

        try:
            # Tahap 3: bungkus data bersih menjadi object StudentTask (otomatis default "Belum Dikerjakan")
            # lalu simpan ke SQLite lewat TaskManager
            task = StudentTask(
                title=cleaned["title"],
                course=cleaned["course"],
                description=cleaned["description"],
                deadline=cleaned["deadline"],
            )
            created = task_manager.add_task(task)
            return _json_success("Tugas berhasil ditambahkan", data=created, status_code=201)
        except ValueError as exc:
            # Error validasi bisnis dari layer OOP ditangkap dan dikembalikan sebagai HTTP 400
            return _json_error(str(exc), 400)
        except sqlite3.Error:
            flask_app.logger.exception("Gagal menyimpan tugas baru ke SQLite")
            return _json_error("Terjadi kesalahan internal pada server", 500)

    # 4.4 Edit detail tugas tanpa mengubah status saat ini (PUT -> 200 / 400 / 404)
    @flask_app.route("/api/tasks/<int:task_id>", methods=["PUT"])
    def update_task_detail(task_id):
        payload, err_response = _parse_json_object()
        if err_response:
            return err_response

        cleaned, err_response = _validate_task_payload(payload)
        if err_response:
            return err_response

        try:
            updated = task_manager.update_task(task_id, cleaned)
            if updated is None:
                return _json_error("Tugas tidak ditemukan", 404)
            return _json_success("Detail tugas berhasil diperbarui", data=updated, status_code=200)
        except ValueError as exc:
            return _json_error(str(exc), 400)
        except sqlite3.Error:
            flask_app.logger.exception("Gagal memperbarui tugas di SQLite")
            return _json_error("Terjadi kesalahan internal pada server", 500)

    # 4.5 Ubah status tugas melalui validasi OOP (PATCH -> 200 / 400 / 404)
    @flask_app.route("/api/tasks/<int:task_id>/status", methods=["PATCH"])
    def update_task_status(task_id):
        payload, err_response = _parse_json_object()
        if err_response:
            return err_response

        new_status = payload.get("status")
        status_ok, status_msg = validate_status(new_status)
        if not status_ok:
            return _json_error(
                "Validasi data gagal",
                400,
                errors={"status": status_msg},
            )

        try:
            updated = task_manager.change_task_status(task_id, new_status)
            if updated is None:
                return _json_error("Tugas tidak ditemukan", 404)
            return _json_success("Status tugas berhasil diperbarui", data=updated, status_code=200)
        except ValueError as exc:
            return _json_error(str(exc), 400)
        except sqlite3.Error:
            flask_app.logger.exception("Gagal memperbarui status tugas di SQLite")
            return _json_error("Terjadi kesalahan internal pada server", 500)

    # 4.6 Hapus tugas berdasarkan ID (DELETE -> 200 / 404)
    @flask_app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
    def remove_task(task_id):
        try:
            deleted = task_manager.delete_task(task_id)
            if not deleted:
                return _json_error("Tugas tidak ditemukan", 404)
            return _json_success(
                "Tugas berhasil dihapus",
                data={"id": task_id},
                status_code=200,
            )
        except sqlite3.Error:
            flask_app.logger.exception("Gagal menghapus tugas dari SQLite")
            return _json_error("Terjadi kesalahan internal pada server", 500)

    # === 5. Penanganan Error Global (404, 405, 500) ===
    # Handler global ini memastikan kalau ada URL yang salah ketik, method HTTP keliru,
    # atau error tak terduga, Flask tetap membalas JSON yang konsisten (bukan halaman HTML error).
    @flask_app.errorhandler(404)
    def handle_not_found(_error):
        return _json_error("Endpoint tidak ditemukan", 404)

    @flask_app.errorhandler(405)
    def handle_method_not_allowed(_error):
        return _json_error("Method HTTP tidak diizinkan", 405)

    @flask_app.errorhandler(500)
    def handle_internal_error(_error):
        return _json_error("Terjadi kesalahan internal pada server", 500)

    return flask_app


# === 6. Titik Masuk Menjalankan Server Lokal ===
app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
