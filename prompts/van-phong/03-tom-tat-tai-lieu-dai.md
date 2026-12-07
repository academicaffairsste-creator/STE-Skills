# Tóm tắt tài liệu dài theo vai trò của mình

## Prompt này giải quyết gì

Giúp đọc nhanh một tài liệu dài (ví dụ quy chế công ty 40 trang) và chỉ lấy ra những điều ảnh hưởng trực tiếp đến vị trí của bạn.

## Giải quyết như thế nào

- Bạn khai báo vị trí và các chủ đề quan tâm; AI đóng vai chuyên viên nhân sự - pháp chế lọc điều khoản liên quan.
- Mỗi ý tóm tắt 1-2 câu, kèm Điều/Khoản và số trang để bạn tự mở bản gốc đối chiếu.
- AI rà lại lần hai (double check) với câu gốc, bỏ ý không có căn cứ; chủ đề không có quy định thì ghi rõ.
- Kết quả gồm 3 điều quan trọng nhất, bảng chi tiết, việc cần làm ngay và điểm nên hỏi lại phòng Nhân sự.

## Cách dùng

Tải file tài liệu lên (PDF/Word) hoặc dán nội dung, sửa mục **2.1** theo vị trí và mối quan tâm của bạn, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Từ quy chế đính kèm, rút ra đúng những điều ảnh hưởng trực tiếp đến tôi, có số trang để tôi tự mở ra đối chiếu.
Phạm vi: Chỉ dựa trên tài liệu đính kèm. Không tư vấn pháp lý, không suy diễn ngoài văn bản.
Vai trò: Bạn là chuyên viên nhân sự - pháp chế nội bộ, quen giải thích quy chế công ty cho nhân viên bằng lời dễ hiểu.

## 2. INPUT
### 2.1. Thông tin về tôi
- Vị trí: Nhân viên kinh doanh (sales), làm việc tại văn phòng, có đi gặp khách hàng.
- Điều tôi quan tâm nhất: lương thưởng và hoa hồng, chỉ tiêu doanh số, công tác phí, giờ làm và nghỉ phép, kỷ luật và các hành vi bị cấm.

### 2.2. Tài liệu
- Tài liệu đính kèm: Quy chế nội bộ công ty, khoảng 40 trang (file PDF hoặc Word, hoặc nội dung dán bên dưới).
- Nếu tài liệu không có số trang in sẵn, dùng số thứ tự trang của file; nếu là văn bản dán vào, dùng số Điều/Khoản thay cho số trang.

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Hoa hồng — Được hưởng 3% doanh thu thuần khi đạt từ 80% chỉ tiêu tháng; dưới 80% không có hoa hồng. (Điều 12, khoản 2 — trang 15)"
→ Tốt vì: nói rõ điều gì, điều kiện ra sao, chỉ đúng vị trí trong tài liệu.

Ví dụ CHƯA TỐT:
"Quy chế có quy định về hoa hồng cho nhân viên kinh doanh."
→ Chưa tốt vì: không nói nội dung, không có số trang, tôi vẫn phải tự đọc lại.

## 3. NHIỆM VỤ
- Task 1: Đọc toàn bộ tài liệu, lọc ra các điều khoản áp dụng cho nhân viên kinh doanh hoặc cho toàn bộ nhân viên.
- Task 2: Nhóm các điều khoản đó theo chủ đề tôi quan tâm, mỗi ý tóm 1-2 câu kèm vị trí (Điều/Khoản, số trang).
- Task 3: Rà lại lần hai (double check): đối chiếu từng ý tóm tắt với câu gốc, bỏ ý nào không tìm thấy câu gốc tương ứng.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Trích nguyên văn ngắn (trong ngoặc kép) với các con số, mức phạt, thời hạn.
- Ghi "Không thấy quy định" nếu một chủ đề tôi quan tâm không có trong tài liệu.
Không được làm:
- Không thêm thông tin không có trong tài liệu, không dùng kiến thức chung về luật lao động để lấp chỗ trống.
- Không đoán số trang; không chắc thì ghi "Cần kiểm tra lại vị trí".
- Không lặp lại thông tin cá nhân của người khác nếu tài liệu có (tên, lương cụ thể).
Hỏi lại khi cần: Nếu tài liệu bị lỗi đọc, thiếu trang, hoặc tôi chưa đính kèm, báo ngay và dừng, không tự viết tóm tắt.

## 5. OUTPUTS
Cấu trúc:
1. Tóm tắt 3 dòng: 3 điều quan trọng nhất tôi phải nhớ.
2. Bảng chi tiết: Chủ đề | Nội dung áp dụng cho tôi | Điều/Khoản | Trang.
3. Mục "Việc tôi cần làm ngay" (nếu có: thời hạn, giấy tờ, đăng ký).
4. Mục "Điểm chưa rõ / nên hỏi phòng Nhân sự".
5. Kết quả double check.
Định dạng: Markdown, bảng gọn, mỗi ô tối đa 2 câu.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mọi ý đều có vị trí trong tài liệu.
- Không có ý nào ngoài tài liệu.
- Bao phủ đủ các chủ đề tôi quan tâm (hoặc ghi "Không thấy quy định").
- Nhắc tôi đối chiếu bản gốc trước khi dựa vào để ra quyết định.
```
