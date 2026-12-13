# Verra Carbon Document Extraction

Đề tài khóa luận về trích xuất và đối chiếu thông tin trong hồ sơ dự án tín chỉ carbon thuộc Verra tại Việt Nam.

## Trạng thái

Repository này lưu bản nguyên mẫu B01 và script kiểm tra liên kết nguồn của các báo cáo giám sát (MR). Đây là bản khởi tạo phục vụ nghiên cứu, chưa phải hệ thống hoàn thiện hay kết quả đánh giá mô hình NLP/LLM.

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `03_DuLieu/` | Danh mục 17 hồ sơ và nguồn tra cứu |
| `04_MaNguon/` | Script kiểm tra MR |
| `06_Demo/` | Demo HTML và kết quả chạy kiểm tra liên kết |

## Chạy demo

Mở `06_Demo/Demo_Verra_B01.html` bằng trình duyệt. Demo gồm danh mục hồ sơ, dữ liệu có cấu trúc và các chức năng đối chiếu nguồn. Bản công khai không chứa các đoạn văn bản gốc được nhúng trong bản làm việc, vì vậy chức năng hỏi đáp theo toàn văn bị giới hạn; xem trang và liên kết registry để đối chiếu. Font nhúng cũng được loại bỏ khỏi bản phân phối.

## Kiểm tra

Cài Node.js, mở terminal tại thư mục gốc và chạy:

```bash
node 04_MaNguon/kiem_tra_mr.js
```

Script kiểm tra số hồ sơ, kỳ giám sát và việc ánh xạ liên kết Verra của bốn MR. Kiểm tra này không đánh giá độ chính xác trích xuất, khả năng truy xuất toàn văn hoặc tính đúng của số liệu phát thải.

## Nguồn và phạm vi công khai

- Nguồn hồ sơ: [Verra Registry](https://registry.verra.org/).
- Không công khai PDF gốc, bản góp ý, báo cáo nội bộ hoặc thông tin xác thực.
- Chưa áp dụng giấy phép mã nguồn mở; quyền đối với tài liệu bên thứ ba vẫn thuộc chủ sở hữu tương ứng.
