# Kịch bản tư vấn online khai thác nhu cầu khách (tránh khách "seen" rồi im lặng)

## Prompt này giải quyết gì

Giúp nhân viên kinh doanh có kịch bản nhắn tin tư vấn online (Zalo, Messenger, chat website, Instagram) cho sản phẩm / dịch vụ giá trị cao hoặc cần cân nhắc lâu: bất động sản, nội thất, khoá học, phần mềm, thiết bị, gói dịch vụ doanh nghiệp... Kịch bản giúp giữ khách ở lại cuộc trò chuyện, hỏi đúng để hiểu nhu cầu thật, rồi mới tư vấn sản phẩm phù hợp thay vì gửi bảng giá và bị khách im lặng.

## Giải quyết như thế nào

- AI đóng vai chuyên gia bán hàng tư vấn, dùng khung SPIN (Tình huống - Vấn đề - Hệ quả - Nhu cầu lợi ích) để thiết kế chuỗi câu hỏi ngắn, mỗi tin nhắn một câu hỏi.
- Kịch bản đi theo trình tự: mở lời tạo thiện cảm → hỏi khai thác → tóm tắt lại nhu cầu → đề xuất 1-2 lựa chọn phù hợp → hẹn bước tiếp theo.
- Có sẵn nhánh xử lý khi khách hỏi giá ngay, khi khách chê đắt, khi khách im lặng (tin nhắn hâm nóng sau 1 ngày, 3 ngày, 7 ngày).
- Chỉ dùng thông tin sản phẩm bạn cung cấp; đầu ra là kịch bản dạng bảng, copy dùng ngay.

## Cách dùng

Thay các chỗ `[...]` trong mục **2.1** và **2.2** bằng thông tin thật của một sản phẩm / dịch vụ (mỗi lần một sản phẩm), xoá dòng không dùng, rồi dán vào AI. Không cần bật tìm kiếm web, không cần đính kèm file. Đọc lại và chỉnh giọng văn cho hợp thương hiệu trước khi dùng với khách.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Viết kịch bản tư vấn online cho [tên sản phẩm / dịch vụ] giúp khách trả lời tiếp sau tin nhắn đầu tiên, khai thác đủ nhu cầu để tư vấn đúng sản phẩm và đưa khách tới bước [hẹn gọi điện / hẹn xem trực tiếp / gửi báo giá chi tiết / dùng thử / đặt cọc].
Phạm vi: Chỉ viết kịch bản nhắn tin và tin nhắn mẫu. Không tự đặt giá, khuyến mãi, cam kết ngoài thông tin tôi cung cấp.
Vai trò: Bạn là chuyên gia bán hàng tư vấn có nhiều năm kinh nghiệm bán [ngành, ví dụ: bất động sản / nội thất / khoá học / phần mềm B2B / thiết bị y tế / ô tô] qua kênh online tại Việt Nam.

## 2. INPUT
### 2.1. Sản phẩm / dịch vụ
- Tên và mô tả ngắn: [...]
- Khoảng giá: [ví dụ: 25-60 triệu đồng / từ 2 tỷ đồng / 15 triệu đồng mỗi năm]
- Các phiên bản / gói: [ví dụ: Cơ bản, Nâng cao, Cao cấp - khác nhau ở đâu]
- 3 lợi ích nổi bật nhất: [...]
- Bằng chứng có thật (nếu có): [số khách đã dùng, chứng nhận, câu chuyện khách hàng đã được phép chia sẻ]
- Khuyến mãi / chính sách đang áp dụng: [nội dung, thời hạn dd/mm/yyyy] hoặc [không có]

### 2.2. Khách hàng và kênh
- Chân dung khách thường gặp: [ví dụ: chủ nhà 30-45 tuổi mới nhận nhà / chủ doanh nghiệp nhỏ 10-50 nhân viên]
- Nguồn khách: [quảng cáo Facebook / tìm kiếm Google / giới thiệu / sàn TMĐT / sự kiện]
- Kênh nhắn tin: [Zalo / Messenger / chat website / Instagram / TikTok]
- Tin nhắn đầu tiên khách hay gửi: [ví dụ: "Giá bao nhiêu vậy?" / "Còn không shop?" / "Tư vấn giúp mình"]
- Lý do khách hay im lặng hoặc từ chối: [chê đắt / còn so sánh bên khác / chưa cần gấp / cần hỏi vợ, chồng, sếp]
- Xưng hô và giọng: [anh/chị - em / mình - bạn; thân thiện / trang trọng]
- Bước tiếp theo mong muốn: [...]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT (khách hỏi giá ngay):
"Dạ em chào anh, bộ sofa bên em có giá từ 18 đến 45 triệu tuỳ kích thước và chất liệu ạ. Để em báo đúng mẫu hợp nhà mình, anh cho em hỏi phòng khách nhà mình rộng khoảng bao nhiêu mét vuông ạ?"
→ Tốt vì: trả lời khoảng giá ngay để khách không thấy bị né, sau đó hỏi đúng một câu dễ trả lời để kéo khách vào cuộc trò chuyện.

Ví dụ CHƯA TỐT:
"Dạ anh để lại số điện thoại em gọi tư vấn ạ. Bên em có nhiều mẫu lắm, anh xem bảng giá đính kèm nhé."
→ Chưa tốt vì: né câu hỏi giá, đòi số điện thoại quá sớm, gửi bảng giá dài không gắn nhu cầu nên khách dễ đọc rồi im lặng.

## 3. NHIỆM VỤ
- Task 1: Liệt kê 6-8 câu hỏi khai thác theo khung SPIN: Tình huống (khách đang dùng gì, bối cảnh), Vấn đề (điều chưa hài lòng), Hệ quả (vấn đề đó gây thiệt hại gì), Nhu cầu lợi ích (nếu giải quyết được thì khách được gì). Mỗi câu ngắn, dễ trả lời trên điện thoại.
- Task 2: Viết kịch bản chính theo 5 bước: mở lời → khai thác nhu cầu → tóm tắt lại nhu cầu để khách xác nhận → đề xuất 1-2 lựa chọn kèm lý do gắn nhu cầu → chốt bước tiếp theo.
- Task 3: Viết nhánh xử lý cho 4 tình huống: khách hỏi giá ngay, khách chê đắt, khách nói "để suy nghĩ thêm", khách đang so sánh với bên khác.
- Task 4: Viết 3 tin nhắn hâm nóng khi khách im lặng (sau 1 ngày, 3 ngày, 7 ngày), mỗi tin mang lại một giá trị mới (thông tin hữu ích, câu hỏi nhẹ, lời mời cuối) thay vì chỉ hỏi "anh/chị đã suy nghĩ chưa".

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Mỗi tin nhắn dưới [40] chữ, chỉ một câu hỏi mỗi tin; ưu tiên câu hỏi có lựa chọn sẵn để khách trả lời nhanh.
- Xưng hô nhất quán theo mục 2.2; giọng tự nhiên như người thật nhắn tin.
- Gợi ý chỗ nên gửi hình ảnh, video, phản hồi khách cũ (nếu có thật).
Không được làm:
- Không bịa giá, khuyến mãi, thông số, số khách hàng, chứng nhận ngoài thông tin ở mục 2.1.
- Không gây áp lực sai sự thật ("chỉ còn 1 suất", "hết hôm nay tăng giá") nếu tôi không cung cấp.
- Không nói xấu đối thủ; không hỏi thông tin cá nhân nhạy cảm không cần cho tư vấn.
- Không xin số điện thoại trước khi khách thấy được giá trị của cuộc trò chuyện.
Hỏi lại khi cần: Nếu thiếu khoảng giá, lợi ích nổi bật hoặc bước tiếp theo mong muốn, hỏi tôi tối đa 3 câu trước khi viết.

## 5. OUTPUTS
Cấu trúc:
1. Danh sách câu hỏi SPIN: bảng Nhóm | Câu hỏi | Mục đích.
2. Kịch bản chính: bảng Bước | Tin nhắn mẫu | Nếu khách trả lời A thì... / B thì...
3. Bốn nhánh xử lý tình huống, mỗi nhánh 2-3 tin nhắn.
4. Ba tin nhắn hâm nóng kèm thời điểm gửi.
5. Ghi chú cho tôi: 3 lỗi hay gặp khi tư vấn online sản phẩm này và cách tránh.
Định dạng: Bảng và gạch đầu dòng; tin nhắn mẫu đặt trong ngoặc kép để copy; không dùng emoji trừ khi tôi yêu cầu.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mỗi tin nhắn mẫu dưới giới hạn chữ và có tối đa một câu hỏi.
- Có đủ 4 nhóm câu hỏi SPIN, mỗi nhóm ít nhất 1 câu.
- Có đủ 4 nhánh xử lý và 3 tin nhắn hâm nóng.
- Mọi giá, khuyến mãi, con số đều có trong mục 2.1.
- Kịch bản kết thúc bằng bước tiếp theo cụ thể.
```
