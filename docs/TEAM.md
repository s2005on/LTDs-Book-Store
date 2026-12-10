# Đóng góp cá nhân và nguồn sử dụng

Lâm Hải Sơn (MSSV 23110216) quản lý dự án LTD’s Book Store trên GitHub qua tài khoản `s2005on`.

| Việc sinh viên thực hiện | Quyết định hoặc kết quả đối chiếu được |
|---|---|
| Chọn phạm vi | Chọn cửa hàng sách tham khảo Toán và lấy bản ZIP v1.3.0 Pro Edition làm nền. Các tiêu chí theo dõi lọc sách, giỏ hàng và đặt đơn nằm trong [hồ sơ Buổi 9](B9.md). |
| Đặt yêu cầu và điều chỉnh ưu tiên | Yêu cầu hai kệ Bán chạy, Xu hướng, quản lý giá và ưu đãi banner, cùng chỉ số theo dõi. Chọn hoàn thiện giao diện trước khi chốt báo cáo. [PR giao diện](https://github.com/s2005on/LTDs-Book-Store/pull/16) · [Hướng dẫn cấu hình](CONFIG.md). |
| Chốt bản bàn giao | Chọn phát hành v1.3.0 để có cùng phiên bản cho mã, bản chạy và tài liệu. [Release](https://github.com/s2005on/LTDs-Book-Store/releases/tag/v1.3.0). |
| Thao tác và kiểm tra trên VPS | Ngày 08/12, sinh viên đăng nhập SSH, chạy các lệnh triển khai, gửi kết quả kiểm tra ứng dụng, Nginx và tên miền. [Kết quả vận hành](FINAL-HANDOVER.md). |

## Mã nền, công cụ và tài nguyên

- Mã nền và ảnh được nhập từ ZIP do chủ dự án cung cấp qua [PR #14](https://github.com/s2005on/LTDs-Book-Store/pull/14). Lịch sử nhập ZIP chưa phân định tác giả từng module.
- ChatGPT/Codex hỗ trợ chỉnh mã giao diện và API, kiểm thử, chuẩn hóa Git, phát hành, phân tích kết quả VPS và biên soạn báo cáo, slide, hồ sơ bàn giao.
- Ứng dụng sử dụng FastAPI, Uvicorn, Pillow và python-dotenv. [Danh sách phụ thuộc](../server/requirements.txt). Bộ ảnh bìa có nguồn từ gói bansach.zip theo [ghi chú ảnh gốc](../ANH-GOC-DOC-TRUOC.txt).
- Các ca kiểm thử dùng dữ liệu mẫu. Hồ sơ hiện có chưa ghi nhận phiên thử độc lập của bạn cùng lớp.
