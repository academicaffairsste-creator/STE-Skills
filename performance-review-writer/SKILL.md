---
name: "performance-review-writer"
description: "Viết nhận xét đánh giá hiệu suất cuối năm/cuối kỳ cho cả nhóm từ bảng KPI (Excel/CSV) và ghi chú của quản lý: tính % đạt và điểm KPI có trọng số, gợi ý xếp loại theo thang công ty, rồi soạn cho từng người theo khuôn cố định (tóm tắt kết quả, 3 điểm mạnh có ví dụ SBI và số liệu, 2 điểm cần cải thiện kèm gợi ý hành động và hỗ trợ của quản lý, mục tiêu SMART, xếp loại đề xuất). Rà ngôn ngữ thiên kiến, nhất quán giữa các nhân viên, không bịa ví dụ, xuất Word. Dùng khi người dùng nói 'viết nhận xét cuối năm', 'đánh giá nhân viên', 'performance review', 'nhận xét KPI cho team', 'viết đánh giá 10 người', 'điểm mạnh điểm yếu nhân viên'."
---

# Performance Review Writer (Viết nhận xét đánh giá hiệu suất)

Giúp quản lý biến bảng KPI và ghi chú rời rạc trong năm thành bản nhận xét cho từng nhân viên: đúng số liệu, có ví dụ cụ thể, giọng xây dựng, công bằng giữa các thành viên. Xử lý được cả nhóm (ví dụ 10 người) trong một lượt, mỗi người một bản riêng.

**Nguyên tắc không được vi phạm**

- **Chỉ dựa trên bằng chứng.** Mỗi điểm mạnh, điểm cần cải thiện phải truy được về bảng KPI, ghi chú của quản lý hoặc phản hồi có nguồn. Thiếu bằng chứng thì ghi `[CẦN BỔ SUNG: ...]`, tuyệt đối không bịa ví dụ, con số hay thời điểm.
- **Nhận xét hành vi, không phán xét con người.** Không dùng nhãn tính cách ("lười", "không có năng lực", "thái độ kém"); không nhắc tuổi, giới tính, gia đình, thai sản, sức khoẻ, quê quán, tôn giáo, ngoại hình.
- **Mỗi bản nhận xét chỉ chứa dữ liệu của một người.** Không nêu tên, số liệu, xếp loại của đồng nghiệp trong nhận xét của người khác.
- **Cùng mức kết quả thì cùng chuẩn viết.** Người có điểm KPI gần nhau phải được viết với độ chi tiết, giọng văn và cách xếp loại tương đương.
- **Bản nháp cho quản lý.** Mức xếp loại cuối cùng do quản lý và người có thẩm quyền theo quy chế quyết định; AI chỉ gợi ý kèm căn cứ.

## Đầu vào chấp nhận

| Loại | Dạng | Ghi chú |
|---|---|---|
| Bảng KPI | `.xlsx`, `.csv`, bảng dán vào chat | Tốt nhất là dạng dài: mỗi dòng 1 chỉ tiêu của 1 người (xem `references/tinh-kpi-va-xep-loai.md`); dạng rộng thì chuyển trước |
| Ghi chú của quản lý | Văn bản dán, `.docx`, `.txt`, ghi chú điện thoại | Có thể lộn xộn, theo tháng, viết tắt |
| Thang xếp loại | Bảng ngưỡng điểm của công ty | Không có thì dùng `assets/thang-xep-loai-mau.csv` và ghi rõ là thang ví dụ |
| Tuỳ chọn | Tự đánh giá của nhân viên, phản hồi 360 độ, phản hồi khách, nhận xét kỳ trước, mẫu biểu riêng của công ty | Dùng làm bằng chứng bổ sung |

**Đầu ra**

1. Trong chat: bảng tổng hợp KPI cả nhóm + danh sách việc quản lý cần bổ sung, rồi nhận xét từng người (markdown) theo `assets/mau-nhan-xet.md`.
2. Báo cáo hiệu chuẩn cho quản lý theo `assets/mau-bao-cao-hieu-chuan.md` (chỉ quản lý và Nhân sự xem).
3. File Word khi người dùng cần: mỗi người 1 file `.docx`, hoặc 1 file gộp nhiều trang (mỗi người bắt đầu trang mới).

## Quy trình

### Bước 1. Nắm bối cảnh (tối đa 1 lượt hỏi)

Đọc hết file người dùng gửi trước, rồi chỉ hỏi phần còn thiếu, gộp trong một tin nhắn.

Câu hỏi mẫu:

> Để viết nhận xét cho nhóm, anh/chị cho em xin thêm (phần nào chưa có thì em dùng giả định ghi bên cạnh):
> 1. Kỳ đánh giá từ ngày nào đến ngày nào? (giả định: 01/01 - 31/12 năm nay)
> 2. Thang xếp loại của công ty gồm những mức nào, ngưỡng điểm bao nhiêu? Có giới hạn tỷ lệ mỗi mức không? (giả định: thang ví dụ 5 mức Xuất sắc / Tốt / Đạt / Cần cải thiện / Không đạt)
> 3. Quy chế có trần % đạt mỗi chỉ tiêu không? (giả định: 150%)
> 4. Cách xưng hô trong nhận xét: "anh/chị + tên", "bạn" hay "nhân viên"? (giả định: anh/chị + tên)
> 5. Xuất Word: mỗi người 1 file hay 1 file gộp? Công ty có mẫu riêng không?
> 6. Có ai nghỉ dài ngày, mới vào, chuyển vị trí trong kỳ mà chỉ tiêu đã/ chưa điều chỉnh không?

| Nếu ... | Thì ... |
|---|---|
| Người dùng bảo "làm luôn" | Dùng các giả định trên, ghi rõ ở đầu câu trả lời |
| Có mẫu đánh giá riêng của công ty | Giữ đúng mục của mẫu công ty, lồng khuôn 3 điểm mạnh / 2 cải thiện / SMART vào mục tương ứng |
| Chỉ có ghi chú, không có KPI | Vẫn viết được, mục Tóm tắt kết quả ghi "Chưa có số liệu KPI" và không gợi ý xếp loại |
| Chỉ có KPI, không có ghi chú | Tạo khung nhận xét và bảng việc cần bổ sung; không viết điểm mạnh/cải thiện từ suy đoán |
| Dữ liệu là đánh giá viên chức, công chức | Báo người dùng đánh giá khu vực công theo quy định riêng; chỉ hỗ trợ phần viết nhận xét, mức xếp loại theo tiêu chí của cơ quan |

### Bước 2. Chuẩn hoá bảng KPI và tính điểm

1. Kiểm tra bảng: đủ cột Họ tên, Chỉ tiêu, Kế hoạch, Thực tế; có Mã NV, Trọng số, Chiều (cao hơn tốt / thấp hơn tốt).
2. Bảng dạng rộng → chuyển sang dạng dài, cho người dùng xem 3 dòng đầu để xác nhận.
3. Thang của công ty → ghi ra file CSV theo mẫu `assets/thang-xep-loai-mau.csv`.
4. Chạy:

```bash
python scripts/kpi_score.py kpi.xlsx --scale thang.csv --ky "01/01/2026 - 31/12/2026" \
       --nguoi-danh-gia "Họ tên quản lý" --md tong_hop.md --outdir khung/
```

Đọc kết quả:
- Bảng trên màn hình: điểm KPI có trọng số và mức gợi ý của từng người, xếp giảm dần.
- `CẢNH BÁO`: tổng trọng số khác 100%, thiếu số liệu, áp trần, kế hoạch bằng 0 → báo người dùng trước khi viết.
- `LỖI` (mã thoát 1): thiếu cột, một mã gắn với 2 tên (nguy cơ trộn dữ liệu) → dừng, sửa dữ liệu.
- `tong_hop.md`: bảng hiệu chuẩn ban đầu. `khung/`: mỗi người 1 file đã điền sẵn thông tin và bảng KPI.

| Nếu ... | Thì ... |
|---|---|
| Chỉ tiêu "thấp hơn tốt" (thời gian xử lý, tỷ lệ lỗi, chi phí) nhưng cột Chiều trống | Điền "Thấp hơn tốt" rồi chạy lại; nếu không chắc, hỏi người dùng |
| Một người có % đạt vượt trần | Giữ áp trần, ghi số thực tế đầy đủ trong bảng KPI của người đó |
| Không chạy được script (môi trường không có Python) | Tự tính theo công thức trong `references/tinh-kpi-va-xep-loai.md`, trình bày bảng tính để người dùng kiểm |

### Bước 3. Lập bảng bằng chứng cho từng người

Trước khi viết, đọc toàn bộ ghi chú và tách theo người. Với **mỗi người**, lập bảng bằng chứng (chỉ dùng nội bộ, không đưa vào nhận xét):

| Nguồn | Thời điểm | Sự việc / hành vi | Kết quả, số liệu | Dùng cho |
|---|---|---|---|---|
| Ghi chú T5 | 05/2026 | Xuống tận nơi xử lý hàng thiếu | Bù trong 48 giờ, khách ký tiếp | Điểm mạnh |

Phân loại từng dòng ghi chú:
- **Dùng được**: có sự việc + hành vi + (tốt nhất) số liệu, thời điểm.
- **Thiếu bằng chứng**: chỉ là tính từ hay nhận định ("nhiệt tình", "có lúc nói thẳng") → không dùng; đưa vào danh sách cần bổ sung nếu quản lý muốn giữ ý này.
- **Loại bỏ**: phán xét tính cách, đời tư, đặc điểm được bảo vệ (xem `references/thien-kien-va-ngon-ngu.md`) → không đưa vào nhận xét, ghi vào mục 4 của báo cáo hiệu chuẩn.
- **Thuộc người khác**: ghi chú nhắc người khác → chỉ dùng cho đúng người đó.

Rà phân bố thời gian của bằng chứng: nếu toàn bộ nằm ở 2-3 tháng cuối, hỏi quản lý có ghi chú các quý trước không (thiên kiến gần).

### Bước 4. Viết nhận xét từng người

Điền `assets/mau-nhan-xet.md` (hoặc file trong `khung/` đã điền sẵn phần KPI). Làm **lần lượt từng người**, chỉ mở bảng bằng chứng của người đó. Kỹ thuật viết chi tiết ở `references/khung-nhan-xet-sbi-smart.md`.

1. **Tóm tắt kết quả** (2-3 câu): điểm KPI có trọng số, số chỉ tiêu đạt/vượt, thành tích nổi bật nhất, trọng tâm kỳ tới. Giữ nguyên bảng KPI do script tạo. "Bối cảnh cần lưu ý" ghi yếu tố khách quan (mới vào, chuyển vị trí, nghỉ theo chế độ - chỉ ghi trung tính) hoặc "Không có".
2. **3 điểm mạnh** theo SBI: Tình huống (thời điểm, việc gì) - Hành vi (làm gì, nhìn thấy được) - Tác động (có số liệu) - Nguồn bằng chứng. Ưu tiên hành vi tác động đến chỉ tiêu trọng số lớn và đóng góp cho nhóm.
3. **2 điểm cần cải thiện**: tiêu đề là hành vi mong muốn ("Nộp báo cáo tuần đúng hạn"), sau đó Hành vi quan sát được - Tác động - Gợi ý hành động (cụ thể, đo được) - Hỗ trợ từ quản lý (việc quản lý cam kết làm).
4. **Mục tiêu kỳ tới**: 2-4 mục tiêu SMART, mỗi mục có chỉ số đo, hạn `dd/mm/yyyy`, gắn với KPI hoặc điểm cần cải thiện. Con số chỉ tiêu năm sau chưa có thì ghi "quản lý chốt con số" và đưa vào mục 6. Thêm 1-2 câu định hướng phát triển (dựa trên nguyện vọng đã ghi nhận, nếu có).
5. **Xếp loại đề xuất**: mức gợi ý theo KPI, mức quản lý đề xuất, căn cứ; khác mức gợi ý thì bắt buộc ghi lý do có bằng chứng ở "Điều chỉnh ngoài KPI".
6. **Cần quản lý bổ sung / xác nhận**: liệt kê mọi chỗ `[CẦN BỔ SUNG]`, con số cần chốt; không có thì ghi "Không có".

| Nếu ... | Thì ... |
|---|---|
| Ghi chú chỉ đủ cho 1-2 điểm mạnh | Viết đủ phần có bằng chứng; điểm còn lại đặt tiêu đề "Chưa đủ bằng chứng" với các trường `[CẦN BỔ SUNG: ...]` |
| Có kết quả KPI nhưng không biết hành vi tạo ra kết quả | Ghi Tác động bằng số KPI, Hành vi = `[CẦN BỔ SUNG: cách làm cụ thể]` |
| Người KPI rất cao | Vẫn đủ 2 điểm cần cải thiện thật, thường là kỹ năng cho bước tiếp theo (giao việc, điều hành, kèm người) |
| Người KPI thấp | Vẫn tìm đủ 3 điểm mạnh thật; giọng thẳng thắn về khoảng cách chỉ tiêu, kèm kế hoạch cải thiện có mốc hằng tháng |
| Ghi chú có thông tin kỷ luật, vi phạm | Chỉ ghi khi có biên bản/quyết định; nêu sự việc và số hiệu văn bản, không bình luận |
| Bằng chứng là phản hồi của đồng nghiệp | Ghi nguồn chung theo bộ phận ("phản hồi 360 độ của kế toán"), không nêu tên người góp ý |

Văn phong: câu ngắn, chủ động, xưng hô thống nhất; khen bằng kết quả, góp ý bằng hành vi và hướng giải quyết; tránh "luôn luôn", "không bao giờ".

Ví dụ chuyển ghi chú thô thành nhận xét (trích từ `references/examples/`):

| Ghi chú của quản lý | Trong nhận xét |
|---|---|
| "Hơi ôm việc, T10 làm tới 9-10h tối 2 tuần cho báo giá thầu" | Điểm cần cải thiện "Phân công việc cho thành viên nhóm": hành vi tháng 10 + tác động + giao ít nhất 2 hạng mục/hồ sơ + quản lý rà bảng phân công 2 tuần/lần |
| "Lười, hay đi muộn, thái độ không tốt" | Bỏ nhãn; dùng dữ liệu: 35/50 báo cáo đúng hạn, chứng từ chậm 3-5 ngày, 14 lần đến muộn tháng 8-10 |
| "Kèm 2 bạn mới, Linh đạt 100% chỉ tiêu tháng thứ 3" | "Một nhân viên mới do chị kèm đạt 100% chỉ tiêu tháng ngay từ tháng thứ 3" (ẩn tên người khác) |
| "Viết lại kịch bản gọi, tỷ lệ hẹn tăng (chưa có số)" | Giữ hành vi; Tác động ghi `[CẦN BỔ SUNG: tỷ lệ hẹn gặp trước và sau]` |
| "Con gái nên khéo léo, dễ thương, khách quý" | Bỏ; thay bằng ví dụ giữ đơn 45 triệu VNĐ/tháng nhờ bảng 3 phương án |

**Xử lý hàng loạt (ví dụ 10 người).** Làm theo thứ tự điểm KPI giảm dần để dễ giữ chuẩn giữa các mức. Trong chat, trình bày 3-4 người mỗi lượt nếu nội dung dài, mỗi người tách bằng tiêu đề `# Nhận xét đánh giá cuối kỳ: Họ tên`; ghi tiến độ "Đã xong 4/10". Lưu mỗi người vào file riêng (tên theo Mã NV) để gửi riêng; file gộp chỉ dùng cho quản lý duyệt.

### Bước 5. Rà thiên kiến và bảo mật (từng người)

Đọc lại từng bản theo `references/thien-kien-va-ngon-ngu.md`:
- Câu nào là đánh giá con người thay vì hành vi → viết lại hoặc bỏ.
- Có từ mang màu giới ("dễ thương", "khéo léo", "mạnh mẽ", "cảm xúc") → thay bằng hành vi và kết quả.
- Có nhắc tên, số liệu của người khác → ẩn ("một nhân viên mới do chị kèm").
- Ví dụ có trải đều trong kỳ không.

### Bước 6. Hiệu chuẩn cả nhóm

1. Xếp danh sách theo điểm KPI giảm dần; kiểm tra mức đề xuất giảm dần tương ứng.
2. Đọc liền từng cặp có điểm KPI chênh dưới 3 điểm: giọng văn, độ dài, độ chi tiết có tương đương không; so cách viết cho nhân viên nam và nữ cùng mức.
3. Đối chiếu phân bố mức với quy định của công ty (nếu có). Không tự hạ/nâng mức để khớp tỷ lệ; nêu trong báo cáo để quản lý quyết định.
| Nếu ... | Thì ... |
|---|---|
| Người điểm thấp hơn lại được mức cao hơn | Kiểm tra lý do điều chỉnh có bằng chứng; không có thì đưa về mức gợi ý và hỏi quản lý |
| Hai người cùng mức nhưng một bản dài gấp rưỡi | Không viết dài thêm từ suy đoán; đánh dấu cần bổ sung cho bản ngắn |
| Điểm KPI sát ngưỡng (chênh dưới 1 điểm) | Nêu trong báo cáo hiệu chuẩn, giữ mức theo thang, để quản lý quyết |
| Cả nhóm dồn vào một mức | Ghi nhận xét về phân bố trong báo cáo; không tự dàn đều |

4. Soạn báo cáo hiệu chuẩn theo `assets/mau-bao-cao-hieu-chuan.md` (ví dụ: `references/examples/bao-cao-hieu-chuan-2026.md`), gồm cả danh sách nội dung đã loại khỏi nhận xét và lý do.

### Bước 7. Kiểm tra bằng script

Lưu các nhận xét ra file (mỗi người 1 file hoặc 1 file gộp, mỗi người bắt đầu bằng `# Nhận xét đánh giá cuối kỳ: Họ tên`) rồi chạy:

```bash
python scripts/check_review.py nhan_xet/*.md --kpi kpi.xlsx --scale thang.csv
```

Script kiểm tra: đủ 6 mục; không còn `{...}`; đúng 3 điểm mạnh (mỗi điểm có Tình huống/Hành vi/Tác động, Tác động có số liệu hoặc dấu cần bổ sung) và 2 điểm cần cải thiện (đủ 4 trường); mục tiêu có số và hạn; mức đề xuất khác mức gợi ý phải có lý do; từ ngữ cấm (tính cách, đời tư, đặc điểm được bảo vệ) và từ nên tránh; độ dài; ví dụ dồn cuối kỳ; nhắc tên người khác; điểm KPI ghi trong nhận xét khớp bảng KPI; cặp nhân viên điểm gần nhau mà khác mức, lệch độ dài hoặc lệch giọng.

| Kết quả | Xử lý |
|---|---|
| `LỖI` | Sửa và chạy lại đến khi ĐẠT |
| `CẢNH BÁO` từ ngữ | Thay bằng hành vi cụ thể; chỉ giữ nếu là tên riêng hoặc trích dẫn bắt buộc |
| `CẢNH BÁO` còn `[CẦN BỔ SUNG]` | Chấp nhận ở bản nháp; liệt kê cho quản lý |
| Bản cuối sau khi quản lý bổ sung | Chạy thêm `--final` (còn `[CẦN BỔ SUNG]` là lỗi) |

### Bước 8. Xuất Word (khi người dùng cần)

Mỗi người 1 file:

```bash
python scripts/md_to_docx.py khung/kd01_nguyen-thi-thu-ha.md -o KD01_Nguyen-Thi-Thu-Ha.docx
```

Một file gộp, mỗi người bắt đầu trang mới:

```bash
python scripts/md_to_docx.py nhan_xet_ca_nhom.md -o Nhan-xet-2026.docx --page-break
```

Báo cáo hiệu chuẩn nhiều cột nên dùng `--landscape`. Tên file Word theo Mã NV, không dấu, không chứa xếp loại (tránh lộ khi gửi nhầm).

### Bước 9. Bàn giao

Trả cho người dùng theo thứ tự:
1. **Việc quản lý cần làm trước** (đặt đầu tiên): danh sách `[CẦN BỔ SUNG]` theo người, con số cần chốt, nội dung đã loại vì thiên kiến/đời tư.
2. Bảng tổng hợp KPI và mức đề xuất cả nhóm.
3. Nhận xét từng người (hoặc đường dẫn file `.docx`).
4. Báo cáo hiệu chuẩn (ghi rõ: chỉ dành cho quản lý và Nhân sự).

Nếu người dùng hỏi thêm cách trao đổi với nhân viên, gợi ý buổi 1:1 khoảng 30-45 phút:

| Thời lượng | Nội dung |
|---|---|
| 5 phút | Mục đích buổi trao đổi; mời nhân viên tự nhận xét trước |
| 10 phút | Kết quả KPI và 3 điểm mạnh (đọc ví dụ cụ thể) |
| 10 phút | 2 điểm cần cải thiện: hành vi - tác động - hỏi ý kiến nhân viên về nguyên nhân |
| 10 phút | Thống nhất mục tiêu SMART và hỗ trợ từ quản lý |
| 5 phút | Mức xếp loại đề xuất, quy trình tiếp theo, lịch theo dõi |

Lời nhắc cuối: "Đây là bản nháp. Anh/chị đọc lại từng bản, bổ sung bằng chứng còn thiếu, thống nhất mức xếp loại với phòng Nhân sự theo quy chế đánh giá của công ty trước khi trao đổi với nhân viên. Mức xếp loại ảnh hưởng đến lương thưởng cần người có thẩm quyền duyệt."

## Xử lý tình huống đặc biệt

| Tình huống | Cách xử lý |
|---|---|
| Nhân viên mới vào giữa năm (ví dụ từ 01/06) | Kiểm tra chỉ tiêu đã tính theo số tháng làm việc chưa; ghi ở Bối cảnh; ví dụ chỉ lấy từ thời gian đã làm |
| Nghỉ thai sản, ốm đau dài ngày | Ghi trung tính "nghỉ theo chế độ từ tháng ... đến tháng ..."; chỉ tiêu phải tương ứng thời gian làm việc thực tế; không dùng thời gian nghỉ làm lý do hạ mức hay giảm giao việc |
| Quản lý ghi "lười", "thái độ", "già rồi", "con nhỏ" | Không đưa vào; tìm dữ liệu hành vi (chấm công, số lần trễ hạn, khiếu nại) để thay; báo quản lý trong báo cáo hiệu chuẩn |
| Hai người trùng tên | Dùng Mã NV trong tên file và tiêu đề; kiểm tra script không báo "một mã gắn với 2 tên" |
| KPI thấp do yếu tố khách quan (mất khách vì công ty tăng giá, đổi địa bàn) | Ghi ở Bối cảnh, không quy hết cho nhân viên; điều chỉnh mức chỉ khi quy chế cho phép và có lý do |
| Quản lý muốn nâng/hạ mức khác KPI | Được, nhưng phải ghi "Điều chỉnh ngoài KPI" có bằng chứng; nêu trong báo cáo hiệu chuẩn |
| Chuyển vị trí giữa năm (ví dụ từ kho sang kinh doanh) | Ghi ở Bối cảnh; mục tiêu kỳ tới gắn với năng lực của vị trí mới |
| Nhân viên sắp nghỉ việc hoặc đang thử việc | Hỏi quản lý có cần nhận xét đầy đủ không; thử việc thường theo mẫu đánh giá thử việc riêng |
| Ghi chú tiếng Anh hoặc lẫn tiếng Anh | Viết nhận xét tiếng Việt, giữ thuật ngữ KPI quen dùng trong công ty |
| Người dùng dán dữ liệu cả phòng vào tài khoản AI cá nhân | Nhắc đây là dữ liệu cá nhân của người lao động; khuyến nghị dùng tài khoản công ty cấp hoặc ẩn danh trước |

## Định dạng đầu ra

- Nhận xét từng người: đúng thứ tự 6 mục trong `assets/mau-nhan-xet.md`; mục không có nội dung ghi "Không có", không xoá mục.
- Báo cáo hiệu chuẩn: `assets/mau-bao-cao-hieu-chuan.md`.
- Số: dấu chấm phân cách hàng nghìn, dấu phẩy thập phân (9.600 triệu VNĐ; 115,8%). Ngày `dd/mm/yyyy`.
- Văn phong: tiếng Việt chuẩn mực, xây dựng, ngôi thứ ba với xưng hô thống nhất; mỗi ý 3-5 dòng; nhận xét mỗi người khoảng 1-2 trang A4.

## Tự kiểm tra trước khi bàn giao

- [ ] Điểm KPI và bảng KPI của từng người khớp kết quả `kpi_score.py`.
- [ ] Mỗi người đúng 3 điểm mạnh, 2 điểm cần cải thiện; mọi ví dụ có nguồn; không có ví dụ, con số, thời điểm tự nghĩ ra.
- [ ] Mọi chỗ thiếu bằng chứng có `[CẦN BỔ SUNG: ...]` và được liệt kê ở mục 6.
- [ ] Không còn từ phán xét tính cách, đời tư, đặc điểm được bảo vệ, từ mang màu giới.
- [ ] Không nhận xét nào nhắc tên hay số liệu của người khác.
- [ ] Mức đề xuất khác mức gợi ý đều có lý do; người điểm gần nhau được viết tương đương.
- [ ] `check_review.py` báo ĐẠT (bản nháp) hoặc ĐẠT với `--final` (bản phát hành).
- [ ] File Word mở được, mỗi người bắt đầu trang mới (nếu gộp).

## Tài nguyên

- `scripts/kpi_score.py`: đọc bảng KPI CSV/XLSX, tính % đạt từng chỉ tiêu (có chiều và trần), điểm có trọng số, mức gợi ý theo thang; xuất bảng tổng hợp và khung nhận xét từng người.
- `scripts/check_review.py`: kiểm tra nhận xét (đủ mục, 3 mạnh/2 cải thiện, SBI và số liệu, SMART, từ ngữ thiên kiến, bảo mật chéo, khớp KPI, nhất quán giữa các nhân viên).
- `scripts/md_to_docx.py`: chuyển markdown sang Word; `--page-break` để gộp nhiều người, mỗi người một trang mới.
- `assets/mau-nhan-xet.md`: mẫu nhận xét cố định cho một người.
- `assets/mau-bao-cao-hieu-chuan.md`: mẫu báo cáo hiệu chuẩn cả nhóm cho quản lý và Nhân sự.
- `assets/thang-xep-loai-mau.csv`: thang xếp loại ví dụ 5 mức, định dạng để thay bằng thang công ty.
- `references/khung-nhan-xet-sbi-smart.md`: SBI, STAR, SMART, cách chọn điểm mạnh/cải thiện, mẫu câu, bảng chuyển câu mơ hồ thành câu có bằng chứng.
- `references/thien-kien-va-ngon-ngu.md`: các loại thiên kiến, danh mục từ cấm/nên tránh và từ thay thế, kiểm tra nhất quán, bảo mật, lưu ý pháp lý.
- `references/tinh-kpi-va-xep-loai.md`: chuẩn bị bảng KPI, công thức, trần, thang xếp loại, khi nào điều chỉnh mức, lỗi dữ liệu hay gặp.
- `references/examples/kpi-phong-kinh-doanh-2026.csv`: ví dụ đầu vào - bảng KPI 10 nhân viên kinh doanh.
- `references/examples/ghi-chu-quan-ly-2026.md`: ví dụ đầu vào - ghi chú thô của quản lý (có cả câu thiên kiến cần loại).
- `references/examples/nhan-xet-mau-2026.md`: ví dụ đầu ra - nhận xét hoàn chỉnh 5 người đại diện (xuất sắc, 2 người cùng mức Tốt, Đạt có nghỉ theo chế độ, Cần cải thiện).
- `references/examples/bao-cao-hieu-chuan-2026.md`: ví dụ đầu ra - báo cáo hiệu chuẩn cả 10 người, nội dung đã loại và việc cần bổ sung.
