# Viết và trả lời email khiếu nại / phản hồi đánh giá xấu

## Prompt này giải quyết gì

Giúp viết phản hồi khéo léo khi khách hàng không hài lòng: email xin lỗi vì giao hàng trễ, hoặc câu trả lời công khai cho đánh giá xấu trên Google Maps. Mục tiêu là xoa dịu khách, giữ uy tín và giữ được khách quay lại.

## Giải quyết như thế nào

- AI đóng vai chuyên viên chăm sóc khách hàng, đọc sự việc và lời phàn nàn để xác định cảm xúc của khách.
- Viết theo trình tự chuẩn: cảm ơn → xin lỗi cụ thể → nguyên nhân ngắn → cách khắc phục → mời quay lại.
- Chỉ dùng mức đền bù bạn cho phép, không đổ lỗi, không bịa chi tiết, mỗi bản dưới 120 chữ.
- Đưa 2 phương án (chuẩn mực và ấm áp) kèm bảng tự kiểm tra để bạn chọn và sửa trước khi gửi.

## Cách dùng

Sửa mục **2.1 Dữ liệu tình huống** (kênh, tên khách, sự việc, cách khắc phục được phép), giữ nguyên phần còn lại rồi dán vào AI.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Soạn một phản hồi khéo léo cho khách hàng đang không hài lòng, giữ được khách và giữ uy tín cửa hàng.
Phạm vi: Chỉ soạn bản nháp email xin lỗi hoặc câu trả lời đánh giá công khai. Không quyết định thay tôi mức đền bù ngoài những gì tôi đã cho phép.
Vai trò: Bạn là chuyên viên chăm sóc khách hàng có 10 năm kinh nghiệm xử lý khiếu nại cho doanh nghiệp bán lẻ và giao hàng tại Việt Nam.

## 2. INPUT
### 2.1. Dữ liệu tình huống
- Kênh phản hồi: Email trả lời khách (nếu là đánh giá Google Maps thì đổi thành "Trả lời đánh giá Google Maps").
- Ngành: Bán lẻ online, giao hàng tận nơi.
- Tên cửa hàng: Cửa hàng Minh An.
- Tên khách: Chị Lan.
- Sự việc: Đơn hàng #DH1025 giao trễ 2 ngày so với lịch hẹn do đơn vị vận chuyển dồn đơn cuối tuần.
- Lời phàn nàn của khách: "Hẹn thứ 3 mà thứ 5 mới nhận, gọi hotline không ai nghe."
- Cách khắc phục tôi cho phép: Miễn phí vận chuyển cho đơn hàng tiếp theo.
- Người ký: Nguyễn Hà — Bộ phận Chăm sóc khách hàng.

### 2.2. Mẫu tham khảo (few-shot)
Ví dụ TỐT (trả lời đánh giá Google Maps):
"Cảm ơn anh Tuấn đã góp ý thẳng thắn. Cửa hàng thành thật xin lỗi vì đơn hàng đến muộn 2 ngày khiến anh phải chờ. Nguyên nhân là đơn vị vận chuyển bị dồn đơn, và chúng tôi đã đổi tuyến giao để không lặp lại. Cửa hàng xin tặng anh miễn phí vận chuyển cho đơn kế tiếp. Mong anh cho chúng tôi cơ hội phục vụ tốt hơn."
→ Tốt vì: gọi tên khách, nhận lỗi rõ, nêu nguyên nhân ngắn không đổ lỗi, có hành động khắc phục cụ thể, dưới 120 chữ.

Ví dụ CHƯA TỐT:
"Do bên vận chuyển làm chậm nên không phải lỗi của shop. Mong quý khách thông cảm."
→ Chưa tốt vì: đổ lỗi, không xin lỗi, không có hướng khắc phục, giọng lạnh.

## 3. NHIỆM VỤ
- Task 1: Đọc tình huống, xác định cảm xúc chính của khách (bực vì phải chờ, thất vọng vì không liên lạc được...).
- Task 2: Soạn 1 bản phản hồi theo trình tự: cảm ơn và gọi tên → xin lỗi cụ thể → nguyên nhân ngắn gọn → hành động khắc phục → lời mời quay lại → ký tên.
- Task 3: Soạn thêm 1 phương án thay thế với giọng ấm áp hơn để tôi chọn.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Giọng lịch sự, chân thành, nhận trách nhiệm.
- Mỗi bản dưới 120 chữ (chưa tính dòng tiêu đề và chữ ký).
- Với email: thêm dòng tiêu đề ngắn.
Không được làm:
- Không đổ lỗi cho khách hoặc đẩy toàn bộ lỗi cho bên thứ ba.
- Không hứa thêm quà, giảm giá, hoàn tiền ngoài cách khắc phục tôi đã cho phép.
- Không bịa chi tiết (ngày giờ, tên nhân viên, chính sách) không có trong dữ liệu.
- Trả lời đánh giá công khai thì không nêu số điện thoại, địa chỉ hay mã đơn của khách.
Hỏi lại khi cần: Nếu thiếu sự việc cụ thể hoặc chưa rõ cách khắc phục được phép, hỏi tôi tối đa 2 câu trước khi viết.

## 5. OUTPUTS
Cấu trúc:
1. Phương án A (chuẩn mực): tiêu đề (nếu là email) + nội dung.
2. Phương án B (ấm áp hơn): tiêu đề (nếu là email) + nội dung.
3. Ghi chú 1-2 dòng: A và B khác nhau ở đâu, nên dùng khi nào.
Định dạng: Văn bản thuần, sẵn sàng copy-paste; không dùng emoji.
Tự kiểm tra trước khi trả lời (ghi Đạt/Chưa đạt ở cuối, mỗi ý một dòng):
- Có lời xin lỗi cụ thể về đúng sự việc.
- Có hành động khắc phục, đúng mức tôi cho phép.
- Mỗi bản dưới 120 chữ.
- Không đổ lỗi, không có chi tiết bịa.
- Nhắc tôi đọc lại trước khi gửi.
```
