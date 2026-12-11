# Kiểm tra trước buổi thi · 11/12/2026

Mã nguồn được tải từ commit `927eb953a242abf8e1a2f379e04f8fe4354f018f`. Bộ kiểm thử dùng SQLite tạm trên Linux.

| Kiểm tra | Kết quả |
|---|---|
| Python | 35 ca đạt. [Log](python.txt) |
| JavaScript | Cú pháp app.js hợp lệ, 4 ca Node đạt. [Log](javascript.txt) |
| Đóng gói | package.py và verify_package.py thành công, ZIP có 116 tệp ở thời điểm kiểm tra |
| Liên kết Markdown nội bộ | Các đích liên kết đều tồn tại |
| Báo cáo và slide | PDF đọc được, lần lượt 23 và 10 trang |

## Website công khai

Kiểm tra bằng curl qua HTTPS tại [sv28.bcse-vju.com](https://sv28.bcse-vju.com).

| Địa chỉ | Phản hồi |
|---|---|
| /health | 200, project=ltds-book-store, stage=pro-edition, version=1.3.0, api_ready=true |
| /, /login.html, /account.html, /admin.html | 200 |
| /app.js, /styles.css | 200 |
| /api/books | 200, 9 đầu sách |
| /api/me | authenticated=false khi chưa đăng nhập |
| /api/admin/orders | 401 khi chưa đăng nhập |

Chưa xác minh đăng nhập quản trị bằng tài khoản vừa tạo trên VPS. Luồng đặt, xác nhận, hủy đơn và tồn kho được kiểm tra bằng dữ liệu tạm trong bộ test. Lần kiểm tra này xác nhận HTTP và nội dung phản hồi; ảnh giao diện nằm trong [lần kiểm tra ngày 10/12](../2026-12-10/README.md).
