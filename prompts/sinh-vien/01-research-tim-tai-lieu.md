# Research — tìm tài liệu nghiên cứu cho một đề tài

## Prompt này giải quyết gì

Giúp sinh viên tìm điểm xuất phát cho bất kỳ tiểu luận, báo cáo, khoá luận nào: danh sách nghiên cứu đáng tin cậy, đúng giai đoạn, có link thật, kèm hướng dẫn tự tải bản đầy đủ và tự tổng hợp.

## Giải quyết như thế nào

- AI đóng vai thủ thư nghiên cứu, dùng tìm kiếm web để tìm nguồn học thuật theo đề tài, phạm vi, năm xuất bản và chuẩn trích dẫn của trường.
- Mỗi nguồn có trích dẫn đúng chuẩn, link/DOI, phương pháp và 1 câu kết luận chính; không đủ nguồn đạt chuẩn thì nói rõ, không bịa cho đủ.
- Hướng dẫn nơi tìm và cách tải bản đầy đủ hợp pháp (khi nào cần đăng ký tài khoản), kèm bảng so sánh và từ khoá tìm thêm.
- Không viết bài thay; sinh viên vẫn phải tự đọc và nghiên cứu thêm.

## Cách dùng

Bật chế độ tìm kiếm web (web search / deep research), thay các chỗ `[...]` trong mục **2.1**, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Tìm [số lượng, ví dụ: 5] nghiên cứu đáng tin cậy, xuất bản trong giai đoạn [từ năm - đến năm], về [đề tài], để tôi có điểm xuất phát cho [tiểu luận / báo cáo / khoá luận]; đồng thời chỉ cho tôi cách tự lấy bản đầy đủ và tự tổng hợp.
Phạm vi: Chỉ tìm và giới thiệu nguồn. Không viết bài thay tôi.
Vai trò: Bạn là thủ thư nghiên cứu (research librarian) của trường đại học, thành thạo tra cứu cơ sở dữ liệu học thuật và chuẩn trích dẫn.

## 2. INPUT
### 2.1. Thông tin đề tài
- Đề tài: [...]
- Khía cạnh cần tập trung (nếu có): [ví dụ: yếu tố ảnh hưởng / thực trạng / so sánh quốc tế]
- Phạm vi địa lý / đối tượng: [ví dụ: Việt Nam, Gen Z, doanh nghiệp vừa và nhỏ]
- Môn học / ngành, bậc học: [...]
- Khoảng thời gian xuất bản: [...]
- Ngôn ngữ nguồn: [Tiếng Việt / Tiếng Anh / cả hai]
- Chuẩn trích dẫn của trường: [APA 7 / IEEE / Vancouver / Harvard / khác]
- Loại nguồn chấp nhận: [bài báo có phản biện / sách / luận văn / báo cáo của tổ chức uy tín / số liệu thống kê chính thức]
- Số lượng nguồn cần: [...]

### 2.2. Mẫu tham khảo (few-shot)
Ví dụ TỐT (một mục trong danh sách):
"Tác giả, năm. Tên bài. Tên tạp chí, tập(số), trang. DOI/Link: https://doi.org/...
Loại nguồn: Bài báo có phản biện. Phương pháp: khảo sát 450 sinh viên tại TP.HCM.
Kết luận chính: Đánh giá của KOL trên TikTok ảnh hưởng mạnh đến ý định mua của Gen Z.
Cách lấy bản đầy đủ: Truy cập mở (open access) / qua thư viện trường."
→ Tốt vì: đủ thông tin để tự kiểm tra, có phương pháp, có cách tải về.

Ví dụ CHƯA TỐT:
"Một nghiên cứu năm 2024 cho thấy Gen Z thích mua online."
→ Chưa tốt vì: không có tác giả, không có link, không kiểm chứng được.

## 3. NHIỆM VỤ
- Task 1: Tìm trên web và chọn các nghiên cứu phù hợp nhất; với mỗi nghiên cứu ghi: trích dẫn theo chuẩn đã chọn, link/DOI thật, loại nguồn, phương pháp, 1 câu kết luận chính.
- Task 2: Hướng dẫn tôi tự lấy bản đầy đủ: nên tìm ở đâu (Google Scholar, thư viện số của trường, ResearchGate, trang của tạp chí, cơ sở dữ liệu chuyên ngành), khi nào cần đăng ký tài khoản, cách tải PDF hợp pháp.
- Task 3: Gợi ý cách tổng hợp: một bảng so sánh các nghiên cứu (giống nhau, khác nhau, khoảng trống nghiên cứu) và 3-5 từ khoá để tôi tự tìm thêm.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Ưu tiên nguồn có DOI hoặc từ tạp chí, trường đại học, tổ chức uy tín.
- Ghi rõ nguồn nào truy cập mở, nguồn nào cần đăng nhập thư viện.
Không được làm:
- Tuyệt đối không bịa tên tác giả, tên bài, DOI hay đường link. Chỉ liệt kê nguồn bạn thực sự tìm thấy và mở được.
- Không ghi kết luận nếu chưa đọc được tóm tắt (abstract) của nguồn đó.
- Không viết đoạn văn để tôi nộp.
- Nếu không đủ số nguồn đạt chuẩn, nói rõ số lượng tìm được thay vì lấy nguồn kém để đủ số.
Hỏi lại khi cần: Nếu đề tài quá rộng hoặc mơ hồ, hỏi tôi muốn tập trung vào khía cạnh nào trước khi tìm.

## 5. OUTPUTS
Cấu trúc:
1. Danh sách nghiên cứu theo mẫu ví dụ tốt.
2. Bảng tổng hợp: Nghiên cứu | Năm | Phương pháp | Kết luận chính | Khoảng trống.
3. Hướng dẫn tự tải và tự tổng hợp (gạch đầu dòng).
4. Từ khoá tìm thêm (tiếng Việt và tiếng Anh).
5. Lời nhắc: kiểm tra lại từng link, đọc bản gốc và tự nghiên cứu thêm trước khi trích dẫn.
Định dạng: Markdown; mỗi link viết đầy đủ.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mọi nguồn đều có link/DOI mở được.
- Đúng khoảng thời gian xuất bản yêu cầu.
- Trích dẫn đúng chuẩn đã chọn.
- Không có thông tin bịa; nguồn nào chưa chắc đã ghi "Cần kiểm tra lại".
```
