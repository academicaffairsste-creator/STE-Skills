# Cột chuẩn và cách nhập vào CRM

## 1. Bộ cột chuẩn (do `notes_to_crm.py` xuất)

Mỗi cuộc gọi một dòng. File CSV mã hoá UTF-8 có BOM nên mở bằng Excel không lỗi tiếng Việt.

| Cột | Bắt buộc | Nội dung | Ghi chú |
|---|---|---|---|
| Ngày gọi | Có | dd/mm/yyyy (hoặc yyyy-mm-dd với `--iso-date`) | |
| Giờ gọi | | hh:mm | |
| Sales phụ trách | | Họ tên sales | Nhiều CRM ghép theo email người dùng: thay bằng email khi nhập |
| Công ty | Có | Tên công ty / tên khách lẻ | Bỏ phần "- tỉnh/thành" |
| Xưng hô | | Anh / Chị / Cô / Chú | Dùng cho mẫu tin nhắn, email |
| Người liên hệ | | Họ tên đầy đủ | |
| Họ | | Họ và tên đệm | |
| Tên | | Tên gọi | Tên một chữ ("anh Quang") thì cột Họ trống |
| Chức danh | | | |
| Điện thoại | | Chỉ số, 10 số | Nhiều số cách nhau bằng "; " |
| Email | | | |
| Ngành / Quy mô | | | |
| Nguồn khách | | | |
| Sản phẩm quan tâm | | | |
| Nhu cầu | | | |
| Ngân sách (VNĐ) | | Số nguyên | Khoảng giá: mức thấp; "Chưa hỏi": trống |
| Ngân sách (ghi chú) | | Nguyên văn trường Ngân sách | |
| Người quyết định & quy trình | | | |
| Thời điểm mua dự kiến | | Chữ (ngày/tháng/quý + cụm gốc) | Không phải ô ngày, vì có thể là "Quý 1/2027" |
| Đối thủ | | | |
| Phản đối / Lo ngại | | | |
| Mức tiềm năng | Có | Nóng / Ấm / Lạnh | Salesforce: Hot / Warm / Cold |
| Lý do xếp mức | | | |
| Bước tiếp theo | Có | Việc có hạn sớm nhất | |
| Hạn bước tiếp theo | Có | Ngày | |
| Người làm bước tiếp theo | Có | | |
| Các việc khác | | Các việc còn lại, kèm hạn và người làm | Nhập làm ghi chú hoặc tạo công việc riêng |
| Câu hỏi lần sau | | | |
| Tóm tắt | Có | 1 câu | Dùng làm nội dung hoạt động/ghi chú |
| Cần xác nhận | | | Xử lý xong mới nhập là tốt nhất |

## 2. Ghép cột sang các CRM phổ biến

Tên trường thực tế phụ thuộc cấu hình từng công ty (trường tuỳ chỉnh, ngôn ngữ giao diện, gói dịch vụ). Bảng dưới chỉ là gợi ý ghép; luôn kiểm tra ở bước **ghép cột (mapping)** của công cụ nhập và chạy thử với 2-3 dòng trước.

| Cột chuẩn | HubSpot (`--profile hubspot`) | Salesforce - Lead (`--profile salesforce`) | CRM Việt Nam (Base, Getfly...) | Google Sheets |
|---|---|---|---|---|
| Công ty | Company Name | Company | Tên công ty / Tên khách hàng | Giữ nguyên |
| Tên / Họ | First Name / Last Name | First Name / Last Name (bắt buộc; tên một chữ đưa vào Last Name) | Họ tên người liên hệ (thường 1 ô - dùng cột Người liên hệ) | Giữ nguyên |
| Chức danh | Job Title | Title | Chức vụ | |
| Điện thoại | Phone Number | Phone | Số điện thoại | |
| Email | Email | Email | Email | |
| Ngân sách (VNĐ) | Amount (thuộc tính của Deal) | Trường tuỳ chỉnh hoặc Opportunity Amount | Giá trị cơ hội / Doanh số dự kiến | |
| Mức tiềm năng | Thuộc tính tuỳ chỉnh (ví dụ "Mức tiềm năng") | Rating (Hot/Warm/Cold) | Trạng thái / Mức độ quan tâm / Nhãn | |
| Bước tiếp theo, Hạn, Người làm | Next Step (Deal) hoặc tạo Task | Next Step hoặc tạo Task | Công việc / Lịch hẹn chăm sóc | |
| Tóm tắt | Ghi chú hoạt động (Note/Call) | Description | Ghi chú / Lịch sử chăm sóc | |
| Các cột còn lại | Tạo thuộc tính tuỳ chỉnh hoặc gộp vào ghi chú | Trường tuỳ chỉnh hoặc gộp vào Description | Trường tuỳ chỉnh / Ghi chú | |

Các CRM Việt Nam thường cho tải file Excel mẫu nhập liệu: tải file mẫu đó, rồi chép cột từ file `.xlsx` do script xuất sang đúng cột của file mẫu (hoặc dùng bước ghép cột nếu có).

## 3. Quy trình nhập an toàn

1. Chạy `check_call_notes.py` → ĐẠT.
2. Xử lý mục "Cần xác nhận" (gọi/nhắn khách, hỏi đồng nghiệp) trước khi nhập.
3. Chạy `notes_to_crm.py` với bộ cột phù hợp.
4. Mở file kiểm tra bằng mắt 2-3 dòng (dấu tiếng Việt, số điện thoại không mất số 0 đầu, ngày đúng).
5. Kiểm tra trùng: tìm theo số điện thoại / email / tên công ty trong CRM trước khi nhập; khách đã có thì **cập nhật** (thêm hoạt động, ghi chú) thay vì tạo mới.
6. Nhập thử 2-3 dòng, kiểm tra hiển thị, rồi mới nhập cả file.

## 4. Lỗi hay gặp khi nhập

| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| Tiếng Việt thành ký tự lạ | Mở/ lưu CSV sai mã hoá | Dùng file `.xlsx`, hoặc nhập CSV với UTF-8 |
| Số điện thoại mất số 0 đầu | Excel tự đổi thành số | Định dạng cột là Text, hoặc dùng file CSV nhập trực tiếp |
| Ngày bị đảo ngày/tháng | CRM đọc kiểu mm/dd/yyyy | Xuất lại với `--iso-date` |
| Tạo trùng khách | Không kiểm tra trước | Bật kiểm tra trùng theo email/số điện thoại của CRM |
| Giá trị Mức tiềm năng không nhận | Danh sách lựa chọn của CRM khác | Đổi giá trị theo đúng danh sách của CRM |
