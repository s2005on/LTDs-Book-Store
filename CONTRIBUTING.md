# Làm việc với mã nguồn

Tạo nhánh từ `main`, ghi rõ thay đổi trong pull request và đợi CI trên Windows, Ubuntu hoàn thành. Với thay đổi giao diện, đính kèm ảnh màn hình liên quan. [Quy trình Git](docs/WORKFLOW.md)

## Chạy kiểm thử

Từ thư mục chứa `VERSION`, chạy trong môi trường Python riêng:

```bash
python -m pip install -r server/requirements-test.txt
python -m unittest discover -s tests -v
node --check server/web/app.js
node --test tests/*.test.cjs
python scripts/package.py
python scripts/verify_package.py
```

Gói ZIP được tạo trong `dist/`. Khi nhập một bản ZIP mới, đối chiếu mã, ảnh và phiên bản theo [hướng dẫn tiếp nhận](docs/VERSION-INTAKE.md). Lưu mật khẩu, dữ liệu khách và bản sao lưu ngoài Git.
