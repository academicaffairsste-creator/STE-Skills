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

### A. Công việc nội bộ

**A1. Yêu cầu thông tin**
Subject: Hỏi về tiến độ [dự án] trước [ngày]

Chào [Tên], mình đang lên kế hoạch cho [mục đích] và cần cập nhật về:
- [Thông tin 1]
- [Thông tin 2]
- [Rào cản hoặc phụ thuộc, nếu có]

Bạn gửi giúp mình trước [ngày giờ] để kịp [mốc]. Cảm ơn bạn.

**A2. Thông báo kỹ thuật / thay đổi hệ thống**
Subject: Thông báo bảo trì hệ thống [ngày]

Chào cả team,

Hệ thống [tên] sẽ bảo trì vào [ngày], từ [giờ] đến [giờ] [múi giờ].
- Ảnh hưởng: [dịch vụ bị gián đoạn]
- Việc cần làm: [hành động cho từng nhóm]
- Liên hệ khi gặp vấn đề: [kênh]

Nếu có xung đột lịch, báo mình trước [ngày].

**A3. Chia sẻ thành tích**
Subject: Chúc mừng: [thành tích]

Chào cả team,

Chúng ta đã [thành tích cụ thể]. Kết quả này nhờ [đóng góp cụ thể].
- [Chỉ số 1]
- [Chỉ số 2]

Cảm ơn mọi người đã nỗ lực.

**A4. Thông báo nội bộ / thay đổi quy trình**
Subject: Thay đổi quy trình [tên] từ [ngày]

Chào cả team,

Từ [ngày], [quy trình] sẽ thay đổi như sau:
- Trước đây: [cũ]
- Từ nay: [mới]
- Lý do: [lý do ngắn gọn]

Tài liệu hướng dẫn: [link]. Có thắc mắc, hỏi mình hoặc [người phụ trách] nhé.

### B. Khách hàng và đối tác

**B1. Phản hồi khiếu nại / hỗ trợ**
Subject: Re: [mã đơn hoặc vấn đề]

Chào [Tên], cảm ơn [anh/chị] đã liên hệ. Chúng tôi đã kiểm tra [đơn / vấn đề] và thấy [tình trạng].

Để xử lý:
- [Hành động 1]
- [Hành động 2]

[Kết quả kỳ vọng] trong [thời gian]. Nếu cần thêm, [anh/chị] phản hồi email này hoặc gọi [số].

**B2. Xin lỗi và đính chính**
Subject: Xin lỗi về [sự cố] và cách khắc phục

Chào [Tên], chúng tôi xin lỗi vì [sự cố cụ thể]. Đây là lỗi của chúng tôi.

Chúng tôi đã:
- [Hành động đã làm]
- [Hành động đang làm]

Những gì chúng tôi sẽ áp dụng để không lặp lại: [biện pháp]. Cảm ơn [anh/chị] đã thông cảm.

**B3. Từ chối lịch sự (yêu cầu, lời mời, đề nghị)**
Subject: Re: [Tiêu đề yêu cầu]

Chào [Tên], cảm ơn [anh/chị] đã nghĩ đến mình cho [việc]. Rất tiếc hiện tại mình chưa thể [tham gia / hỗ trợ] vì [lý do ngắn gọn, tùy chọn].

Mình gợi ý [phương án thay thế, nếu có]. Mong được hợp tác với [anh/chị] trong dịp khác.

**B4. Đề xuất và chào hàng**
Subject: Đề xuất hợp tác [mục đích]

Kính gửi [anh/chị] [Tên],

Mình là [Tên], [chức danh] tại [tên đơn vị]. Chúng tôi chuyên [lĩnh vực] và muốn đề xuất [giải pháp] giúp [lợi ích cụ thể cho đối tác].

Nếu phù hợp, mình xin trao đổi 20 phút. Khung giờ: [lựa chọn 1], [lựa chọn 2].

Trân trọng,
[Tên]

### C. Lịch hẹn và nhắc việc

**C1. Mời họp**
Subject: Mời họp: [chủ đề] - [ngày giờ]

Chào [Tên], mình muốn đặt lịch trao đổi về [chủ đề]. Thời lượng khoảng [số] phút.

Nội dung:
- [Mục 1]
- [Mục 2]
- [Mục 3]

Khung giờ: [lựa chọn 1], [lựa chọn 2]. Bạn chọn giúp mình nhé.

**C2. Nhắc hạn công việc**
Subject: Nhắc: [công việc] cần hoàn thành trước [ngày giờ]

Chào [Tên], mình nhắc lại [công việc] để kịp [mốc]. Nếu đã xong, bạn bỏ qua email này. Nếu chưa, cho mình biết dự kiến hoàn thành khi nào để mình sắp xếp.

**C3. Theo dõi khi chưa có phản hồi**
Subject: Theo dõi: [chủ đề] đã gửi ngày [ngày]

Chào [Tên], mình gửi lại [chủ đề] để khỏi bị lỡ trong hộp thư. Mình hiểu bạn đang bận.

Nếu tiện, cho mình biết [có / không] tiếp tục, để mình điều chỉnh kế hoạch.

**C4. Chốt quyết định**
Subject: Cần quyết định trước [ngày]: [chủ đề]

Chào [Tên], mình cần [quyết định cụ thể] trước [ngày giờ] để kịp [mốc]. Các lựa chọn:
- A: [lựa chọn A, ưu điểm / rủi ro]
- B: [lựa chọn B, ưu điểm / rủi ro]

Mình đề xuất [lựa chọn], bạn đồng ý hoặc cho mình biết nhé.

### D. Cảm ơn, giới thiệu và phản hồi

**D1. Cảm ơn sau cuộc họp / hợp tác**
Subject: Cảm ơn buổi trao đổi hôm nay

Chào [Tên], cảm ơn bạn đã dành thời gian. Tóm tắt nhanh:
- [Thống nhất 1]
- [Thống nhất 2]
- Bước tiếp theo: [việc cụ thể], [người phụ trách], hạn [ngày]

**D2. Giới thiệu bản thân**
Subject: Giới thiệu: [Tên] - [chức danh]

Chào [Tên], mình xin giới thiệu [Tên], [chức danh] tại [đơn vị]. [Tên] đang [việc đang làm] và có kinh nghiệm [lĩnh vực]. Hai bạn có thể trao đổi về [chủ đề chung].

**D3. Yêu cầu phản hồi (feedback)**
Subject: Nhờ bạn góp ý về [sản phẩm / báo cáo / buổi học]

Chào [Tên], mình đang cải thiện [đối tượng]. Nếu có thời gian, bạn trả lời giúp 3 câu:
1. [Câu hỏi 1]
2. [Câu hỏi 2]
3. [Câu hỏi 3]

Cảm ơn bạn rất nhiều.

**D4. Chúc mừng / cảm ơn dịp đặc biệt**
Subject: Chúc mừng [dịp]!

Chào [Tên], nhân dịp [dịp], mình gửi lời chúc tốt đến bạn và gia đình. Cảm ơn bạn đã đồng hành cùng mình trong [khoảng thời gian].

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