# Ví dụ 1 - Đầu vào thô: yêu cầu soạn thông báo nghỉ Tết

> Tin nhắn Zalo của chị Trưởng phòng Hành chính - Nhân sự gửi trợ lý, ngày 04/01/2027.

"Em soạn giúp chị cái thông báo nghỉ Tết Đinh Mùi 2027 cho toàn công ty nhé, ban hành ngày mai 05/01 cho kịp báo trước 1 tháng.
- Công ty mình nghỉ thứ 7, CN như bình thường.
- Anh Quang (Giám đốc) chốt phương án: nghỉ 1 ngày trước Tết, 4 ngày sau Tết. Mùng 1 Tết là thứ Bảy 06/02/2027.
- Trùng thứ 7, CN thì cho nghỉ bù theo luật.
- Bộ phận kho và bảo vệ trực theo lịch riêng, ai trực ngày Tết thì trả lương làm thêm theo quy định.
- Các phòng dọn dẹp, tắt điện, khoá cửa trước khi nghỉ. Phòng Kế toán chốt lương, thưởng Tết trước ngày 03/02.
- Số văn bản bên văn thư cấp là 05. Gửi các phòng ban, chi nhánh Đà Nẵng, đăng nhóm Zalo công ty.
Công ty: Công ty Cổ phần Thương mại Minh Phát, viết tắt MP, trụ sở Hà Nội. Anh Quang tên đầy đủ Trần Minh Quang."

## Phân tích của trợ lý trước khi soạn

| Thông tin | Giá trị | Nguồn |
|---|---|---|
| Loại văn bản | Thông báo → ký hiệu TB | Yêu cầu |
| Số - ký hiệu | 05/TB-MP | Văn thư cấp |
| Ngày ban hành | 05/01/2027 (thứ Ba) → in "Hà Nội, ngày 05 tháng 01 năm 2027" | Yêu cầu |
| Ngày Tết theo luật | 05 ngày Tết Âm lịch (Điều 112 Bộ luật Lao động 2019) | Luật, đối chiếu văn bản hiện hành |
| Phương án công ty chọn | 1 ngày trước + 4 ngày sau mùng 1 | Giám đốc chốt |
| Các ngày Tết | thứ Sáu 05/02, thứ Bảy 06/02 (mùng 1), Chủ nhật 07/02, thứ Hai 08/02, thứ Ba 09/02/2027 | Tự tính, đã đối chiếu thứ |
| Trùng nghỉ hằng tuần | thứ Bảy 06/02 và Chủ nhật 07/02 → nghỉ bù 02 ngày làm việc kế tiếp: thứ Tư 10/02, thứ Năm 11/02/2027 | Điều 111 khoản 3 BLLĐ 2019 |
| Tổng thời gian nghỉ | từ thứ Sáu 05/02/2027 đến hết thứ Năm 11/02/2027 (07 ngày liên tục) | Tự tính |
| Đi làm lại | thứ Sáu, ngày 12/02/2027 | Tự tính |
| Người ký | GIÁM ĐỐC Trần Minh Quang, ký trực tiếp | Yêu cầu |
| Báo trước | 05/01 → 05/02 = 31 ngày, đáp ứng mốc "ít nhất 30 ngày" thường được nêu trong thông báo lịch nghỉ hằng năm | Kiểm tra |

Lưu ý đã nêu với người dùng: ngày mùng 1 Tết cần đối chiếu lịch âm chính thức; thông báo lịch nghỉ Tết năm 2027 của cơ quan quản lý nhà nước về lao động có thể có hướng dẫn riêng, cần đối chiếu trước khi phát hành.

Đầu ra: file dữ liệu `thong-bao-nghi-tet.json` (cùng thư mục), dựng Word bằng `build_admin_docx.py`.
