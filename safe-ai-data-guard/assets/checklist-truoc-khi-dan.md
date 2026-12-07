# Bảng kiểm trước khi dán dữ liệu vào AI

## Trước khi ẩn danh
- [ ] Dữ liệu không thuộc nhóm 🔴 (mật khẩu, OTP, khoá API, thẻ đầy đủ, sức khoẻ, tài liệu Mật, thông tin chưa công bố).
- [ ] Đang dùng công cụ AI được công ty cho phép (ưu tiên tài khoản công ty cấp).
- [ ] Làm trên bản sao, đã bỏ cột / sheet / trang không cần cho câu hỏi.
- [ ] Đã lập danh sách tên riêng (khách hàng, đối tác, dự án) cần ẩn.

## Sau khi ẩn danh
- [ ] Đã xem trước và xác nhận các loại được ẩn.
- [ ] Đã rà bằng mắt: không còn tên, biệt danh, tổ hợp chức danh + phòng ban + ngày có thể nhận ra một người.
- [ ] Quét lại (`--scan-only`) báo không còn sót.
- [ ] Tên file dán / tải lên trung tính, không chứa tên khách hàng.
- [ ] Không dán ảnh chụp màn hình chưa che thông tin.

## Bảng đối chiếu
- [ ] Bảng đối chiếu nằm trên máy, không nằm trong thư mục đồng bộ đám mây dùng chung.
- [ ] Không dán bảng đối chiếu vào AI, không gửi cho người khác.
- [ ] Xoá bảng đối chiếu khi xong việc (nếu không cần dùng lại).

## Khi nhận kết quả
- [ ] Dặn AI giữ nguyên các mã [LOAI_001], không tự tạo mã mới.
- [ ] Khôi phục giá trị thật bằng `restore.py` trên máy.
- [ ] Kiểm tra lại nội dung AI trả về trước khi dùng; xử lý file kết quả như tài liệu nội bộ.
