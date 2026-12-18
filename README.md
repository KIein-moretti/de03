# Ứng dụng quản lý User — Đề 04 (Repository `de03`)

Ứng dụng web nhỏ viết bằng **Python Flask** kết nối **MySQL 8** (bảng `user(id, name)`), hỗ trợ xem danh sách và thêm user mới.

## 1. Cách chạy local

### Cách 1: Chạy bằng Docker Compose (Khuyên dùng)
```bash
docker compose up -d --build
```
Sau đó mở trình duyệt truy cập: `http://localhost:5004`

### Cách 2: Chạy trực tiếp bằng Python
```bash
pip install -r requirements.txt
python app.py
```
*(Cần có MySQL đang chạy và tạo sẵn database `de03db` bằng file `init.sql`.)*

## 2. Cách deploy (CI/CD với GitHub Actions)

1. Tạo Web Service trên **Render.com** kết nối repo `de03` (Build: `pip install -r requirements.txt`, Start: `gunicorn app:app`).
2. Lấy **Deploy Hook URL** từ Render Settings và lưu vào **GitHub Repo → Settings → Secrets and variables → Actions** với tên `RENDER_DEPLOY_HOOK`.
3. Mỗi khi `git push` lên nhánh `main` (hoặc merge Pull Request vào `main`), workflow `.github/workflows/ci-cd.yml` sẽ tự động kiểm tra code và gọi deploy lên hosting.

## 3. Phân phối Docker Image

```bash
docker build -t kiein/de03-user-app:latest .
docker push kiein/de03-user-app:latest
docker pull kiein/de03-user-app:latest
```
