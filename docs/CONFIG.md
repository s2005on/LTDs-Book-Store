# Cấu hình LTD’s Book Store Pro Edition

## Chỉnh ba ô thông tin trên banner

| Ô trên trang chủ | Nguồn và cách chỉnh |
|---|---|
| Khối lớp | Trong [index.html](../server/web/index.html), tìm `hero-stats` rồi sửa giá trị `06–10`. Đây là nhãn giới thiệu phạm vi khối lớp. |
| Đầu sách chọn lọc | Trang chủ lấy số đầu sách từ danh mục đã tải. Vào **Quản trị → Kho sách & Tồn kho** để cập nhật danh mục rồi tải lại trang chủ. |
| Phí vận chuyển | Vào **Quản trị → Giao diện, Vận chuyển & Liên hệ**, đặt phí giao và ngưỡng miễn phí rồi bấm **Lưu cấu hình Cửa hàng & Vận chuyển**. Khi bật tính phí, phí giao lớn hơn 0 và có ngưỡng miễn phí, banner hiện ngưỡng đó. Khi tắt tính phí, banner hiện phí giao 0đ. |

## Sách nổi bật và ưu đãi

Trong **Giao diện, Vận chuyển & Liên hệ → Chỉnh sửa Banner quảng cáo**, chọn sách và mã ưu đãi, rồi bấm **Lưu Banner quảng cáo**. Nút **Sửa giá sách trong kho** mở đúng đầu sách để cập nhật giá bán. Nút **Quản lý mã và giá trị giảm** mở phần mã giảm giá. Để mã xuất hiện trên banner, bật chức năng mã giảm giá và chọn một mã đang hoạt động, được phép hiển thị công khai.

## Bán chạy, xu hướng và tracker

- **Bán chạy** xếp theo tổng số cuốn trong đơn đã hoàn tất.
- **Xu hướng** xếp theo lượt mở chi tiết trong bảy ngày tính theo UTC. Khi bảng xếp hạng chưa có dữ liệu, trang hiển thị sách gợi ý từ danh mục.
- Dưới biểu mẫu banner, mục **Hiệu quả cửa hàng · 7 ngày** có nút **Cập nhật số liệu**. Tổng giá trị cộng các đơn toàn cửa hàng được tạo trong kỳ và đã hoàn tất. Lượt bấm sách trên banner là một chỉ số riêng.

## Chạy và lưu dữ liệu

Ứng dụng dùng FastAPI và SQLite, mặc định ở `127.0.0.1:8017`. Giao diện nằm trong `server/web/`. Dữ liệu mẫu nằm ở `server/web/catalog.json`, dữ liệu vận hành mặc định ở `server/data/`, còn giỏ hàng được lưu trong trình duyệt. Xem [hướng dẫn chạy Windows](../START-HERE.md).

Khi triển khai qua Nginx và HTTPS, giữ Uvicorn trên localhost. Giữ mật khẩu, tệp cấu hình riêng và dữ liệu khách hàng ngoài Git.
