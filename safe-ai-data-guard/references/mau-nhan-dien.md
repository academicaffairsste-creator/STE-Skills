# Các loại thông tin được nhận diện

| Mã | Loại | Cách nhận diện | Ví dụ gốc → sau ẩn danh |
|---|---|---|---|
| `TEN` | Họ tên | Sau danh xưng (anh, chị, ông, bà, cô, chú, em, KH, khách hàng, Mr/Ms) hoặc bắt đầu bằng họ phổ biến (Nguyễn, Trần, Lê...) + từ viết hoa; cột "Họ tên" | chị Lan → chị [TEN_001] |
| `SDT` | Số điện thoại | Di động 10 số (03x, 05x, 07x, 08x, 09x) hoặc +84; cố định 02x; chấp nhận dấu cách, chấm, gạch | 0912 345 678 → [SDT_001] |
| `EMAIL` | Email | Mẫu email chuẩn | an@abc.vn → [EMAIL_001] |
| `CCCD` | CCCD / CMND / hộ chiếu | 12 số sau từ khoá CCCD/căn cước/ID; hoặc 12 số bắt đầu bằng mã tỉnh hợp lệ (001-096) và chữ số thế kỷ hợp lệ; 9 số CMND chỉ khi có từ khoá | CCCD: 001190012345 → CCCD: [CCCD_001] |
| `STK` | Số tài khoản | 6-19 chữ số trong khoảng 30 ký tự sau từ khoá STK / số tài khoản / tên ngân hàng | STK Vietcombank 0071001234567 → STK Vietcombank [STK_001] |
| `THE` | Số thẻ | 13-19 chữ số, đạt kiểm tra Luhn | 4111 1111 1111 1111 → [THE_001] |
| `MST` | Mã số thuế | 10 hoặc 10-3 chữ số sau từ khoá MST / mã số thuế | MST 0101234567 → MST [MST_001] |
| `BIENSO` | Biển số xe | 2 số + 1-2 chữ cái (+ số) + 4-5 số | 30A-123.45 → [BIENSO_001] |
| `NGAYSINH` | Ngày sinh | Ngày hoặc năm ngay sau "ngày sinh", "sinh năm", "DOB" | ngày sinh: 12/05/1990 → ngày sinh: [NGAYSINH_001] |
| `DIACHI` | Địa chỉ | Phần còn lại của dòng sau "Địa chỉ:", "Đ/c:", "Thường trú:" | Địa chỉ: số 12 ngõ 34... → Địa chỉ: [DIACHI_001] |
| `BIMAT` | Mật khẩu, OTP, khoá API | Giá trị sau "mật khẩu:", "password=", "OTP:"; mẫu khoá API phổ biến | Mật khẩu: Abc@123 → Mật khẩu: [BIMAT_001] |
| `KHAC` / loại tự đặt | Tên riêng theo danh sách người dùng | Khớp chính xác (không phân biệt hoa thường, cả dạng không dấu) | Công ty Minh Phát → [CONGTY_001] |

## Những gì công cụ **không** tự ẩn (có chủ đích)

- Số tiền, doanh thu, số lượng, ngày tháng thông thường (không phải ngày sinh): thường cần cho việc phân tích. Nếu số tiền gắn với một cá nhân cụ thể và là bí mật (lương), ẩn bằng danh sách tên riêng hoặc xoá cột.
- Mã đơn hàng, số hợp đồng, mã khách hàng nội bộ: định dạng mỗi công ty khác nhau. Thêm vào danh sách tên riêng nếu cần ẩn.

## Trường hợp hay nhận nhầm và cách xử lý

| Trường hợp | Xử lý |
|---|---|
| Địa danh trùng họ ("Hà Nội", "Cao Bằng") bị coi là tên | Đã có sẵn danh sách địa danh lớn được giữ nguyên; thêm dòng `GIU: <tên>` vào file tên riêng cho trường hợp khác |
| Tên sản phẩm / thương hiệu viết hoa sau danh xưng ("anh Grab") | Thêm `GIU: Grab` |
| Tên không có danh xưng, không bắt đầu bằng họ phổ biến, hoặc viết thường | Không bắt được tự động → thêm vào file tên riêng |
| Cùng một người nhiều cách gọi ("Nguyễn Thị Lan", "chị Lan", "Ms. Lan") | Ghi cùng một dòng, cách nhau bằng `|`, để ra cùng một mã |
| Số 12 chữ số là mã đơn hàng nhưng bị coi là CCCD | Chấp nhận (an toàn hơn bỏ sót), hoặc thêm `GIU: <mã>` nếu cần giữ |
| Số điện thoại viết liền với chữ ("ĐT0912345678") | Có thể bị bỏ sót → bước rà bằng mắt |

## Ẩn danh thủ công (khi không chạy được script)

1. Tạo bảng 3 cột trên máy: Mã | Giá trị thật | Ghi chú.
2. Với mỗi người / số / địa chỉ, đặt mã theo bảng trên (`[TEN_001]`, `[SDT_001]`...), dùng Tìm và Thay thế (Ctrl+H) để thay toàn bộ.
3. Đọc lại toàn văn, tìm chỗ sót.
4. Khi nhận kết quả AI, dùng Tìm và Thay thế theo chiều ngược lại.
