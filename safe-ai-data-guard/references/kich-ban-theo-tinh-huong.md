# Kịch bản xử lý theo tình huống

Mỗi kịch bản cho biết: mức dữ liệu, cái gì phải ẩn, cái gì nên giữ để AI vẫn làm được việc, lệnh chạy và câu dặn AI. Lệnh giả định đang ở thư mục skill; thay tên file theo thực tế.

## 1. Danh sách khách hàng (Excel/CSV) nhờ AI phân tích doanh số, phân nhóm khách

- Mức: 🟡. Ẩn: họ tên, SĐT, email, địa chỉ, mã khách hàng nội bộ, tên công ty khách. Giữ: khu vực, ngành, doanh số, số đơn, ngày mua (cần cho phân tích).
- Chỉ giữ các cột cần cho câu hỏi; xoá cột không dùng trước khi chạy.
- Lệnh:

```bash
python scripts/build_terms.py khach_hang.xlsx --person-col "Họ tên" --company-col "Công ty" -o ten_rieng.txt
python scripts/redact.py khach_hang.xlsx --terms ten_rieng.txt --keep-cols "Khu vực,Doanh số,Số đơn" --col-type "Mã KH=MAKH" --preview
python scripts/redact.py khach_hang.xlsx --terms ten_rieng.txt --keep-cols "Khu vực,Doanh số,Số đơn" --col-type "Mã KH=MAKH" -o an_danh/
```

- Dặn AI: dùng mẫu 1 trong `assets/cau-dan-kem-mau.md`.
- Lưu ý: nếu một nhóm chỉ có 1-2 khách (ví dụ "khách duy nhất ở Cà Mau doanh số 5 tỷ"), tổ hợp khu vực + doanh số vẫn có thể nhận ra khách. Gộp khu vực nhỏ hoặc làm tròn số trước khi gửi.

## 2. Email / tin nhắn khiếu nại của khách, nhờ AI soạn thư trả lời

- Mức: 🟡. Ẩn: tên khách, tên nhân viên được nhắc, SĐT, email, số tài khoản, MST, tên công ty khách. Giữ: nội dung sự việc, số tiền đền bù đang bàn, ngày giao hàng.
- Mã đơn hàng: thường không cần cho AI; nếu muốn ẩn, thêm dòng `MADON: DH-2026-1189` vào file tên riêng.
- Lệnh:

```bash
python scripts/redact.py email_khieu_nai.txt --terms ten_rieng.txt -o an_danh/
python scripts/redact.py an_danh/tai_lieu_an_danh.txt --terms ten_rieng.txt --scan-only
```

- Sau khi AI soạn thư: `python scripts/restore.py thu_tra_loi.txt --map an_danh/tai_lieu_bang_doi_chieu.json -o thu_that.txt`.

## 3. Hợp đồng nhờ AI tóm tắt hoặc rà điều khoản

- Mức: 🟡 (hoặc 🔴 nếu hợp đồng được đánh dấu Mật / có điều khoản bảo mật cấm tiết lộ cho bên thứ ba: hỏi pháp chế trước).
- Ẩn: tên các bên, người đại diện, địa chỉ, MST, số tài khoản, CCCD người ký. Giữ: nội dung điều khoản, giá trị, thời hạn, mức phạt (cần cho việc rà).
- Thêm vào file tên riêng: `CONGTY: <tên bên kia>|<tên viết tắt>` và `CONGTY: <tên công ty mình>`.
- File Word: script đọc nội dung và xuất bản `.txt`; bình luận, lịch sử sửa đổi, thuộc tính tác giả của file gốc không đi theo.

## 4. Bảng lương, đánh giá nhân sự, dữ liệu tuyển dụng

- Mức: 🟡 mức cao. Chỉ đưa vào AI khi thật cần, ưu tiên số liệu tổng hợp (trung bình theo phòng, theo bậc) thay vì từng người.
- Ẩn: họ tên, mã nhân viên, CCCD, số tài khoản, ngày sinh, địa chỉ. Cân nhắc: chức danh duy nhất (ví dụ "Kế toán trưởng") kết hợp lương là nhận ra người, nên thay chức danh bằng bậc/nhóm.
- Lệnh: `--col-type "Mã NV=MANV" --col-type "Chức danh=CHUCDANH"`.
- Thông tin sức khoẻ, kỷ luật, lý do nghỉ việc riêng tư: 🔴, không đưa vào.

## 5. Ảnh chụp màn hình, ảnh chứng từ

- Script không xử lý ảnh. Che bằng công cụ vẽ (tô kín, không làm mờ nhẹ), cắt bỏ thanh địa chỉ, avatar, tên tài khoản, thông báo hiện trên màn hình.
- Kiểm tra lại ảnh sau khi che ở cỡ phóng to. Không dùng ảnh gốc có thông tin vị trí (nên chụp màn hình lại ảnh đã che).

## 6. Bản ghi cuộc họp có nhắc khách hàng

- Mức: 🟡. Ẩn: tên khách, giá chào riêng, điều kiện thương mại riêng nếu không cần.
- Tên đồng nghiệp trong cuộc họp: nếu nhờ AI soạn biên bản thì thường cần giữ tên để gán việc. Khi đó dùng tài khoản AI công ty và chỉ ẩn thông tin khách.

## 7. Mã nguồn, file cấu hình, log hệ thống

- Mức: 🔴 với mật khẩu, khoá API, token, chuỗi kết nối cơ sở dữ liệu: xoá hẳn, không chỉ che. Script báo `BIMAT` để phát hiện; vẫn phải tự rà vì định dạng bí mật rất đa dạng.
- Log có địa chỉ IP, email người dùng, mã phiên: ẩn trước khi gửi.

## 8. Dữ liệu đã lỡ dán vào AI

1. Dừng gửi thêm.
2. Xoá cuộc trò chuyện đó trong công cụ AI (nếu có chức năng).
3. Với mật khẩu/khoá API: đổi ngay mật khẩu, thu hồi khoá.
4. Báo bộ phận IT / bảo mật theo quy định nội bộ, nói rõ loại dữ liệu, thời điểm, công cụ.
5. Ghi nhận để lần sau ẩn danh trước.
