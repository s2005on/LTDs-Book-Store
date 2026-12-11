# LTD's Book Store

Website bán sách tham khảo Toán lớp 6–10. Khách chọn sách theo lớp, đặt hàng và xem lại đơn. Người quản lý cập nhật giá, tồn kho, ưu đãi và trạng thái giao hàng.

**Đồ án cá nhân CSE3045 · Lâm Hải Sơn · MSSV 23110216**

[Báo cáo (23 trang)](docs/cuoi-ky/bao-cao.pdf) · [Slide (10 trang)](docs/cuoi-ky/thuyet-trinh.pdf) · [Kịch bản demo](docs/FINAL-HANDOVER.md)

[Mở website trên sv28](https://sv28.bcse-vju.com) · [Kiểm tra ngày 11/12](docs/evidence/2026-12-11/README.md)

## Chạy trên Windows

1. Cài Python 3.11 trở lên và chọn **Add python.exe to PATH**.
2. Tải [bản v1.3.0 Pro Edition](https://github.com/s2005on/LTDs-Book-Store/releases/tag/v1.3.0), giải nén rồi mở `RUN-WINDOWS.bat`. Lần đầu cần Internet để cài thư viện.
3. Làm theo lời nhắc tạo tài khoản quản trị. Mở cửa hàng tại `http://127.0.0.1:8017/` hoặc thêm `/admin.html` để quản lý.

[Hướng dẫn chạy và sao lưu](START-HERE.md)

## Mã nguồn

- [server/web](server/web) chứa giao diện HTML, CSS và JavaScript.
- [server/app.py](server/app.py) xử lý đăng nhập, tính tiền, ghi đơn và cập nhật kho. SQLite lưu dữ liệu trong `server/data/` theo mặc định.
- [tests](tests) kiểm tra luồng mua hàng, quyền quản trị, tồn kho và cách xếp hạng sách. [Lệnh chạy kiểm thử](CONTRIBUTING.md).

[Hồ sơ học phần](docs/README.md) · [Nhật ký phát triển](docs/SPRINT-TRACKER.md) · [Kết quả kiểm thử](VERIFICATION.md)
