# Phân tích nguyên nhân gốc định kỳ và KPI

Tài liệu tra cứu khi dựng mục 14 (Phân tích nguyên nhân gốc), mục 15 (KPI) và khi đọc báo cáo của `sla_report.py`.

## 1. Danh mục nhóm nguyên nhân chuẩn

Ghi nhóm nguyên nhân vào mỗi ticket ngay khi xác minh xong (bước xác minh), chọn từ danh sách cố định để thống kê được. Danh sách gợi ý cho bán lẻ:

| Nhóm | Ví dụ | Bộ phận thường phải sửa |
|---|---|---|
| Lỗi sản phẩm từ nhà sản xuất | Không lên nguồn, rò rỉ, hỏng sau vài ngày | Thu mua, chất lượng |
| Giao thiếu, giao sai | Thiếu phụ kiện, nhầm màu, nhầm mẫu | Kho (đóng gói) |
| Vận chuyển làm hỏng | Móp, vỡ, trầy | Kho (đóng gói), đơn vị vận chuyển |
| Giao trễ | Quá thời gian cam kết | Vận hành, đơn vị vận chuyển |
| Hoàn tiền, đổi trả chậm | Chờ nhiều ngày | Kế toán, kho |
| Thông tin sai lệch | Ảnh, mô tả khác thực tế; tư vấn sai | Marketing, bán hàng |
| Hướng dẫn sử dụng | Khó hiểu, thiếu tiếng Việt | Sản phẩm, marketing |
| Thái độ phục vụ | Trả lời cộc, không gọi lại | CSKH, showroom |
| Chính sách | Khách không đồng ý điều kiện đổi trả | Ban giám đốc |

Tối đa 8-10 nhóm; nhóm "Khác" không được vượt 10% (nếu vượt, tách nhóm mới).

## 2. Nhịp phân tích

| Nhịp | Việc | Người làm |
|---|---|---|
| Hằng ngày (5 phút đầu ca) | Xem ticket sắp quá hạn, ticket P1-P2 đang mở | Trưởng nhóm CSKH |
| Hằng tuần | Tỷ lệ đạt SLA, ticket quá hạn, lý do | Trưởng nhóm CSKH |
| Hằng tháng | Pareto + 5 Whys cho nhóm lớn; theo dõi hành động tháng trước | Quản lý CSKH chủ trì, mời bộ phận liên quan |
| Sau mỗi ca P1 | Họp rút kinh nghiệm trong 3 ngày làm việc, sơ đồ xương cá | Quản lý CSKH |
| Hằng quý | Rà lại SLA, hạn mức đền bù, mẫu câu; cập nhật phiên bản quy trình | Chủ quy trình |

## 3. Pareto (80/20)

1. Xuất nhật ký ticket tháng ra CSV, chạy `python scripts/sla_report.py nhat_ky.csv --quy-trinh quy_trinh.md`.
2. Đọc bảng "Pareto nhóm nguyên nhân": các nhóm đứng đầu cộng dồn tới khoảng 80% là nhóm ưu tiên.
3. Xem thêm "Pareto sản phẩm" và "Phân bố theo kênh" để khoanh vùng (ví dụ: lỗi tập trung ở một mẫu máy xay, hay một kênh sàn).
4. Chọn tối đa 3 vấn đề để phân tích sâu trong tháng. Làm ít mà làm tới nơi.

## 4. 5 Whys (5 lần hỏi "vì sao")

Hỏi "vì sao" liên tiếp tới khi chạm tới nguyên nhân mà doanh nghiệp **sửa được bằng một thay đổi trong quy trình, tiêu chuẩn hoặc hệ thống**, không dừng ở "do nhân viên cẩu thả".

Ví dụ:
1. Vì sao khách khiếu nại thiếu nắp máy xay? Vì kiện hàng giao đi không có nắp.
2. Vì sao kiện hàng không có nắp? Vì nhân viên đóng gói không kiểm.
3. Vì sao không kiểm? Vì không có danh sách phụ kiện theo từng mã hàng ở bàn đóng gói.
4. Vì sao không có danh sách? Vì mã hàng mới nhập tháng trước chưa được cập nhật vào bảng kiểm.
5. Vì sao chưa cập nhật? Vì quy trình nhập mã hàng mới không có bước gửi danh sách phụ kiện cho kho.
→ Hành động: thêm bước "gửi danh sách phụ kiện cho kho" vào quy trình nhập mã hàng mới; dán bảng kiểm tại bàn đóng gói.

Lỗi hay gặp: dừng ở lần 1-2; đổ lỗi cá nhân; nhảy sang giải pháp trước khi hỏi đủ; một chuỗi cho vấn đề có nhiều nguyên nhân (dùng xương cá).

## 5. Sơ đồ xương cá cho dịch vụ khách hàng

Sáu nhánh gợi ý (điều chỉnh từ 6M của sản xuất):
- **Con người:** đào tạo, ca kíp, số lượng nhân viên lúc cao điểm.
- **Quy trình:** bước thiếu, bàn giao, thời hạn nội bộ.
- **Sản phẩm:** chất lượng lô hàng, nhà cung cấp, hướng dẫn kèm theo.
- **Đối tác:** vận chuyển, sàn TMĐT, trung tâm bảo hành.
- **Hệ thống, công cụ:** bảng ticket, phần mềm, thông báo tự động.
- **Chính sách:** điều kiện đổi trả, hạn mức, cam kết quảng cáo.

## 6. Bảng hành động khắc phục (đầu ra của buổi phân tích)

| Vấn đề | Nguyên nhân gốc | Hành động | Người phụ trách | Hạn chót | Cách đo hiệu quả |
|---|---|---|---|---|---|
| Thiếu phụ kiện máy xay (6 ca/tháng) | Mã hàng mới không có bảng kiểm phụ kiện | Thêm bước gửi danh sách phụ kiện khi nhập mã mới; bảng kiểm tại bàn đóng gói | Trưởng kho | dd/mm/yyyy | Ca "giao thiếu" tháng sau giảm còn dưới 2 |

Tháng sau mở bảng này đầu tiên: hành động nào chưa làm, hành động nào đã làm mà số liệu không giảm.

## 7. KPI: định nghĩa, cách tính, chỉ tiêu tham khảo

Chỉ tiêu tham khảo là điểm xuất phát; tháng đầu nên đo hiện trạng trước rồi đặt chỉ tiêu cải thiện dần.

| KPI | Cách tính | Chỉ tiêu tham khảo | Ghi chú |
|---|---|---|---|
| Thời gian phản hồi đầu (FRT) | Trung bình thời gian từ lúc khách gửi tới phản hồi người thật đầu tiên | Theo SLA từng mức | Tính riêng từng mức, không gộp |
| Tỷ lệ phản hồi đầu đúng SLA | Ticket phản hồi đúng hạn / tổng ticket | ≥ 90-95% | |
| Tỷ lệ giải quyết đúng hạn | Ticket có phương án trong thời hạn / ticket đã xong | ≥ 85-90% | Cộng thêm ticket đang mở đã quá hạn khi đánh giá |
| Giải quyết ngay lần đầu (FCR) | Ticket chỉ một người xử lý, không chuyển / ticket đã xong | ≥ 60-70% | Đo mức "chuyền bóng" |
| Điểm hài lòng (CSAT) | Phiếu 4-5 sao / phiếu trả lời | ≥ 80-85% | Báo kèm tỷ lệ phản hồi khảo sát |
| Tỷ lệ mở lại | Ticket mở lại / ticket đã xong | ≤ 5% | Cao = đóng ticket vội |
| Tỷ lệ leo thang | Ticket leo thang / tổng ticket | ≤ 10-15% | Quá cao = hạn mức tuyến 1 quá thấp hoặc đào tạo chưa đủ; quá thấp bất thường = có thể giấu ca khó |
| Khiếu nại trên 1.000 đơn | Số ticket / số đơn × 1.000 | Giảm dần theo tháng | Đo chất lượng gốc, không phải chất lượng CSKH |
| Chi phí đền bù | Tổng giá trị đền bù / tháng | Theo ngân sách | Xem theo nhóm nguyên nhân |

Mỗi KPI trong quy trình phải có: cách tính, chỉ tiêu bằng con số, tần suất, người theo dõi (script kiểm tra chỉ tiêu có con số).

## 8. Đọc báo cáo `sla_report.py`

| Nếu báo cáo cho thấy | Thì nên |
|---|---|
| Phản hồi đầu đạt nhưng giải quyết không đạt | Tìm bước nội bộ chậm (kho, kế toán): xem cột thời gian trong ticket quá hạn |
| Một mức có tỷ lệ đạt thấp hẳn | Kiểm tra SLA mức đó có thực tế không, hay thiếu người lúc cao điểm |
| FCR thấp, leo thang cao | Xem lại hạn mức đền bù tuyến 1 và tài liệu đào tạo |
| CSAT thấp nhưng SLA đạt | Vấn đề ở chất lượng phương án hoặc giọng văn: đọc lại hội thoại các ca 1-2 sao |
| Nhiều ticket đang mở quá hạn | Họp nhanh xử lý tồn, kiểm tra ai đang giữ |
| Nhóm "Chưa ghi" lớn | Nhắc ghi nhóm nguyên nhân bắt buộc trước khi đóng ticket |
