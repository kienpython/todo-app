# Taskly — Todo App

Ứng dụng Todo đơn giản dùng cho lộ trình học DevOps.

## Stack

| Layer    | Tech              |
|----------|-------------------|
| Frontend | HTML/CSS/JS + Nginx |
| Backend  | Python Flask      |
| Database | PostgreSQL 16     |

## Cấu trúc thư mục

```
todo-app/
├── frontend/
│   ├── index.html      # UI
│   ├── nginx.conf      # Nginx config
│   └── Dockerfile
├── backend/
│   ├── app.py          # Flask API
│   ├── requirements.txt
│   └── Dockerfile
├── database/
│   └── init.sql        # Schema + seed data
├── docker-compose.yml  # Chạy local
└── README.md
```

## Chạy local

```bash
docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- Health check: http://localhost:5000/health

## API Endpoints

| Method | Endpoint           | Mô tả               |
|--------|--------------------|---------------------|
| GET    | /health            | Health check        |
| GET    | /api/todos         | Lấy tất cả todo     |
| GET    | /api/todos/:id     | Lấy một todo        |
| POST   | /api/todos         | Tạo todo mới        |
| PUT    | /api/todos/:id     | Cập nhật todo       |
| DELETE | /api/todos/:id     | Xóa todo            |

### Ví dụ request

```bash
# Tạo todo mới
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Deploy lên K8s"}'

# Toggle completed
curl -X PUT http://localhost:5000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

## Environment variables (Backend)

| Biến       | Mặc định  | Mô tả            |
|------------|-----------|------------------|
| DB_HOST    | localhost | PostgreSQL host  |
| DB_PORT    | 5432      | PostgreSQL port  |
| DB_NAME    | tododb    | Database name    |
| DB_USER    | postgres  | DB username      |
| DB_PASS    | postgres  | DB password      |
| PORT       | 5000      | App port         |
| FLASK_ENV  | production| development/production |
