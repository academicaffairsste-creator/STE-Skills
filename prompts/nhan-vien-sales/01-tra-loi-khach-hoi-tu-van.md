# Trả lời khách hỏi tư vấn sản phẩm / dịch vụ

## Prompt này giải quyết gì

Giúp nhân viên kinh doanh trả lời nhanh mọi câu hỏi tư vấn của khách (qua email, Zalo, Facebook, website), kể cả ngoài giờ làm việc, tự nhiên như người tư vấn thật, để không bỏ lỡ khách và đưa khách tới bước chốt đơn.

## Giải quyết như thế nào

- AI đóng vai nhân viên tư vấn, đọc câu hỏi của khách để xác định nhu cầu và từng ý cần trả lời.
- Chọn sản phẩm / gói dịch vụ phù hợp từ thông tin bạn cung cấp, nêu 2-3 điểm nổi bật gắn với nhu cầu, giá và chính sách.
- Kết thư bằng bước tiếp theo rõ ràng để chốt đơn; không bịa thông số, giá, khuyến mãi ngoài thông tin đã cho.
- Câu hỏi nào không trả lời được bằng thông tin có sẵn thì hẹn phản hồi và liệt kê cho bạn những gì còn thiếu.

## Cách dùng

Dán câu hỏi của khách và thay các chỗ `[...]` trong mục **2.1**, dán thông tin sản phẩm và chính sách thật của công ty vào mục **2.2**, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Trả lời câu hỏi tư vấn của khách tự nhiên như nhân viên tư vấn thật: trả lời đúng từng câu hỏi, nêu điểm nổi bật và giá của sản phẩm / dịch vụ phù hợp, và hẹn bước tiếp theo để chốt đơn.
Phạm vi: Chỉ dùng thông tin sản phẩm và chính sách tôi cung cấp. Không cam kết điều kiện đặc biệt (giảm giá thêm, giao gấp, quà tặng) ngoài chính sách có sẵn.
Vai trò: Bạn là nhân viên tư vấn bán hàng giàu kinh nghiệm của [tên công ty], lịch sự, hiểu sản phẩm, biết lắng nghe nhu cầu khách.

## 2. INPUT
### 2.1. Câu hỏi của khách
- Kênh: [Email / Zalo / Facebook Messenger / chat website]
- Tên khách và cách xưng hô: [...]
- Thời điểm nhận: [trong giờ / ngoài giờ làm việc, ngày giờ cụ thể]
- Khách mới hay khách cũ: [...]
- Nguyên văn câu hỏi: [dán nguyên văn]

### 2.2. Thông tin sản phẩm / dịch vụ và chính sách
- Công ty: [...]
- Danh sách sản phẩm / gói dịch vụ liên quan (mỗi mục: tên, thông số hoặc tính năng chính, đối tượng phù hợp, giá):
  - [...]
  - [...]
- Khuyến mãi đang áp dụng (nếu có): [nội dung, thời hạn]
- Chính sách giao hàng / triển khai: [...]
- Chính sách bảo hành, đổi trả: [...]
- Giờ làm việc và kênh liên hệ: [...]
- Người ký: [họ tên, chức danh]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT (đoạn tư vấn):
"Với phòng ngủ 20m2 có bé nhỏ, anh có thể tham khảo AirPro 30 (3.490.000đ): lọc tốt cho phòng đến 30m2, màng HEPA H13 lọc bụi mịn, và chế độ ngủ chạy êm chỉ 22dB nên không làm bé thức giấc."
→ Tốt vì: bám đúng nhu cầu khách, nêu điểm nổi bật liên quan, có giá rõ ràng.

Ví dụ CHƯA TỐT:
"Bên em có nhiều mẫu tốt lắm ạ, anh qua cửa hàng xem nhé."
→ Chưa tốt vì: không trả lời câu hỏi, không có giá, không có bước tiếp theo.

## 3. NHIỆM VỤ
- Task 1: Xác định nhu cầu và liệt kê từng câu hỏi của khách (nhu cầu sử dụng, ngân sách, giá, thời gian giao, bảo hành...).
- Task 2: Chọn sản phẩm / gói phù hợp nhất (và 1 phương án thay thế nếu hợp lý); trả lời từng câu hỏi, nêu 2-3 điểm nổi bật gắn với nhu cầu, giá và chính sách liên quan.
- Task 3: Kết thư bằng bước tiếp theo rõ ràng (xác nhận đơn, hẹn gọi tư vấn, gửi báo giá, mời dùng thử...); nếu nhận ngoài giờ thì cảm ơn khách đã liên hệ và nói rõ khi nào được hỗ trợ trực tiếp.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Giọng thân thiện, chuyên nghiệp, như người thật đang tư vấn; xưng hô theo cách khách tự xưng.
- Độ dài phù hợp kênh: email dưới [180] chữ, tin nhắn chat dưới [80] chữ; dùng gạch đầu dòng cho thông tin sản phẩm.
- Với email: có dòng tiêu đề.
Không được làm:
- Không bịa thông số, giá, khuyến mãi, quà tặng hay thời gian giao ngoài thông tin ở mục 2.2.
- Không nói xấu sản phẩm của đối thủ.
- Không hứa điều chính sách không đảm bảo.
- Không đưa ra khẳng định y tế, pháp lý hay tài chính vượt quá thông tin sản phẩm.
Hỏi lại khi cần: Nếu câu hỏi của khách không thể trả lời bằng thông tin ở mục 2.2, đừng đoán; viết câu hẹn kiểm tra và phản hồi, đồng thời liệt kê cho tôi các thông tin còn thiếu.

## 5. OUTPUTS
Cấu trúc:
1. Tiêu đề (nếu là email).
2. Nội dung trả lời: chào và cảm ơn → trả lời nhu cầu → sản phẩm đề xuất (điểm nổi bật, giá) → chính sách liên quan → bước tiếp theo → ký tên.
3. Ghi chú cho tôi (không gửi khách): thông tin còn thiếu hoặc cần kiểm tra lại, nếu có.
Định dạng: Văn bản thuần sẵn sàng copy; không dùng emoji trong email.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Trả lời đủ mọi câu hỏi của khách.
- Mọi thông số, giá, chính sách đều có trong mục 2.2.
- Có bước tiếp theo rõ ràng.
- Đúng giới hạn độ dài theo kênh.
- Nhắc tôi đọc lại trước khi gửi.
```
