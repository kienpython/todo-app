FROM python:3.12-slim

WORKDIR /app

# Cài dependencies trước (tận dụng Docker layer cache)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY app.py .

# Tạo user non-root cho bảo mật
RUN adduser --disabled-password --gecos '' appuser
USER appuser

EXPOSE 5000

# Dùng gunicorn cho production
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
