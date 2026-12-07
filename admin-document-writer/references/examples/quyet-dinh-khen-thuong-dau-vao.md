# Ví dụ 2 - Đầu vào thô: yêu cầu soạn quyết định khen thưởng

> Email của Phó Giám đốc gửi Phòng Hành chính - Nhân sự, ngày 12/01/2027.

"Gửi phòng HCNS,
Hội đồng thi đua đã họp ngày 08/01 chốt danh sách khen thưởng năm 2026 (biên bản họp đính kèm). Em làm quyết định để anh ký thay Giám đốc trong tuần này, ngày ký để 15/01/2027:
- Tập thể xuất sắc: Chi nhánh Đà Nẵng (vượt 132% kế hoạch doanh thu), thưởng 20 triệu.
- Cá nhân xuất sắc: chị Lê Thị Hồng Nhung - Trưởng nhóm Kinh doanh, thưởng 8 triệu; anh Phạm Đức Long - Nhân viên Kho vận, thưởng 5 triệu.
- Tiền lấy từ Quỹ khen thưởng, phúc lợi, kế toán chi trước 25/01.
Quy chế thi đua khen thưởng ban hành theo QĐ 45/QĐ-MP ngày 10/3/2025.
Phạm Văn Hải - Phó Giám đốc."

## Phân tích trước khi soạn

| Thông tin | Giá trị |
|---|---|
| Loại | Quyết định (ký hiệu QĐ), trích yếu "Về việc khen thưởng ..." |
| Thẩm quyền | Giám đốc Công ty; Phó Giám đốc ký thay → quyền hạn ký "KT. GIÁM ĐỐC", chức vụ "PHÓ GIÁM ĐỐC" |
| Căn cứ | Điều lệ Công ty; Quy chế thi đua, khen thưởng (QĐ số 45/QĐ-MP ngày 10/3/2025); biên bản Hội đồng thi đua ngày 08/01/2027; đề nghị của Trưởng phòng HCNS |
| Số văn bản | Chưa có → để trống, văn thư cấp số khi đăng ký (script cảnh báo, không phải lỗi) |
| Tổng tiền thưởng | 20.000.000 + 8.000.000 + 5.000.000 = 33.000.000 đồng (Ba mươi ba triệu đồng) |
| Cần người dùng xác nhận | Thẩm quyền khen thưởng của Giám đốc theo Quy chế; mức thưởng đúng biên bản Hội đồng |

Đầu ra: file `quyet-dinh-khen-thuong.md` (cùng thư mục), dựng Word bằng `build_admin_docx.py`.
