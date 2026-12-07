---
name: "work-instruction-writer"
description: "Chuyển quy trình vận hành dài (SOP 5-20 trang) thành hướng dẫn công việc 1 trang để in dán cạnh máy cho công nhân mới: tối đa 8 bước ngắn mở đầu bằng động từ, điểm chính và lý do, cảnh báo an toàn theo cấp NGUY HIỂM / CẢNH BÁO / CHÚ Ý / LƯU Ý đặt trước bước, đồ bảo hộ bắt buộc, việc tuyệt đối không làm, xử lý sự cố, chỗ ảnh minh hoạ, người phê duyệt. Có script trích mọi câu an toàn của quy trình gốc và đối chiếu để không bỏ sót, xuất Word khổ in. Dùng khi người dùng nói 'rút gọn quy trình thành 1 trang', 'hướng dẫn công việc dán máy', 'work instruction', 'công nhân mới không đọc nổi quy trình', 'làm tờ hướng dẫn vận hành máy', 'viết 8 bước có cảnh báo an toàn'."
---

# Work Instruction Writer (Hướng dẫn công việc 1 trang)

Biến quy trình vận hành dài thành **một tờ hướng dẫn in dán cạnh máy**: công nhân mới đứng đọc trong khoảng 1 phút là biết phải đeo gì, làm 8 bước nào, chỗ nào nguy hiểm, có sự cố thì làm gì. Mặc định tiếng Việt, ngôn ngữ cho người trình độ phổ thông.

**Nguyên tắc không được vi phạm**

- **Không bỏ sót cảnh báo an toàn của quy trình gốc.** Mọi câu an toàn được trích bằng `scripts/extract_safety.py` và phải có mặt trong bảng "Đối chiếu cảnh báo": hoặc nằm ở một vị trí trong tờ 1 trang, hoặc ghi "Không áp dụng - lý do" để người duyệt quyết định.
- **Không bịa thông số, đồ bảo hộ, số điện thoại hay cách sơ cứu.** Chỉ dùng điều có trong quy trình gốc hoặc người dùng cung cấp. Thấy thiếu thì đưa vào danh sách câu hỏi cho người duyệt.
- **Cảnh báo đặt TRƯỚC bước liên quan, đúng cấp.** Không hạ cấp so với gốc nếu chưa hỏi; khi phân vân chọn cấp cao hơn.
- **Tối đa 8 bước, mỗi bước tối đa 15 chữ, mở đầu bằng động từ.** Nhiều hơn thì gộp hoặc tách tờ, không cắt bước an toàn.
- **Bản AI soạn là bản nháp.** Phải có người phụ trách an toàn hoặc quản đốc duyệt, ký, ghi ngày hiệu lực trước khi in dán. Tờ hướng dẫn không thay thế huấn luyện an toàn bắt buộc.

## Đầu vào chấp nhận

- Quy trình gốc: file `.docx`, `.md`, `.txt` (khuyến nghị), hoặc văn bản dán thẳng vào chat. File `.pdf` thì chuyển sang văn bản trước (copy chữ ra hoặc dùng công cụ đọc PDF có sẵn), PDF ảnh scan phải nhận dạng chữ trước.
- Thông tin bổ sung (nếu gốc thiếu): tên máy / khu vực, mã tài liệu, người phê duyệt, ngày hiệu lực, số nội bộ khi có sự cố, ảnh có sẵn.
- Có thể nhiều quy trình một lúc: làm lần lượt từng tờ, mỗi tờ một mã.

## Đầu ra

1. Tờ hướng dẫn công việc dạng Markdown trong chat, đúng mẫu `assets/huong-dan-cong-viec-template.md`, gồm phần in dán máy và bảng "Đối chiếu cảnh báo" (bản lưu cho người duyệt).
2. File `.docx` khổ in 1 trang (khi người dùng cần in): khổ A3 chữ lớn để dán máy, hoặc A4 để lưu hồ sơ.
3. Danh sách **câu hỏi cho người duyệt** (cấp cảnh báo phân vân, đồ bảo hộ nghi thiếu, câu an toàn đánh "Không áp dụng", tờ cần soạn thêm).

## Quy trình

### Bước 1. Nhận quy trình gốc và hỏi thông tin còn thiếu (tối đa 1 lượt)

Đọc lướt quy trình gốc để biết: máy gì, công việc gì, ai làm, gốc dài bao nhiêu, có mấy giai đoạn (đầu ca, chạy máy, cuối ca, xử lý sự cố). Sau đó chỉ hỏi phần còn thiếu, gộp trong **một** lượt.

Câu hỏi mẫu:

> Để làm tờ hướng dẫn dán máy, anh/chị cho em xin thêm (phần nào chưa có thì em để trống và đánh dấu cần bổ sung):
> 1. Tờ này cho **công việc nào, ai đọc**? (ví dụ: công nhân mới vận hành máy ép E-01 đến E-12, chỉ phần đầu ca và chạy máy)
> 2. **Mã tài liệu, phiên bản, ngày hiệu lực** dự kiến? Ai **kiểm tra an toàn** và ai **phê duyệt**?
> 3. Khi có sự cố gọi **ai, số nội bộ / số điện thoại** nào? Nút dừng khẩn **màu gì, ở đâu**?
> 4. In dán **khổ A3 hay A4**? Có cần **bản song ngữ** (công nhân người nước ngoài / người dân tộc) không?
> 5. Anh/chị đã có **ảnh** máy, nút bấm, sản phẩm mẫu chưa? Nếu chưa, em sẽ ghi rõ cần chụp ảnh gì.

| Nếu | Thì |
|---|---|
| Người dùng muốn làm luôn, không trả lời | Làm với thông tin có được; mã tài liệu, người duyệt, ngày hiệu lực **không** tự bịa: để trống `{...}` trong bản nháp, báo rõ là bản chưa đạt kiểm tra cho tới khi điền |
| Quy trình gốc chỉ là lời kể / ghi chú ngắn, không có câu an toàn nào | Báo rủi ro: không đủ căn cứ an toàn. Hỏi người dùng có nội quy an toàn của máy không; nếu không, soạn bản nháp và đánh dấu toàn bộ phần an toàn "cần người phụ trách an toàn bổ sung" |
| Gốc gồm nhiều giai đoạn, rõ ràng hơn 8 bước | Đề xuất ngay cách tách tờ (đầu ca / chạy máy / cuối ca), hỏi người dùng làm tờ nào trước |
| Gốc là PDF ảnh scan | Nhờ người dùng chuyển sang chữ trước; không đoán nội dung ảnh mờ |
| Máy thuộc loại đặc biệt nguy hiểm (lò hơi, thiết bị nâng, bình áp lực, hoá chất độc) | Nhắc: loại máy này thường có yêu cầu kiểm định, huấn luyện riêng; tờ hướng dẫn chỉ là công cụ nhắc việc, nội dung bắt buộc người có chuyên môn duyệt |

### Bước 2. Trích mọi câu an toàn của quy trình gốc

Lưu quy trình gốc thành file (nếu người dùng dán chữ thì lưu ra `quy_trinh_goc.md`), rồi chạy:

```bash
python scripts/extract_safety.py quy_trinh_goc.docx -o ds_an_toan.md --json ds_an_toan.json
```

Script đọc `.docx/.md/.txt`, tách câu, đánh mã **AT01, AT02...** cho mọi câu có từ khoá an toàn (cấm, không được, bắt buộc, đồ bảo hộ, điện, nóng, áp suất, kẹp, cắt, hoá chất, cháy, sơ cứu, khoá - treo thẻ...). Cùng một file gốc luôn cho cùng danh sách mã.

Cách đọc kết quả:
- Xem bảng `ds_an_toan.md`: mỗi dòng là một câu phải được xử lý ở Bước 5.
- Script cố ý bắt rộng: sẽ có câu "dương tính giả" (ví dụ định nghĩa có chữ "khoá"). Không xoá khỏi danh sách; ở bảng đối chiếu ghi "Không áp dụng - chỉ là định nghĩa".
- Máy có mối nguy riêng mà danh sách từ khoá chưa có (ví dụ "xe nâng", "palet", "tia laser"): chạy lại với `--them-tu "xe nâng,palet,laser"` và nhớ dùng cùng `--them-tu` khi chạy script kiểm tra.
- Script báo "không tìm thấy câu an toàn nào": kiểm tra file gốc có phải ảnh scan, có nằm trong bảng/ô văn bản không; tự đọc lại toàn bộ gốc để tìm cảnh báo bằng mắt.

Ngoài script, **tự đọc lại toàn bộ gốc** tìm mối nguy được nói ngầm, không dùng từ khoá (ví dụ "chờ khuôn mở hết mới lấy hàng" là an toàn dù không có chữ "nguy hiểm"). Ghi thêm vào danh sách nháp của mình để đưa vào tờ.

### Bước 3. Bóc tách công việc: bước quan trọng - điểm chính - lý do

Đọc `references/quy-tac-viet-rut-gon.md` (mục 1, 4). Lập bảng nháp 3 cột cho phạm vi tờ này:

1. Liệt kê mọi thao tác của người đọc tờ này theo đúng thứ tự trong gốc.
2. Đánh dấu thao tác nào là **bước quan trọng** (công việc tiến lên), thao tác nào chỉ là **điểm chính** của bước khác.
3. Với mỗi bước, ghi điểm chính thuộc 3 loại: an toàn, thành bại (số đo, thứ tự, thời gian chờ), mẹo. Ghi lý do ngắn.
4. Phân loại phần còn lại của gốc: giữ / cắt / chuyển thành "KHÔNG tự ..." / tách tờ.

| Nếu | Thì |
|---|---|
| Hơn 8 bước quan trọng | Gộp động tác liền nhau cùng vị trí; chuyển kiểm tra nhỏ vào điểm chính; vẫn hơn 8 thì tách tờ theo giai đoạn và báo người dùng |
| Bước do người khác làm (kỹ thuật viên chỉnh thông số, thay khuôn, thợ điện) | Không viết thành bước; đưa vào "Tuyệt đối không làm": "KHÔNG tự đổi thông số / tự sửa máy" |
| Gốc mâu thuẫn (hai chỗ ghi hai con số khác nhau) | Không tự chọn; giữ con số an toàn hơn trong bản nháp và đưa vào câu hỏi cho người duyệt |
| Bước không có lý do trong gốc | Viết lý do hiển nhiên ngắn gọn (tránh hỏng hàng, tránh tai nạn); không bịa thông tin kỹ thuật mới |
| Gốc có thông số nhưng mơ hồ ("nhiệt độ phù hợp") | Hỏi người dùng con số cụ thể; chưa có thì ghi "theo bảng thông số dán trên máy" và đưa vào câu hỏi |

### Bước 4. Viết các mục của tờ 1 trang

Điền mẫu `assets/huong-dan-cong-viec-template.md` theo thứ tự:

1. **Bảng đầu trang**: mã tài liệu, phiên bản, ngày hiệu lực (dd/mm/yyyy), máy / khu vực, mã quy trình gốc.
2. **Đồ bảo hộ bắt buộc**: tra `references/canh-bao-va-bao-ho.md` mục 3; ghi rõ "suốt ca" hay "khi làm việc X"; in đậm tên đồ bảo hộ. Không được ghi "Không có".
3. **Tuyệt đối không làm**: mỗi dòng mở đầu bằng "KHÔNG", việc gây tai nạn nặng nhất đặt đầu tiên; gồm cả việc vượt quyền (tự sửa, tự đổi thông số, gỡ khoá - thẻ của người khác). 4-7 dòng.
4. **Các bước thực hiện**: mỗi bước một dòng in đậm `**Bước n. Động từ ...**`, ngay dưới là một gạch đầu dòng `- Điểm chính: ... **Lý do:** ...`; có ảnh thì ghi `(ẢNH n)` trong điểm chính.
5. **Cảnh báo**: mỗi cảnh báo một dòng `> **CẤP:** mối nguy + hậu quả. Cách tránh.`, đặt ngay trước bước, có dòng trống giữa hai cảnh báo.
6. **Ảnh minh hoạ**: bảng một hàng `[ẢNH n: cần chụp gì]`, hàng dưới "(dán ảnh)". 3-5 ảnh.
7. **Khi có sự cố**: thứ tự DỪNG - BÁO - SƠ CỨU - GIỮ HIỆN TRƯỜNG, có tên và màu nút dừng khẩn, số nội bộ.
8. **Phê duyệt**: người soạn, người kiểm tra an toàn, người phê duyệt, ngày hiệu lực (ghi chức danh nếu chưa có tên).

Quy tắc viết bước (chi tiết ở `references/quy-tac-viet-rut-gon.md` mục 2, 3):
- Mở đầu bằng động từ: Bật, Kiểm tra, Đặt, Nhấn, Chờ, Xả, Đóng, Lấy... Không mở đầu bằng "Sau khi", "Tiến hành", "Đảm bảo".
- Tối đa 15 chữ. Số đo cụ thể với đơn vị (°C, bar, mm, phút). Tên nút đúng chữ trên máy, kèm màu.
- Từ phổ thông: "đồ bảo hộ" thay "phương tiện bảo vệ cá nhân", "chạy máy" thay "vận hành thiết bị".

Chọn cấp cảnh báo theo `references/canh-bao-va-bao-ho.md` mục 1:

| Nếu hậu quả | Thì cấp |
|---|---|
| Chắc chắn chết / thương tật nặng nếu làm sai (khuôn kẹp, trục cuốn, điện cao thế khi chạm) | **NGUY HIỂM** |
| Có thể chết / thương tật nặng | **CẢNH BÁO** |
| Thương tích nhẹ, vừa (bỏng nhẹ, trượt ngã, trầy) | **CHÚ Ý** |
| Chỉ hỏng máy, hỏng hàng, không hại người | **LƯU Ý** |
| Gốc dùng từ khác ("Nguy hiểm chết người", "Quan trọng", "Warning") | Chuyển về 1 trong 4 cấp trên, ghi trong bảng đối chiếu |
| Gốc ghi cấp thấp mà hậu quả nặng (ví dụ "Lưu ý: có thể bị điện giật") | Nâng cấp, ghi lý do vào bảng đối chiếu và câu hỏi cho người duyệt |

### Bước 5. Lập bảng "Đối chiếu cảnh báo"

Với **từng mã** trong `ds_an_toan.md`, ghi vào bảng cuối tờ (phần này không in dán máy):

| Mã | Nội dung gốc (tóm tắt) | Vị trí trong bản 1 trang |
|---|---|---|
| AT09 | Lực kẹp 150 tấn gây dập nát | Trước Bước 5 (NGUY HIỂM) |

Vị trí hợp lệ: `Trước Bước n (CẤP)`, `Bước n`, `Đồ bảo hộ`, `Tuyệt đối không làm`, `Khi có sự cố`, hoặc `Không áp dụng - lý do cụ thể`. Nhiều mã cùng một vị trí được gộp một dòng ("AT13, AT14").

| Nếu câu an toàn | Thì |
|---|---|
| Thuộc công việc của tờ này | Phải nằm trong tờ; không được ghi "Không áp dụng" |
| Thuộc công đoạn khác (cuối ca, bàn hoàn thiện) | "Không áp dụng - thuộc tờ [mã], cần soạn" và báo người dùng soạn tờ đó |
| Là việc của người khác (kỹ thuật, thợ điện) | Chuyển thành dòng "KHÔNG tự ..." nếu công nhân có thể làm nhầm; còn lại "Không áp dụng - việc của ..." |
| Chỉ là định nghĩa, tên tài liệu | "Không áp dụng - chỉ là định nghĩa / tên tài liệu" |
| Mối nguy có mặt suốt ca | Vừa ở "Tuyệt đối không làm" vừa nhắc bằng cảnh báo trước bước tiếp xúc trực tiếp |

### Bước 6. Chạy script kiểm tra và sửa đến khi đạt

```bash
python scripts/check_work_instruction.py huong_dan.md --source quy_trinh_goc.docx --print-md huong_dan_in.md
```

(Hoặc dùng `--safety-list ds_an_toan.json` thay `--source`.) Script kiểm tra: đủ mục, không còn `{...}`, bảng đầu trang và ngày hiệu lực hợp lệ, tối đa 8 bước đánh số liên tục, mỗi bước tối đa 15 chữ, mở đầu bằng động từ, có điểm chính và lý do, cảnh báo chỉ dùng 4 cấp, đứng trước bước, cấp không quá thấp so với hậu quả, có đồ bảo hộ, sự cố có cách dừng và số liên lạc, có người phê duyệt, và **mọi mã AT của quy trình gốc đều có trong bảng đối chiếu**.

Cách đọc kết quả:

| Dòng báo | Cách sửa |
|---|---|
| `LỖI: BỎ SÓT câu an toàn ATnn` | Thêm câu đó vào tờ (cảnh báo, đồ bảo hộ, cấm, sự cố) hoặc ghi "Không áp dụng - lý do" |
| `LỖI: Có 9 bước, vượt tối đa 8` | Gộp bước hoặc tách tờ |
| `LỖI: Bước n dài 18 chữ` | Bỏ chữ thừa, chuyển chi tiết xuống điểm chính |
| `LỖI: Bước n không mở đầu bằng động từ` | Viết lại: động từ đứng đầu |
| `LỖI: Cấp cảnh báo 'X' không hợp lệ` | Đổi về NGUY HIỂM / CẢNH BÁO / CHÚ Ý / LƯU Ý, viết hoa |
| `LỖI: ... nói tới hậu quả nặng nhưng chỉ ghi CHÚ Ý` | Nâng cấp cảnh báo |
| `LỖI: Cảnh báo ... không đứng ngay TRƯỚC một bước` | Dời cảnh báo lên ngay trên dòng bước |
| `CẢNH BÁO: chưa chắc '...' là động từ` | Tự xem lại; nếu đúng là động từ thì giữ nguyên |
| `CẢNH BÁO: Phần in khá dài` | Rút gọn điểm chính, gộp dòng sự cố, bỏ ảnh ít quan trọng |

Khi đạt, `--print-md` ghi ra bản chỉ gồm phần in dán máy (bỏ bảng đối chiếu).

### Bước 7. Xuất file Word khổ in

Dán máy (khuyến nghị, chữ to, 1 trang):

```bash
python scripts/md_to_docx.py huong_dan_in.md -o huong_dan_A3.docx --paper A3 --size 16 --compact --no-page-number
```

Bản lưu hồ sơ khổ A4 (1 trang):

```bash
python scripts/md_to_docx.py huong_dan_in.md -o huong_dan_A4.docx --size 10.5 --compact --no-page-number
```

Bản đầy đủ kèm bảng đối chiếu để người duyệt ký: chạy `md_to_docx.py` trên file `huong_dan.md` gốc (không `--compact`).

| Nếu | Thì |
|---|---|
| Bản A3 cỡ 16 tràn sang trang 2 | Rút gọn chữ (xem dòng CẢNH BÁO độ dài của script); không giảm cỡ chữ dưới 14 cho bản dán máy |
| Xưởng chỉ có máy in A4 | In bản A4 cỡ 10,5 rồi photo phóng to lên A3, hoặc chia thành 2 tờ (an toàn + các bước) |
| Muốn khổ ngang | Thêm `--landscape`; kiểm tra lại số trang |
| Cần ảnh | Người dùng mở file Word, dán ảnh vào ô "(dán ảnh)", chỉnh khung |

Sau khi in: ép plastic (cán màng) để chống dầu, nước; dán ngang tầm mắt cạnh bảng điều khiển; thu hồi bản cũ.

### Bước 8. Cập nhật phiên bản và làm nhiều tờ

Khi quy trình gốc thay đổi, máy được cải tạo, hoặc có tai nạn / sự cố suýt xảy ra, tờ hướng dẫn phải được xem lại.

Câu hỏi mẫu khi người dùng gửi bản sửa:

> Quy trình gốc đổi ở những mục nào (hoặc anh/chị gửi cả bản mới)? Lý do sửa là gì: đổi máy, đổi thông số, hay sau một sự cố? Phiên bản mới có hiệu lực từ ngày nào?

| Nếu | Thì |
|---|---|
| Có bản gốc mới | Chạy lại `extract_safety.py` trên bản mới; mã AT có thể đổi nên lập lại toàn bộ bảng đối chiếu, không sửa vá |
| Sửa sau tai nạn / sự cố suýt xảy ra | Thêm cảnh báo cho đúng mối nguy đó trước bước liên quan; đưa vào câu hỏi cho người duyệt xem có cần nâng cấp cảnh báo khác |
| Chỉ đổi thông số | Sửa đúng con số, tăng phiên bản, đổi ngày hiệu lực |
| Làm nhiều tờ cho nhiều máy / nhiều công đoạn | Mỗi tờ một mã (ví dụ HD-SX-07-01, -02, -03), cùng mã quy trình gốc; dùng chung danh sách AT và ghi rõ tờ nào phủ mã nào để tổng các tờ không bỏ sót câu an toàn |
| Tờ cũ đang dán ở máy | Nhắc người dùng thu hồi, huỷ bản cũ cùng ngày dán bản mới |

## Xử lý tình huống đặc biệt

| Tình huống | Cách xử lý |
|---|---|
| Quy trình gốc 10-20 trang gồm cả vận hành, bảo trì, thay khuôn | Chỉ làm phần công nhân vận hành; bảo trì, thay khuôn ghi "Không áp dụng - việc của kỹ thuật" và chuyển thành dòng "KHÔNG tự ..." |
| Sếp yêu cầu "cắt bớt cảnh báo cho gọn" | Giải thích không được bỏ cảnh báo; gộp các câu trùng thành một dòng, chuyển cảnh báo suốt ca vào mục cấm; nếu vẫn dài thì tách tờ |
| Công nhân người nước ngoài (Trung, Hàn) hoặc người dân tộc | Làm bản tiếng Việt chuẩn trước, đạt kiểm tra rồi mới dịch; bản dịch phải có người biết tiếng kiểm tra lại; giữ nguyên số đo và chữ trên máy |
| Gốc ghi tên nút bằng tiếng Anh (START, EMERGENCY STOP) | Giữ đúng chữ in trên máy, thêm màu và nghĩa ngắn: "nút EMERGENCY STOP (dừng khẩn, màu đỏ)" |
| Không có số nội bộ / số khẩn cấp | Không tự điền số; ghi "Gọi tổ trưởng" và để chỗ số trong câu hỏi cho người duyệt; script sẽ cảnh báo thiếu số |
| Gốc không có đồ bảo hộ nhưng máy rõ ràng có mối nguy (nhựa nóng bắn, tiếng ồn) | Không tự thêm vào bản chính thức; đưa vào câu hỏi "Đề nghị bổ sung kính bảo hộ, người duyệt xác nhận" |
| Một máy nhiều mẫu sản phẩm, thông số khác nhau | Không ghi thông số từng mẫu vào tờ; ghi "theo bảng thông số dán trên máy" và tách tờ nếu thao tác khác nhau |
| Quy trình gốc đã cũ, máy đã đổi | Hỏi người dùng đã cập nhật chưa; ghi chú trong câu hỏi cho người duyệt; không trộn thông tin cũ và mới |
| Người dùng chỉ kể miệng cách làm, không có văn bản | Lưu lời kể thành file rồi chạy `extract_safety.py`; hỏi thêm "chỗ nào từng có người bị thương / suýt bị thương?"; đánh dấu bản này cần người phụ trách an toàn bổ sung |

## Định dạng đầu ra và văn phong

- Theo đúng mẫu `assets/huong-dan-cong-viec-template.md`, giữ thứ tự mục. Mục nào không có nội dung ghi "Không có", không xoá mục; riêng **Đồ bảo hộ bắt buộc** không được ghi "Không có".
- `[ẢNH n: ...]` là chỗ ảnh cố ý chừa lại; `{...}` là chỗ trống phải điền hết trước khi bàn giao.
- Ví dụ hoàn chỉnh: quy trình gốc `references/examples/may-ep-nhua-quy-trinh-goc.md` (15 mục, 48 câu an toàn) → tờ 1 trang `references/examples/may-ep-nhua-huong-dan-1-trang.md`. Xem ví dụ để nắm độ dài, giọng văn, cách ghi bảng đối chiếu.
- Văn phong: câu ra lệnh ngắn, chủ động; một câu một ý; từ phổ thông; chữ HOA chỉ dùng cho cấp cảnh báo, "KHÔNG" ở mục cấm và chữ in trên máy.
- Độ dài: phần in khoảng 600-800 chữ là vừa 1 trang A3 cỡ 16.

## Tự kiểm tra trước khi bàn giao

Chạy `scripts/check_work_instruction.py` với `--source` (bắt buộc ĐẠT), rồi tự rà:

- [ ] Mọi mã AT trong `ds_an_toan.md` có trong bảng đối chiếu; mọi dòng "Không áp dụng" có lý do người duyệt chấp nhận được.
- [ ] Đã tự đọc lại gốc tìm mối nguy nói ngầm (không có từ khoá).
- [ ] Mỗi cảnh báo đúng cấp, đứng ngay trước bước; tối đa 2-3 dòng NGUY HIỂM.
- [ ] Mọi con số (nhiệt độ, áp suất, thời gian, số lượng) khớp gốc.
- [ ] Không có thông tin bịa: đồ bảo hộ, số điện thoại, sơ cứu, tên người.
- [ ] Đọc thử từng bước như một công nhân mới: có từ nào khó, có chỗ nào phải hỏi lại không.
- [ ] File Word in ra đúng 1 trang ở khổ đã chọn.

## Bàn giao

Trả cho người dùng:
1. **Câu hỏi cho người duyệt** (đặt đầu câu trả lời): cấp cảnh báo đã thay đổi so với gốc, đồ bảo hộ nghi thiếu, các dòng "Không áp dụng", tờ cần soạn thêm, thông tin còn trống.
2. Tờ hướng dẫn hoàn chỉnh (Markdown) kèm bảng đối chiếu.
3. File Word bản in (A3 hoặc A4) và bản đầy đủ cho người duyệt, nếu người dùng cần.
4. Kết quả script kiểm tra (số bước, số cảnh báo, số mã an toàn đã đối chiếu).

Mẫu tin bàn giao ngắn:

> Em đã rút quy trình [mã gốc] thành tờ hướng dẫn 1 trang [mã tờ]: 8 bước, [số] cảnh báo, đã đối chiếu đủ [số]/[số] câu an toàn của bản gốc. Có [số] câu em ghi "Không áp dụng" vì thuộc công đoạn khác, cần soạn thêm tờ [mã]. Anh/chị xem giúp [số] câu hỏi ở đầu trước khi trình duyệt.

Lời nhắc bắt buộc ở cuối:
> Đây là bản nháp. Người phụ trách an toàn hoặc quản đốc cần kiểm tra, ký duyệt và ghi ngày hiệu lực trước khi in dán. Tờ hướng dẫn không thay thế huấn luyện an toàn lao động bắt buộc. Căn cứ tham khảo: Luật An toàn, vệ sinh lao động 2015 (Luật số 84/2015/QH13) - đối chiếu văn bản hiện hành và nội quy công ty. Nhớ cho một công nhân mới đọc và làm thử trước khi ban hành, và thu hồi bản cũ.

## Tài nguyên

- `assets/huong-dan-cong-viec-template.md`: mẫu tờ hướng dẫn 1 trang có chỗ điền `{...}`, gồm cả bảng đối chiếu cảnh báo.
- `references/canh-bao-va-bao-ho.md`: 4 cấp cảnh báo và cách chọn cấp, cấu trúc câu cảnh báo, màu biển báo, tra đồ bảo hộ theo mối nguy, khoá - treo thẻ, khung xử lý sự cố, căn cứ pháp lý.
- `references/quy-tac-viet-rut-gon.md`: bóc tách bước quan trọng - điểm chính - lý do, bảng động từ mở đầu, từ khó sang từ phổ thông, giữ/cắt/chuyển/tách tờ, ảnh minh hoạ, thử với công nhân, lỗi hay gặp.
- `references/examples/may-ep-nhua-quy-trinh-goc.md`: ví dụ đầu vào - quy trình vận hành máy ép nhựa nhiều trang.
- `references/examples/may-ep-nhua-huong-dan-1-trang.md`: ví dụ đầu ra hoàn chỉnh, đạt script kiểm tra kể cả đối chiếu 48 câu an toàn.
- `scripts/extract_safety.py`: trích mọi câu liên quan an toàn từ quy trình gốc (.docx/.md/.txt), đánh mã AT01..., xuất Markdown/JSON.
- `scripts/check_work_instruction.py`: kiểm tra tờ hướng dẫn (số bước, độ dài, động từ, cấp và vị trí cảnh báo, đồ bảo hộ, phê duyệt, đối chiếu đủ câu an toàn gốc), ghi bản chỉ phần in.
- `scripts/md_to_docx.py`: chuyển Markdown sang Word; thêm tuỳ chọn `--paper A3` và `--compact` để in vừa 1 trang.
