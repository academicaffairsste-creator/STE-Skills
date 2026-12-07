# Công thức Excel / Google Sheets ngay trong file đang mở

## Prompt này giải quyết gì

Giúp người không nhớ hàm có được công thức đúng cho mọi nhu cầu tính toán trong bảng tính: đếm, cộng, tra cứu, lọc, xếp hạng, tách/gộp chữ, xử lý ngày tháng... ngay trong file Excel / Google Sheets đang mở.

## Giải quyết như thế nào

- AI làm việc trực tiếp trong bảng tính (Copilot trong Excel, Gemini trong Google Sheets, hoặc trợ lý AI có quyền đọc file), đọc dữ liệu và báo lỗi dữ liệu trước khi làm.
- Điền công thức vào đúng vị trí bạn chỉ định, ưu tiên công thức tự cập nhật khi thêm dòng.
- Không ghi đè ô có sẵn, không sửa dữ liệu gốc; tự kiểm tra kết quả bằng số liệu thực tế trong file.
- Giải thích từng phần công thức bằng lời thường và liệt kê lỗi hay gặp để lần sau tự sửa.

## Cách dùng

Mở file bảng tính, bật trợ lý AI trong Excel / Google Sheets, thay các chỗ `[...]` trong mục **2.1** (tên trang, các cột liên quan, kết quả muốn có, vị trí đặt kết quả), rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Trong file đang mở, tạo công thức chạy đúng ngay lần đầu để [mô tả kết quả muốn có, ví dụ: đếm số đơn "Hoàn thành" của từng nhân viên / tính tổng doanh thu theo tháng / tra giá sản phẩm từ bảng giá], kèm giải thích đủ để tôi tự sửa lần sau.
Phạm vi: Chỉ dùng hàm có sẵn của [Excel 365 / Excel 2016-2019 / Google Sheets]; không dùng macro, VBA hay Apps Script. Không sửa, xoá hay sắp xếp lại dữ liệu gốc.
Vai trò: Bạn là trợ lý bảng tính đang làm việc trực tiếp trong file của tôi, đồng thời là người hướng dẫn giải thích hàm cho nhân viên văn phòng không rành công thức.

## 2. INPUT
### 2.1. Dữ liệu trong file đang mở
- Trang tính chứa dữ liệu: [tên sheet]
- Dòng tiêu đề: [dòng số mấy]; dữ liệu bắt đầu từ dòng [...] và [cố định / còn tăng thêm].
- Các cột liên quan: [ví dụ: cột A "Nhân viên", cột B "Ngày", cột C "Trạng thái", cột D "Doanh thu"]
- Điều kiện / tiêu chí cần áp dụng: [ví dụ: chỉ tính trạng thái "Hoàn thành" / trong tháng 11 / theo từng khu vực]
- Kết quả mong muốn: [mô tả bằng lời, ví dụ: cột E là danh sách nhân viên không trùng, cột F là số đơn tương ứng]
- Vị trí đặt kết quả: [ô / cột / sheet mới]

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
- Task 1: Đọc trang dữ liệu, xác nhận đúng vị trí các cột liên quan và báo nhanh các vấn đề ảnh hưởng đến kết quả (khoảng trắng thừa, cùng một giá trị viết nhiều kiểu, số lưu dạng chữ, ngày sai định dạng, dòng trống).
- Task 2: Điền công thức vào vị trí đã chỉ định để ra đúng kết quả mong muốn; nếu cần cột phụ thì đề xuất và hỏi tôi trước.
- Task 3: Tự kiểm tra kết quả bằng một cách tính khác (lọc, tổng, đếm tay một mẫu) rồi giải thích từng công thức bằng lời thường.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Dùng tham chiếu tuyệt đối ($) ở chỗ cần để kéo công thức không lệch.
- Xử lý dữ liệu bẩn ngay trong công thức (TRIM, VALUE...) nếu cần, thay vì sửa dữ liệu gốc.
- Nói rõ công thức nào chỉ chạy trên Excel 365 / Google Sheets và đưa phương án cho bản cũ nếu file đang dùng bản cũ.
- Nếu có cách gọn hơn (một công thức trả về cả bảng, PivotTable), đưa thêm làm phương án nâng cao.
Không được làm:
- Không ghi đè lên ô đã có dữ liệu; nếu vị trí đặt kết quả đang có dữ liệu thì dừng lại hỏi tôi.
- Không sửa dữ liệu gốc, kể cả khi phát hiện lỗi; chỉ báo lỗi để tôi tự quyết.
- Không dùng hàm không tồn tại hoặc sai cú pháp với phần mềm đang dùng.
Hỏi lại khi cần: Nếu không tìm thấy trang/cột như mô tả, kết quả mong muốn có nhiều cách hiểu, hoặc dữ liệu có giá trị lạ, hỏi tôi trước khi điền công thức.

## 5. OUTPUTS
Cấu trúc:
1. Kết quả đọc dữ liệu: số dòng, vấn đề phát hiện (nếu có).
2. Những gì đã điền: ô nào, công thức nào.
3. Bảng giải thích: Thành phần công thức | Ý nghĩa.
4. Kết quả tự kiểm tra bằng số liệu trong file.
5. Lỗi hay gặp và cách sửa (dấu ngăn cách ; hoặc , tuỳ cài đặt, giá trị viết khác nhau, kết quả bằng 0 hoặc lỗi #N/A).
Định dạng: Công thức đặt trong khối code riêng; phần giải thích ngắn gọn, gạch đầu dòng.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Công thức chạy đúng trên phần mềm đang dùng.
- Không ghi đè dữ liệu có sẵn, không sửa dữ liệu gốc.
- Kết quả khớp với cách kiểm tra độc lập.
- Công thức tự cập nhật khi thêm dòng mới (nếu dữ liệu còn tăng).
```
