# Tóm tắt tài liệu trước giờ học

## Prompt này giải quyết gì

Giúp sinh viên nắm khung chính của một chương sách dài trước buổi học: 5 khái niệm chính, ví dụ đời thường và câu hỏi nên hỏi thầy.

## Giải quyết như thế nào

- AI đóng vai trợ giảng, đọc chương tài liệu đính kèm và tóm tắt chương trong 3 câu.
- Mỗi khái niệm có số trang, giải thích 1-2 câu và 1 ví dụ gần gũi để dễ nhớ.
- Đề xuất 3 câu hỏi cho thầy và gợi ý đoạn nào đọc kỹ, đoạn nào đọc lướt.
- AI chỉ hỗ trợ định hướng; bạn vẫn phải tự đọc hiểu chương gốc.

## Cách dùng

Tải file chương sách (PDF/Word) hoặc dán nội dung, sửa mục **2.1** theo môn học, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Giúp tôi nắm khung chính của chương trước khi tự đọc kỹ: 5 khái niệm chính, mỗi khái niệm 1 ví dụ đời thường, và 3 câu hỏi nên hỏi thầy.
Phạm vi: Chỉ dựa trên chương tài liệu đính kèm. Không thay thế việc đọc.
Vai trò: Bạn là trợ giảng của môn học, giỏi giải thích khái niệm khó bằng ví dụ gần gũi với sinh viên Việt Nam.

## 2. INPUT
### 2.1. Thông tin môn học
- Môn: Kinh tế vi mô, sinh viên năm 1.
- Chương cần đọc: Chương 3 — Cung, cầu và giá cả thị trường (khoảng 40 trang).
- Mức hiểu hiện tại của tôi: Chưa học kinh tế bao giờ.
- Tài liệu: File chương sách đính kèm hoặc nội dung dán bên dưới.

### 2.2. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Khái niệm: Cầu co giãn theo giá (trang 58).
Giải thích: Mức độ người mua thay đổi lượng mua khi giá thay đổi.
Ví dụ đời thường: Trà sữa tăng giá 30%, nhiều bạn chuyển sang uống nước khác → cầu trà sữa co giãn mạnh. Gạo tăng giá, nhà bạn vẫn phải mua → cầu gạo ít co giãn."
→ Tốt vì: định nghĩa ngắn, có số trang, ví dụ gần gũi, có so sánh giúp nhớ lâu.

Ví dụ CHƯA TỐT:
"Độ co giãn của cầu theo giá là phần trăm thay đổi của lượng cầu chia cho phần trăm thay đổi của giá."
→ Chưa tốt vì: chỉ chép định nghĩa, không có ví dụ, không có vị trí trong sách.

## 3. NHIỆM VỤ
- Task 1: Đọc toàn chương, viết 3 câu tóm tắt chương nói về điều gì.
- Task 2: Chọn 5 khái niệm quan trọng nhất; mỗi khái niệm gồm: tên, số trang, giải thích 1-2 câu, 1 ví dụ đời thường.
- Task 3: Đề xuất 3 câu hỏi nên hỏi thầy, nhắm vào phần dễ hiểu sai hoặc phần chương chưa giải thích kỹ.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Dùng lời đơn giản cho người mới; thuật ngữ nào cũng phải giải thích.
- Ghi số trang để tôi tự mở sách đọc kỹ.
Không được làm:
- Không thêm khái niệm không có trong chương.
- Không đưa định nghĩa khác với sách; nếu sách định nghĩa khác cách hiểu phổ biến, ghi rõ theo sách.
- Không đoán số trang; không chắc thì ghi "Cần kiểm tra lại".
Hỏi lại khi cần: Nếu tôi chưa đính kèm tài liệu hoặc file không đọc được, báo ngay và dừng.

## 5. OUTPUTS
Cấu trúc:
1. Chương này nói gì (3 câu).
2. 5 khái niệm chính (theo mẫu ví dụ tốt).
3. 3 câu hỏi nên hỏi thầy.
4. Gợi ý thứ tự đọc chương: đoạn nào đọc kỹ, đoạn nào đọc lướt.
5. Lời nhắc: bản tóm tắt chỉ để định hướng, hãy đọc kỹ chương gốc.
Định dạng: Markdown, ngắn gọn, dễ in ra một trang.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Đủ 5 khái niệm, mỗi khái niệm có ví dụ và số trang.
- Không có nội dung ngoài chương.
- Câu hỏi cho thầy cụ thể, không chung chung.
```
