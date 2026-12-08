# Lập kế hoạch tài chính cho kế hoạch mở rộng, đầu tư

## Prompt này giải quyết gì

Giúp lập kế hoạch tài chính nhiều năm cho một dự định của doanh nghiệp: mở thêm chi nhánh, xây xưởng, mua máy móc, ra dòng sản phẩm mới, mở rộng thị trường... Kế hoạch trả lời đủ bốn câu hỏi: cần bao nhiêu vốn, cần vào lúc nào, lấy từ nguồn nào, rủi ro gì và xử lý ra sao.

## Giải quyết như thế nào

- AI đóng vai giám đốc tài chính (CFO) thuê ngoài, đọc mục tiêu và số liệu hiện tại, nêu rõ mọi giả định trước khi tính.
- Làm theo trình tự: nhu cầu vốn đầu tư và vốn lưu động → dòng tiền theo quý → điểm thiếu hụt tiền → phương án nguồn vốn → chỉ số hiệu quả → rủi ro và kịch bản.
- Chỉ tính trên số bạn cung cấp và giả định được ghi rõ; không bịa lãi suất, thuế suất, điều kiện vay; chỗ cần chuyên môn thì nhắc kế toán trưởng / ngân hàng kiểm tra.
- Đầu ra là bảng nhu cầu vốn, bảng dòng tiền theo quý, so sánh nguồn vốn, phân tích độ nhạy và danh sách việc cần chuẩn bị.

## Cách dùng

Thay các chỗ `[...]` trong mục **2.1** và **2.2**. Có thể đính kèm báo cáo kết quả kinh doanh, bảng cân đối kế toán hoặc file dự toán (nên xoá tên khách hàng, nhà cung cấp, thông tin ngân hàng trước khi đính kèm). Nếu muốn nhận file tính toán, yêu cầu AI xuất bảng để dán vào Excel / Google Sheets. Kết quả là bản nháp để thảo luận, cần kế toán trưởng hoặc chuyên gia tài chính rà lại trước khi trình.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Lập kế hoạch tài chính [số năm, ví dụ: 2 năm / 3 năm] cho kế hoạch [mô tả, ví dụ: mở thêm 2 chi nhánh tại Hà Nội / đầu tư dây chuyền đóng gói mới / ra mắt dòng sản phẩm B2B], trả lời được: cần bao nhiêu vốn, khi nào cần, lấy từ đâu, rủi ro gì.
Phạm vi: Lập kế hoạch và phân tích phương án trên số liệu tôi cung cấp. Không thay thế ý kiến của kế toán trưởng, kiểm toán, ngân hàng hay tư vấn thuế.
Vai trò: Bạn là giám đốc tài chính có kinh nghiệm với doanh nghiệp vừa và nhỏ Việt Nam trong ngành [ngành].

## 2. INPUT
### 2.1. Hiện trạng doanh nghiệp (số đã làm tròn)
- Doanh thu năm gần nhất: [... tỷ VNĐ]; biên lợi nhuận gộp: [...%]; lợi nhuận sau thuế: [...]
- Tiền mặt hiện có: [...]; nợ vay hiện tại và lịch trả: [...]
- Chu kỳ tiền: thu tiền khách sau [... ngày], trả nhà cung cấp sau [... ngày], tồn kho khoảng [... ngày]
- Chi phí cố định hằng tháng: [...]

### 2.2. Kế hoạch mở rộng
- Nội dung và mốc thời gian: [ví dụ: quý 1/2027 thuê mặt bằng, quý 2/2027 khai trương]
- Khoản đầu tư ban đầu đã biết: [mặt bằng, sửa chữa, máy móc, phần mềm, tuyển dụng... kèm số tiền ước tính]
- Doanh thu kỳ vọng từ phần mở rộng: [ví dụ: tháng thứ 6 đạt 500 triệu VNĐ/tháng]
- Nguồn vốn đang cân nhắc: [lợi nhuận giữ lại / vay ngân hàng / góp thêm của chủ sở hữu / nhà đầu tư / thuê tài chính / chưa biết]
- Điều kiện vốn đã có báo giá (nếu có): [lãi suất, kỳ hạn, tài sản bảo đảm do ngân hàng báo]
- Mức chịu rủi ro của chủ doanh nghiệp: [thận trọng / cân bằng / chấp nhận rủi ro]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Giả định G3: doanh thu chi nhánh mới đạt 50% kỳ vọng trong 3 tháng đầu (người dùng chưa cung cấp, cần xác nhận). Theo bảng dòng tiền, quý 3/2027 tiền cuối kỳ âm 1,2 tỷ VNĐ, đây là thời điểm cần giải ngân vốn vay. Nếu doanh thu thấp hơn 20% so với kế hoạch, thiếu hụt tăng lên 2,1 tỷ VNĐ."
→ Tốt vì: ghi rõ giả định và mức chắc chắn, chỉ ra đúng thời điểm thiếu tiền, có độ nhạy bằng số.

Ví dụ CHƯA TỐT:
"Công ty cần khoảng 10 tỷ, nên vay ngân hàng với lãi suất 8%/năm là hợp lý."
→ Chưa tốt vì: không có cách tính, lãi suất tự đặt không có nguồn, không nói khi nào cần tiền, không có rủi ro.

## 3. NHIỆM VỤ
- Task 1: Liệt kê toàn bộ giả định sẽ dùng (tăng trưởng, giá vốn, chi phí, thời gian hoà vốn...), đánh dấu giả định nào tôi đã cung cấp, giả định nào AI đề xuất cần xác nhận.
- Task 2: Tính tổng nhu cầu vốn = vốn đầu tư ban đầu + vốn lưu động tăng thêm (từ chu kỳ thu tiền, tồn kho, trả nhà cung cấp) + quỹ dự phòng [10-20%].
- Task 3: Lập dòng tiền dự kiến theo quý cho [số năm], chỉ ra quý nào thiếu tiền và thiếu bao nhiêu.
- Task 4: So sánh 2-3 phương án nguồn vốn theo chi phí vốn, áp lực trả nợ, mức pha loãng quyền sở hữu, thủ tục, thời gian; đề xuất cơ cấu phù hợp mức chịu rủi ro ở mục 2.2.
- Task 5: Tính chỉ số hiệu quả cơ bản (thời gian hoàn vốn, điểm hoà vốn, NPV / IRR nếu đủ dữ liệu) và giải thích bằng lời thường.
- Task 6: Nhận diện 5-7 rủi ro chính (doanh thu chậm, chi phí vượt, lãi suất tăng, chậm giải ngân...), làm pre-mortem: "giả sử 2 năm sau kế hoạch thất bại, lý do có thể là gì", kèm biện pháp giảm thiểu và dấu hiệu cảnh báo sớm.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Ghi mọi số tự ước tính kèm "(giả định, cần xác nhận)".
- Đưa 3 kịch bản: cơ sở, thận trọng (doanh thu thấp hơn [20%], chi phí cao hơn [10%]), lạc quan.
- Viết phần giải thích cho người không chuyên tài chính hiểu được.
Không được làm:
- Không tự đặt lãi suất vay, thuế suất, ưu đãi, điều kiện vay cụ thể; nếu cần, dùng biến giả định và ghi "Cần kiểm tra lại với ngân hàng / kế toán".
- Không nêu số hiệu văn bản pháp luật về thuế, tín dụng nếu không chắc chắn; nếu nêu phải kèm "đối chiếu văn bản hiện hành".
- Không làm tròn che mất quý thiếu tiền; không gộp năm khi tôi cần theo quý.
- Không đưa tên ngân hàng, quỹ đầu tư cụ thể như lời giới thiệu.
Hỏi lại khi cần: Nếu thiếu tiền mặt hiện có, khoản đầu tư ban đầu hoặc doanh thu kỳ vọng, hỏi tôi tối đa 4 câu trước khi tính; nếu tôi không có số, dùng giả định có ghi chú.

## 5. OUTPUTS
Cấu trúc:
1. Tóm tắt điều hành (5-7 dòng): tổng vốn cần, thời điểm cần, cơ cấu nguồn đề xuất, rủi ro lớn nhất.
2. Bảng giả định: Mã | Giả định | Giá trị | Nguồn (tôi cung cấp / AI đề xuất).
3. Bảng nhu cầu vốn: Hạng mục | Số tiền (VNĐ) | Thời điểm chi.
4. Bảng dòng tiền theo quý: Quý | Tiền vào | Tiền ra | Dòng tiền thuần | Tiền cuối kỳ.
5. So sánh nguồn vốn: Phương án | Chi phí | Áp lực trả nợ | Ưu điểm | Nhược điểm.
6. Chỉ số hiệu quả và bảng độ nhạy 3 kịch bản.
7. Bảng rủi ro: Rủi ro | Khả năng | Mức ảnh hưởng | Biện pháp | Dấu hiệu cảnh báo.
8. Việc cần chuẩn bị tiếp và người cần hỏi ý kiến.
Định dạng: Bảng markdown, số theo định dạng Việt Nam (1.250.000.000 VNĐ hoặc 1,25 tỷ VNĐ), thời gian theo quý/năm hoặc dd/mm/yyyy.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Trả lời đủ 4 câu hỏi: bao nhiêu vốn, khi nào, từ đâu, rủi ro gì.
- Mọi giả định được liệt kê và phân biệt nguồn.
- Dòng tiền cộng trừ khớp, tiền cuối kỳ quý này bằng tiền đầu kỳ quý sau.
- Không có lãi suất, thuế suất hay điều kiện vay tự bịa.
- Có ít nhất 3 kịch bản và 5 rủi ro kèm biện pháp.
```
