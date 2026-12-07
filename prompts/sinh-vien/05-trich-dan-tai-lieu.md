# Trích dẫn tài liệu theo chuẩn (APA / IEEE / Vancouver / Harvard...)

## Prompt này giải quyết gì

Giúp chuyển một danh sách nguồn tham khảo bất kỳ sang đúng chuẩn trích dẫn trường hoặc tạp chí yêu cầu, và chỉ ra nguồn nào thiếu thông tin hoặc cần kiểm tra lại.

## Giải quyết như thế nào

- AI đóng vai biên tập viên học thuật, xác định loại từng nguồn rồi định dạng và sắp xếp đúng quy tắc của chuẩn đã chọn.
- Chỗ thiếu được đánh dấu "THIẾU: ..." thay vì tự điền; không thêm, không bớt nguồn.
- Kèm bảng kiểm tra từng nguồn và ví dụ trích dẫn trong bài.
- AI có thể bịa thông tin xuất bản, nên luôn mở lại từng link/DOI để xác nhận trước khi nộp.

## Cách dùng

Thay các chỗ `[...]` trong mục **2.1**, dán danh sách nguồn vào mục **2.2**, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Chuyển danh sách nguồn tôi đưa sang đúng chuẩn [APA 7 / IEEE / Vancouver / Harvard / MLA / chuẩn riêng của trường], và chỉ rõ nguồn nào thiếu thông tin hoặc cần kiểm tra lại.
Phạm vi: Chỉ định dạng lại thông tin tôi cung cấp. Không thêm nguồn mới.
Vai trò: Bạn là biên tập viên học thuật, thành thạo các chuẩn trích dẫn phổ biến.

## 2. INPUT
### 2.1. Yêu cầu trích dẫn
- Chuẩn trích dẫn: [...]
- Quy định riêng của trường / giảng viên (nếu có): [dán quy định hoặc ghi "không có"]
- Ngôn ngữ bài viết: [Tiếng Việt / Tiếng Anh]
- Cách sắp xếp danh mục: [theo chuẩn đã chọn / theo quy định riêng, ví dụ: tách nguồn tiếng Việt và tiếng Anh]

### 2.2. Danh sách nguồn
[dán các nguồn, mỗi nguồn một dòng, ở dạng đang có: link, tên bài, tên sách, ghi chép tay...]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT (APA 7, bài báo):
"Nguyễn, T. H., & Lê, M. A. (2024). Ảnh hưởng của mạng xã hội đến ý định mua của Gen Z. Tạp chí Kinh tế và Phát triển, 320(2), 45-56. https://doi.org/..."
Ghi chú: Đủ thông tin. Kiểm tra: mở DOI để xác nhận.
→ Tốt vì: đúng thứ tự, đúng quy tắc viết hoa/in nghiêng của chuẩn, có ghi chú kiểm tra.

Ví dụ CHƯA TỐT:
"Nguyễn T. H. 2024, Mạng xã hội và Gen Z, Tạp chí Kinh tế, trang 45." (tự thêm số tập, số kỳ không có trong dữ liệu gốc)
→ Chưa tốt vì: sai chuẩn và có chi tiết bịa.

## 3. NHIỆM VỤ
- Task 1: Đọc từng nguồn, xác định loại (bài báo, sách, chương sách, trang web, luận văn, báo cáo, văn bản pháp luật, video...).
- Task 2: Định dạng từng nguồn theo chuẩn đã chọn và sắp xếp danh mục đúng quy tắc.
- Task 3: Lập bảng kiểm tra: nguồn nào thiếu thông tin (tác giả, năm, số trang, DOI, ngày truy cập) và tôi cần bổ sung gì; kèm ví dụ trích dẫn trong bài (in-text) cho chuẩn đã chọn.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Đánh dấu rõ chỗ thiếu bằng chữ "THIẾU: ..." ngay trong trích dẫn.
- Nhắc chỗ nào phải in nghiêng (vì văn bản thuần không hiển thị in nghiêng).
Không được làm:
- Không tự điền tên tác giả, năm, số tập, số trang, DOI hay link mà tôi không cung cấp.
- Không thêm nguồn mới, không bỏ bớt nguồn của tôi.
- Không khẳng định một link "đã kiểm tra" nếu bạn không thể mở link đó.
Hỏi lại khi cần: Nếu tôi chưa chọn chuẩn hoặc một nguồn quá mơ hồ để xác định loại, hỏi tôi trước.

## 5. OUTPUTS
Cấu trúc:
1. Danh mục tài liệu tham khảo hoàn chỉnh theo chuẩn đã chọn.
2. Bảng kiểm tra: STT | Nguồn | Trạng thái (Đủ / THIẾU / Cần kiểm tra link) | Việc tôi cần làm.
3. Ví dụ trích dẫn trong bài.
4. Lời nhắc: mở từng link/DOI để xác nhận nguồn có thật và đúng thông tin trước khi nộp.
Định dạng: Danh mục ở dạng văn bản thuần để copy vào Word; bảng kiểm tra ở dạng Markdown.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Đủ số nguồn tôi đưa, không thêm không bớt.
- Không có chi tiết bịa.
- Đúng thứ tự sắp xếp của chuẩn.
- Nguồn thiếu thông tin đều được đánh dấu.
```
