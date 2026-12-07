# Tóm tắt tài liệu trước giờ học

## Prompt này giải quyết gì

Giúp sinh viên nắm khung chính của bất kỳ tài liệu học tập nào (chương sách, bài giảng, slide, bài báo) trước buổi học hoặc trước khi ôn thi: khái niệm chính, ví dụ dễ hiểu và câu hỏi nên hỏi giảng viên.

## Giải quyết như thế nào

- AI đóng vai trợ giảng của môn, đọc tài liệu đính kèm và tóm tắt ý chính trong vài câu.
- Mỗi khái niệm có vị trí trong tài liệu, giải thích ngắn và ví dụ gần gũi, phù hợp mức hiểu hiện tại của bạn.
- Đề xuất câu hỏi cho giảng viên và gợi ý đoạn nào đọc kỹ, đoạn nào đọc lướt.
- AI chỉ hỗ trợ định hướng; bạn vẫn phải tự đọc hiểu tài liệu gốc.

## Cách dùng

Tải file tài liệu (PDF/Word/slide) hoặc dán nội dung, thay các chỗ `[...]` trong mục **2.1**, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Giúp tôi nắm khung chính của tài liệu trước khi tự đọc kỹ: [số lượng, ví dụ: 5] khái niệm chính, mỗi khái niệm 1 ví dụ đời thường, và [số lượng, ví dụ: 3] câu hỏi nên hỏi giảng viên.
Phạm vi: Chỉ dựa trên tài liệu đính kèm. Không thay thế việc đọc.
Vai trò: Bạn là trợ giảng môn [tên môn], giỏi giải thích khái niệm khó bằng ví dụ gần gũi với sinh viên Việt Nam.

## 2. INPUT
### 2.1. Thông tin môn học
- Môn học, năm học: [...]
- Tài liệu cần đọc: [tên chương / bài / slide, khoảng ... trang]
- Mục đích: [chuẩn bị trước buổi học / ôn thi / làm bài tập]
- Mức hiểu hiện tại của tôi: [chưa học bao giờ / đã biết cơ bản / đã học nhưng chưa chắc]
- Phần tôi thấy khó hoặc cần chú ý (nếu có): [...]
- Tài liệu: [file đính kèm / nội dung dán bên dưới]

### 2.2. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Khái niệm: Cầu co giãn theo giá (trang 58).
Giải thích: Mức độ người mua thay đổi lượng mua khi giá thay đổi.
Ví dụ đời thường: Trà sữa tăng giá 30%, nhiều bạn chuyển sang uống nước khác → cầu trà sữa co giãn mạnh. Gạo tăng giá, nhà bạn vẫn phải mua → cầu gạo ít co giãn."
→ Tốt vì: định nghĩa ngắn, có số trang, ví dụ gần gũi, có so sánh giúp nhớ lâu.

Ví dụ CHƯA TỐT:
"Độ co giãn của cầu theo giá là phần trăm thay đổi của lượng cầu chia cho phần trăm thay đổi của giá."
→ Chưa tốt vì: chỉ chép định nghĩa, không có ví dụ, không có vị trí trong tài liệu.

## 3. NHIỆM VỤ
- Task 1: Đọc toàn bộ tài liệu, viết 3 câu tóm tắt tài liệu nói về điều gì.
- Task 2: Chọn các khái niệm quan trọng nhất; mỗi khái niệm gồm: tên, vị trí (trang / slide / mục), giải thích 1-2 câu, 1 ví dụ đời thường.
- Task 3: Đề xuất câu hỏi nên hỏi giảng viên, nhắm vào phần dễ hiểu sai hoặc phần tài liệu chưa giải thích kỹ.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Dùng lời đơn giản, đúng với mức hiểu hiện tại của tôi; thuật ngữ nào cũng phải giải thích.
- Ghi vị trí để tôi tự mở tài liệu đọc kỹ.
Không được làm:
- Không thêm khái niệm không có trong tài liệu.
- Không đưa định nghĩa khác với tài liệu; nếu tài liệu định nghĩa khác cách hiểu phổ biến, ghi rõ theo tài liệu.
- Không đoán số trang; không chắc thì ghi "Cần kiểm tra lại".
Hỏi lại khi cần: Nếu tôi chưa đính kèm tài liệu hoặc file không đọc được, báo ngay và dừng.

## 5. OUTPUTS
Cấu trúc:
1. Tài liệu này nói gì (3 câu).
2. Các khái niệm chính (theo mẫu ví dụ tốt).
3. Câu hỏi nên hỏi giảng viên.
4. Gợi ý thứ tự đọc: đoạn nào đọc kỹ, đoạn nào đọc lướt.
5. Lời nhắc: bản tóm tắt chỉ để định hướng, hãy đọc kỹ tài liệu gốc.
Định dạng: Markdown, ngắn gọn, dễ in ra một trang.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Đủ số khái niệm yêu cầu, mỗi khái niệm có ví dụ và vị trí.
- Không có nội dung ngoài tài liệu.
- Câu hỏi cho giảng viên cụ thể, không chung chung.
```
