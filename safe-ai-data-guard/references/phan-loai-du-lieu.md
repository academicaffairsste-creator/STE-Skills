# Phân loại dữ liệu khi dùng AI

## 1. Ba mức dữ liệu

### 🔴 Không được đưa vào AI (kể cả đã ẩn danh)

- Mật khẩu, mã OTP, mã PIN, khoá API, token truy cập, file cấu hình chứa bí mật.
- Thông tin thẻ thanh toán đầy đủ (số thẻ + ngày hết hạn + CVV).
- Dữ liệu sức khoẻ, sinh trắc học, tiền án tiền sự, đời sống riêng tư của cá nhân (dữ liệu cá nhân nhạy cảm).
- Tài liệu được đánh dấu Mật / Tuyệt mật / Chỉ lưu hành nội bộ hạn chế.
- Thông tin chưa công bố có thể ảnh hưởng thị trường: kết quả kinh doanh trước khi công bố, thương vụ mua bán - sáp nhập, kế hoạch tái cấu trúc, cắt giảm nhân sự.
- Mã nguồn có chứa thông tin bí mật hoặc thuộc sản phẩm cốt lõi khi chưa được phép.

Cách xử lý: loại hẳn khỏi tài liệu. Nếu cần AI giúp phần còn lại, chỉ đưa phần còn lại.

### 🟡 Chỉ đưa vào sau khi ẩn danh

- Thông tin cá nhân của khách hàng, nhân viên, đối tác: họ tên, số điện thoại, email, địa chỉ, ngày sinh, CCCD/CMND/hộ chiếu, số tài khoản, mã số thuế cá nhân, biển số xe, ảnh chân dung.
- Lương, thưởng, đánh giá năng lực của một người cụ thể.
- Tên khách hàng doanh nghiệp, giá trị hợp đồng cụ thể với từng khách, điều khoản thương mại riêng.
- Email, tin nhắn, biên bản có nêu tên người.

Cách xử lý: ẩn danh bằng `scripts/redact.py`, rà lại, rồi mới dán.

### 🟢 Được đưa vào

- Thông tin đã công khai (website công ty, báo cáo đã công bố, văn bản pháp luật).
- Câu hỏi chung, kiến thức nghiệp vụ, mẫu biểu trống.
- Số liệu tổng hợp không thể truy ngược về cá nhân (ví dụ "doanh thu khu vực miền Bắc quý 3"), nếu công ty không coi là bí mật.

## 2. Chọn công cụ AI

| Tình huống | Khuyến nghị |
|---|---|
| Có tài khoản AI do công ty cấp (gói doanh nghiệp, đã ký thỏa thuận bảo mật, không dùng dữ liệu để huấn luyện) | Dùng tài khoản này cho mọi việc liên quan dữ liệu công ty; vẫn ẩn danh dữ liệu 🟡 |
| Chỉ có tài khoản cá nhân | Chỉ dùng cho dữ liệu 🟢 hoặc dữ liệu 🟡 đã ẩn danh kỹ; tắt tuỳ chọn cho phép dùng dữ liệu để cải thiện mô hình nếu có |
| Công cụ AI lạ, tiện ích trình duyệt, ứng dụng "AI miễn phí" không rõ nguồn gốc | Không đưa dữ liệu công ty vào |
| Không chắc công ty cho phép công cụ nào | Hỏi IT / bộ phận bảo mật / pháp chế trước |

Nguyên tắc ít nhất: chỉ đưa phần dữ liệu cần cho câu hỏi, không đưa cả file khi chỉ cần vài dòng.

## 3. Căn cứ pháp lý cần lưu ý (Việt Nam)

- Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân và Luật Bảo vệ dữ liệu cá nhân năm 2025 quy định việc xử lý dữ liệu cá nhân phải có căn cứ, đúng mục đích, và chuyển dữ liệu cá nhân ra bên ngoài phải tuân thủ điều kiện luật định.
- Đưa dữ liệu cá nhân của khách hàng vào dịch vụ AI của bên thứ ba (thường có máy chủ ở nước ngoài) có thể được xem là chuyển giao / xử lý dữ liệu bởi bên thứ ba.
- Quy chế bảo mật thông tin, hợp đồng lao động và thỏa thuận bảo mật (NDA) với khách hàng có thể cấm đưa thông tin ra ngoài.

Nội dung trên chỉ để nâng cao nhận thức; khi cần kết luận cho trường hợp cụ thể, đối chiếu văn bản hiện hành và hỏi bộ phận pháp chế.

## 4. Câu trả lời mẫu cho câu hỏi "Dán số liệu công ty vào AI có sao không?"

> Tuỳ loại số liệu và công cụ AI. Số liệu đã công khai hoặc tổng hợp không gắn với ai thì thường không sao. Thông tin khách hàng, nhân viên (tên, số điện thoại, số tài khoản...) thì phải ẩn danh trước, và nên dùng tài khoản AI công ty cấp. Mật khẩu, tài liệu mật, thông tin chưa công bố thì không đưa vào AI. Nếu chưa chắc, hỏi IT hoặc pháp chế trước khi dán.
