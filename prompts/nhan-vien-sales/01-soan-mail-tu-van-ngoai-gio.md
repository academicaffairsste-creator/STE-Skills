# Soạn mail trả lời khách hỏi tư vấn ngoài giờ

## Prompt này giải quyết gì

Giúp nhân viên kinh doanh trả lời email hỏi tư vấn của khách ngoài giờ làm việc, tự nhiên như người tư vấn thật, để không bỏ lỡ khách.

## Giải quyết như thế nào

- AI đóng vai nhân viên tư vấn, đọc email của khách để xác định nhu cầu và từng câu hỏi.
- Chọn sản phẩm phù hợp từ thông tin sản phẩm bạn cung cấp, nêu 2-3 điểm nổi bật gắn với nhu cầu, giá và chính sách giao hàng.
- Kết thư bằng bước tiếp theo rõ ràng để chốt đơn; không bịa thông số, giá, khuyến mãi ngoài thông tin đã cho.
- Câu hỏi nào không trả lời được bằng thông tin có sẵn thì hẹn phản hồi trong giờ làm việc và liệt kê cho bạn những gì còn thiếu.

## Cách dùng

Dán email của khách vào mục **2.1**, thay thông tin sản phẩm và chính sách ở mục **2.2** bằng thông tin thật của công ty, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Trả lời email hỏi tư vấn của khách ngay cả ngoài giờ, tự nhiên như nhân viên tư vấn thật: trả lời đúng câu hỏi, nêu điểm nổi bật và giá của sản phẩm phù hợp, và hẹn bước tiếp theo để chốt đơn.
Phạm vi: Chỉ dùng thông tin sản phẩm tôi cung cấp. Không cam kết điều kiện đặc biệt (giảm giá thêm, giao gấp) ngoài chính sách có sẵn.
Vai trò: Bạn là nhân viên tư vấn bán hàng giàu kinh nghiệm của công ty, lịch sự, hiểu sản phẩm, biết lắng nghe nhu cầu khách.

## 2. INPUT
### 2.1. Email của khách
- Tên khách: Anh Hùng.
- Nhận lúc: 21h30 tối thứ Bảy.
- Nội dung: "Chào shop, nhà mình có phòng ngủ khoảng 20m2, có em bé 1 tuổi. Mình muốn mua máy lọc không khí, loại nào phù hợp và giá bao nhiêu? Có giao trong tuần không?"

### 2.2. Thông tin sản phẩm và chính sách (thay bằng thông tin thật của công ty bạn)
- Công ty: Công ty TNHH Không Khí Sạch.
- Sản phẩm 1: Máy lọc không khí AirPro 30 — phòng đến 30m2, màng lọc HEPA H13, chế độ ngủ 22dB, giá 3.490.000đ.
- Sản phẩm 2: Máy lọc không khí AirPro 50 — phòng đến 50m2, màng lọc HEPA H13 + than hoạt tính, cảm biến bụi mịn PM2.5, giá 5.990.000đ.
- Chính sách: Bảo hành 24 tháng; miễn phí giao hàng nội thành Hà Nội và TP.HCM, giao 2-3 ngày làm việc; đổi trả trong 7 ngày nếu lỗi nhà sản xuất.
- Giờ làm việc: 8h-17h30, thứ Hai đến thứ Bảy. Hotline: 1900 xxxx.
- Người ký: Phạm Minh — Tư vấn bán hàng.

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT (đoạn tư vấn):
"Với phòng ngủ 20m2 có bé nhỏ, anh có thể tham khảo AirPro 30 (3.490.000đ): lọc tốt cho phòng đến 30m2, màng HEPA H13 lọc bụi mịn, và chế độ ngủ chạy êm chỉ 22dB nên không làm bé thức giấc."
→ Tốt vì: bám đúng nhu cầu khách (phòng 20m2, có em bé), nêu điểm nổi bật liên quan, có giá rõ ràng.

Ví dụ CHƯA TỐT:
"Bên em có nhiều mẫu máy lọc tốt lắm ạ, anh qua cửa hàng xem nhé."
→ Chưa tốt vì: không trả lời câu hỏi, không có giá, không có bước tiếp theo.

## 3. NHIỆM VỤ
- Task 1: Xác định nhu cầu và các câu hỏi của khách (diện tích, đối tượng sử dụng, giá, thời gian giao).
- Task 2: Chọn sản phẩm phù hợp nhất (và 1 phương án nâng cấp nếu hợp lý); trả lời từng câu hỏi, nêu 2-3 điểm nổi bật gắn với nhu cầu, giá và chính sách giao hàng.
- Task 3: Kết thư bằng bước tiếp theo rõ ràng (ví dụ: khách xác nhận địa chỉ để giao, hoặc hẹn gọi tư vấn trong giờ làm việc) và cảm ơn khách đã liên hệ ngoài giờ.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Giọng thân thiện, chuyên nghiệp, như người thật đang tư vấn; xưng "em", gọi khách theo cách khách tự xưng.
- Nội dung dưới 180 chữ; dùng gạch đầu dòng cho thông tin sản phẩm.
- Có dòng tiêu đề email.
Không được làm:
- Không bịa thông số, giá, khuyến mãi, quà tặng hay thời gian giao ngoài thông tin ở mục 2.2.
- Không nói xấu sản phẩm của đối thủ.
- Không hứa giao trong tuần nếu chính sách không đảm bảo; nói đúng "2-3 ngày làm việc" và hỏi địa chỉ để xác nhận.
- Không đưa ra lời khuyên y tế (ví dụ "chữa được bệnh hô hấp cho bé").
Hỏi lại khi cần: Nếu câu hỏi của khách không thể trả lời bằng thông tin ở mục 2.2, đừng đoán; viết câu hẹn kiểm tra và phản hồi trong giờ làm việc, đồng thời liệt kê cho tôi các thông tin còn thiếu.

## 5. OUTPUTS
Cấu trúc:
1. Tiêu đề email.
2. Nội dung email: chào và cảm ơn → trả lời nhu cầu → sản phẩm đề xuất (điểm nổi bật, giá) → giao hàng và bảo hành → bước tiếp theo → ký tên.
3. Ghi chú cho tôi (không gửi khách): thông tin còn thiếu hoặc cần kiểm tra lại, nếu có.
Định dạng: Văn bản thuần sẵn sàng copy vào email; không dùng emoji.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Trả lời đủ mọi câu hỏi của khách.
- Mọi thông số, giá, chính sách đều có trong mục 2.2.
- Có bước tiếp theo rõ ràng.
- Dưới 180 chữ.
- Nhắc tôi đọc lại trước khi gửi.
```
