# Ma trận leo thang, chống chuyền bóng và quyền hạn đền bù

Tài liệu tra cứu khi dựng mục 4 (Nguyên tắc), mục 5 (RACI), mục 9 (Ma trận leo thang) và mục 10 (Quyền hạn đền bù).

## 1. Vì sao khiếu nại bị chuyển qua lại

Nguyên nhân thường gặp ở doanh nghiệp Việt Nam và cách chặn trong quy trình:

| Hiện tượng | Nguyên nhân gốc | Cách chặn trong quy trình |
|---|---|---|
| Khách nhắn kênh nào, người trực kênh đó xử lý; ca sau không biết gì | Không có nơi ghi nhận chung | Mọi kênh đổ về một bảng ticket (Google Sheet hoặc phần mềm ticket); mỗi ticket có mã |
| CSKH chuyển kho, kho trả lại CSKH | Không ai là người chịu trách nhiệm cuối cùng | Nguyên tắc chủ ticket; bộ phận hỗ trợ chỉ là R của một bước, không nhận lại ticket |
| "Để em hỏi sếp" rồi im lặng | Không có hạn phản hồi cho cấp trên | Ma trận leo thang có cột "người nhận phải phản hồi trong" |
| Mỗi người đền bù một kiểu | Không có hạn mức | Bảng quyền hạn đền bù theo cấp, ghi đền bù vào ticket |
| Khách phải kể lại nhiều lần | Bàn giao bằng miệng | Bàn giao bắt buộc có ghi chú trên ticket; mẫu hồ sơ leo thang |
| Ticket "treo" chờ bộ phận khác | Đồng hồ SLA được dừng sai | Chỉ dừng SLA khi chờ khách |

## 2. Nguyên tắc chủ ticket

1. Người đầu tiên nhận khiếu nại tạo ticket và là chủ ticket, trừ khi trưởng nhóm phân công lại theo ca hoặc theo chuyên môn (ví dụ một người chuyên trách sàn).
2. Chủ ticket là người **duy nhất** nhắn tin, gọi điện cho khách về ticket đó. Bộ phận khác (kho, kỹ thuật, kế toán) làm việc qua chủ ticket.
3. Khi leo thang, **quyền quyết định** chuyển lên, **việc liên lạc** vẫn ở chủ ticket. Ngoại lệ: ca P1 hoặc khách yêu cầu nói chuyện trực tiếp với quản lý; khi đó quản lý gọi khách và ghi lại trên ticket.
4. Chủ ticket nghỉ phép, nghỉ việc: trưởng nhóm phân công người nhận lại, người mới nhắn khách giới thiệu bản thân và tóm tắt tình trạng (khách không phải kể lại).
5. Chuyển nội bộ phải là **chuyển có người nhận**: gắn tên người nhận, người nhận xác nhận "đã nhận" trong thời hạn quy định; chưa xác nhận thì việc vẫn thuộc người chuyển.

## 3. Bốn loại điều kiện leo thang

Một ma trận đầy đủ cần cả bốn loại. Script kiểm tra cảnh báo nếu thiếu loại nào.

| Loại | Kích hoạt khi | Ví dụ dòng ma trận |
|---|---|---|
| Theo thời gian | Sắp hoặc đã quá SLA; bộ phận hỗ trợ không trả kết quả đúng hạn | P2 quá 1 ngày làm việc chưa có phương án → Quản lý CSKH |
| Theo mức độ | Ticket được xếp hoặc nâng lên mức cao | Xác định P1 → Quản lý CSKH trong 15 phút, Giám đốc trong 1 giờ |
| Theo yêu cầu khách | Khách đòi gặp quản lý, không đồng ý phương án | Khách từ chối phương án lần 1 → Trưởng nhóm |
| Theo số tiền | Đền bù vượt hạn mức của người đang xử lý | Đền bù trên 1.000.000 đ → Quản lý CSKH |

Mỗi dòng ma trận có đủ: điều kiện kích hoạt cụ thể (đo được), chuyển từ ai, chuyển lên ai (vai trò có trong RACI), người nhận phải phản hồi trong bao lâu, kênh báo (gọi điện cho việc gấp; tin nhắn nhóm cho việc thường).

Nên tránh:
- Điều kiện mơ hồ: "khi cần thiết", "ca phức tạp". Thay bằng tiêu chí đo được.
- Leo thang vượt cấp mặc định (CSKH báo thẳng giám đốc mọi ca): làm quá tải cấp cao, cấp giữa không được biết.
- Leo thang mà không có hạn phản hồi cho người nhận.

## 4. Hồ sơ leo thang (gửi kèm mỗi lần chuyển lên)

```
[LEO THANG] Mã ticket - Mức - Khách hàng (không ghi số điện thoại trong nhóm chung)
1. Khách gặp gì (1-2 câu):
2. Đã làm gì, kết quả ra sao:
3. Đang vướng gì / vì sao cần cấp trên:
4. Thời gian đã trôi qua so với SLA:
5. Khách đang yêu cầu:
6. Đề xuất của em + số tiền cần duyệt (nếu có):
7. Bằng chứng: ảnh, video, mã đơn (đính kèm)
Cần phản hồi trước: [giờ, ngày]
```

## 5. Quyền hạn đền bù

### 5.1 Bảng hạn mức mẫu theo quy mô (chỉ là ví dụ, doanh nghiệp tự điền)

| Quy mô | Nhân viên tuyến 1 | Trưởng nhóm | Quản lý bộ phận | Giám đốc |
|---|---|---|---|---|
| Hộ kinh doanh, shop online nhỏ (1-3 nhân viên CSKH) | 100.000 đ | Không có cấp này | 1.000.000 đ | Trên 1.000.000 đ |
| Doanh nghiệp nhỏ (5-15 nhân viên CSKH) | 300.000 đ | 1.000.000 đ | 5.000.000 đ | Trên 5.000.000 đ |
| Doanh nghiệp vừa, chuỗi | 500.000 đ | 2.000.000 đ | 10.000.000 đ | Trên 10.000.000 đ |

Cách gợi ý con số khi người dùng chưa có: hạn mức tuyến 1 khoảng bằng phí vận chuyển hai chiều cộng một voucher nhỏ; trưởng nhóm khoảng bằng giá trị đơn trung bình; quản lý khoảng bằng giá trị đơn lớn thường gặp. Luôn ghi các con số gợi ý vào mục Cần xác nhận để người có thẩm quyền duyệt.

### 5.2 Hình thức đền bù (từ nhẹ đến nặng)

1. Xin lỗi, giải thích, hướng dẫn khắc phục (không tốn tiền nhưng phải có).
2. Miễn phí vận chuyển đổi trả; ưu tiên giao lại nhanh.
3. Voucher, mã giảm giá cho lần mua sau; quà tặng phụ kiện.
4. Đổi sản phẩm mới, đổi mẫu khác (có thể bù chênh lệch).
5. Hoàn tiền một phần.
6. Hoàn tiền toàn bộ, thu hồi hoặc không thu hồi sản phẩm.
7. Bồi thường thiệt hại phát sinh (tài sản, chi phí y tế): luôn do cấp cao nhất quyết, có văn bản thoả thuận.

Đổi trả, bảo hành **đúng chính sách đã công bố** là quyền của khách, không tính vào hạn mức đền bù. Hạn mức chỉ dành cho phần vượt chính sách hoặc phần bù cho sự bất tiện.

### 5.3 Quy tắc dùng hạn mức

| Nếu | Thì |
|---|---|
| Lỗi rõ ràng do công ty | Sửa lỗi theo chính sách + xin lỗi; thêm đền bù nhỏ cho bất tiện nếu khách đã chờ quá SLA |
| Lỗi do vận chuyển | Công ty vẫn xử lý với khách trước, sau đó làm việc với đơn vị vận chuyển; không bắt khách tự khiếu nại bên giao hàng |
| Lỗi do khách sử dụng sai, có căn cứ | Từ chối có lý do theo điều khoản cụ thể, đề xuất hỗ trợ có phí ưu đãi nếu có |
| Chưa xác định được lỗi | Ưu tiên phương án giữ khách trong hạn mức; ghi "chưa xác định" để phân tích sau |
| Khách đòi mức vượt hạn mức | Không từ chối ngay, không hứa; leo thang theo số tiền và hẹn giờ trả lời |
| Cùng một khách được đền bù nhiều lần trong thời gian ngắn | Báo trưởng nhóm xem xét trước khi đền bù tiếp |

Mọi khoản đền bù ghi vào ticket: hình thức, giá trị, người duyệt. Kế toán đối chiếu hằng tháng.

### 5.4 Lưu ý pháp lý

- Quyền của người tiêu dùng khi mua hàng hoá lỗi, quyền được khiếu nại và yêu cầu bồi thường được quy định trong Luật Bảo vệ quyền lợi người tiêu dùng 2023 và các văn bản hướng dẫn; trách nhiệm dân sự chung theo Bộ luật Dân sự 2015. Khi quy trình có nội dung bồi thường, từ chối trách nhiệm hay giải quyết tranh chấp, cần **đối chiếu văn bản hiện hành** và để người có thẩm quyền (pháp chế, giám đốc) duyệt.
- Không đưa vào quy trình câu chữ kiểu "công ty không chịu trách nhiệm trong mọi trường hợp"; điều khoản loại trừ trách nhiệm phải cụ thể và đúng luật.
- Bảng hạn mức đền bù là quyết định quản trị nội bộ, phải do người có thẩm quyền phê duyệt và ghi vào lịch sử phiên bản.
