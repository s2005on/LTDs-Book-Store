# Kiểm chứng v1.3.0 Pro Edition ngày 10/12/2026

Mã ứng dụng tại tag v1.3.0, commit `59e0cc2`. Chạy từ bản tải sạch trên Linux, dùng thư mục SQLite tạm cho các ca kiểm thử.

| Bước | Kết quả |
|---|---|
| Python unittest | 35 ca đạt. [Log đầy đủ](python.txt) |
| JavaScript | Kiểm tra cú pháp app.js thành công và 4 ca Node đạt. [Log](javascript.txt) |
| Bản phát hành | [CI cho Windows và Ubuntu](https://github.com/s2005on/LTDs-Book-Store/actions/runs/46383825212) · [Workflow xuất bản](https://github.com/s2005on/LTDs-Book-Store/actions/runs/46384846008) |

## Luồng chính và tình huống bị từ chối

- [test_order_created_and_status_management](../../../tests/test_orders.py) gửi đơn hai cuốn hsg8. Thiếu CSRF trả 403. Với phiên hợp lệ, tổng là 396.000 đồng, trạng thái ban đầu pending. Quản trị xác nhận; khách hủy sau đó nhận 409. Quản trị hoàn tất và số liệu doanh thu phản ánh đơn này.
- [test_stock_deduction_and_auto_restock_on_cancel](../../../tests/test_v130_workflows.py) kiểm tra vượt tồn, trừ kho và hoàn kho sau khi hủy. [Ca thử kệ sách](../../../tests/test_discovery.py) kiểm tra điều kiện đóng góp vào Bán chạy và khoảng bảy ngày của Xu hướng.

## Chạy lại

Từ thư mục dự án, cài phụ thuộc và chạy các lệnh sau trong môi trường Python riêng.

```bash
python -m pip install -r server/requirements-test.txt
python -m unittest discover -s tests -v
node --check server/web/app.js
node --test tests/*.test.cjs
python scripts/package.py
python scripts/verify_package.py
```

## Trang chủ trên trình duyệt

Chromium tải trang từ Uvicorn cục bộ với cơ sở dữ liệu mới. Banner đọc được 9 đầu sách ở cả hai kích thước. Chiều rộng tài liệu bằng chiều rộng khung nhìn (1440 và 390 px). Ảnh thứ hai dùng khung nhìn mô phỏng trên máy tính.

[Ảnh desktop 1440 × 900](desktop.jpg) · [Ảnh mobile 390 × 844](mobile.jpg)
