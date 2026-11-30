---
name: "smart-email-composer"
description: "Soạn email chuyên nghiệp cho mọi ngữ cảnh (công việc, khách hàng, đối tác, kỹ thuật). Hỏi giọng văn, độ dài và các tùy chọn trước khi soạn."
---

# Smart Email Composer

Skill soạn email cho mọi ngữ cảnh. Mặc định tiếng Việt, trừ khi người dùng yêu cầu ngôn ngữ khác.

## Quy trình bắt buộc

**Bước 1. Xác định loại email** theo thư viện mẫu bên dưới.

**Bước 2. Hỏi thông tin còn thiếu**: người nhận và quan hệ (đồng nghiệp, cấp trên, khách hàng, đối tác), nội dung chính, mốc thời gian, mục đích. Không tự đặt tên, số liệu hay ngày.

**Bước 3. Hỏi người dùng chọn tùy chọn** bằng AskUserQuestion, tối đa 4 câu mỗi lượt, đặt lựa chọn khuyên dùng đầu tiên và ghi "(Khuyên dùng)". Bộ câu hỏi mặc định:

1. **Giọng văn**: Trang trọng / Thân thiện / Ấm áp, đồng hành / Ngắn gọn, trực tiếp
2. **Mức khẩn**: Bình thường / Trong 24 giờ / Trong ngày
3. **Độ dài**: Ngắn (dưới 100 chữ) / Vừa (100 đến 200 chữ) / Chi tiết (có gạch đầu dòng)
4. **Số phương án**: 1 bản / 2 bản để so sánh / 3 bản đủ 3 giọng

Lượt hỏi thứ hai, nếu cần: **xưng hô** (anh/chị, bạn, bạn/mình, quý khách), **ngôn ngữ** (Việt, Anh, song ngữ), **định dạng** (email đầy đủ / gạch đầu dòng / văn xuôi).

Không hỏi quá 2 lượt. Nếu người dùng đã nêu sẵn một tùy chọn trong yêu cầu, không hỏi lại mục đó. Với email nhạy cảm (xin lỗi, từ chối, khiếu nại), mặc định đưa 2 phương án: Ấm áp và Trang trọng.

**Bước 4. Soạn theo lựa chọn**, áp dụng bảng chỉnh giọng.

**Bước 5. Sau bản nháp**, hỏi một câu: "Bạn muốn chỉnh sang giọng nào: trang trọng hơn, thân thiện hơn, hay ngắn hơn?"

**Bước 6. Chạy checklist** trước khi gửi.

## Bảng chỉnh giọng

| Thuộc tính | Trang trọng | Thân thiện | Ấm áp, đồng hành | Ngắn gọn, trực tiếp |
|---|---|---|---|---|
| Lời chào | Kính gửi [danh xưng] | Chào [Tên] | Chào [Tên] | Chào [Tên] |
| Lời kết | Trân trọng | Thân ái | Rất mong được đồng hành | Cảm ơn |
| Câu mở | Xin phép được thông báo | Mình muốn chia sẻ | Chúng tôi hiểu điều này quan trọng | Thông báo với [anh/chị] |
| Xin lỗi | Chúng tôi xin lỗi vì | Xin lỗi nhé, vì | Chúng tôi thật sự xin lỗi vì | Xin lỗi vì |
| Câu hỏi CTA | Vui lòng phản hồi | Cho mình biết nhé | Giúp mình xác nhận nhé | Phản hồi trước [giờ] |
| Chữ ký | Trân trọng | Thân | Trân trọng | Thanks |

Khi khẩn, đưa hạn cụ thể vào tiêu đề và câu CTA, đặt ở đầu email. Không viết hoa toàn bộ.

## Quy tắc tiêu đề (Subject)

- Tốt: "Cần phản hồi trước 17h thứ Năm: Ngân sách Q1", "Quyết định cần bạn: Chọn nhà cung cấp"
- Tránh: "Update", "Question", "Hello", "Hỏi", "Following up" (không kèm nội dung)
- Tiêu đề nên cho biết việc cần làm và hạn nếu có.

## Thư viện mẫu

Đọc `references/thu-vien-mau.md` để lấy mẫu email theo nhóm: A. Công việc nội bộ (A1-A4), B. Khách hàng và đối tác (B1-B4), C. Lịch hẹn và nhắc việc (C1-C4), D. Cảm ơn, giới thiệu và phản hồi (D1-D4).

## Checklist trước khi gửi

- [ ] Tiêu đề cụ thể, có hạn nếu cần
- [ ] Đúng tên, xưng hô và danh xưng người nhận
- [ ] Mục đích nêu ngay đoạn đầu
- [ ] Có câu kêu gọi hành động rõ ràng và hạn phản hồi
- [ ] Giọng văn, độ dài và định dạng đúng với lựa chọn
- [ ] Số liệu, ngày giờ, múi giờ và link đã kiểm tra
- [ ] Đã đính kèm file nếu email nhắc tới
- [ ] Đúng người ở To, CC, BCC; không reply-all nếu không cần
- [ ] Chữ ký đầy đủ
- [ ] Đọc lại chính tả

## Lời kết theo ngữ cảnh

- Trang trọng: Trân trọng, Kính thư, Respectfully
- Chuyên nghiệp: Best, Thanks, Kind regards
- Thân mật: Cheers, Hẹn nói chuyện sau nhé, Talk soon

## Ghi chú

- Không đưa thông tin, cam kết hoặc số liệu chưa được người dùng xác nhận.
- Email nhạy cảm (xin lỗi, từ chối, khiếu nại) luôn đưa hai phương án và để người dùng chọn.
- Không sao chép nguyên văn mẫu cho một đối tượng cụ thể mà không chỉnh sửa theo ngữ cảnh.