# Phân loại thay đổi và cách đánh giá ảnh hưởng

Tài liệu tra cứu khi điền 3 cột **Ảnh hưởng tới bên mình | Mức độ | Đề xuất** cho từng mã TĐ. Luôn đánh giá **từ góc nhìn bên mình** (bên mua/bên bán, bên A/bên B): cùng một thay đổi có thể có lợi cho bên này và bất lợi cho bên kia.

## 1. Các loại thay đổi script phát hiện

| Loại (cột Loại thay đổi) | Ý nghĩa | Việc Claude phải làm thêm |
|---|---|---|
| Sửa câu chữ | Câu tồn tại ở cả 2 bản nhưng chữ khác | Đọc diff từ (`[-xoá-]{+thêm+}`), xác định nghĩa vụ/quyền của ai thay đổi |
| Sửa câu chữ; Đổi số tiền / ngày / tỷ lệ % / thời hạn | Có con số thay đổi | Tính chênh lệch ra tiền hoặc ngày cụ thể (ví dụ phạt 8% → 3% trên lô 200.000.000 đồng = mất 10.000.000 đồng quyền đòi) |
| Thêm câu / Xoá câu | Câu mới chen vào hoặc câu bị bỏ trong một khoản | Câu bị xoá thường là nghĩa vụ của đối tác; câu thêm thường là điều kiện, ngoại lệ, mặc nhiên chấp thuận |
| Thêm khoản/đoạn, Xoá khoản/đoạn | Cả khoản mới hoặc mất cả khoản | Kiểm tra khoản mới có làm vô hiệu khoản khác không (trần trách nhiệm, miễn trừ) |
| Thêm Điều / Xoá Điều | Cả Điều mới (ví dụ Điều chỉnh giá) hoặc mất cả Điều | Thêm Điều thường là thay đổi lớn nhất, đọc kỹ toàn văn |
| Di chuyển Điều / Di chuyển khoản | Nội dung chuyển chỗ (có thể kèm sửa chữ) | Chuyển chỗ có thể đổi ngữ cảnh: khoản từ "Giao hàng" sang "Nghiệm thu" có thể đổi thời điểm áp dụng; xem diff kèm theo |
| Đánh lại số Điều | Do chèn/xoá Điều nên số các Điều sau bị lệch | Thường 🟢 Xanh, nhưng phải kiểm tra mọi tham chiếu "theo Điều x" đã cập nhật đúng |
| Đổi tham chiếu điều khoản | Câu chỉ khác số Điều/khoản được dẫn chiếu, sau khi đã quy đổi theo số mới | Xem tham chiếu mới trỏ tới nội dung gì; nếu trỏ sai (quên cập nhật) thì yêu cầu sửa, nếu cố ý trỏ sang Điều khác thì đánh giá như sửa nội dung |
| Đổi tiêu đề Điều | Tên Điều khác | Thường Xanh, trừ khi tên mới thu hẹp phạm vi (ví dụ "Bảo hành" → "Bảo hành sản xuất") |

Script KHÔNG phát hiện: thay đổi trong ảnh/chữ ký scan, đầu trang/chân trang, chú thích (comment), định dạng (in đậm, màu), phụ lục không nằm trong file. Ghi những phần này vào mục "Điểm cần xác nhận" nếu có nghi ngờ.

## 2. Thang mức độ

| Mức | Khi nào dùng | Đề xuất mặc định |
|---|---|---|
| 🔴 Đỏ | Làm bên mình mất quyền quan trọng, chịu rủi ro tài chính lớn hoặc không giới hạn, đổi cơ chế giải quyết tranh chấp, đổi thông tin nhận tiền, nội dung có dấu hiệu trái luật | Từ chối (hoặc Đàm phán nếu có phương án thay thế chấp nhận được); bắt buộc pháp chế xem |
| 🟡 Vàng | Lệch về phía đối tác so với bản cũ nhưng có thể chấp nhận nếu đổi được lợi ích khác; thay đổi mơ hồ cần làm rõ | Đàm phán (nêu phương án cụ thể) |
| 🟢 Xanh | Sửa lỗi chính tả, trình bày, đánh số; thay đổi trung tính; thay đổi có lợi cho bên mình | Chấp nhận |

Quy tắc nâng/hạ mức:
- Giá trị ảnh hưởng ước tính trên 10% giá trị hợp đồng hoặc không giới hạn → tối thiểu 🔴 Đỏ.
- Thay đổi không được đối tác nhắc trong email/thư gửi kèm ("chỉ chỉnh câu chữ") → nâng 1 bậc mức cảnh giác, ghi vào Tóm tắt.
- Nhiều thay đổi nhỏ cùng hướng (cùng làm yếu nghĩa vụ của đối tác) → đánh giá gộp, có thể nâng mức của nhóm.
- Thay đổi có lợi cho bên mình → 🟢 Xanh, Chấp nhận (nhưng vẫn ghi để không bị đảo lại ở vòng sau).

## 3. Cách viết cột "Ảnh hưởng tới bên mình"

Một câu, lời thường, trả lời: **ai được/mất gì, bao nhiêu, khi nào**.
- Tốt: "Bên mình phải trả tiền sớm hơn 15 ngày và trả kể cả khi chưa có hoá đơn, tăng áp lực dòng tiền khoảng 500 triệu đồng mỗi đợt."
- Chưa tốt: "Bất lợi cho bên mình." / "Thay đổi thời hạn thanh toán."

## 4. Cách viết cột "Đề xuất"

Bắt đầu bằng đúng một trong ba từ, sau đó là hành động cụ thể:
- `Chấp nhận` (có thể thêm điều kiện nhỏ: "Chấp nhận, cập nhật lại tham chiếu").
- `Đàm phán: ...` nêu mức/câu chữ mình đề nghị (ví dụ "Đàm phán: giữ 30 ngày kể từ ngày nhận đủ hàng và hoá đơn; nhượng bộ tối đa 20 ngày").
- `Từ chối: ...` nêu lý do ngắn, quay về câu chữ bản cũ.

## 5. "Thay đổi lặng lẽ" hay gặp khi đối tác sửa mà không bật theo dõi

| # | Dấu hiệu trong diff | Ý nghĩa thực tế | Mức thường gặp |
|---|---|---|---|
| 1 | "phải" → "có thể", "sẽ", "nỗ lực" | Nghĩa vụ bắt buộc thành tuỳ ý | 🔴/🟡 tuỳ nghĩa vụ |
| 2 | "ngày làm việc" ↔ "ngày" | Đổi cách tính thời hạn (05 ngày làm việc có thể là 7-9 ngày lịch, dịp Tết còn dài hơn) | 🟡 |
| 3 | Bỏ "bằng văn bản" | Thông báo qua điện thoại/Zalo cũng có thể bị coi là hợp lệ, khó chứng minh | 🟡 |
| 4 | Thêm "và/hoặc", "bao gồm nhưng không giới hạn" | Mở rộng phạm vi nghĩa vụ của bên mình hoặc quyền của đối tác | 🟡 |
| 5 | Đổi mốc tính thời hạn ("kể từ ngày nhận đủ hàng và hoá đơn" → "kể từ ngày giao hàng") | Thời hạn bắt đầu sớm hơn, mất điều kiện kiểm soát | 🟡/🔴 |
| 6 | Tăng % phạt bên mình hoặc giảm % phạt đối tác, đổi cơ sở tính ("giá trị phần nghĩa vụ bị vi phạm" → "giá trị hợp đồng") | Thay đổi trực tiếp số tiền | 🔴/🟡 |
| 7 | Thêm trần trách nhiệm, miễn trừ ("trong mọi trường hợp không vượt quá", "không chịu trách nhiệm đối với thiệt hại gián tiếp") | Giới hạn số tiền đòi được | 🔴 nếu trần thấp |
| 8 | Thêm "mặc nhiên", "được coi là đã chấp thuận/nghiệm thu nếu không phản hồi" | Im lặng thành đồng ý | 🔴/🟡 |
| 9 | Đổi Tòa án ↔ trọng tài, đổi nơi giải quyết, "do Bên A lựa chọn" | Chi phí và lợi thế tố tụng thay đổi | 🔴 |
| 10 | Thêm "tự động gia hạn" | Hợp đồng kéo dài nếu quên thông báo | 🟡 |
| 11 | Đổi số tài khoản, tên ngân hàng, người đại diện, mã số thuế | Rủi ro lừa đảo chuyển tiền hoặc sai chủ thể ký | 🔴 cho tới khi xác minh |
| 12 | Đổi "cố định" → bỏ chữ cố định, thêm điều chỉnh giá | Giá có thể tăng giữa chừng | 🔴/🟡 |
| 13 | Xoá câu về chi phí ("Bên A chịu toàn bộ chi phí ...") | Chi phí chuyển sang bên mình (khi không quy định, dễ tranh cãi) | 🟡 |
| 14 | Tăng/giảm dung sai kỹ thuật (độ ẩm, kích thước, tỷ lệ lỗi cho phép) | Chất lượng hàng thấp hơn mà vẫn "đạt" | 🟡 |
| 15 | Đổi ngày giao, ngày hiệu lực, số đợt | Ảnh hưởng kế hoạch sản xuất/bán hàng | 🟡 |
| 16 | Tham chiếu "theo Điều x" không còn khớp sau khi chèn Điều mới | Điều khoản dẫn chiếu sai nội dung, dễ tranh chấp | 🟡 (yêu cầu sửa) |

## 6. Mốc pháp lý hay dùng khi đánh giá (đối chiếu văn bản hiện hành, pháp chế duyệt)

- Phạt vi phạm: Bộ luật Dân sự 2015 Điều 418; với hợp đồng thương mại, Luật Thương mại 2005 Điều 300-301: mức phạt do các bên thoả thuận nhưng **không quá 8% giá trị phần nghĩa vụ hợp đồng bị vi phạm** (trừ trường hợp luật riêng quy định khác). Thay đổi đẩy mức phạt bên mình vượt 8% → ghi `[PHÁP CHẾ DUYỆT: mức phạt có thể vượt giới hạn luật định]`.
- Bồi thường thiệt hại: BLDS 2015 Điều 419; Luật Thương mại 2005 Điều 302-303; quan hệ giữa phạt và bồi thường: Điều 307 (nếu hợp đồng có thoả thuận phạt thì bên bị vi phạm có quyền áp dụng cả phạt và buộc bồi thường, trừ khi luật có quy định khác).
- Lãi chậm thanh toán: Luật Thương mại 2005 Điều 306; BLDS 2015 Điều 357 và Điều 468 (lãi suất thoả thuận không quá 20%/năm; không thoả thuận rõ thì áp dụng 50% mức trần, tức 10%/năm). Thay đổi kiểu "0,05%/ngày" ≈ 18,25%/năm cần quy đổi ra %/năm để so sánh.
- Bất khả kháng: BLDS 2015 Điều 156. Đơn phương chấm dứt: BLDS 2015 Điều 428.
- Thời hạn khiếu nại: Luật Thương mại 2005 Điều 318; thời hiệu khởi kiện tranh chấp thương mại: Điều 319 (2 năm).
- Không tự nêu căn cứ khác nếu không chắc chắn; ghi `[PHÁP CHẾ DUYỆT: ...]` để người có chuyên môn kiểm tra.

## 7. Mẫu câu phản hồi đối tác

Mở đầu:
> Kính gửi Quý Công ty, Công ty chúng tôi đã nhận bản hợp đồng Quý Công ty gửi ngày {dd/mm/yyyy}. Qua đối chiếu với bản gửi ngày {dd/mm/yyyy}, chúng tôi ghi nhận {N} điểm điều chỉnh, trong đó một số điểm chưa được nêu trong thư trao đổi. Chúng tôi xin phản hồi như sau:

Theo từng loại đề xuất:
- Chấp nhận: "Chúng tôi đồng ý với điều chỉnh tại {vị trí}."
- Đàm phán: "Về {vị trí}, chúng tôi đề nghị điều chỉnh thành: '{câu đề xuất}', nhằm {lý do ngắn, khách quan}."
- Từ chối: "Về {vị trí}, chúng tôi đề nghị giữ nguyên nội dung như bản ngày {dd/mm/yyyy}: '{câu cũ}', vì {lý do}."
- Thông tin tài khoản thay đổi: "Đề nghị Quý Công ty xác nhận thông tin tài khoản mới bằng công văn có chữ ký, đóng dấu; chúng tôi sẽ xác minh qua số điện thoại đã đăng ký trước khi thanh toán."

Kết thư:
> Để thuận tiện cho việc rà soát, đề nghị các lần điều chỉnh tiếp theo được thực hiện ở chế độ theo dõi thay đổi (Track Changes). Trân trọng.

Giọng văn: lịch sự, khách quan, nêu lý do kinh doanh; không buộc tội đối tác "sửa lén" dù thay đổi không được báo trước.
