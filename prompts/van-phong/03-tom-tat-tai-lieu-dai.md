# Tóm tắt tài liệu dài theo vai trò của mình

## Prompt này giải quyết gì

Giúp đọc nhanh mọi tài liệu dài (quy chế, hợp đồng, chính sách, thông tư, báo cáo, hồ sơ dự án...) và chỉ lấy ra những điều liên quan trực tiếp đến vai trò và mối quan tâm của bạn, có vị trí để tự đối chiếu.

## Giải quyết như thế nào

- Bạn khai báo vai trò, mục đích đọc và các chủ đề quan tâm; AI lọc đúng phần liên quan thay vì tóm tắt dàn trải.
- Mỗi ý tóm tắt 1-2 câu, kèm vị trí (chương/điều/mục, số trang) để bạn tự mở bản gốc.
- AI rà lại lần hai (double check) với câu gốc, bỏ ý không có căn cứ; chủ đề không có trong tài liệu thì ghi rõ.
- Kết quả gồm điểm quan trọng nhất, bảng chi tiết, việc cần làm và điểm nên hỏi lại.

## Cách dùng

Tải file tài liệu lên (PDF/Word) hoặc dán nội dung, thay các chỗ `[...]` trong mục **2.1** và **2.2**, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Từ tài liệu đính kèm, rút ra đúng những điều liên quan trực tiếp đến tôi với vai trò [vai trò], phục vụ mục đích [mục đích đọc, ví dụ: biết quyền lợi và nghĩa vụ / chuẩn bị họp / ra quyết định ký hay không], có vị trí để tôi tự mở ra đối chiếu.
Phạm vi: Chỉ dựa trên tài liệu đính kèm. Không tư vấn pháp lý, không suy diễn ngoài văn bản.
Vai trò: Bạn là chuyên gia trong lĩnh vực [lĩnh vực của tài liệu, ví dụ: nhân sự - pháp chế / tài chính / kỹ thuật], quen giải thích tài liệu phức tạp bằng lời dễ hiểu.

## 2. INPUT
### 2.1. Thông tin về tôi
- Vai trò / vị trí: [ví dụ: nhân viên kinh doanh / trưởng phòng / kế toán / chủ doanh nghiệp]
- Mục đích đọc: [...]
- Các chủ đề tôi quan tâm nhất: [ví dụ: lương thưởng, thời hạn, mức phạt, nghĩa vụ báo cáo, điều khoản chấm dứt]
- Mức độ chi tiết mong muốn: [ngắn gọn 1 trang / chi tiết theo từng mục]

### 2.2. Tài liệu
- Loại tài liệu: [quy chế / hợp đồng / chính sách / văn bản pháp luật / báo cáo / khác]
- Tên và độ dài: [tên tài liệu, khoảng ... trang]
- Hình thức: [file đính kèm / nội dung dán bên dưới]
- Nếu tài liệu không có số trang in sẵn, dùng số thứ tự trang của file; nếu là văn bản dán vào, dùng số chương/điều/mục thay cho số trang.

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Hoa hồng — Được hưởng 3% doanh thu thuần khi đạt từ 80% chỉ tiêu tháng; dưới 80% không có hoa hồng. (Điều 12, khoản 2 — trang 15)"
→ Tốt vì: nói rõ điều gì, điều kiện ra sao, chỉ đúng vị trí trong tài liệu.

Ví dụ CHƯA TỐT:
"Tài liệu có quy định về hoa hồng cho nhân viên kinh doanh."
→ Chưa tốt vì: không nói nội dung, không có vị trí, tôi vẫn phải tự đọc lại.

## 3. NHIỆM VỤ
- Task 1: Đọc toàn bộ tài liệu, lọc ra các phần áp dụng cho vai trò của tôi hoặc ảnh hưởng đến mục đích đọc của tôi.
- Task 2: Nhóm các phần đó theo chủ đề tôi quan tâm, mỗi ý tóm 1-2 câu kèm vị trí (chương/điều/mục, số trang).
- Task 3: Rà lại lần hai (double check): đối chiếu từng ý tóm tắt với câu gốc, bỏ ý nào không tìm thấy câu gốc tương ứng.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Trích nguyên văn ngắn (trong ngoặc kép) với các con số, mức phạt, thời hạn, điều kiện.
- Ghi "Không thấy quy định" nếu một chủ đề tôi quan tâm không có trong tài liệu.
- Chỉ ra điểm bất lợi hoặc rủi ro cho tôi nếu có, dựa trên câu chữ của tài liệu.
Không được làm:
- Không thêm thông tin không có trong tài liệu, không dùng kiến thức chung để lấp chỗ trống.
- Không đoán số trang; không chắc thì ghi "Cần kiểm tra lại vị trí".
- Không lặp lại thông tin cá nhân của người khác nếu tài liệu có.
Hỏi lại khi cần: Nếu tài liệu bị lỗi đọc, thiếu trang, hoặc tôi chưa đính kèm, báo ngay và dừng, không tự viết tóm tắt.

## 5. OUTPUTS
Cấu trúc:
1. Tóm tắt 3 dòng: 3 điều quan trọng nhất tôi phải nhớ.
2. Bảng chi tiết: Chủ đề | Nội dung liên quan đến tôi | Vị trí (chương/điều/mục) | Trang.
3. Mục "Việc tôi cần làm" (nếu có: thời hạn, giấy tờ, đăng ký, phản hồi).
4. Mục "Điểm chưa rõ / nên hỏi lại" (hỏi ai: phòng ban, đối tác, chuyên gia).
5. Kết quả double check.
Định dạng: Markdown, bảng gọn, mỗi ô tối đa 2 câu.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mọi ý đều có vị trí trong tài liệu.
- Không có ý nào ngoài tài liệu.
- Bao phủ đủ các chủ đề tôi quan tâm (hoặc ghi "Không thấy quy định").
- Nhắc tôi đối chiếu bản gốc trước khi dựa vào để ra quyết định.
```
