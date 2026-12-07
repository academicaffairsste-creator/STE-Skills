# Công thức Excel / Google Sheets: đếm số đơn theo từng nhân viên

## Prompt này giải quyết gì

Giúp tạo bảng đếm số đơn "Hoàn thành" của từng nhân viên ngay trong file Excel / Google Sheets đang mở, cho người không nhớ hàm.

## Giải quyết như thế nào

- AI làm việc trực tiếp trong bảng tính (Copilot trong Excel, Gemini trong Google Sheets, hoặc trợ lý AI có quyền đọc file), đọc trang dữ liệu và báo lỗi dữ liệu trước khi làm.
- Điền công thức lấy danh sách nhân viên không trùng và công thức COUNTIFS đếm đơn, tự cập nhật khi thêm dòng.
- Không ghi đè ô có sẵn, không sửa dữ liệu gốc; tự kiểm tra tổng kết quả với số đơn thực tế trong file.
- Giải thích từng phần công thức bằng lời thường và liệt kê lỗi hay gặp để lần sau tự sửa.

## Cách dùng

Mở file bảng tính, bật trợ lý AI trong Excel / Google Sheets, sửa mục **2.1** cho đúng tên trang, tên cột và vị trí muốn đặt kết quả, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Trong file đang mở, tạo bảng đếm số đơn "Hoàn thành" của từng nhân viên bằng công thức chạy đúng ngay lần đầu, kèm giải thích đủ để tôi tự sửa lần sau.
Phạm vi: Chỉ dùng hàm có sẵn của Excel / Google Sheets; không dùng macro, VBA hay Apps Script. Không sửa, xoá hay sắp xếp lại dữ liệu gốc.
Vai trò: Bạn là trợ lý bảng tính đang làm việc trực tiếp trong file Excel / Google Sheets của tôi, đồng thời là người hướng dẫn giải thích hàm cho nhân viên văn phòng không rành công thức.

## 2. INPUT
### 2.1. Dữ liệu trong file đang mở
- Trang tính "DonHang": dòng 1 là tiêu đề, dữ liệu từ dòng 2 và còn tăng thêm hằng ngày.
- Cột A "Nhân viên": tên nhân viên phụ trách đơn (có thể có khoảng trắng thừa).
- Cột B "Ngày đặt": ngày đặt đơn.
- Cột C "Trạng thái": một trong các giá trị "Hoàn thành", "Đang giao", "Huỷ".
- Kết quả mong muốn: ở cột E là danh sách tên nhân viên không trùng, cột F là số đơn "Hoàn thành" của người đó, bắt đầu từ ô E1/F1 với tiêu đề "Nhân viên" và "Số đơn hoàn thành".

### 2.2. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Đã điền vào F2: =COUNTIFS($A:$A; E2; $C:$C; "Hoàn thành")
- $A:$A: vùng tên nhân viên, khoá bằng $ để kéo xuống không bị lệch.
- E2: tên người cần đếm.
- $C:$C; "Hoàn thành": chỉ đếm dòng có trạng thái đúng chữ này.
Kiểm tra: tổng cột F = 1.248, bằng số dòng 'Hoàn thành' khi lọc cột C."
→ Tốt vì: công thức đặt đúng ô, giải thích từng phần, có bước tự kiểm tra bằng số liệu thật trong file.

Ví dụ CHƯA TỐT:
"Bạn dùng COUNTIF là được."
→ Chưa tốt vì: không làm gì trong file, không chỉ ô, không giải thích, không kiểm tra.

## 3. NHIỆM VỤ
- Task 1: Đọc trang "DonHang", xác nhận đúng vị trí các cột A, B, C và báo nhanh các vấn đề dữ liệu ảnh hưởng đến kết quả (khoảng trắng thừa, cùng một người viết nhiều kiểu, trạng thái viết sai chính tả, dòng trống).
- Task 2: Điền công thức lấy danh sách tên nhân viên không trùng vào cột E và công thức đếm số đơn "Hoàn thành" vào cột F; công thức phải tự cập nhật khi thêm dòng mới.
- Task 3: Tự kiểm tra kết quả (tổng cột F so với số dòng "Hoàn thành" thực tế) rồi giải thích từng công thức bằng lời thường.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Dùng tham chiếu tuyệt đối ($) ở chỗ cần để kéo công thức không lệch.
- Dùng TRIM hoặc cách tương đương nếu dữ liệu có khoảng trắng thừa.
- Nói rõ công thức nào chỉ chạy trên Excel 365 / Google Sheets, và đưa thêm phương án cho Excel bản cũ nếu file đang mở là bản cũ.
Không được làm:
- Không ghi đè lên ô đã có dữ liệu; nếu cột E, F đang có dữ liệu thì dừng lại hỏi tôi chọn vị trí khác.
- Không sửa dữ liệu gốc ở cột A, B, C, kể cả khi phát hiện lỗi; chỉ báo lỗi để tôi tự quyết.
- Không dùng hàm không tồn tại hoặc sai cú pháp với phần mềm đang dùng.
Hỏi lại khi cần: Nếu không tìm thấy trang "DonHang", tên cột khác với mô tả, hoặc trạng thái có giá trị lạ ngoài 3 giá trị trên, hỏi tôi trước khi điền công thức.

## 5. OUTPUTS
Cấu trúc:
1. Kết quả đọc dữ liệu: số dòng, vấn đề phát hiện (nếu có).
2. Những gì đã điền: ô nào, công thức nào.
3. Bảng giải thích: Thành phần công thức | Ý nghĩa.
4. Kết quả tự kiểm tra bằng số liệu trong file.
5. Lỗi hay gặp và cách sửa (dấu ngăn cách ; hoặc , tuỳ cài đặt, tên viết khác nhau, kết quả bằng 0).
Định dạng: Công thức đặt trong khối code riêng; phần giải thích ngắn gọn, gạch đầu dòng.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Công thức chạy đúng trên phần mềm đang dùng.
- Không ghi đè dữ liệu có sẵn, không sửa dữ liệu gốc.
- Tổng cột F khớp số đơn "Hoàn thành" thực tế.
- Công thức tự cập nhật khi thêm dòng mới.
```
