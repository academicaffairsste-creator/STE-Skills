# Ví dụ trọn vẹn: ẩn danh danh sách khách hàng và email khiếu nại

Đầu vào: `khach-hang-mau.csv` (5 khách) và `phan-anh-khach-hang-mau.txt` (email khiếu nại của một khách trong danh sách). Mục tiêu: nhờ AI (1) phân nhóm khách theo doanh số, (2) soạn thư trả lời khiếu nại, mà không lộ thông tin khách.

## Bước 1. Phân loại

- Danh sách khách: 🟡 (thông tin cá nhân khách hàng). Cột cần cho phân tích: Khu vực, Doanh số 2026 → giữ nguyên.
- Email khiếu nại: 🟡. Không có mật khẩu hay dữ liệu 🔴.

## Bước 2. Tạo danh sách tên riêng từ file khách hàng

```bash
python scripts/build_terms.py references/examples/khach-hang-mau.csv --person-col "Họ tên" --company-col "Công ty" -o ten_rieng.txt
```

Kết quả: 10 đối tượng (5 người, 5 công ty). Rà tay, bổ sung tên nhân viên bán hàng được nhắc trong email: `TEN: Hương|chị Hương`.

## Bước 3. Xem trước và ẩn danh danh sách

```bash
python scripts/redact.py references/examples/khach-hang-mau.csv --terms ten_rieng.txt --keep-cols "Khu vực,Doanh số 2026" --col-type "Mã KH=MAKH" -o an_danh/
```

Báo cáo (chỉ số lượng): Họ tên 8 lần thay / 5 giá trị; Số điện thoại 6 / 5; Mã KH 5 / 5; Email 5 / 5; Công ty 5 / 5; Số tài khoản 1; Ngày sinh 1. Cột Khu vực và Doanh số 2026 giữ nguyên.

Hai dòng đầu bản ẩn danh:

```
Mã KH,Họ tên,SĐT,Email,Công ty,Khu vực,Doanh số 2026,Ghi chú
[MAKH_001],[TEN_001],[SDT_001],[EMAIL_001],[CONGTY_001],Hà Nội,1250000000,Chị [TEN_001] muốn gia hạn hợp đồng; gọi lại số [SDT_001] sau 17h
[MAKH_002],[TEN_002],[SDT_002],[EMAIL_002],[CONGTY_002],Đà Nẵng,860000000,Anh [TEN_002] phàn nàn giao trễ 2 lần
```

Nhận xét: tên trong cột Ghi chú ("Chị Lan") được thay đúng mã của khách đó ([TEN_001]) và giữ danh xưng; số điện thoại viết khác định dạng ("0912 345 678") vẫn ra cùng mã [SDT_001].

## Bước 4. Ẩn danh email, dùng chung bảng đối chiếu

```bash
python scripts/redact.py references/examples/phan-anh-khach-hang-mau.txt --terms ten_rieng.txt --map an_danh/tai_lieu_bang_doi_chieu.json -o an_danh_email/
```

Kết quả (trích):

```
Từ: [TEN_002] <[EMAIL_002]>
Tôi là [TEN_002], [CONGTY_002]. Đơn DH-2026-1189 hẹn giao 20/11 nhưng đến 25/11 mới nhận...
Chị [TEN_006] bên kinh doanh hứa sẽ gọi lại ... Số tôi là [SDT_002].
... vào tài khoản Techcombank [STK_002] của công ty.
MST công ty: [MST_001]
```

Khách trong email là cùng một người với dòng thứ 2 của danh sách nên dùng lại [TEN_002], [SDT_002], [CONGTY_002].

## Bước 5. Rà lần hai bằng mắt

- Mã đơn hàng `DH-2026-1189` còn nguyên: không nhận ra cá nhân, nhưng là mã nội bộ. Quyết định: giữ, vì AI cần nhắc mã đơn trong thư trả lời.
- "Trưởng phòng Vật tư" + tên công ty đã ẩn: không nhận ra người. Giữ.

## Bước 6. Quét lại

```bash
python scripts/redact.py an_danh_email/tai_lieu_an_danh.txt --terms ten_rieng.txt --scan-only
```

Kết quả: KHÔNG phát hiện dữ liệu nhạy cảm còn sót.

## Bước 7. Dán vào AI và khôi phục

- Dán bảng ẩn danh kèm Mẫu 1, email ẩn danh kèm Mẫu 2 trong `assets/cau-dan-kem-mau.md`.
- AI trả về thư bắt đầu "Kính gửi anh [TEN_002]..." → lưu `thu_tra_loi.txt`:

```bash
python scripts/restore.py thu_tra_loi.txt --map an_danh/tai_lieu_bang_doi_chieu.json -o thu_tra_loi_that.txt
```

- Kết quả: "Kính gửi anh Trần Văn Bình...". Đọc lại, gửi khách. Xoá `ten_rieng.txt` và bảng đối chiếu khi xong việc.
