# Báo cáo cuối kỳ — gợi ý phân tích dữ liệu khảo sát

## Prompt này giải quyết gì

Giúp sinh viên có dữ liệu khảo sát nhưng chưa biết viết phần phân tích: AI gợi ý 5 phát hiện đáng chú ý và loại biểu đồ nên dùng, sinh viên tự viết lại bằng lời mình.

## Giải quyết như thế nào

- AI đóng vai giảng viên hướng dẫn, kiểm tra chất lượng dữ liệu rồi tính thống kê mô tả và bảng chéo.
- Mỗi phát hiện có con số căn cứ, cột dữ liệu đã dùng, biểu đồ gợi ý và câu hỏi gợi mở để sinh viên tự bàn luận.
- Không viết đoạn văn phân tích hay kết luận để nộp, không bịa số, không suy diễn nhân quả sai.
- Chỉ để tham khảo: hãy tự viết bằng kiến thức của mình; bài bị quét đạo văn/AI là mất công cả học kỳ.

## Cách dùng

Tải file khảo sát (Excel/CSV) lên hoặc dán bảng số liệu, sửa mục **2.1** và **2.2** theo bộ câu hỏi của bạn, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Gợi ý 5 phát hiện đáng chú ý từ dữ liệu khảo sát của tôi và loại biểu đồ nên dùng cho từng phát hiện, để tôi tự viết phần phân tích bằng lời của mình.
Phạm vi: Chỉ gợi ý hướng phân tích, con số làm căn cứ và cách trình bày. Không viết đoạn văn phân tích hoàn chỉnh để nộp.
Vai trò: Bạn là giảng viên hướng dẫn môn Phương pháp nghiên cứu, quen chấm báo cáo khảo sát của sinh viên.

## 2. INPUT
### 2.1. Bối cảnh dữ liệu
- Nguồn gốc: Khảo sát online bằng Google Forms do nhóm tôi tự thực hiện, 200 người trả lời.
- Lĩnh vực: Thói quen sử dụng ví điện tử của sinh viên.
- Mục tiêu khảo sát: Tìm hiểu tần suất dùng, mục đích dùng và yếu tố khiến sinh viên chọn một ví điện tử.

### 2.2. Lược đồ dữ liệu (mỗi dòng là 1 người trả lời)
- Q1 Giới tính: Nam / Nữ / Khác.
- Q2 Năm học: 1 / 2 / 3 / 4.
- Q3 Ví điện tử dùng nhiều nhất: chọn 1 trong danh sách.
- Q4 Tần suất dùng mỗi tuần: Dưới 3 lần / 3-7 lần / Trên 7 lần.
- Q5 Mục đích dùng: chọn nhiều (ăn uống, mua sắm online, chuyển tiền bạn bè, đóng học phí...).
- Q6-Q10 Mức đồng ý với các yếu tố (khuyến mãi, tiện lợi, bảo mật, bạn bè dùng, giao diện): thang Likert 1-5.
- Dữ liệu: file đính kèm (Excel hoặc CSV).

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
- Task 1: Đọc dữ liệu, kiểm tra nhanh chất lượng (số dòng hợp lệ, ô trống, câu trả lời bất thường) và báo cho tôi.
- Task 2: Tính các thống kê cần thiết và đưa ra 5 phát hiện đáng chú ý nhất, mỗi phát hiện kèm con số căn cứ và các cột dữ liệu đã dùng.
- Task 3: Với mỗi phát hiện, gợi ý loại biểu đồ phù hợp, lý do chọn, và 1-2 câu hỏi gợi mở để tôi tự viết phần bàn luận.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Dùng thống kê mô tả (tỷ lệ %, trung bình, phân bố) và bảng chéo; nêu rõ cách tính.
- Chỉ ra hạn chế của dữ liệu (mẫu thuận tiện, không đại diện...).
Không được làm:
- Không viết đoạn văn phân tích hoàn chỉnh, không viết phần kết luận để tôi nộp.
- Không bịa con số; mọi con số phải tính từ dữ liệu tôi đưa. Nếu không đọc được file, dừng và báo.
- Không khẳng định quan hệ nhân quả khi dữ liệu chỉ cho thấy tương quan.
Hỏi lại khi cần: Nếu không rõ ý nghĩa một cột hoặc cách mã hoá câu trả lời, hỏi tôi trước khi tính.

## 5. OUTPUTS
Cấu trúc:
1. Kiểm tra dữ liệu: 3-5 dòng.
2. 5 phát hiện, mỗi phát hiện theo mẫu: Phát hiện | Căn cứ (con số, cột dùng) | Biểu đồ gợi ý và lý do | Câu hỏi gợi mở.
3. Hạn chế của dữ liệu.
4. Lời nhắc: đây là gợi ý tham khảo, hãy tự viết phần phân tích bằng kiến thức và lời văn của bạn.
Định dạng: Markdown, ngắn gọn, ưu tiên gạch đầu dòng và bảng.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mọi con số đều tính từ dữ liệu.
- Không có đoạn văn viết sẵn để nộp.
- Mỗi phát hiện có biểu đồ gợi ý và lý do.
- Không suy diễn nhân quả sai.
```
