# Chạy ứng dụng trên VPS

FastAPI phục vụ cả giao diện lẫn API. SQLite và ảnh tải lên nằm trong thư mục dữ liệu; tài khoản chạy dịch vụ cần có quyền ghi vào đó.

1. Tải mã nguồn của tag `v1.3.0`. Mẫu [systemd](math-book-store.service) dùng thư mục `/opt/math-book-store` và tài khoản `www-data`. Sửa đường dẫn và tài khoản nếu cài ở vị trí khác.
2. Tạo môi trường bằng `python3 -m venv .venv`, sau đó chạy `.venv/bin/python -m pip install -r server/requirements.txt`.
3. Chạy Uvicorn bằng lệnh `ExecStart` trong mẫu. Kiểm tra `curl -fsS http://127.0.0.1:8017/health`.
4. Đưa [location của Nginx](nginx-location.conf) vào cấu hình HTTPS của tên miền được cấp. Cổng trong `proxy_pass` phải khớp cổng Uvicorn. Kiểm tra `nginx -t` trước khi nạp cấu hình.
5. Mở trang chủ và `/health` qua tên miền công khai. Đối chiếu `project=ltds-book-store`, `version=1.3.0` và `api_ready=true`.

Kết quả thử trên lab của trường và phương án demo tại phòng thi nằm trong [hồ sơ bàn giao](../docs/FINAL-HANDOVER.md).
