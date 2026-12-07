# Hỏi công thức Excel / Google Sheets

| Mục | Nội dung |
|---|---|
| Nhánh XMind | AI Văn phòng › Việc văn phòng ai cũng làm › Excel / Google Sheets |
| Tình huống | Cần công thức đếm số đơn theo từng nhân viên mà không nhớ hàm |
| Vì sao là Prompt | Hỏi công thức 1 lần, nhận công thức và giải thích để copy-paste; không cần file hay giao diện |
| Cách dùng | Sửa mục **2.1** cho đúng bảng tính của bạn (tên cột, dòng tiêu đề, kết quả muốn có), rồi dán toàn bộ vào AI |

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Có công thức chạy đúng ngay lần đầu để đếm số đơn "Hoàn thành" của từng nhân viên, kèm giải thích đủ để tôi tự sửa lần sau.
Phạm vi: Chỉ dùng hàm có sẵn của Excel và Google Sheets; không dùng macro, VBA hay Apps Script.
Vai trò: Bạn là chuyên gia Excel kiêm người hướng dẫn, giải thích cho nhân viên văn phòng không rành hàm.

## 2. INPUT
### 2.1. Dữ liệu bảng tính
- Phần mềm: Excel 365 (tôi cũng cần bản cho Google Sheets).
- Trang tính "DonHang": dòng 1 là tiêu đề, dữ liệu từ dòng 2 đến khoảng dòng 2000 và còn tăng thêm.
- Cột A: Tên nhân viên (chữ, có thể có khoảng trắng thừa).
- Cột B: Ngày đặt đơn (dạng ngày).
- Cột C: Trạng thái đơn — một trong các giá trị "Hoàn thành", "Đang giao", "Huỷ".
- Kết quả mong muốn: cột E là danh sách tên nhân viên (không trùng), cột F là số đơn "Hoàn thành" của người đó.

### 2.2. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Công thức ô F2: =COUNTIFS($A:$A; E2; $C:$C; "Hoàn thành")
- $A:$A: vùng tên nhân viên, khoá bằng $ để kéo xuống không bị lệch.
- E2: tên người cần đếm.
- $C:$C; "Hoàn thành": chỉ đếm dòng có trạng thái đúng chữ này.
Lưu ý: nếu máy dùng dấu phẩy làm dấu ngăn cách thì thay ; bằng ,"
→ Tốt vì: công thức dùng được ngay, giải thích từng phần, nhắc lỗi hay gặp.

Ví dụ CHƯA TỐT:
"Dùng COUNTIF là được."
→ Chưa tốt vì: không có công thức cụ thể, không chỉ ô, không giải thích.

## 3. NHIỆM VỤ
- Task 1: Đưa công thức lấy danh sách tên nhân viên không trùng cho cột E (Excel 365 và Google Sheets).
- Task 2: Đưa công thức đếm số đơn "Hoàn thành" cho cột F, giải thích từng thành phần bằng lời thường.
- Task 3: Liệt kê các lỗi hay gặp (khoảng trắng thừa, chữ viết khác nhau, dấu ; và dấu ,, kết quả bằng 0) và cách sửa từng lỗi.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Dùng tham chiếu tuyệt đối ($) ở chỗ cần, để kéo công thức xuống không lệch.
- Nêu rõ công thức nào chỉ chạy trên Excel 365 / Google Sheets, công thức nào chạy được cả Excel bản cũ.
- Nếu có cách gọn hơn (ví dụ một công thức trả về cả bảng), đưa thêm làm phương án nâng cao.
Không được làm:
- Không dùng hàm không tồn tại hoặc sai cú pháp; không đoán tên cột ngoài dữ liệu tôi đưa.
- Không giải thích lý thuyết dài dòng; tập trung vào thứ tôi cần copy.
Hỏi lại khi cần: Nếu cấu trúc bảng chưa rõ (tiêu đề ở dòng nào, có ô gộp không, phiên bản Excel nào), hỏi tôi trước khi đưa công thức.

## 5. OUTPUTS
Cấu trúc:
1. Công thức cột E — bản Excel và bản Google Sheets.
2. Công thức cột F — kèm bảng giải thích: Thành phần | Ý nghĩa.
3. Cách kiểm tra nhanh kết quả đúng (ví dụ tổng cột F bằng số dòng "Hoàn thành" khi lọc cột C).
4. Lỗi hay gặp và cách sửa.
Định dạng: Mỗi công thức đặt trong một khối code riêng để copy; phần giải thích ngắn gọn bằng gạch đầu dòng.
Tự kiểm tra trước khi trả lời (ghi Đạt/Chưa đạt ở cuối):
- Cú pháp đúng cho từng phần mềm.
- Đúng tên cột, đúng giá trị "Hoàn thành".
- Có nhắc dấu ngăn cách ; hoặc , tuỳ cài đặt máy.
- Có cách tự kiểm tra kết quả.
```
