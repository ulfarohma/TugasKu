# === 1. Base Image Python 3.12 Ringan ===
FROM python:3.12-slim

# === 2. Pengaturan Environment Python di Dalam Container ===
# Mencegah pembuatan file .pyc dan memastikan log Flask langsung tampil di docker logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# === 3. Direktori Kerja Aplikasi ===
WORKDIR /app

# === 4. Instalasi Dependensi Flask ===
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# === 5. Salin File Aplikasi TugasKu yang Diperlukan ===
COPY app.py database.py models.py task_manager.py validators.py ./
COPY templates/ ./templates/
COPY static/ ./static/

# Siapkan folder data/ untuk titik bind mount database SQLite (data/tasks.db)
RUN mkdir -p /app/data

# === 6. Port Aplikasi dan Perintah Menjalankan Server ===
EXPOSE 5000
CMD ["python", "app.py"]
