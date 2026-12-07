---
name: "safe-ai-data-guard"
description: "Quy trình dùng AI an toàn tại văn phòng: phân loại dữ liệu được / không được đưa vào AI, ẩn danh hoá thông tin cá nhân và bí mật (họ tên, số điện thoại, email, CCCD, số tài khoản, số thẻ, mã số thuế, địa chỉ, mật khẩu, tên khách hàng, công ty) trong văn bản, Word, Excel/CSV bằng mã giả nhất quán chạy trên máy, quét lại phần sót, khôi phục giá trị thật vào kết quả AI, và soạn quy tắc dùng AI 1 trang cho nhân viên. Dùng khi người dùng hỏi 'dán dữ liệu công ty vào AI có sao không', 'ẩn danh file này', 'xoá thông tin khách hàng trước khi gửi AI', 'che số điện thoại, số tài khoản', 'quy định dùng ChatGPT trong công ty'."
---

# Safe AI Data Guard (Dùng AI an toàn)

Giúp người dùng đưa dữ liệu công việc vào AI mà không làm lộ thông tin cá nhân của khách hàng, đồng nghiệp hay bí mật kinh doanh, và vẫn giữ đủ thông tin để AI làm được việc. Mặc định tiếng Việt.

## Nguyên tắc không được vi phạm

1. **Ẩn danh chạy trên máy người dùng.** `scripts/redact.py` xử lý tại chỗ, không gửi dữ liệu đi đâu. Chỉ bản đã ẩn danh mới được đưa vào AI.
2. **Bảng đối chiếu và danh sách tên riêng là dữ liệu mật.** Giữ trên máy, không dán vào AI, không gửi người khác, không để trong thư mục đồng bộ đám mây dùng chung; xoá khi xong việc.
3. **Dữ liệu 🔴 không bao giờ đưa vào AI**, kể cả đã che (mật khẩu, OTP, khoá API, thẻ đầy đủ, sức khoẻ, tài liệu Mật).
4. **Công cụ tự động chỉ là lớp đầu tiên.** Luôn có bước rà bằng mắt và quét lại trước khi dán.
5. **Không lặp lại giá trị nhạy cảm** (số điện thoại, số tài khoản, CCCD...) trong câu trả lời, kể cả khi người dùng đã dán vào cuộc trò chuyện; chỉ nói loại và số lượng.

## Ba chế độ làm việc

| Người dùng cần | Chế độ | Đi tới |
|---|---|---|
| Hỏi "dán cái này vào AI có sao không?" | Tư vấn nhanh | Bước 1-2, trả lời theo mẫu cuối `references/phan-loai-du-lieu.md` |
| Có file / văn bản cần ẩn danh để dùng AI | Ẩn danh đầy đủ | Bước 1-9 |
| Cần quy định dùng AI cho phòng ban / công ty | Soạn quy tắc nội bộ | Mục "Soạn quy tắc nội bộ" |

## Quy trình ẩn danh đầy đủ

### Bước 1. Xác định bối cảnh (1 lượt hỏi)

> Để ẩn danh vừa đủ an toàn vừa giữ được thông tin AI cần, bạn cho mình biết:
> 1. Dữ liệu là gì (danh sách khách hàng, email, hợp đồng, bảng lương...) và định dạng file?
> 2. Bạn định nhờ AI làm gì với nó (phân tích số liệu, soạn thư trả lời, tóm tắt...)?
> 3. Dùng công cụ AI nào, tài khoản công ty cấp hay tài khoản cá nhân?
> 4. Có danh sách tên khách hàng / đối tác / dự án cần ẩn không (file Excel khách hàng cũng được)?

Mục đích quyết định giữ gì, ẩn gì:

| Mục đích | Giữ nguyên | Ẩn |
|---|---|---|
| Phân tích số liệu | Số tiền, số lượng, ngày, khu vực, ngành, sản phẩm | Tên, liên lạc, mã khách, tên công ty khách |
| Soạn thư / tin nhắn trả lời | Sự việc, số tiền đang bàn, ngày | Tên, liên lạc, số tài khoản, MST |
| Tóm tắt / rà hợp đồng | Điều khoản, giá trị, thời hạn, mức phạt | Tên các bên, người đại diện, địa chỉ, MST, tài khoản |
| Biên bản họp có khách | Tên đồng nghiệp (nếu cần gán việc), nội dung | Tên khách, giá chào riêng |

### Bước 2. Phân loại dữ liệu

Đối chiếu `references/phan-loai-du-lieu.md`, nói rõ cho người dùng dữ liệu thuộc mức nào:

| Nếu | Thì |
|---|---|
| Có dữ liệu 🔴 | Dừng; hướng dẫn loại bỏ khỏi tài liệu (không chỉ che); với mật khẩu/khoá đã lỡ lộ thì đổi ngay |
| Dữ liệu 🟡 + tài khoản AI công ty | Ẩn danh theo quy trình |
| Dữ liệu 🟡 + tài khoản cá nhân | Khuyến nghị dùng tài khoản công ty; nếu không có, ẩn danh kỹ và chỉ gửi phần tối thiểu, hoặc hỏi IT/pháp chế |
| Chỉ dữ liệu 🟢 | Không cần ẩn danh; nhắc vẫn đọc lại trước khi dán |
| Tài liệu có điều khoản bảo mật với khách / đối tác | Hỏi pháp chế trước, kể cả đã ẩn danh |

Tình huống cụ thể (danh sách khách, email khiếu nại, hợp đồng, bảng lương, ảnh chụp màn hình, mã nguồn, đã lỡ dán): theo `references/kich-ban-theo-tinh-huong.md`.

### Bước 3. Chuẩn bị file

- Làm trên **bản sao**, không sửa file gốc.
- Giữ tối thiểu: bỏ cột, sheet, trang không cần cho câu hỏi.
- Nhắc chỗ dễ lộ ngoài nội dung: tên file, thuộc tính tác giả, bình luận, lịch sử sửa đổi, sheet/dòng ẩn, ảnh chụp màn hình, chữ ký email. Script xuất file văn bản / CSV mới với tên trung tính (`tai_lieu_an_danh...`) nên không mang theo thuộc tính, bình luận; sheet ẩn vẫn được xử lý và có cảnh báo.
- Có file danh sách khách hàng / nhân viên: tạo danh sách tên riêng tự động:

```bash
python scripts/build_terms.py khach_hang.xlsx --person-col "Họ tên" --company-col "Công ty" -o ten_rieng.txt
```

Script sinh các cách gọi trên cùng một dòng để ra cùng một mã: họ tên đầy đủ, bản không dấu, "anh/chị/cô... + tên", tên công ty đầy đủ và tên rút gọn bỏ loại hình doanh nghiệp. Rà lại file: xoá cách gọi có thể trùng từ thông dụng, thêm biệt danh, tên nhân viên được nhắc trong tài liệu. Không có file nguồn thì viết tay theo `assets/ten-rieng-mau.txt`.

### Bước 4. Xem trước

```bash
python scripts/redact.py <file> --terms ten_rieng.txt [--keep-cols "Khu vực,Doanh số"] [--col-type "Mã KH=MAKH"] --preview
```

Báo cáo chỉ gồm loại, số lần thay, số giá trị khác nhau và cách xử lý từng cột. Trình bày cho người dùng và hỏi:
- Có loại nào thiếu (tên không có danh xưng, mã nội bộ)? → thêm vào file tên riêng hoặc `--col-type`.
- Có cột cần giữ cho phân tích? → `--keep-cols`.
- Có chỗ bị nhận nhầm (địa danh, tên sản phẩm)? → thêm dòng `GIU: ...` vào file tên riêng.

Tuỳ chọn cho bảng:

| Tuỳ chọn | Tác dụng | Ví dụ |
|---|---|---|
| `--keep-cols` | Giữ nguyên các cột, không quét | `--keep-cols "Khu vực,Doanh số 2026"` |
| `--col-type` | Ẩn toàn bộ một cột theo loại tự đặt (dùng nhiều lần được) | `--col-type "Mã KH=MAKH" --col-type "Chức danh=CHUCDANH"` |
| (tự động) | Cột tiêu đề Họ tên, SĐT, Email, STK, CCCD, Địa chỉ, MST, Ngày sinh được ẩn toàn bộ | |

### Bước 5. Ẩn danh

```bash
python scripts/redact.py <file> --terms ten_rieng.txt [tuỳ chọn cột] -o an_danh/
```

Kết quả:
- `an_danh/tai_lieu_an_danh.txt` hoặc `.csv` (Excel nhiều sheet: mỗi sheet một CSV): bản dùng để dán vào AI. Mỗi giá trị thay bằng mã cố định ([TEN_001], [SDT_002], [STK_001]); cùng giá trị luôn ra cùng mã; danh xưng "anh/chị" được giữ ngoài mã.
- `an_danh/tai_lieu_bang_doi_chieu.json`: mã → giá trị thật, chỉ dùng để khôi phục. Script cảnh báo nếu file này nằm trong thư mục đồng bộ đám mây.

Nhiều file cho cùng một việc: thêm `--map an_danh/tai_lieu_bang_doi_chieu.json` khi chạy file thứ hai trở đi để cùng một người có cùng mã ở mọi file.

Các loại được nhận diện, cách nhận diện và trường hợp nhận nhầm: `references/mau-nhan-dien.md`.

### Bước 6. Rà lần hai bằng mắt

Đọc **bản đã ẩn danh** và tìm thông tin vẫn nhận ra được một người hoặc khách hàng:
- Tên không có danh xưng, viết thường, biệt danh, tên viết tắt, tên trong địa chỉ email nội bộ.
- Tổ hợp nhận diện: chức danh duy nhất + phòng ban + ngày; khu vực chỉ có 1 khách + doanh số.
- Mã hợp đồng, mã đơn, mã khách hàng nội bộ, tên dự án mật, đường link nội bộ.

Báo cho người dùng theo vị trí (dòng, cột), không chép giá trị gốc ra. Quyết định cùng người dùng: ẩn thêm (bổ sung file tên riêng, chạy lại Bước 5) hay giữ vì AI cần (ví dụ mã đơn để nhắc trong thư).

### Bước 7. Quét lại

```bash
python scripts/redact.py an_danh/tai_lieu_an_danh.txt --terms ten_rieng.txt --scan-only
```

Phải ra "KHÔNG phát hiện" (mã thoát 0). Còn sót thì script liệt kê dòng và loại (giá trị đã che bớt); quay lại Bước 5. Sau đó người dùng tự đọc lướt toàn bộ bản ẩn danh một lần.

### Bước 8. Dùng AI và khôi phục

1. Dán bản ẩn danh kèm câu dặn phù hợp trong `assets/cau-dan-kem-mau.md` (phân tích số liệu / soạn thư / tóm tắt văn bản).
2. Lưu câu trả lời của AI ra file, khôi phục trên máy:

```bash
python scripts/restore.py ket_qua_ai.txt --map an_danh/tai_lieu_bang_doi_chieu.json -o ket_qua_that.txt
```

Script chấp nhận các biến thể AI hay viết lại ([ SDT_001 ], SDT_001, [sdt_001]) và cảnh báo khi có mã không có trong bảng (AI tự tạo mã mới).

3. File kết quả đã chứa dữ liệu thật: xử lý như tài liệu nội bộ.

### Bước 9. Dọn dẹp và bàn giao

- Xoá `ten_rieng.txt` và bảng đối chiếu khi xong việc (hoặc lưu ở nơi chỉ người có thẩm quyền truy cập nếu cần dùng lại).
- Kết thúc bằng bảng kiểm `assets/checklist-truoc-khi-dan.md` đã đánh dấu theo tình huống của người dùng.

Ví dụ trọn vẹn từ đầu đến cuối (danh sách khách + email khiếu nại): `references/examples/ket-qua-mau.md`.

## Soạn quy tắc nội bộ

Khi người dùng cần quy định dùng AI cho phòng ban / công ty:
1. Hỏi: tên công ty/phòng ban, công cụ AI được phép, đầu mối hỏi đáp, công cụ ẩn danh nội bộ (có thể là skill này), ngày hiệu lực.
2. Điền `assets/quy-tac-noi-bo-1-trang.md`, điều chỉnh ví dụ theo ngành của công ty (bán lẻ: dữ liệu khách hàng; sản xuất: bản vẽ, công thức; tài chính: số liệu chưa công bố).
3. Xuất Word để ban hành:

```bash
python scripts/md_to_docx.py quy_tac.md -o Quy-tac-dung-AI-an-toan.docx
```

4. Nhắc: quy tắc cần lãnh đạo, IT và pháp chế duyệt; đối chiếu quy định bảo vệ dữ liệu cá nhân hiện hành.

## Khi không chạy được script

Môi trường không chạy được Python (chỉ có giao diện chat):
- Hướng dẫn ẩn danh thủ công theo mục cuối `references/mau-nhan-dien.md` (Tìm và Thay thế trong Word/Excel, bảng đối chiếu riêng trên máy).
- Nếu người dùng đã dán dữ liệu thật vào cuộc trò chuyện: không lặp lại các giá trị đó; trả về bản đã thay mã kèm danh sách mã (không kèm giá trị); nhắc lần sau ẩn danh trước khi dán; nếu có mật khẩu/khoá thì khuyên đổi ngay.

## Xử lý tình huống đặc biệt

| Tình huống | Cách xử lý |
|---|---|
| File PDF | Trích văn bản ra `.txt` bằng công cụ có sẵn trên máy, rồi ẩn danh file `.txt` |
| Ảnh chụp màn hình, ảnh chứng từ | Script không xử lý ảnh: hướng dẫn tô kín bằng công cụ vẽ, cắt bỏ phần thừa |
| Cùng người nhiều cách gọi | Gom trên một dòng file tên riêng: `TEN: Nguyễn Thị Lan|chị Lan|Ms. Lan` |
| Số 12 chữ số là mã đơn nhưng bị coi là CCCD | Chấp nhận (an toàn hơn bỏ sót) hoặc thêm `GIU: <mã>` |
| AI trả kết quả có mã mới (không có trong bảng) | `restore.py` cảnh báo; kiểm tra và sửa tay |
| Bảng rất lớn (hàng chục nghìn dòng) | Chỉ gửi mẫu hoặc số liệu tổng hợp; AI thường không cần toàn bộ dòng |
| Người dùng muốn che kiểu "0912***678" để dễ đọc | Giải thích cách che này không khôi phục được và vẫn lộ một phần; khuyên dùng mã giả |

## Tài nguyên

- `references/phan-loai-du-lieu.md`: 3 mức dữ liệu, chọn công cụ AI, lưu ý pháp lý, câu trả lời mẫu cho câu hỏi "dán vào AI có sao không".
- `references/mau-nhan-dien.md`: các loại thông tin được nhận diện, mã thay thế, trường hợp nhận nhầm, cách ẩn danh thủ công.
- `references/kich-ban-theo-tinh-huong.md`: 8 kịch bản thực tế kèm lệnh chạy.
- `references/examples/khach-hang-mau.csv`: danh sách khách hàng mẫu (dữ liệu giả).
- `references/examples/phan-anh-khach-hang-mau.txt`: email khiếu nại mẫu (dữ liệu giả).
- `references/examples/ket-qua-mau.md`: ví dụ trọn vẹn từ phân loại đến khôi phục.
- `assets/ten-rieng-mau.txt`: mẫu file danh sách tên riêng.
- `assets/cau-dan-kem-mau.md`: câu dặn AI khi dán dữ liệu đã ẩn danh.
- `assets/checklist-truoc-khi-dan.md`: bảng kiểm trước khi dán vào AI.
- `assets/quy-tac-noi-bo-1-trang.md`: mẫu quy tắc dùng AI an toàn để ban hành nội bộ.
- `scripts/redact.py`: nhận diện, ẩn danh bằng mã giả nhất quán, tuỳ chọn theo cột, xem trước, quét lại.
- `scripts/build_terms.py`: tạo danh sách tên riêng từ file khách hàng / nhân viên.
- `scripts/restore.py`: khôi phục giá trị thật vào kết quả AI.
- `scripts/md_to_docx.py`: xuất quy tắc nội bộ ra Word.
