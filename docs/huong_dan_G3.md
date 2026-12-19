# Kiểm tra nhãn thủ công v0.2
Chạy từ gốc kho bằng Python 3.10 trở lên. Bản cập nhật giữ nguyên demo và mã kiểm tra SHA-256. Không đưa đáp án, nhật ký cá nhân hoặc PDF lên GitHub công khai. Lưu bản làm việc riêng bên ngoài kho. Tên tệp trong lệnh dưới đây là ví dụ.
```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python src/make_gold_skeleton.py "D:/Nhan/khung_moi.csv"
python src/validate_gold.py "D:/Nhan/khung_moi.csv" --structure
python src/validate_gold.py "D:/Nhan/gold_pilot_v0.1.csv" --root "D:/CoW/03_DuLieu/pilot_v0" --times "D:/Nhan/thoi_gian.csv"
```
Tạo trước thư mục đích. Lệnh sinh khung từ chối ghi đè. Nếu tải khung từ Drive, không cần tạo lại. Thư mục --root chứa PDF/VCS... theo file_path của manifest. Với CSV của người thứ hai, thêm --second và dùng nhật ký của người đó. Người phụ trách chạy kiểm tra trên kho PDF gốc.
## Cách đọc lỗi
--structure chỉ đếm và kiểm tra cặp tài liệu, trường core. Kiểm tra đầy đủ yêu cầu mã cá nhân, ngày giờ ISO, nhật ký phút và bằng chứng. Cột value_norm chứa JSON kể cả khi là chuỗi. Số trang bắt đầu từ 1. Khi có lỗi, xem số dòng, doc_id và field. Đối chiếu PDF, ghi nhận trường hợp khó rồi đi tiếp. Không tự chấp nhận giá trị vì mã thoát bằng 0.
Trích đoạn được chuẩn hóa Unicode và khoảng trắng. Với đoạn dài từ 24 ký tự, kiểm tra thêm mức giống nhau từ 97% và cùng chuỗi chữ số. Bảng nhiều cột, chữ bị tách và cách viết số khác định dạng tiếng Anh cần rà thủ công. Kiểm tra số tự động tập trung vào lượng giảm phát thải và mã dự án. Kiểm tra tổng chỉ áp dụng cho vintage cấp dự án liền kỳ. Thiếu kỳ tín chỉ ở cả MR và PD thì đối soát thủ công. Từ điển là bản dự thảo, không tự thay giá trị.
## Chọn mẫu và M2
Giữ 8 dự án pilot ở dev. Với dự án nhiều chủ, tính mỗi mã dự án một lần trong hạn mức của từng chủ và từng đơn vị soạn, tối đa 3 dự án mỗi đơn vị trong test. Đọc PD trước khi phân nhóm 6 dự án còn thiếu. Chương 4 tách theo chủ và đơn vị soạn.
Chốt hai bản độc lập trước khi trao đổi. So sánh 67 dòng core theo doc_id và field. Báo cáo tỷ lệ khớp status, value_norm khi cả hai found và trang bằng chứng khi cả hai có trang. Báo cáo mẫu số từng phép tính, phân bố nhãn và Cohen’s kappa cho status, sectoral_scope, grouped_project. Sắp xếp tập mã lĩnh vực trước khi so sánh. Khi không xác định được kappa, ghi rõ lý do. Lưu quyết định, lý do và thay đổi codebook vào nhật ký. Sau đối soát mới chốt v1.
