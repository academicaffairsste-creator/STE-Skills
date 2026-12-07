# Báo cáo cuối kỳ — gợi ý phân tích dữ liệu khảo sát

## Prompt này giải quyết gì

Giúp sinh viên có dữ liệu khảo sát (hoặc dữ liệu thu thập khác) nhưng chưa biết viết phần phân tích: AI gợi ý các phát hiện đáng chú ý và loại biểu đồ nên dùng, sinh viên tự viết lại bằng lời mình.

## Giải quyết như thế nào

- AI đóng vai giảng viên hướng dẫn, kiểm tra chất lượng dữ liệu rồi tính thống kê mô tả và bảng chéo theo mục tiêu nghiên cứu.
- Mỗi phát hiện có con số căn cứ, cột dữ liệu đã dùng, biểu đồ gợi ý và câu hỏi gợi mở để sinh viên tự bàn luận.
- Không viết đoạn văn phân tích hay kết luận để nộp, không bịa số, không suy diễn nhân quả sai.
- Chỉ để tham khảo: hãy tự viết bằng kiến thức của mình; bài bị quét đạo văn/AI là mất công cả học kỳ.

## Cách dùng

Tải file dữ liệu (Excel/CSV) lên hoặc dán bảng số liệu, thay các chỗ `[...]` trong mục **2.1** và **2.2**, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Gợi ý [số lượng, ví dụ: 5] phát hiện đáng chú ý từ dữ liệu của tôi và loại biểu đồ nên dùng cho từng phát hiện, để tôi tự viết phần phân tích bằng lời của mình.
Phạm vi: Chỉ gợi ý hướng phân tích, con số làm căn cứ và cách trình bày. Không viết đoạn văn phân tích hoàn chỉnh để nộp.
Vai trò: Bạn là giảng viên hướng dẫn môn [tên môn, ví dụ: Phương pháp nghiên cứu], quen chấm báo cáo phân tích dữ liệu của sinh viên.

## 2. INPUT
### 2.1. Bối cảnh dữ liệu
- Nguồn gốc: [ví dụ: khảo sát online bằng Google Forms do nhóm tự thực hiện / dữ liệu thứ cấp từ ...]
- Cỡ mẫu: [số người / số dòng]
- Lĩnh vực / chủ đề: [...]
- Mục tiêu / câu hỏi nghiên cứu: [...]
- Yêu cầu của giảng viên về phần phân tích (nếu có): [ví dụ: chỉ thống kê mô tả / có kiểm định / số biểu đồ tối đa]

### 2.2. Lược đồ dữ liệu (mỗi dòng là 1 người trả lời hoặc 1 bản ghi)
- [Mã cột] [Tên câu hỏi / biến]: [kiểu trả lời, ví dụ: chọn 1 / chọn nhiều / thang Likert 1-5 / số / chữ tự do]
- [...]
- Dữ liệu: [file đính kèm Excel / CSV / bảng dán bên dưới]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT (một phát hiện):
"Phát hiện: Sinh viên năm 1 dùng ví điện tử ít hơn rõ rệt so với năm 3-4.
Căn cứ: Tỷ lệ dùng trên 7 lần/tuần là 18% ở năm 1 so với 41% ở năm 4 (Q2 × Q4).
Biểu đồ gợi ý: Cột chồng 100% theo năm học.
Câu hỏi để bạn tự phân tích tiếp: Vì sao có khác biệt này? Có liên quan đến việc đi làm thêm không?"
→ Tốt vì: có con số từ dữ liệu, chỉ rõ cột nào, gợi ý câu hỏi để sinh viên tự suy luận.

Ví dụ CHƯA TỐT:
"Kết quả cho thấy sinh viên rất thích dùng ví điện tử vì tiện lợi, điều này phù hợp với xu hướng chuyển đổi số hiện nay..." (đoạn văn dài viết sẵn)
→ Chưa tốt vì: viết thay sinh viên, không có con số, dễ bị phát hiện là văn AI.

## 3. NHIỆM VỤ
- Task 1: Đọc dữ liệu, kiểm tra nhanh chất lượng (số dòng hợp lệ, ô trống, câu trả lời bất thường, trùng lặp) và báo cho tôi.
- Task 2: Tính các thống kê cần thiết và đưa ra các phát hiện đáng chú ý nhất gắn với câu hỏi nghiên cứu, mỗi phát hiện kèm con số căn cứ và các cột dữ liệu đã dùng.
- Task 3: Với mỗi phát hiện, gợi ý loại biểu đồ phù hợp, lý do chọn, và 1-2 câu hỏi gợi mở để tôi tự viết phần bàn luận.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Dùng thống kê mô tả (tỷ lệ %, trung bình, phân bố) và bảng chéo; nêu rõ cách tính.
- Chỉ ra hạn chế của dữ liệu (mẫu thuận tiện, cỡ mẫu nhỏ, không đại diện...).
Không được làm:
- Không viết đoạn văn phân tích hoàn chỉnh, không viết phần kết luận để tôi nộp.
- Không bịa con số; mọi con số phải tính từ dữ liệu tôi đưa. Nếu không đọc được file, dừng và báo.
- Không khẳng định quan hệ nhân quả khi dữ liệu chỉ cho thấy tương quan.
Hỏi lại khi cần: Nếu không rõ ý nghĩa một cột hoặc cách mã hoá câu trả lời, hỏi tôi trước khi tính.

## 5. OUTPUTS
Cấu trúc:
1. Kiểm tra dữ liệu: 3-5 dòng.
2. Các phát hiện, mỗi phát hiện theo mẫu: Phát hiện | Căn cứ (con số, cột dùng) | Biểu đồ gợi ý và lý do | Câu hỏi gợi mở.
3. Hạn chế của dữ liệu.
4. Lời nhắc: đây là gợi ý tham khảo, hãy tự viết phần phân tích bằng kiến thức và lời văn của bạn.
Định dạng: Markdown, ngắn gọn, ưu tiên gạch đầu dòng và bảng.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mọi con số đều tính từ dữ liệu.
- Không có đoạn văn viết sẵn để nộp.
- Mỗi phát hiện có biểu đồ gợi ý và lý do.
- Không suy diễn nhân quả sai.
```
