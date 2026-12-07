# Ví dụ hoàn chỉnh: Talkshow 200 người, CLB 15 thành viên, ngày 20/12/2026

Ví dụ này đi từ tin nhắn thô của người dùng đến kế hoạch cuối cùng ở `ke-hoach-mau.md`.

## 1. Đầu vào thô (người dùng gửi ngày 16/11/2026)

> Chào AI, CLB Kỹ năng Sinh viên trường mình tổ chức talkshow hướng nghiệp "Từ giảng đường đến doanh nghiệp" sáng Chủ nhật 20/12/2026, khoảng 200 bạn tham dự, ở hội trường lớn tầng 3 nhà A. CLB có 15 người, chia 4 ban như mọi năm, chủ nhiệm là Khang làm trưởng BTC. Chia việc cho 15 người theo 4 ban, lập bảng deadline ngược từ ngày 20/12 giúp mình. Tuần 14-18/12 nhiều bạn thi cuối kỳ. Ngân sách tầm 15-17 triệu, đang xin tài trợ 2 đơn vị, quỹ CLB còn 3 triệu, Đoàn trường có thể hỗ trợ 2 triệu.
>
> Danh sách thành viên (file đính kèm `thanh-vien-mau.csv`):
> Khang (chủ nhiệm); ND: Hà (trưởng), Bảo (thi 14-16/12), Linh (thi 17/12), Minh (giúp được việc BTC); TT: Mai Anh (trưởng), Huy, Vy (thi 10-12/12), Kiệt; HC: Nam (trưởng), Đăng (thi 15-18/12), Trâm; DN: Tùng (trưởng), Thảo (thi 08-09/12), Ngọc (giúp được hậu cần).

Người dùng **không gửi quy trình riêng của CLB** → dùng quy trình mặc định `assets/quy-trinh-clb-mau.md`.

## 2. Thông tin còn thiếu và cách xử lý

Câu hỏi gộp một lượt Claude gửi:

> Mình đã có đủ để lập kế hoạch. Cho mình hỏi nhanh 4 điểm (bạn chưa rõ thì mình dùng giả định ghi bên cạnh):
> 1. CLB có quy trình tổ chức riêng (file hoặc ghi chú các bước, mốc nộp giấy tờ của trường) không? (Giả định: dùng quy trình mặc định 5 giai đoạn, nộp kế hoạch xin phép trước 26 ngày.)
> 2. Mục tiêu chính và chỉ số thành công? (Giả định: 240 đăng ký, 180 check-in, hài lòng từ 4/5.)
> 3. Khung giờ sự kiện? (Giả định: 08:00 - 11:30, BTC có mặt 06:30.)
> 4. Có mấy diễn giả, đã có tên chưa? (Giả định: 2 diễn giả + 1 dự phòng, chưa có tên.)

Người dùng trả lời: "Chưa có quy trình riêng, cứ theo giả định." → mọi giả định được ghi vào mục Cần xác nhận của kế hoạch.

## 3. Lệnh đã chạy

```bash
python scripts/backward_schedule.py assets/quy-trinh-clb-mau.md --event-date 20/12/2026 \
    --members references/examples/thanh-vien-mau.csv --today 16/11/2026 --vn-holidays \
    -o bang_phan_cong.md --csv bang_phan_cong.csv
```

Kết quả tóm tắt của script:

```
Tóm tắt: 36 việc, đường găng 3 việc, dự phòng nhỏ nhất 1 ngày, 0 việc quá hạn/không kịp, 0 việc gấp, 0 cảnh báo, 0 lỗi.
```

Cách đọc kết quả:
- Ngưỡng tải tự tính 9 điểm/người; không ai quá tải; Khang đúng ngưỡng (9/9) → ghi nhận xét đề xuất Minh hỗ trợ.
- Đường găng BTC01 → HC01 → BTC02 (tuần đầu) chỉ có 1 ngày dự phòng → trưởng BTC theo dõi hằng ngày tuần đầu.
- Script tự né lịch thi: Đăng (thi 15-18/12) không nhận HC04 in ấn (14-16/12) và HC05 setup (18/12), hai việc này sang Trâm; Bảo (thi 14-16/12) nhận ND07 (17/12) và ND08 ngày D, đều sau tuần thi của Bảo.
- Hai việc trùng 1 ngày bận (DN04 với Thảo, ND06 với Linh) → ghi chú để trưởng ban hỗ trợ.

Bảng Markdown của script được dán vào mục 4, 5, 6 của kế hoạch; file CSV gửi kèm để nhập Google Sheets.

## 4. Phần Claude tự soạn (không có trong script)

- Mục 1-3: thông tin chung, cơ cấu ban (từ danh sách thành viên), giai đoạn và cổng kiểm soát (từ quy trình mặc định, quy đổi ra ngày cụ thể).
- Mục 7: kịch bản talkshow theo khung trong `references/run-of-show-va-hau-can.md`, gán người phụ trách khớp với việc ngày D trong bảng phân công.
- Mục 8: checklist hậu cần chọn lọc cho hội trường trong nhà.
- Mục 9: dự toán theo nhóm khoản mục trong `references/ngan-sach-va-rui-ro.md`, đơn giá ghi rõ là ước tính; cân đối thu - chi và phương án cắt giảm.
- Mục 10: 10 rủi ro chọn từ thư viện rủi ro, mỗi rủi ro có mốc kiểm tra theo ngày cụ thể và một người xử lý.
- Mục 11: lịch họp quy đổi từ lịch họp chuẩn, tránh tuần thi (tuần thi chỉ họp nhanh online 15 phút).

## 5. Kiểm tra

```bash
python scripts/check_plan.py references/examples/ke-hoach-mau.md
# Kết quả: ĐẠT (0 cảnh báo)
```

## 6. Biến thể: lập kế hoạch muộn (còn 13 ngày)

Nếu người dùng gửi yêu cầu ngày 07/12/2026 (T-13) và đã làm xong một số việc: thêm cột "Trạng thái" ghi "Xong" cho việc đã làm, chạy thêm `--today 07/12/2026 --compress`. Script nén mốc theo tỉ lệ (khoảng 0,67), xếp lại việc trễ theo ngày sớm nhất có thể làm, và báo LỖI nếu việc nào dù xếp sớm nhất vẫn xong sau ngày sự kiện. Khi đó Claude đề xuất cắt phạm vi (bỏ tài trợ tiền, dùng ấn phẩm số thay in ấn, giảm quy mô) trước khi giao việc.
