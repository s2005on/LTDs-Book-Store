# Bàn giao cuối kỳ CSE3045 · LTD’s Book Store

**Lâm Hải Sơn · 23110216 · Trường Đại học Việt Nhật.** Bản trình diễn là v1.3.0 Pro Edition, commit `59e0cc256ed0da6e1e4b5176233fd0ec33b9a130`.

| Thành phần | Mở khi chấm |
|---|---|
| Báo cáo cá nhân | [PDF, 23 trang](cuoi-ky/bao-cao.pdf) |
| Thuyết trình và câu hỏi bảo vệ | [PDF, 10 trang](cuoi-ky/thuyet-trinh.pdf) |
| Mã nguồn ứng dụng và ZIP | [Tag v1.3.0](https://github.com/s2005on/LTDs-Book-Store/tree/v1.3.0) · [Tải ZIP phát hành](https://github.com/s2005on/LTDs-Book-Store/releases/download/v1.3.0/LTDs-Book-Store-v1.3.0.zip) |
| Tiến độ, thay đổi và đóng góp | [Kế hoạch](05-schedule.md) · [Nhật ký](SPRINT-TRACKER.md) · [Phần việc cá nhân](TEAM.md) |
| Kiểm chứng | [Log và kết quả](evidence/2026-12-10/README.md) · [CI của bản phát hành](https://github.com/s2005on/LTDs-Book-Store/actions/runs/46383825212) |

## Trình diễn trong phòng thi

1. Giải nén ZIP vào thư mục riêng, chạy `RUN-WINDOWS.bat` theo [hướng dẫn](../START-HERE.md). Chạy thử trước buổi thi để cài thư viện và tạo tài khoản quản trị.
2. Mở cửa hàng tại `http://127.0.0.1:8017/`. Dùng cửa sổ thường cho khách và cửa sổ riêng tư cho quản trị. Đăng ký khách bằng dữ liệu thử.
3. Chọn sách còn hàng, ghi giá và số lượng. Đặt đơn, lưu mã, tải lại trang tài khoản. Đối chiếu dòng sách, phí giao và tổng tiền theo cấu hình hiện hành.
4. Trong quản trị, mở cùng mã đơn và xác nhận. Quay lại phía khách, tải lại để thấy trạng thái. Mở [ca thử đơn hàng](../tests/test_orders.py) để đối chiếu tình huống khách hủy sau xác nhận, API trả 409.
5. Mở [cấu hình banner và tracker](CONFIG.md). Giải thích vì sao đơn vừa xác nhận chưa đóng góp vào kệ Bán chạy, và vì sao cùng một người xem nhiều lần có thể tăng lượt xem Xu hướng.

## Triển khai tại phòng lab

Ngày 08/12/2026, kết quả trên terminal của VPS cho thấy `/health` qua sv25 trả HTTP 200, project `ltds-book-store`, version `1.3.0`, api_ready `true` sau khi sửa vòng lặp chuyển hướng. Khi kiểm tra lại ngày 10/12, cả sv25 và sv28 trả trang 404 tại `/health`. Vì vậy địa chỉ dùng để trình diễn trong hồ sơ này là localhost. Tệp dữ liệu và tài khoản quản trị thuộc từng máy cài đặt.

Kết quả CI và các ca kiểm thử dùng dữ liệu giả. Thanh toán và giao hàng ngoài đời nằm ngoài phạm vi trình diễn.
