# Bộ prompt "AI Văn phòng"

Thư mục này chứa các **prompt riêng lẻ**, mỗi file giải quyết một tình huống cụ thể. Các tình huống lấy từ những nhánh trong sơ đồ "AI Văn phòng" được đánh dấu (cờ hoặc nguyên tử) và có hình thức triển khai là **Prompt**: việc làm một lần, chỉ cần một câu lệnh tốt, không cần file mẫu, skill hay web app.

## Danh sách prompt

| Nhóm | File | Tình huống |
|---|---|---|
| Việc văn phòng ai cũng làm | [`van-phong/01-viet-tra-loi-email-khieu-nai.md`](van-phong/01-viet-tra-loi-email-khieu-nai.md) | Khách phàn nàn giao trễ hoặc đánh giá xấu trên Google Maps |
| | [`van-phong/02-cong-thuc-excel-google-sheets.md`](van-phong/02-cong-thuc-excel-google-sheets.md) | Cần công thức đếm số đơn theo từng nhân viên |
| | [`van-phong/03-tom-tat-tai-lieu-dai.md`](van-phong/03-tom-tat-tai-lieu-dai.md) | Quy chế 40 trang, cần biết điều gì liên quan đến mình |
| | [`van-phong/04-viet-tin-nhan-kho-noi.md`](van-phong/04-viet-tin-nhan-kho-noi.md) | Nhắc đồng nghiệp trễ deadline mà không mất lòng |
| Sinh viên | [`sinh-vien/01-research-tim-tai-lieu.md`](sinh-vien/01-research-tim-tai-lieu.md) | Tìm nghiên cứu cho tiểu luận (cần AI có tìm kiếm web) |
| | [`sinh-vien/02-bao-cao-cuoi-ky-phan-tich-khao-sat.md`](sinh-vien/02-bao-cao-cuoi-ky-phan-tich-khao-sat.md) | Có dữ liệu khảo sát 200 người, không biết viết phần phân tích |
| | [`sinh-vien/03-lam-cv-thuc-tap.md`](sinh-vien/03-lam-cv-thuc-tap.md) | Làm CV thực tập khi chưa có kinh nghiệm |
| | [`sinh-vien/04-tom-tat-tai-lieu-truoc-gio-hoc.md`](sinh-vien/04-tom-tat-tai-lieu-truoc-gio-hoc.md) | Đọc trước 1 chương 40 trang |
| | [`sinh-vien/05-trich-dan-tai-lieu.md`](sinh-vien/05-trich-dan-tai-lieu.md) | Trích dẫn chuẩn APA / IEEE / Vancouver |
| | [`sinh-vien/06-luyen-phong-van-thuc-tap.md`](sinh-vien/06-luyen-phong-van-thuc-tap.md) | AI nhập vai HR phỏng vấn thử |
| | [`sinh-vien/07-email-gui-giang-vien.md`](sinh-vien/07-email-gui-giang-vien.md) | Xin gia hạn nộp bài hoặc xin phúc khảo |
| Nhân viên Sales | [`nhan-vien-sales/01-soan-mail-tu-van-ngoai-gio.md`](nhan-vien-sales/01-soan-mail-tu-van-ngoai-gio.md) | Khách hỏi tư vấn sản phẩm ngoài giờ |

## Cấu trúc một file prompt

Mỗi file gồm 2 phần:

1. **Bảng thông tin** ở đầu file: nhánh trong sơ đồ, tình huống, vì sao chọn hình thức Prompt, lưu ý và cách dùng.
2. **Khối prompt** (trong khung code, bấm nút copy trên GitHub để sao chép), viết theo 5 phần chuẩn:

| Phần | Nội dung |
|---|---|
| 1. Mục tiêu và vai trò | Mục tiêu, phạm vi của prompt; vai trò AI đảm nhận |
| 2. Input | Dữ liệu tình huống (bối cảnh, nguồn gốc, ngành), lược đồ dữ liệu nếu có, tài liệu đính kèm, ví dụ tốt và ví dụ chưa tốt (few-shot) |
| 3. Nhiệm vụ | Task 1, Task 2, Task 3 làm theo thứ tự |
| 4. Yêu cầu / Quy tắc | Việc được làm, việc không được làm, khi nào phải hỏi lại |
| 5. Outputs | Cấu trúc đầu ra, định dạng, tiêu chí tự kiểm tra (self-review) |

Quy tắc chung có mặt trong mọi prompt: không bịa dữ kiện (chỗ chưa chắc ghi "Cần kiểm tra lại"), hỏi lại khi thiếu thông tin, không tự ý cam kết thay người dùng, và nhắc người dùng đọc lại bản nháp trước khi dùng.

## Cách dùng

1. Mở file prompt đúng tình huống.
2. Copy toàn bộ khối prompt.
3. Sửa mục **2. INPUT** (dữ liệu tình huống) cho đúng trường hợp của bạn. Dữ liệu trong file là một tình huống mẫu đã điền sẵn, chạy được ngay để thử.
4. Dán vào ChatGPT, Claude hoặc Gemini; đính kèm file nếu prompt yêu cầu (quy chế, chương sách, dữ liệu khảo sát).
5. Đọc phần tự kiểm tra ở cuối câu trả lời, chỉnh lại bản nháp rồi mới gửi hoặc nộp.

Với prompt **Research**, bật chế độ tìm kiếm web trước khi dán. Với các prompt dành cho sinh viên, AI chỉ đóng vai trò hỗ trợ: bạn vẫn cần tự đọc, tự viết bằng lời của mình và kiểm tra lại mọi nguồn.
