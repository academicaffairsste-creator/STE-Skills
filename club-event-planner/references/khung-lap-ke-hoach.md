# Khung lập kế hoạch: chia việc, deadline ngược, RACI, đường găng, cân tải

Tài liệu tra cứu khi lập bảng phân công. Áp dụng cho sự kiện CLB sinh viên 50-500 người, BTC 8-30 thành viên.

## 1. Chia việc theo cấu trúc phân rã công việc (WBS)

Mục tiêu: từ "tổ chức sự kiện" chia thành những việc **một người làm được, kiểm tra được**.

Cách chia 3 tầng:

| Tầng | Là gì | Ví dụ |
|---|---|---|
| 1. Sự kiện | Kết quả cuối | Talkshow 200 người ngày 20/12 |
| 2. Mảng việc (= ban) | Nhóm kết quả lớn | Nội dung, Truyền thông, Hậu cần - Kỹ thuật, Đối ngoại - Tài trợ - Tài chính |
| 3. Việc | Đơn vị giao cho 1 người | "Thiết kế ấn phẩm in (backdrop, standee, thẻ BTC)" |

Tiêu chí một việc ở tầng 3 đạt chuẩn:
- Bắt đầu bằng động từ, có **kết quả cần có** cụ thể (file, danh sách, xác nhận...). "Lo truyền thông" là chưa đạt; "Đăng 8 bài theo lịch, báo số đăng ký mỗi tối" là đạt.
- Làm trong **1-7 ngày**. Việc dài hơn 7 ngày thì tách (trừ việc chạy liên tục như chuỗi bài truyền thông, theo dõi tài trợ).
- Có **đúng 1 người phụ trách chính**. Việc cả ban cùng làm vẫn ghi 1 người chịu trách nhiệm, người khác ghi ở cột Phối hợp.
- Kiểm tra được lúc họp tiến độ: hỏi "xong chưa?" thì trả lời được có/không.

Lỗi hay gặp:
- Gộp "thiết kế + in ấn" thành một việc: hai việc khác người, khác ban, khác mốc. Tách ra để thấy phụ thuộc.
- Quên việc "vô hình": xin phép, xác nhận lần 2, nhắc lịch người đăng ký, trả thiết bị, quyết toán, báo cáo tài trợ.
- Không có việc sau sự kiện: chứng từ thất lạc, nhà tài trợ không nhận được báo cáo, lần sau khó xin tài trợ.

## 2. Lập lịch ngược từ ngày sự kiện

Nguyên tắc: **ngày sự kiện cố định**, mọi hạn chót tính lùi từ đó.

Các bước:
1. Đánh dấu ngày D. Liệt kê mốc cứng không đổi được: hạn nộp kế hoạch theo quy định của trường, ngày thi của thành viên, ngày lễ, hạn đặt cọc thiết bị.
2. Gán mỗi việc một **mốc** (T-n). Mốc là ngày muộn nhất phải xong, không phải ngày nên xong.
3. Gán **thời lượng** (số ngày lịch cần để làm, tính cả thời gian chờ phản hồi).
4. Gán **phụ thuộc**: việc nào phải xong trước thì việc này mới bắt đầu được.
5. Lùi ngược: hạn chót thực tế = mốc của việc, nhưng phải sớm hơn ngày bắt đầu của mọi việc phụ thuộc vào nó. Ngày bắt đầu = hạn chót - thời lượng + 1.
6. Đối chiếu với hôm nay: ngày bắt đầu đã qua thì việc là GẤP; hạn chót đã qua thì QUÁ HẠN, phải xếp lại.

Script `backward_schedule.py` làm bước 5-6 tự động.

Quy ước mốc dùng trong skill:

| Mốc | Ý nghĩa | Việc điển hình |
|---|---|---|
| T-30 | 1 tháng trước | Chốt concept, dự toán, giữ địa điểm, xin phép |
| T-21 | 3 tuần trước | Thư mời diễn giả, bộ nhận diện, kế hoạch truyền thông |
| T-14 | 2 tuần trước | Mở đăng ký từ trước đó; xác nhận diễn giả lần 1; chốt tài trợ |
| T-7 | 1 tuần trước | Kịch bản chốt, sơ đồ, file in, họp chốt |
| T-3 | 3 ngày trước | In xong, vật tư đủ, MC tập, xác nhận lần 2 |
| T-1 | Hôm trước | Setup, tổng duyệt, nhắc lịch |
| D | Ngày sự kiện | Vận hành theo kịch bản |
| D+n | Sau sự kiện | Cảm ơn, bài tổng kết, quyết toán, rút kinh nghiệm |

Thời gian chuẩn bị gợi ý theo quy mô (kiểm tra với quy định của trường):

| Quy mô | Thời gian chuẩn bị nên có | Ghi chú |
|---|---|---|
| Dưới 50 người, trong phòng học | 2-3 tuần | Thường chỉ cần đăng ký phòng |
| 100-300 người, hội trường | 4-6 tuần | Cần kế hoạch xin phép, có diễn giả, có tài trợ |
| Trên 300 người hoặc ngoài trời, có khách ngoài trường | 6-10 tuần | Thường cần thêm phương án an ninh, y tế, thời tiết |

Thời lượng tham khảo cho việc hay gặp (thời lượng = số ngày lịch, gồm cả chờ):

| Việc | Thời lượng gợi ý | Lưu ý |
|---|---|---|
| Xin phép, mượn hội trường | 3-7 ngày | Hỏi trước đơn vị quản lý; có trường cần nộp sớm hơn |
| Mời diễn giả và chờ phản hồi | 3-7 ngày | Mời song song 2-3 người, có dự phòng |
| Thiết kế bộ nhận diện | 3-5 ngày | Gồm 1-2 vòng sửa |
| Thiết kế file in | 2-4 ngày | Chờ logo nhà tài trợ |
| In backdrop, standee | 1-3 ngày | Mùa cuối năm xưởng in đông, đặt sớm |
| Tìm và chốt tài trợ | 2-4 tuần | Bắt đầu càng sớm càng tốt |
| Kịch bản chi tiết | 3-5 ngày | Cần thông tin diễn giả trước |

## 3. Đệm thời gian (dự phòng)

- Đặt **2-3 ngày đệm** trước các mốc khó cứu: in ấn, xin phép, xác nhận diễn giả. Cách làm: đặt mốc sớm hơn ngày thật sự cần.
- Không cộng đệm cho mọi việc: kế hoạch sẽ bị kéo dài vô lý và thành viên mất cảm giác gấp.
- Cột "Dự phòng (ngày)" của script = số ngày việc có thể trễ mà vẫn kịp các việc sau, tính từ hôm nay. Dự phòng 0-2 ngày: theo dõi hằng ngày. Âm: đang không kịp.

## 4. Việc phụ thuộc và đường găng

- Phụ thuộc dùng trong skill là loại "xong trước - bắt đầu sau": B phụ thuộc A nghĩa là A xong thì B mới bắt đầu.
- **Đường găng** là chuỗi việc nối nhau có dự phòng nhỏ nhất. Việc trên đường găng trễ bao nhiêu ngày, cả kế hoạch trễ bấy nhiêu ngày.
- Chuỗi hay thành đường găng ở sự kiện CLB:
  - Chốt concept → giữ địa điểm → xin phép → thư mời diễn giả (xin phép xong mới mời được).
  - Diễn giả xác nhận → kịch bản → MC tập → tổng duyệt.
  - Chốt tài trợ (có logo) → thiết kế file in → in → setup.
- Cách rút ngắn đường găng: làm song song (thiết kế file in trước, chừa vùng logo tài trợ), chia nhỏ việc cho 2 người, cắt phạm vi (bỏ standee thứ hai), đổi nhà cung cấp nhanh hơn.
- **Vòng lặp phụ thuộc** (A chờ B, B chờ A) là lỗi nhập liệu; script dừng và báo vòng lặp để sửa.

## 5. RACI rút gọn cho CLB

| Vai | Ý nghĩa | Quy tắc |
|---|---|---|
| R - Người làm chính | Làm ra kết quả | Mỗi việc ghi 1 người chính |
| A - Người duyệt | Chịu trách nhiệm cuối, duyệt kết quả | Mặc định trưởng ban; việc trưởng ban tự làm thì trưởng BTC duyệt |
| C - Phối hợp | Cần hỏi ý kiến, cùng làm | Ghi ban hoặc người; không quá 2 đơn vị |
| I - Được thông báo | Cần biết kết quả | Không ghi trong bảng; mặc định cả BTC qua nhóm chat |

Lỗi hay gặp: một việc có 2 người duyệt (không ai chốt); trưởng BTC là R của quá nhiều việc (nghẽn cổ chai); ban phối hợp không biết mình phải làm gì (ghi rõ việc phối hợp trong cột Ghi chú hoặc tách thành việc riêng).

## 6. Cân tải thành viên

Điểm tải mỗi việc: **1 nhẹ** (dưới 3 giờ công), **2 vừa** (3-8 giờ công), **3 nặng** (trên 8 giờ công hoặc áp lực cao như điều phối ngày D).

Hệ số sức nhận việc (mặc định trong script):

| Vai trò | Hệ số | Lý do |
|---|---|---|
| Thành viên | 1 | |
| Trưởng ban | 0,7 | Còn duyệt việc của ban, họp tiến độ |
| Trưởng BTC / chủ nhiệm | 0,5 | Điều phối, xử lý phát sinh |
| Thành viên năm nhất mới vào | 0,7-0,8 | Cần kèm cặp (ghi vào cột Hệ số nếu muốn) |

Quy tắc cân tải:
- Ngưỡng mặc định = 1,5 lần điểm tải trung bình (theo hệ số), không thấp hơn điểm của việc nặng nhất. Có thể đặt ngưỡng riêng bằng `--max-load`.
- Không ai có quá 3 việc chạy cùng lúc (`--max-parallel`).
- Không giao việc rơi trọn vào lịch thi/lịch bận. Việc trùng một phần lịch bận: giao được nhưng ghi chú để trưởng ban hỗ trợ.
- Tuần thi cuối kỳ: dồn việc nặng ra trước hoặc sau tuần thi; giao việc tuần thi cho người không thi.
- Người "Nhàn" (dưới một nửa trung bình): giao thêm việc hỗ trợ ban khác bằng cột "Hỗ trợ ban" trong danh sách thành viên.

## 7. Cổng kiểm soát (quyết định tiếp tục hay đổi phương án)

| Mốc | Câu hỏi | Nếu "không" |
|---|---|---|
| T-21 | Đã có xác nhận địa điểm và giấy phép? | Chuyển địa điểm dự phòng hoặc dời ngày |
| T-14 | Số đăng ký đạt từ 40% chỉ tiêu? | Kích hoạt phương án ít người đăng ký |
| T-12 | Đã chốt tài trợ đủ bù chi? | Áp dụng phương án cắt giảm ngân sách |
| T-7 | Diễn giả chính đã xác nhận lần 2? | Mời diễn giả dự phòng, đổi format |
| T-3 | Vật tư, ấn phẩm, thiết bị đã đủ? | Trưởng BTC điều người ban khác hỗ trợ |

## 8. Lịch họp tiến độ

- Kick-off: toàn CLB, 60-90 phút, giao việc theo bảng phân công, mỗi người xác nhận việc và hạn của mình.
- Hằng tuần: trưởng BTC + trưởng ban, 30 phút, mỗi ban trả lời 4 câu: đã xong gì, tuần này làm gì, đang vướng gì, cần ai hỗ trợ.
- Tuần cuối: họp nhanh 15 phút mỗi tối, chỉ xem việc trên đường găng và việc trễ.
- Họp chốt T-7 và tổng duyệt T-1: toàn CLB.
- Rút kinh nghiệm trong 10 ngày sau sự kiện, khi mọi người còn nhớ: giữ gì, bỏ gì, thử gì lần sau.
