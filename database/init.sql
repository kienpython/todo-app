-- Script này chạy tự động khi PostgreSQL container khởi động lần đầu
-- (đặt trong /docker-entrypoint-initdb.d/)

CREATE TABLE IF NOT EXISTS todos (
    id         SERIAL PRIMARY KEY,
    title      VARCHAR(200) NOT NULL,
    completed  BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Thêm vài dữ liệu mẫu để test
INSERT INTO todos (title, completed) VALUES
    ('Setup Docker Compose',       TRUE),
    ('Viết Dockerfile cho backend', TRUE),
    ('Cấu hình CI/CD pipeline',    FALSE),
    ('Deploy lên Kubernetes',      FALSE),
    ('Cài Prometheus + Grafana',   FALSE);
