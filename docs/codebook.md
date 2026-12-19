# Sổ tay gán nhãn v0.2

19/12/2026 · Phạm vi gồm PD và MR tại Việt Nam. Đơn vị ghi là một trường trong một tài liệu, một phạm vi và kỳ cụ thể. Đánh số trang PDF từ 1, gồm cả bìa. Ví dụ ghi MR hoặc PD không có mã dự án đều thuộc VCS2548.

## Cách ghi một tài liệu
Mỗi người tự đọc PDF, dùng mã cá nhân và làm trên bản sao riêng. Không lấy đáp án từ mô hình, tên tệp hay nhãn người khác. Đếm trang từ 1 kể cả bìa. Lưu CSV UTF-8. Giữ nguyên các cột định danh đã cấp. Khi kết thúc từng dòng, ghi annotated_at theo ISO 8601 có múi giờ, ví dụ 2026-12-21T09:30:00+07:00. Kết thúc mỗi PDF, ghi giờ bắt đầu, kết thúc và số phút thực làm vào thoi_gian.csv. Tách thời gian nghỉ ra khỏi số phút.
## Đơn vị đánh giá
Khóa duy nhất là (doc_id, field, scope, period, vintage). Mỗi cặp tài liệu và trường áp dụng có đúng một core. Tám PD × 11, chín MR × 14 và riêng PD VCS3836 thêm validation_body, tổng 215. Các trường ngoài ma trận không tạo dòng. Không dùng not_applicable để thay cho thiếu dữ liệu ở dòng bắt buộc.
Core ghi project và để trống vintage. Với trường định lượng MR, period luôn là toàn kỳ của MR kể cả khi thiếu giá trị. Nếu chỉ có số từng PA, core ghi not_in_doc, giải thích ở note. Thêm detail theo PA, CPA hoặc vintage bằng cách sao chép các cột định danh. Không tự cộng các PA để điền core. Trường dự kiến theo năm trong PD dùng annual. Trường khác để trống period khi không gắn với kỳ. Ghi ngày theo YYYY-MM-DD/YYYY-MM-DD. Với vintage ghi năm bốn chữ số và khoảng ngày thực tế trong năm đó.
Giữ cách viết gốc ở scope_raw nếu tài liệu nêu phạm vi. Chuẩn hóa PA 1 và PA 001 thành PA-001, CPA 5 thành CPA-005. Địa điểm riêng một PA thuộc detail. Không gán cho cả dự án. Đối chiếu tổng vintage chỉ khi các khoảng liền nhau phủ đủ kỳ và cùng phạm vi, trường và đơn vị.
## Giá trị và nguồn
Khi found, nhập value_raw đúng bản gốc, value_norm là JSON hợp lệ trong ô CSV. Chuỗi cần dấu ngoặc kép, số không dùng dấu phân nhóm, boolean dùng true hoặc false. Danh sách dùng mảng JSON. Kỳ dùng đối tượng có start và end. Nhiều phương pháp ghi một mảng các đối tượng code và version, giữ phiên bản dưới dạng chuỗi. Không tự suy thông tin còn thiếu. Ngoài found, bỏ trống value_norm và giải thích trong note.
Ghi section_title, section_number nếu có, page và quote liên tục từ đúng trang. Chọn evidence_type là cover cho bìa, table cho bảng ở phần thân và text cho văn bản khác. Với bảng trải trang, lấy trang chứa giá trị và ghi trang tiêu đề vào note. Khi chữ bị tách, kiểm tra PDF gốc, ghi vào nhật ký đối soát nếu bộ trích chữ không đọc được. Không sửa câu nguồn để vượt kiểm tra.
## Tên chuẩn và bất đồng
Tra schema/aliases theo đúng loại tổ chức hoặc phương pháp. So khớp sau khi thống nhất khoảng trắng và chữ hoa thường. Tên chưa rõ phải đối soát trước khi thêm. Không gộp pháp nhân chỉ do tên gần giống. Lưu biến thể gốc trong value_raw và tên chuẩn trong value_norm. Sai từ điển là lỗi chuẩn hóa. Kiểm tra chương trình và vai trò trước khi chuẩn hóa VVB. Mỗi MR giữ giá trị riêng. Nếu tên chuẩn vẫn khác giữa các kỳ, gắn conflict trong sổ đối soát, giữ cả hai nguồn cho nguyên mẫu.

## Quy tắc chung

Tra doc_id và template_version từ document_manifest.csv. Đọc đúng tệp trước khi tra dự án khác. Ghi số mục, tiêu đề đúng bản gốc và đoạn bằng chứng tối thiểu. Bìa không có số mục thì để trống section_number, ghi Cover cho section_title. Giữ nguyên value_raw. Tra từ điển trước khi ghi value_norm. Nếu đọc đúng nhưng đổi sai mã, phân loại là lỗi chuẩn hóa.

found = có bằng chứng. not_in_doc = đã tìm trong tài liệu áp dụng nhưng không thấy. ambiguous = có nhiều cách hiểu, nêu lý do trong note. not_applicable = ngoài phạm vi của loại hồ sơ, loại khỏi mẫu số. Thiếu cả tệp ghi vào sổ sàng lọc. Nếu AI bỏ sót giá trị found thì tính FN. Hai người gán độc lập 5/17 tài liệu, tính đồng thuận trước khi đối soát.

Trong CSV, ô trống biểu thị null trừ note. value_norm chứa JSON, kể cả dấu ngoặc kép đối với chuỗi. page và vintage là số nguyên. scope dùng project hoặc PA kèm mã gốc. period ghi ngày đầu/ngày cuối dạng YYYY-MM-DD/YYYY-MM-DD, riêng giá trị năm ghi annual. Đối chiếu thứ tự ngày và số theo bảng gốc. Không đổi số thiếu thành 0. Đơn vị trong JSON dùng tCO2e và tCO2e/year. Ba dòng trong gold_template.csv là ví dụ chưa được người gán nhãn xác nhận.

## 1. project_id — Mã dự án

Mã định danh do Verra cấp.

Kiểu chuẩn hóa: string · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Bìa MR hoặc PD có trường Project ID. Không tự điền mã từ tên tệp.

Quy tắc: Ghép VCS với dãy số, không có khoảng trắng.

Ví dụ đúng: MR 1 · 2548 → VCS2548.

Dễ nhầm: MR 1 · Version 02 là phiên bản báo cáo.

## 2. project_name — Tên dự án

Tên chính thức của dự án.

Kiểu chuẩn hóa: string · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Bìa PD, đối chiếu Project title trên MR.

Quy tắc: Bỏ khoảng trắng thừa, giữ tên, dấu và chữ hoa theo nguồn.

Ví dụ đúng: MR 1 · Grouped projects for Improved cookstove for climate and community action.

Dễ nhầm: MR 1 · SIPCO là tên viết tắt của tổ chức.

## 3. project_type — Loại dự án

Loại hoạt động theo phân loại ghi trong hồ sơ.

Kiểu chuẩn hóa: string · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Mục Sectoral Scope and Project Type.

Quy tắc: Giữ tên loại và mã nếu có. Lưu nhóm phân tầng VROD riêng.

Ví dụ đúng: MR 6 · Type II – Energy efficiency improvement project.

Dễ nhầm: MR 6 · 03 – Energy Demand là lĩnh vực, không phải loại hoạt động.

## 4. sectoral_scope — Lĩnh vực VCS

Lĩnh vực VCS của hoạt động.

Kiểu chuẩn hóa: array · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Mục Sectoral Scope and Project Type.

Quy tắc: Ghi mã hai chữ số, giữ số 0 đầu. Nếu nhiều mã, lưu danh sách duy nhất.

Ví dụ đúng: MR 6 · 03 – Energy Demand → ["03"].

Dễ nhầm: MR 6 · Type II không chuyển thành mã lĩnh vực 02.

## 5. grouped_project — Dự án nhóm

Dự án có cấu trúc nhóm hay không.

Kiểu chuẩn hóa: boolean · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Project Design hoặc mô tả trực tiếp trong phần tóm tắt. MR chỉ lấy nếu có thông tin rõ.

Quy tắc: true hoặc false theo phát biểu rõ ràng. Không suy false khi thiếu dữ liệu.

Ví dụ đúng: PD 4 · grouped project activity → true.

Dễ nhầm: MR 7 · chỉ thấy PA 001 ở một trang không đủ kết luận dự án đơn lẻ.

## 6. project_proponent — Chủ dự án

Tổ chức đứng tên chủ dự án.

Kiểu chuẩn hóa: array · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Project Proponent trong PD, đối chiếu MR. Xét đúng vai trò nếu có nhiều tổ chức.

Quy tắc: Danh sách tên pháp nhân, giữ tên gốc. SIPCO và KCM là mã nhóm mẫu riêng.

Ví dụ đúng: MR 6 · Sustainability Investment Promotion and Development Joint Stock Company.

Dễ nhầm: VCS908 PD 4 · Wilmar Agro Vietnam Company Limited được ghi là Project Host.

## 7. location — Địa điểm

Địa điểm của dự án hoặc từng hoạt động.

Kiểu chuẩn hóa: string · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Project Location, bảng PA và mô tả địa lý.

Quy tắc: Lưu tên gốc, chuẩn hóa dấu và khoảng trắng khi có căn cứ, giữ scope. Ánh xạ địa giới mới cần nguồn riêng.

Ví dụ đúng: MR 7 · Tuyen Quang → Tuyên Quang, scope PA-001.

Dễ nhầm: MR 7 · không gán tỉnh này cho cả dự án chín tỉnh.

## 8. methodology — Mã và phiên bản phương pháp

Mã và phiên bản phương pháp áp dụng.

Kiểu chuẩn hóa: array · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Title and Reference of Methodology. Chỉ ghi các dòng phương pháp.

Quy tắc: Lưu danh sách cặp code và version. Chuẩn hóa AMS II.G thành AMS-II.G. Thiếu phiên bản ghi null.

Ví dụ đúng: MR 9 · AMS-II.G và AMS-I.E đều có version 12.0.

Dễ nhầm: MR 1 · VCS Standard 04.6 không phải phiên bản phương pháp.

## 9. project_start_date — Ngày bắt đầu

Ngày thực tế bắt đầu dự án.

Kiểu chuẩn hóa: string · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Project Start Date, xem phần giải thích nếu có nhiều ngày.

Quy tắc: Ngày ISO YYYY-MM-DD. Không tự điền ngày hoặc tháng còn thiếu.

Ví dụ đúng: MR 6 · 01-Nov-2021 → 2021-11-01.

Dễ nhầm: MR 1 · 08-Mar-2024 là ngày phát hành lần đầu của chính MR này.

## 10. crediting_period — Kỳ tín chỉ

Khoảng thời gian tạo tín chỉ được hồ sơ xác định.

Kiểu chuẩn hóa: object · không có đơn vị đo. Phạm vi: PD và MR.

Nguồn ưu tiên: Project Crediting Period được ưu tiên hơn chú thích có điều kiện.

Quy tắc: Ngày đầu và cuối theo ISO, loại fixed hoặc renewable nếu có, số năm nếu nêu. Ghi điều kiện vào note.

Ví dụ đúng: PD 9 · fixed, 2021-11-01 đến 2031-10-31, 10 năm.

Dễ nhầm: PD 9 · chú thích 1 nói 5 năm nếu không phân phối lại bếp. Không thay giá trị chính.

## 11. monitoring_period — Kỳ giám sát

Khoảng giám sát cụ thể của MR.

Kiểu chuẩn hóa: object · không có đơn vị đo. Phạm vi: MR.

Nguồn ưu tiên: Bìa MR, đối chiếu mục tóm tắt.

Quy tắc: Một cặp ngày ISO mỗi MR. Tách vintage khi đọc từng năm.

Ví dụ đúng: MR 1 · 2023-07-01 đến 2024-02-29.

Dễ nhầm: MR 58 · 01-Jul-2023 đến 31-Dec-2023 chỉ là phần năm 2023.

## 12. er_exante_annual — Giảm phát thải dự kiến hằng năm

Lượng giảm phát thải ước tính cho một năm.

Kiểu chuẩn hóa: number · tCO2e/year. Phạm vi: PD.

Nguồn ưu tiên: PD, bảng Project Scale và mô tả nêu rõ phạm vi.

Quy tắc: Số theo tCO2e/năm. Giữ phạm vi và cơ sở năm, không tự chia tổng kỳ.

Ví dụ đúng: PD 4 · 52,078 → 52078 tCO₂e/năm, PA-001.

Dễ nhầm: PD 9 · 520,780 là tổng ước tính nhiều năm.

## 13. er_exante_period — Dự kiến trong kỳ

Lượng dự kiến đúng kỳ giám sát.

Kiểu chuẩn hóa: number · tCO2e. Phạm vi: MR.

Nguồn ưu tiên: MR, cột Ex-ante trong bảng so sánh.

Quy tắc: Số theo tCO2e. Giữ cùng kỳ và PA, không suy từ ước tính năm.

Ví dụ đúng: MR 58 · PA-001, tổng dự kiến 34814.

Dễ nhầm: MR 58 · 1708 là số đạt được, không phải dự kiến.

## 14. er_expost_net — Giảm phát thải ròng báo cáo

Lượng giảm ròng được báo cáo cho một kỳ.

Kiểu chuẩn hóa: number · tCO2e. Phạm vi: MR.

Nguồn ưu tiên: MR, bảng tổng hợp theo vintage hoặc bảng PA, kiểm tra tiêu đề cột.

Quy tắc: Số theo tCO2e. Tách từng phạm vi, ghi vintage nếu có. Không lấy số tín chỉ phát hành.

Ví dụ đúng: MR 58 · toàn dự án 218129 tCO₂e trong kỳ 2023-07-01 đến 2024-02-29.

Dễ nhầm: MR 58 · 1708 chỉ thuộc PA-001. Số 164497 ở hàng năm 2023 dễ bị tách khỏi dòng.

## 15. validation_body — Đơn vị thẩm định

Đơn vị thẩm định cho chương trình VCS.

Kiểu chuẩn hóa: string · không có đơn vị đo. Phạm vi: MR, PD chỉ khi có bảng thẩm định.

Nguồn ưu tiên: MR, Audit History, dòng VCS Validation. PD chỉ khi có bảng tương ứng.

Quy tắc: Giữ tên pháp nhân, chuẩn hóa khoảng trắng, ghi chú dòng gộp. Không dùng Verification hoặc dòng CDM.

Ví dụ đúng: MR 5 · Carbon Check (India) Private Ltd.

Dễ nhầm: MR 5 · Ecolance Private Limited thuộc lần xác minh thứ hai.

## Quy tắc riêng cho validation_body

VCS1031 MR tr. 4: KBS Certification Services Limited ở dòng gộp Validation/Verification, ghi rõ dòng gộp. VCS2492 MR tr. 5: lấy VCS Validation của EPIC Sustainability Services Pvt. Ltd, dòng CDM CPA Inclusion chỉ ghi chú dù cùng tổ chức. VCS3836 PD tr. 5 có bảng Audit Type/VVB Name nên được chấm. Với VCS908 v3 ghi nhận thiếu bảng ở cả hai tệp (not_in_doc), loại PD không có bảng khỏi mẫu số bằng mặt nạ áp dụng. Ngày đánh giá, khảo sát và phê duyệt không phải trường lõi. VCS2581 MR tr. 5 kỳ 2022–2023 và tr. 6 kỳ 2025–2026 ghi hai ngày với ý nghĩa khác nhau.

Ở cấp dự án, hợp nhất theo các MR. Giữ liên kết từng nguồn, chuyển bất đồng sang đối soát. Nếu không MR nào cung cấp, ghi “không tìm thấy trong PD/MR đã thu thập” và kiểm tra riêng ngoại lệ PD nếu có. Registry chỉ để đối chiếu, không bổ sung nhãn từ Validation Report.

## Bảng khó cho tuần 05

Đối chiếu bố cục gốc trước khi nối dòng. VCS3836 MR tr. 5: Ecolance Pvt. Ltd. bị tách khỏi dòng Verification. VCS2548 MR tr. 58: số 164,497 nằm lệch khỏi vintage 2023. Khi so hai công cụ, đếm riêng số hàng gán sai công việc hoặc sai vintage.
