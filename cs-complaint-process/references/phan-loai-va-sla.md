# Phân loại mức độ khiếu nại và đặt SLA

Tài liệu tra cứu khi dựng mục 7 (Phân loại mức độ và SLA) và mục 3 (Định nghĩa) của quy trình.

## 1. Hai trục để xếp mức

Xếp mức theo **tác động** (khách bị ảnh hưởng nặng đến đâu) và **độ lan / độ gấp** (bao nhiêu người, tình hình có đang xấu đi không). Lấy mức cao hơn của hai trục.

| Tác động \ Độ lan | Một khách, không gấp | Một khách nhưng gấp hoặc khách quan trọng | Nhiều khách hoặc đang công khai | Đang lan nhanh, báo chí, cơ quan nhà nước |
|---|---|---|---|---|
| An toàn tính mạng, sức khoẻ, tài sản; thông tin cá nhân bị lộ | P1 | P1 | P1 | P1 |
| Không dùng được sản phẩm/dịch vụ đã trả tiền; mất tiền | P2 | P2 | P1 hoặc P2 | P1 |
| Dùng được nhưng lỗi, trễ, thái độ phục vụ | P3 | P2 | P2 | P1 |
| Góp ý, bất tiện nhỏ, thắc mắc chính sách | P4 | P3 | P3 | P2 |

Luôn coi là **P1**, không cần cân nhắc:
- Dấu hiệu nguy hiểm: điện giật, rò điện, cháy, nổ, bỏng, ngộ độc, dị vật trong thực phẩm, dị ứng, trẻ em nuốt phải linh kiện.
- Lộ thông tin cá nhân của khách (gửi nhầm hoá đơn, lộ số điện thoại, địa chỉ).
- Khủng hoảng mạng xã hội: bài đăng tố cáo đang tăng lượt chia sẻ nhanh, người có ảnh hưởng (KOL, hội nhóm lớn) đăng, nhiều bình luận cùng phản ánh một lỗi trong thời gian ngắn.
- Báo chí liên hệ, cơ quan quản lý nhà nước, hội bảo vệ người tiêu dùng vào cuộc; khách nói sẽ khởi kiện hoặc tố cáo.

Ngưỡng "lan nhanh" do doanh nghiệp tự đặt theo quy mô fanpage (ví dụ số lượt chia sẻ trong vài giờ đầu). Không có ngưỡng chung; ghi vào mục Cần xác nhận nếu người dùng chưa nêu.

## 2. Tín hiệu nhận biết trong lời khách (tiếng Việt)

| Tín hiệu | Ví dụ câu khách nói | Gợi ý |
|---|---|---|
| An toàn | "giật điện", "bốc khói", "chập", "khét", "bỏng tay", "con tôi nuốt", "đau bụng sau khi ăn" | P1, hướng dẫn ngừng dùng ngay |
| Doạ công khai | "tôi sẽ đăng lên group", "bóc phốt", "review cho mọi người biết", "gửi báo" | Nâng ít nhất 1 mức; nếu đã đăng thì P1/P2 |
| Pháp lý | "kiện", "luật sư", "báo công an", "quản lý thị trường", "hội người tiêu dùng" | P1, báo quản lý ngay, không tranh luận về luật với khách |
| Lặp lại | "lần thứ 2/3 rồi", "đã gọi mấy lần", "không ai trả lời" | Nâng 1 mức, kiểm tra ticket cũ |
| Không dùng được | "không lên nguồn", "không chạy", "thiếu nắp", "giao nhầm màu/size" | P2 |
| Bất tiện | "giao trễ", "hộp móp", "trầy nhẹ", "nhân viên nói chuyện khó nghe" | P3 |
| Góp ý | "nên thêm", "giá mà có", "hướng dẫn khó hiểu" | P4 |

## 3. Bảng SLA tham khảo theo loại hình

Các con số dưới đây là **điểm khởi đầu để thảo luận**, không phải chuẩn bắt buộc. Doanh nghiệp chỉnh theo nhân lực thực tế; cam kết ít nhưng làm đúng tốt hơn cam kết nhanh mà không đạt.

| Loại hình | P1 phản hồi đầu / giải quyết | P2 | P3 | P4 |
|---|---|---|---|---|
| Bán lẻ online, đồ gia dụng, mỹ phẩm | 30 phút / 24 giờ (giờ lịch) | 2 giờ làm việc / 2 ngày làm việc | 4 giờ làm việc / 3 ngày làm việc | 8 giờ làm việc / 5 ngày làm việc |
| F&B, chuỗi cửa hàng | 15 phút / 4 giờ (giờ lịch) | 1 giờ / 1 ngày | 4 giờ / 2 ngày | 1 ngày làm việc / 5 ngày làm việc |
| Dịch vụ B2B, phần mềm | 1 giờ / 8 giờ (giờ lịch) | 4 giờ làm việc / 2 ngày làm việc | 1 ngày làm việc / 5 ngày làm việc | 2 ngày làm việc / 10 ngày làm việc |
| Giáo dục, đào tạo | 2 giờ / 1 ngày | 4 giờ làm việc / 3 ngày làm việc | 1 ngày làm việc / 5 ngày làm việc | 2 ngày làm việc / 10 ngày làm việc |

Quy tắc đặt SLA hợp lý (script kiểm tra các quy tắc 1-2):
1. Trong cùng một mức: phản hồi đầu **ngắn hơn** thời hạn giải quyết.
2. Giữa các mức: mức thấp hơn có thời gian **bằng hoặc dài hơn** mức cao hơn (P1 ≤ P2 ≤ P3 ≤ P4).
3. P1 tính **giờ lịch** (cả đêm, cuối tuần) và phải có người trực khẩn cấp có số điện thoại; nếu không có người trực thì đừng cam kết P1 theo giờ lịch.
4. Thời hạn giải quyết của từng bước nội bộ (kho kiểm hàng, kế toán hoàn tiền) cộng lại phải nhỏ hơn thời hạn giải quyết của mức. Nếu kho mất 2 ngày kiểm hàng thì không thể hứa P2 giải quyết trong 2 ngày.
5. Sàn thương mại điện tử có quy định riêng về thời gian trả lời chat, xử lý yêu cầu trả hàng, đánh giá shop. Quy định này thay đổi theo thời kỳ: luôn đề nghị người dùng kiểm tra trong trang quản lý người bán; nếu ngắn hơn SLA nội bộ thì áp dụng thời hạn của sàn.

## 4. Giờ lịch, giờ làm việc và tạm dừng SLA

- **Giờ làm việc** phải ghi rõ khung giờ và ngày, ví dụ 08:00-17:30 thứ Hai đến thứ Bảy, trừ lễ Tết. Khiếu nại đến lúc 21:00 thì SLA giờ làm việc bắt đầu chạy từ 08:00 sáng hôm sau.
- Nếu nhân viên trực chat tới 22:00 nhưng SLA tính giờ hành chính: ghi rõ để không ai hiểu nhầm rằng tin nhắn 21:00 bị trễ.
- **Tạm dừng đồng hồ** chỉ khi chờ khách (gửi ảnh, video, gửi hàng về, xác nhận phương án) và đã nhắc khách. Không tạm dừng khi chờ bộ phận nội bộ, chờ nhà cung cấp hay chờ sếp duyệt: đó chính là chỗ khiếu nại hay bị "treo".
- Ghi thời điểm dừng và chạy lại trên ticket để báo cáo SLA tính đúng.

## 5. Quy tắc nâng / hạ mức

| Nếu | Thì |
|---|---|
| Khách liên hệ lần 2 cùng vấn đề | Nâng 1 mức, giữ chủ ticket cũ |
| Quá thời hạn giải quyết | Nâng 1 mức và leo thang theo thời gian |
| Khách đăng công khai, đánh giá 1 sao | Nâng 1 mức (tối thiểu P2) |
| Phát hiện yếu tố an toàn sau khi đã xếp mức thấp | Chuyển thẳng P1, ai phát hiện cũng được làm |
| 3 khách trở lên cùng một lỗi trong 1 ngày | Mở ticket "sự cố chung" mức P2 hoặc P1, gắn các ticket con vào |
| Xác minh cho thấy vấn đề nhẹ hơn khách mô tả | Chỉ trưởng nhóm được hạ mức, ghi lý do; không hạ ticket đang công khai |
| Phân vân giữa hai mức | Chọn mức cao hơn |

## 6. Định nghĩa nên có trong mục 3

- **Khiếu nại** khác **yêu cầu hỗ trợ**: khiếu nại có yếu tố không hài lòng. Một câu hỏi "khi nào hàng tới" là yêu cầu; "đã 5 ngày chưa thấy hàng, shop làm ăn kiểu gì" là khiếu nại.
- **Phản hồi đầu** phải là người thật trả lời có nội dung (đã nhận, mã ticket, hẹn giờ). Tin nhắn tự động không tính.
- **Giải quyết** = khách nhận được phương án cuối cùng và phương án bắt đầu được thực hiện; không phải lúc khách nhận được hàng đổi (phụ thuộc vận chuyển). Nếu doanh nghiệp muốn tính tới lúc khách nhận hàng, ghi rõ và kéo dài thời hạn tương ứng.
- **Chủ ticket**: người duy nhất liên lạc với khách cho ticket đó.
