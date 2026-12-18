# Trích xuất và chuẩn hóa thông tin từ hồ sơ Verra tại Việt Nam

Đề tài nghiên cứu cách truy xuất giá trị kèm trang và đoạn trích trong Project Description (PD) và Monitoring Report (MR). Phiên bản 0.1 gồm quy tắc gán nhãn, cấu trúc dữ liệu và công cụ kiểm tra 17 tệp pilot.

- [Sổ tay 15 trường](docs/codebook.md)
- [JSON Schema cho một bản ghi](schema/fields_v0.1.json)
- [Danh mục tài liệu](03_DuLieu/document_manifest.csv)
- [Hướng dẫn đọc danh mục](03_DuLieu/README.md)

## Kiểm tra tại thư mục gốc

Dùng Python 3.10 trở lên. Không cần cài thêm thư viện. Lệnh đầu chạy với dữ liệu thử, lệnh sau cần bản sao riêng của 17 PDF.

```powershell
python -m unittest discover -s tests
python 04_MaNguon/verify_sha256.py --root "D:/CoW/03_DuLieu/pilot_v0"
```

Thay đường dẫn bằng thư mục chứa PDF/VCS908/ và các dự án còn lại. Nếu bỏ --root, chương trình dùng biến môi trường PILOT_ROOT hoặc 03_DuLieu/pilot_v0. Kết quả mong đợi là 17/17 MATCH. MISSING báo thiếu tệp, MISMATCH báo nội dung khác mã băm trong danh mục. Mã thoát khác 0 khi có lỗi. Giữ PDF ngoài kho công khai.

## Kiểm tra liên kết trong demo B01

Mở 06_Demo/Demo_Verra_B01.html bằng trình duyệt. Dùng Node.js 18 trở lên để kiểm tra đích liên kết của bốn MR trong mã demo.

```powershell
node 04_MaNguon/kiem_tra_mr.js
```

Bốn dòng PASS xác nhận liên kết trỏ đến trang dự án trên Verra. Phép thử chạy ngoại tuyến và không kiểm tra tình trạng máy chủ. Thực nghiệm so sánh B0–B3 sẽ thực hiện sau khi hoàn tất gán nhãn.
