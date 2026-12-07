---
name: "safe-ai-data-guard"
description: "Quy trình dùng AI an toàn tại văn phòng: phân loại dữ liệu được / không được đưa vào AI, ẩn danh hoá thông tin cá nhân và bí mật (họ tên, số điện thoại, email, CCCD, số tài khoản, số thẻ, mã số thuế, địa chỉ, mật khẩu...) bằng mã giả nhất quán trước khi dán, quét lại phần còn sót và khôi phục giá trị thật vào kết quả AI. Dùng khi người dùng hỏi 'dán dữ liệu công ty vào AI có sao không', 'ẩn danh file này', 'xoá thông tin khách hàng trước khi gửi AI', 'che số điện thoại, số tài khoản'."
---

# Safe AI Data Guard (Dùng AI an toàn)

Giúp người dùng đưa dữ liệu công việc vào AI mà không làm lộ thông tin cá nhân của khách hàng, đồng nghiệp hay bí mật kinh doanh. Mặc định tiếng Việt.

Ba nguyên tắc:
1. **Ẩn danh chạy trên máy người dùng.** Script `scripts/redact.py` xử lý tại chỗ, không gửi dữ liệu đi đâu. Chỉ bản đã ẩn danh mới được đưa vào AI.
2. **Bảng đối chiếu là dữ liệu mật.** File `*_bang_doi_chieu.json` giữ trên máy, không dán vào AI, không gửi cho người khác, không để trong thư mục đồng bộ đám mây dùng chung.
3. **Công cụ tự động chỉ là lớp bảo vệ đầu tiên.** Luôn có bước người đọc lại trước khi dán.

Không lặp lại giá trị nhạy cảm (số điện thoại, số tài khoản, CCCD...) trong câu trả lời của mình, kể cả khi người dùng đã dán vào cuộc trò chuyện; chỉ nói về loại và số lượng.

## Quy trình

### Bước 1. Xác định bối cảnh (1 lượt hỏi)

Hỏi gộp những gì chưa rõ:
- Dữ liệu gì (danh sách khách hàng, hợp đồng, báo cáo, email, bảng lương...), định dạng file.
- Dự định dùng AI để làm gì (tóm tắt, phân tích, soạn thư...). Mục đích quyết định mức ẩn danh: phân tích số liệu thì cần giữ số tiền, soạn thư thì không cần số tài khoản.
- Dùng công cụ AI nào, **tài khoản công ty hay cá nhân**.
- Có danh sách tên riêng cần ẩn không (tên khách hàng, đối tác, dự án, sản phẩm chưa công bố).

### Bước 2. Phân loại dữ liệu

Đối chiếu `references/phan-loai-du-lieu.md` và nói rõ cho người dùng dữ liệu thuộc mức nào:
- 🔴 **Không được đưa vào AI** (kể cả đã ẩn danh): mật khẩu, mã OTP, khoá API, thông tin thẻ đầy đủ, dữ liệu sức khoẻ, tài liệu được đánh dấu Mật, thông tin chưa công bố có thể ảnh hưởng giá cổ phiếu hoặc thương vụ. → Dừng, hướng dẫn loại bỏ khỏi tài liệu.
- 🟡 **Chỉ đưa vào sau khi ẩn danh**: thông tin cá nhân của khách hàng, nhân viên, đối tác; số liệu nội bộ gắn với cá nhân.
- 🟢 **Được đưa vào**: thông tin công khai, nội dung chung không gắn với cá nhân, mẫu biểu trống.

Nếu người dùng dùng tài khoản AI cá nhân miễn phí cho dữ liệu 🟡: khuyến nghị dùng tài khoản AI do công ty cấp (đã tắt dùng dữ liệu để huấn luyện), hoặc hỏi bộ phận IT/pháp chế trước.

### Bước 3. Chuẩn bị file

- Làm việc trên **bản sao**, không sửa file gốc.
- Chỉ giữ phần dữ liệu thật sự cần cho việc nhờ AI (bỏ cột, bỏ sheet, bỏ trang không liên quan). Ít dữ liệu nhất có thể là cách an toàn nhất.
- Nhắc các chỗ dễ lộ ngoài nội dung chính: tên file (ví dụ `HopDong_NguyenVanA.docx`), thuộc tính tác giả, bình luận, lịch sử sửa đổi (track changes), sheet hoặc dòng bị ẩn, ảnh chụp màn hình, chữ ký email. Script xuất ra file văn bản/CSV mới với tên trung tính nên không mang theo thuộc tính và bình luận; sheet ẩn vẫn được xử lý và có cảnh báo.
- Tạo file danh sách tên riêng theo mẫu `assets/ten-rieng-mau.txt` nếu có tên khách hàng, công ty, dự án cần ẩn. Gom các cách gọi của cùng một người trên một dòng (`TEN: Nguyễn Thị Lan|chị Lan|Ms. Lan`) để ra cùng một mã.

### Bước 4. Xem trước

```bash
python scripts/redact.py <file> --terms ten_rieng.txt --preview
```

Báo cáo chỉ gồm loại và số lượng. Trình bày cho người dùng và hỏi: có loại nào bị thiếu (ví dụ tên khách không có danh xưng), có cột nào cần giữ nguyên (ví dụ cột doanh số cần cho phân tích), có chỗ nào bị nhận nhầm (thêm dòng `GIU: ...` vào file tên riêng).

### Bước 5. Ẩn danh

```bash
python scripts/redact.py <file> --terms ten_rieng.txt -o <thu_muc_ra>
```

Kết quả:
- `tai_lieu_an_danh.txt` / `.csv`: bản dùng để dán vào AI. Mỗi giá trị được thay bằng mã cố định như `[TEN_001]`, `[SDT_002]`, `[STK_001]`; cùng một giá trị luôn ra cùng một mã, nên AI vẫn hiểu được "khách hàng nào gọi mấy lần".
- `tai_lieu_bang_doi_chieu.json`: bảng mã → giá trị thật, chỉ dùng để khôi phục.

Ẩn danh nhiều file cho cùng một việc: truyền `--map` trỏ tới cùng bảng đối chiếu để mã giữ nhất quán giữa các file.

Bảng biểu (CSV/Excel): cột có tiêu đề như Họ tên, SĐT, Email, STK, CCCD, Địa chỉ, MST, Ngày sinh được ẩn toàn bộ cột; các cột khác được quét theo mẫu.

### Bước 6. Rà lần hai bằng mắt (do Claude hỗ trợ)

Đọc **bản đã ẩn danh** (không đọc file gốc nếu không cần) và tìm thông tin vẫn có thể nhận ra một người hoặc một khách hàng cụ thể:
- Tên không có danh xưng hoặc viết thường, biệt danh, tên viết tắt.
- Tổ hợp nhận diện: chức danh duy nhất + phòng ban + ngày ("trưởng phòng kế toán chi nhánh Đà Nẵng nghỉ ngày 3/12").
- Số hợp đồng, mã đơn hàng, mã khách hàng nội bộ, tên dự án mật, đường link nội bộ.

Liệt kê các điểm này theo vị trí (không chép giá trị gốc ra ngoài nếu không cần), bổ sung vào file tên riêng rồi chạy lại Bước 5.

### Bước 7. Quét lại

```bash
python scripts/redact.py <thu_muc_ra>/tai_lieu_an_danh.txt --terms ten_rieng.txt --scan-only
```

Phải ra "KHÔNG phát hiện". Còn sót thì quay lại Bước 5. Sau đó người dùng tự đọc lướt toàn bộ bản ẩn danh một lần trước khi dán.

### Bước 8. Dùng AI và khôi phục

Hướng dẫn người dùng:
1. Dán bản ẩn danh vào AI, kèm câu dặn: "Giữ nguyên các mã dạng [TEN_001], [SDT_001] trong câu trả lời, không tự tạo mã mới."
2. Lưu câu trả lời của AI thành file, rồi khôi phục trên máy:

```bash
python scripts/restore.py ket_qua_ai.txt --map <thu_muc_ra>/tai_lieu_bang_doi_chieu.json -o ket_qua_that.txt
```

3. File kết quả đã chứa dữ liệu thật: xử lý như tài liệu nội bộ.
4. Xoá bảng đối chiếu khi công việc kết thúc nếu không còn cần.

### Bước 9. Bàn giao

Kết thúc bằng bảng kiểm `assets/checklist-truoc-khi-dan.md` đã đánh dấu theo tình huống của người dùng.

## Khi không chạy được script

Nếu môi trường không chạy được Python (ví dụ chỉ có giao diện chat):
- Hướng dẫn người dùng tự ẩn danh thủ công theo bảng mã trong `references/mau-nhan-dien.md` (dùng Tìm và Thay thế trong Word/Excel, giữ một bảng đối chiếu riêng trên máy).
- Nếu người dùng đã dán dữ liệu thật vào cuộc trò chuyện: không lặp lại các giá trị đó; trả về bản đã thay mã kèm danh sách mã (không kèm giá trị), và nhắc rằng lần sau nên ẩn danh trước khi dán.

## Tài nguyên

- `references/phan-loai-du-lieu.md`: 3 mức dữ liệu, quy tắc chọn công cụ AI, căn cứ pháp lý cần lưu ý.
- `references/mau-nhan-dien.md`: các loại thông tin được nhận diện, mã thay thế, quy tắc nhận diện và các trường hợp nhận nhầm.
- `assets/ten-rieng-mau.txt`: mẫu file danh sách tên riêng.
- `assets/checklist-truoc-khi-dan.md`: bảng kiểm trước khi dán vào AI.
- `scripts/redact.py`: nhận diện, ẩn danh bằng mã giả nhất quán, xem trước, quét lại.
- `scripts/restore.py`: khôi phục giá trị thật vào kết quả AI.
