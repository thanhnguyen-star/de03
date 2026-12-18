# de03 - Ứng dụng quản lý User (Flask + Database) Ca 2

Ứng dụng web hiển thị và thêm dữ liệu vào bảng `user(id, name)`.
Hỗ trợ PostgreSQL qua biến môi trường `DATABASE_URL` (mặc định dùng SQLite `users.db` nếu không cấu hình).

## Cách chạy local

```bash
pip install -r requirements.txt
python app.py
```

Truy cập: `http://localhost:5000`

## Cách chạy bằng Docker Compose (kèm PostgreSQL + named volume)

```bash
docker compose up -d --build
```

Truy cập: `http://localhost:5000`

## Cách deploy (CI/CD với GitHub Actions + Render)

- Hosting: Render Web Service (Runtime `Python 3`, Build: `pip install -r requirements.txt`, Start: `gunicorn -w 1 app:app`).
- Lưu `Deploy Hook` của Render vào GitHub Secret tên `RENDER_DEPLOY_HOOK`.
- Khi push code lên nhánh `main` hoặc merge Pull Request vào `main`, GitHub Actions tự động kiểm tra ứng dụng và gọi webhook deploy lên Render.
