# Xây dựng ngân sách chi phí vận hành

## Prompt này giải quyết gì

Giúp nhân viên vận hành lập ngân sách chi phí vận hành theo tháng, quý hoặc năm cho mọi mô hình: chuỗi cửa hàng, nhà hàng, kho, văn phòng, xưởng nhỏ. Prompt liệt kê đủ nhóm chi phí, chỉ ra cách ước tính từng nhóm từ số liệu thật và chỉ ra khoản nào cần nhập số, khoản nào là giả định.

## Giải quyết như thế nào

- AI đóng vai chuyên viên vận hành kiêm kiểm soát chi phí, phân loại chi phí thành cố định, biến đổi, bán biến đổi và một lần.
- Với mỗi nhóm chi phí, đưa ra công thức ước tính (đơn giá x số lượng, % doanh thu, bình quân lịch sử điều chỉnh) và dữ liệu cần thu thập.
- Dùng nguyên tắc Pareto để chỉ ra các khoản chiếm phần lớn chi phí, cần ưu tiên kiểm soát; có kịch bản thấp, cơ sở, cao.
- Không bịa đơn giá, mức thuế, mức đóng bảo hiểm; khoản thiếu số liệu để trống và ghi "Cần nhập số liệu thực tế" hoặc "Cần kiểm tra lại".

## Cách dùng

Thay các chỗ `[...]` trong mục **2.1**, dán số liệu chi phí kỳ trước (nếu có) vào mục **2.2** rồi dán vào AI. Bảng đầu ra có cột công thức để copy sang Excel / Google Sheets. Che tên nhà cung cấp, lương từng người trước khi dán; chỉ dùng số tổng hợp. Khoản liên quan thuế, bảo hiểm, lương nên nhờ kế toán kiểm tra lại.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Lập ngân sách chi phí vận hành [kỳ, ví dụ: quý 1/2027 / năm 2027 / 6 tháng đầu] cho [mô hình, ví dụ: chuỗi 5 cửa hàng / 1 kho 2.000 m2 / văn phòng 40 người], đủ nhóm chi phí và có cách ước tính rõ ràng.
Phạm vi: Chi phí vận hành thường xuyên và khoản một lần trong kỳ. Không lập báo cáo kết quả kinh doanh, không tư vấn hạch toán hay thuế.
Vai trò: Bạn là chuyên viên vận hành kiêm kiểm soát chi phí có kinh nghiệm với [ngành, ví dụ: bán lẻ / F&B / kho vận / dịch vụ] tại Việt Nam.

## 2. INPUT
### 2.1. Bối cảnh
- Mô hình và quy mô: [số điểm, diện tích, số nhân sự, giờ mở cửa]
- Kỳ ngân sách: [tháng / quý / năm], từ [dd/mm/yyyy] đến [dd/mm/yyyy]
- Doanh thu kỳ vọng (nếu có, để tính chi phí theo %): [VNĐ]
- Thay đổi trong kỳ: [ví dụ: mở thêm 1 điểm / tăng giá thuê / mùa cao điểm Tết / không có thay đổi]
- Mục tiêu ngân sách: [giữ bằng kỳ trước / giảm ...% / chấp nhận tăng để mở rộng]
- Mức chi tiết: [theo nhóm chi phí / theo từng điểm / theo từng tháng]
- Chi phí đã biết chắc: [ví dụ: tiền thuê theo hợp đồng, phí phần mềm hằng tháng]
- Các khoản thường phát sinh ngoài dự kiến: [...]

### 2.2. Số liệu kỳ trước (nếu có)
[dán bảng chi phí tổng hợp theo nhóm hoặc theo tháng; số tổng, không kèm tên cá nhân]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT (một dòng ngân sách):
"Điện | Bán biến đổi | Cách ước tính: bình quân 3 tháng gần nhất 18.500.000 VNĐ/điểm/tháng x 5 điểm x 3 tháng, cộng 10% cho mùa nóng | Ngân sách: 305.250.000 VNĐ | Dữ liệu cần: hóa đơn điện 3 tháng gần nhất | Người kiểm tra: quản lý vận hành."
→ Tốt vì: có phân loại, công thức tính rõ, giả định nêu ra, chỉ ra nguồn số liệu.
Ví dụ CHƯA TỐT:
"Điện nước: khoảng 300 triệu."
→ Chưa tốt vì: gộp 2 khoản, không có cách tính, không biết giả định nào, không kiểm tra được.

## 3. NHIỆM VỤ
- Task 1: Liệt kê đủ nhóm chi phí vận hành phù hợp mô hình (ví dụ: mặt bằng, nhân sự, điện nước và tiện ích, vận chuyển và logistics, bảo trì sửa chữa, vật tư tiêu hao, công nghệ và phần mềm, marketing tại điểm, an ninh và vệ sinh, bảo hiểm tài sản, phí ngân hàng và thanh toán, dự phòng).
- Task 2: Phân loại từng khoản: cố định, biến đổi, bán biến đổi, một lần.
- Task 3: Với mỗi khoản, đưa công thức ước tính, giả định, dữ liệu cần thu thập và người cung cấp số liệu.
- Task 4: Nếu có số liệu kỳ trước, tính ngân sách kỳ này và so sánh chênh lệch; nếu không có, để trống số và ghi "Cần nhập số liệu thực tế".
- Task 5: Xác định nhóm khoản chiếm khoảng 80% tổng chi phí (Pareto) và đề xuất 3-5 cách kiểm soát khả thi.
- Task 6: Lập 3 kịch bản: thấp, cơ sở, cao, nêu giả định khác nhau của từng kịch bản.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Tiền theo VNĐ, có dấu chấm phân tách hàng nghìn; ngày dd/mm/yyyy.
- Ghi công thức dạng có thể nhập vào Excel / Google Sheets.
- Đề xuất khoản dự phòng (ví dụ % trên tổng) và nêu rõ đó là đề xuất để tôi quyết.
Không được làm:
- Không bịa đơn giá thị trường, mức lương, mức đóng bảo hiểm, thuế suất; khoản nào cần thì ghi "Cần kiểm tra lại với kế toán".
- Không cộng gộp các khoản khác bản chất vào một dòng.
- Không đưa tên nhân viên hay lương từng người vào bảng.
Hỏi lại khi cần: Nếu chưa rõ quy mô, kỳ ngân sách, hoặc không có số liệu kỳ trước mà cần số để tính, hỏi tôi tối đa 3 câu (ví dụ: tiền thuê mỗi điểm, số nhân sự, doanh thu kỳ vọng).

## 5. OUTPUTS
Cấu trúc:
1. Tóm tắt: tổng ngân sách kịch bản cơ sở, chênh lệch so với kỳ trước, 3 điểm cần lưu ý.
2. Bảng ngân sách: Nhóm | Khoản | Phân loại | Công thức ước tính | Giả định | Ngân sách (VNĐ) | Kỳ trước (VNĐ) | Chênh lệch % | Dữ liệu cần | Người cung cấp.
3. Bảng 3 kịch bản: Kịch bản | Giả định chính | Tổng chi phí (VNĐ).
4. Phân tích Pareto và 3-5 đề xuất kiểm soát chi phí.
5. Danh sách số liệu còn thiếu cần thu thập.
Định dạng: Bảng markdown copy được sang Excel / Google Sheets; phần còn lại gạch đầu dòng; không dùng emoji.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Tổng các dòng khớp với tổng trong tóm tắt.
- Mỗi khoản có phân loại và công thức ước tính.
- Không có đơn giá, thuế suất, mức đóng nào bịa; ô thiếu số đều có ghi chú.
- Có đủ 3 kịch bản với giả định khác nhau.
- Có danh sách số liệu cần thu thập.
```
