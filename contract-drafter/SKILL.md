---
name: "contract-drafter"
description: "Soạn khung hợp đồng theo bố cục chuẩn Việt Nam (Quốc hiệu, căn cứ, thông tin các bên, các Điều) từ thông tin thương mại: trọng tâm hợp đồng mua bán hàng hoá/nguyên liệu, hỗ trợ hợp đồng dịch vụ và hợp đồng nguyên tắc. Hỏi đủ dữ kiện (hàng hoá, quy cách, giá, giao hàng, nghiệm thu, bảo hành), phân tích phương án thanh toán theo vị thế, chọn điều khoản giao hàng trễ, hàng lỗi, phạt và bồi thường, bất khả kháng, chấm dứt, tranh chấp từ thư viện mẫu; đánh dấu chỗ cần pháp chế duyệt, kiểm tra số liệu và xuất file Word. Dùng khi người dùng nói ('soạn hợp đồng mua bán', 'soạn khung hợp đồng', 'làm hợp đồng mua nguyên liệu', 'thêm điều khoản giao hàng trễ, hàng lỗi', 'phân tích điều khoản thanh toán', 'soạn hợp đồng dịch vụ', 'hợp đồng nguyên tắc')."
---

# Contract Drafter (Soạn khung hợp đồng)

Biến ghi chú thương mại (báo giá, tin nhắn, biên bản đàm phán) thành **bản dự thảo hợp đồng** đúng bố cục Việt Nam, có điều khoản bảo vệ bên mình, số liệu khớp nhau, và chỉ rõ chỗ Pháp chế phải duyệt. Trọng tâm: hợp đồng mua bán hàng hoá/nguyên liệu; hỗ trợ hợp đồng dịch vụ và hợp đồng nguyên tắc (khung).

Kết quả là **bản dự thảo để Pháp chế duyệt**, không phải tư vấn pháp lý và không phải bản ký ngay.

**Nguyên tắc không được vi phạm**

1. **Không bịa dữ kiện thương mại.** Giá, số lượng, ngày, tên, mã số thuế, tài khoản chỉ lấy từ người dùng. Thiếu thì hỏi; người dùng muốn làm luôn thì ghi `[CẦN XÁC NHẬN: ...]` và liệt kê ở đầu kết quả.
2. **Không bịa luật.** Chỉ dẫn căn cứ có trong `references/kien-thuc-phap-ly.md`; luôn kèm câu "đối chiếu văn bản hiện hành, pháp chế duyệt". Mức phạt hợp đồng thương mại không vượt 8% giá trị phần nghĩa vụ bị vi phạm.
3. **Đứng đúng phía bên mình.** Xác định bên mình là bên mua hay bên bán trước khi chọn điều khoản; chọn sai phía thì mọi điều khoản bảo vệ đảo ngược.
4. **Số liệu phải khớp.** Bảng hàng hoá, tổng giá trị, lịch thanh toán, số bằng chữ, ngày tháng được kiểm tra bằng script trước khi bàn giao.
5. **Đánh dấu điểm pháp lý nhạy cảm** bằng `[PHÁP CHẾ DUYỆT: lý do]`: phạt, trần trách nhiệm, lãi chậm trả, bảo lãnh/L/C, bất khả kháng, chấm dứt, tranh chấp, thuế suất.

## Đầu vào chấp nhận

- Ghi chú dán trực tiếp: tin nhắn Zalo/email, ghi chú cuộc họp đàm phán, chỉ đạo của lãnh đạo.
- File `.docx`, `.txt`, `.md`, `.pdf` (đọc bằng công cụ có sẵn): báo giá, đơn đặt hàng, hợp đồng cũ với cùng đối tác, mẫu hợp đồng của công ty.
- Phiếu thông tin đã điền theo `assets/phieu-thong-tin-hop-dong.md`.

## Đầu ra

1. Bản dự thảo hợp đồng (Markdown trong chat) theo `assets/hop-dong-mua-ban-template.md`.
2. Bảng phân tích phương án thanh toán (2-3 phương án, khuyến nghị 1).
3. Ghi chú trình Pháp chế theo `assets/ghi-chu-gui-phap-che-template.md`.
4. File Word `.docx` của bản dự thảo (và ghi chú, nếu người dùng cần).

## Quy trình

### Bước 1. Xác định loại hợp đồng, bên mình và vị thế

Đọc toàn bộ thông tin người dùng gửi, xác định:

| Nếu thông tin cho thấy | Thì |
|---|---|
| Mua/bán hàng hoá, nguyên liệu, một hoặc vài lần giao, chốt tổng giá trị | Hợp đồng mua bán hàng hoá (`--loai mua-ban`) |
| Mua lặp lại nhiều đơn trong 6-12 tháng, giá theo bảng giá, chưa chốt tổng | Hợp đồng nguyên tắc (`--loai nguyen-tac`), xem mục 2.3 `references/bo-cuc-va-the-thuc.md` |
| Thuê làm một việc (vận chuyển, vệ sinh, bảo trì, phần mềm, tư vấn) | Hợp đồng dịch vụ (`--loai dich-vu`), xem mục 2.2 cùng file |
| Nhập khẩu / xuất khẩu | Mua bán quốc tế: thêm Incoterms 2020, chứng từ, đồng tiền, luật áp dụng (mục 10 `references/kien-thuc-phap-ly.md`) |
| Thuộc lĩnh vực có luật riêng (xây dựng, bảo hiểm, tín dụng, lao động, bất động sản) | Báo người dùng skill chỉ soạn khung; đánh dấu `[PHÁP CHẾ DUYỆT: luật chuyên ngành]` toàn bộ phần chế tài |

Vị thế đàm phán quyết định phương án điều khoản (bảng chọn ở đầu `references/thu-vien-dieu-khoan.md`):
- **Mạnh**: bên mình có nhiều lựa chọn thay thế, đơn hàng lớn với đối tác.
- **Ngang nhau**: quan hệ lâu dài, hai bên cần nhau.
- **Yếu**: đối tác độc quyền, hàng khan hiếm, bên mình là khách hàng nhỏ.

Quy ước: Bên A = bên mua / bên sử dụng dịch vụ; Bên B = bên bán / bên cung cấp. Người dùng muốn đảo thì làm theo và ghi rõ trong phần thông tin các bên.

### Bước 2. Thu thập dữ kiện thương mại (tối đa 1 lượt hỏi)

Đối chiếu thông tin đã có với danh sách trong `assets/phieu-thong-tin-hop-dong.md`. **Chỉ hỏi phần còn thiếu, gộp trong một lượt**, ưu tiên các mục ảnh hưởng tiền và chất lượng. Câu hỏi mẫu:

> Để soạn hợp đồng mua bán với {đối tác}, tôi cần thêm vài thông tin (trả lời ngắn từng dòng là được):
> 1. Bên mình là bên mua hay bên bán? Ngoài {đối tác} còn nhà cung cấp/khách hàng nào thay thế được không?
> 2. Quy cách hàng: các chỉ tiêu đo được (ví dụ độ ẩm, kích thước, chỉ số kỹ thuật) và dung sai số lượng cho phép?
> 3. Giá đã gồm VAT, vận chuyển, bốc xếp chưa? Thuế suất GTGT kế toán xác nhận là bao nhiêu?
> 4. Lịch giao hàng (ngày, số lô, số lượng mỗi lô) và địa điểm giao?
> 5. Đối tác đề nghị thanh toán thế nào, bên mình chấp nhận tối đa đến đâu? Có cần bảo lãnh ngân hàng không?
> 6. Trước đây đã gặp sự cố gì (giao trễ, hàng lỗi) và thiệt hại khoảng bao nhiêu?
> 7. Người ký hai bên (họ tên, chức vụ, có ký theo uỷ quyền không) và thông tin pháp lý của đối tác (tên đầy đủ, mã số thuế, địa chỉ, tài khoản)?
> 8. Muốn giải quyết tranh chấp ở toà án nơi nào hay trọng tài?

Quy tắc khi người dùng không trả lời hết:

| Nếu thiếu | Thì |
|---|---|
| Bên mình là bên nào | **Phải hỏi lại**, không đoán (ngoại lệ: người dùng ở phòng Thu mua → giả định bên mua và ghi rõ) |
| Quy cách kỹ thuật | Để chỗ điền là bảng chỉ tiêu trống có `[CẦN XÁC NHẬN: chỉ tiêu kỹ thuật]`; không tự đặt thông số |
| Thông tin pháp lý của đối tác | Giữ `{ten_ben_b}`, `{mst_b}`... và báo đây là lý do bản dự thảo chưa đạt kiểm tra |
| Thuế suất GTGT | Ghi theo người dùng nói + `[PHÁP CHẾ DUYỆT: Kế toán xác nhận thuế suất]` |
| Vị thế đàm phán | Dùng phương án cân bằng [CB] và nói rõ |
| Nơi giải quyết tranh chấp | Toà án nhân dân có thẩm quyền nơi bên mình đặt trụ sở |
| Người dùng nói "làm luôn" | Soạn ngay, liệt kê mọi giả định ở đầu kết quả dưới tiêu đề "Giả định đang dùng" |

### Bước 3. Phân tích phương án thanh toán

1. Xác định đề nghị của đối tác và giới hạn của bên mình.
2. Đọc `references/phuong-an-thanh-toan.md`, chọn 2-3 phương án khả thi theo bảng quyết định đúng vị thế (bên mua / bên bán).
3. Tính lịch thanh toán của phương án khuyến nghị:

```bash
python scripts/payment_schedule.py --tong 4217400000 \
  --dot "Tạm ứng trong 05 ngày làm việc kể từ ngày ký:20:truoc" \
  --dot "Lô 1: trong 30 ngày sau nghiệm thu và nhận đủ hồ sơ:20:sau" \
  --dot "Lô 2: điều kiện như đợt 2:20:sau" --dot "Lô 3: điều kiện như đợt 2:20:sau" \
  --dot "Lô 4: điều kiện như đợt 2:20:sau"
```

Cách đọc kết quả: bảng Markdown dán thẳng vào khoản 4.2 (số tiền đã có "bằng chữ", đợt cuối nhận phần chênh do làm tròn); phần "Phân tích dòng tiền" cho biết bao nhiêu tiền bên mua trả trước khi nhận hàng và bao nhiêu bên bán giao trước rồi mới thu, kèm gợi ý bảo lãnh. Tổng tỷ lệ khác 100% thì script báo LỖI (mã thoát 1).

Đọc riêng một số thành chữ: `python scripts/payment_schedule.py --doc-so 1054350000`.

4. Trình bày bảng so sánh phương án (mẫu ở mục 4 của `references/phuong-an-thanh-toan.md`), nêu phương án khuyến nghị và phương án lùi khi đối tác không đồng ý.

| Nếu | Thì |
|---|---|
| Bên mình là bên mua và đối tác đòi trả trước trên 30% | Khuyến nghị tạm ứng có bảo lãnh hoàn tạm ứng, hoặc đổi trả trước lấy giá/phạt giao trễ tốt hơn |
| Hàng phải kiểm phòng thí nghiệm mới biết đạt | Mốc thanh toán tính từ ngày nghiệm thu chất lượng, không từ ngày giao |
| Bên mình là bên bán, khách hàng mới | Tạm ứng tối thiểu 30% hoặc bảo lãnh thanh toán/L/C cho phần trả sau |
| Nhập khẩu từ đối tác mới | L/C kèm chứng thư giám định độc lập; đánh dấu `[PHÁP CHẾ DUYỆT: điều kiện L/C]` |
| Người dùng gọi là "đặt cọc" nhưng ý là trả trước một phần giá | Giải thích khác biệt (BLDS 2015 Điều 328) và dùng đúng từ "tạm ứng" trừ khi người dùng thật sự muốn đặt cọc |

### Bước 4. Chọn điều khoản theo vị thế

Với từng nhóm trong `references/thu-vien-dieu-khoan.md` (giao hàng trễ, chuyển rủi ro, nghiệm thu, hàng lỗi - bảo hành, phạt - bồi thường - trần trách nhiệm, thanh toán, bất khả kháng, chấm dứt, tranh chấp, bảo mật, điều chỉnh giá):

1. Chọn phương án [MUA] / [CB] / [BÁN] theo bảng chọn ở đầu file.
2. Thay `{...}` bằng con số phù hợp với dữ kiện (ví dụ thời gian đổi hàng phải ngắn hơn khoảng cách giữa hai lô giao).
3. Gắn điều khoản với **sự cố người dùng từng gặp**: đã từng bị giao trễ gây dừng máy → thêm quyền mua thay thế và bồi thường chi phí dừng máy; từng bị hàng ẩm → thêm chỉ tiêu độ ẩm, mẫu lưu niêm phong, thời hạn khiếu nại khuyết tật ẩn.
4. Luôn có câu nền về quan hệ phạt - bồi thường (Luật Thương mại 2005 Điều 307) và câu trần phạt 8%.

Quy tắc quyết định:

| Nếu | Thì |
|---|---|
| Người dùng muốn phạt trên 8% (ví dụ "phạt 10% giá trị hợp đồng") | Giải thích ngưỡng 8% giá trị phần nghĩa vụ bị vi phạm; đề xuất 8% + bồi thường thiệt hại thực tế; nếu vẫn muốn giữ thì để nguyên câu, đánh dấu `[PHÁP CHẾ DUYỆT: vượt ngưỡng 8%]` và chạy kiểm tra với `--max-phat` theo hướng dẫn pháp chế |
| Phạt theo ngày | Luôn kèm "tổng mức phạt không vượt quá 8% giá trị phần ... bị vi phạm" |
| Bên mình là bên bán | Dùng thư viện theo chiều ngược: giới hạn trách nhiệm, thời hạn khiếu nại ngắn, quyền tạm ngừng giao khi bị chậm trả |
| Vị thế yếu | Giữ phương án [MUA]/[BÁN] chỉ cho 2-3 điểm sống còn (chất lượng, thanh toán), còn lại [CB] để dễ được chấp nhận |
| Hàng là máy móc, thiết bị | Thêm bảo hành (thời hạn, thời gian phản hồi, thời gian khắc phục, thiết bị thay thế) |

### Bước 5. Soạn bản dự thảo

1. Điền `assets/hop-dong-mua-ban-template.md` theo thứ tự: Quốc hiệu - tiêu ngữ - tên - số - căn cứ - ngày, nơi ký - thông tin hai bên - 14 Điều - phần ký. Hợp đồng dịch vụ / nguyên tắc: giữ phần đầu và phần ký, thay các Điều theo mục 2.2 / 2.3 của `references/bo-cuc-va-the-thuc.md`.
2. Bảng hàng hoá: Thành tiền = Số lượng × Đơn giá; dòng Cộng tiền hàng, Thuế GTGT, Tổng cộng. Tổng cộng nhắc lại ở Điều Giá trị kèm "(Bằng chữ: ...)".
3. Áp dụng văn phong ở mục 3 `references/bo-cuc-va-the-thuc.md`: "phải" cho nghĩa vụ, thời hạn có mốc bắt đầu, tiêu chí đo được, thuật ngữ nhất quán, tham chiếu chính xác "khoản 9.2 Điều 9".
4. Mục không áp dụng: ghi "Không có" hoặc xoá khoản con, **không xoá Điều bắt buộc**.
5. Dòng phụ đề dưới số hợp đồng: "(Bản dự thảo ngày dd/mm/yyyy - chưa có giá trị ký kết cho đến khi Pháp chế duyệt)".

### Bước 6. Đánh dấu điểm cần duyệt

- Đặt `[PHÁP CHẾ DUYỆT: lý do]` ngay cuối khoản liên quan, theo danh sách mục 11 `references/kien-thuc-phap-ly.md`.
- Đặt `[CẦN XÁC NHẬN: ...]` cho dữ kiện người soạn tự giả định.
- Không đánh dấu tràn lan: điều khoản tiêu chuẩn (thông báo, số bản) không cần.

### Bước 7. Kiểm tra bằng script

Lưu bản dự thảo ra file `.md` rồi chạy:

```bash
python scripts/check_contract.py hop_dong.md --loai mua-ban --max-phat 8
```

Script kiểm tra: Quốc hiệu, tiêu ngữ, số hợp đồng, căn cứ, thông tin hai bên, phần ký; đủ Điều bắt buộc theo loại; số Điều liên tục; tham chiếu "Điều x" tồn tại; không còn `{chỗ_điền}`; mức phạt không vượt ngưỡng và phạt theo ngày có trần; ngày tồn tại; số bằng số khớp bằng chữ; bảng hàng hoá tính đúng (Số lượng × Đơn giá, Cộng, Thuế GTGT, Tổng cộng); tỷ lệ các đợt thanh toán đủ 100%; đếm điểm `[PHÁP CHẾ DUYỆT]`.

Cách đọc kết quả:

| Kết quả | Việc làm |
|---|---|
| `LỖI: Thiếu Điều bắt buộc` | Bổ sung Điều, đánh lại số và sửa mọi tham chiếu |
| `LỖI: Còn ... chỗ điền` | Điền dữ liệu; nếu chưa có thì hỏi người dùng, không bịa |
| `LỖI: Mức phạt ... vượt ngưỡng` | Sửa về ngưỡng, hoặc giữ theo yêu cầu người dùng + đánh dấu pháp chế + ghi lý do trong ghi chú trình |
| `LỖI: Số tiền ... không khớp bằng chữ` | Sinh lại bằng chữ bằng `payment_schedule.py --doc-so` |
| `LỖI: Bảng hàng hoá ...` | Tính lại, kiểm tra cả Điều Giá trị và lịch thanh toán |
| `CẢNH BÁO` | Xem từng cảnh báo; cảnh báo giữ lại phải giải thích trong ghi chú trình Pháp chế |

Sửa đến khi **ĐẠT**. Sau đó tự đọc lại một lượt theo checklist ở mục "Tự kiểm tra trước khi bàn giao".

### Bước 8. Xuất Word và ghi chú trình Pháp chế

```bash
python scripts/md_to_docx.py hop_dong.md -o HD_045-2026_MP-DT_du-thao.docx --center-top 4
```

`--center-top 4` căn giữa Quốc hiệu, tiêu ngữ, tên hợp đồng và số hợp đồng. Font mặc định Times New Roman 13. Đặt tên file: `HD_{số}_{đối tác}_du-thao.docx`, không dấu, không khoảng trắng.

Điền `assets/ghi-chu-gui-phap-che-template.md`: thông tin hợp đồng, điều kiện thương mại chính, bảng phân tích thanh toán, danh sách điểm `[PHÁP CHẾ DUYỆT]` kèm lý do, giả định còn lại, kết quả script. Xuất Word nếu người dùng cần gửi kèm.

## Ví dụ rút gọn: từ ghi chú đến điều khoản

Ghi chú của phòng Thu mua (đầy đủ ở `references/examples/dau-vao-ghi-chu-thu-mua.md`) và cách skill chuyển thành điều khoản:

| Ghi chú người dùng | Quyết định khi soạn | Vị trí trong hợp đồng mẫu |
|---|---|---|
| "Mình là bên mua, thị trường còn 2-3 nhà cung cấp khác" | Vị thế mạnh → phương án [MUA] cho giao trễ, hàng lỗi; [CB] cho bất khả kháng, tranh chấp | Toàn bộ |
| "NCC cũ giao trễ 9 ngày, dừng 2 line, mất khoảng 180 triệu" | Thời hạn giao là điều khoản cơ bản; phạt 0,5%/ngày tối đa 8%; chậm quá 10 ngày được huỷ và mua thay thế; bồi thường chi phí dừng máy | Khoản 5.1, 5.5, 9.2, 9.3 |
| "Có lần hàng ẩm, phải huỷ 3 tấn thành phẩm" | Chỉ tiêu độ ẩm đo được; mẫu lưu niêm phong; khiếu nại khuyết tật ẩn 06 tháng; bồi thường thành phẩm phải huỷ | Khoản 2.1, 6.1, 7.4, 9.3 |
| "Đại Thành đòi cọc 30%, sếp chốt tối đa 20%" | Tạm ứng 20% (không gọi là cọc), khấu trừ đều 4 lô; phương án lùi: 30% kèm bảo lãnh hoàn tạm ứng | Khoản 4.2, 4.4; ghi chú trình |
| "Trả từng lô trong 30 ngày sau khi nhận hàng + hồ sơ" | Mốc tính từ nghiệm thu và đủ hồ sơ; liệt kê hồ sơ; không bị coi là chậm trả khi thiếu hồ sơ | Khoản 4.2, 4.3 |
| "VAT kế toán nói 10%, để kế toán check lại" | Ghi 10% và đánh dấu Kế toán xác nhận | Khoản 1.3 |
| "Tranh chấp thì kiện ở toà Bình Dương" | Thương lượng 30 ngày rồi Toà án có thẩm quyền tại tỉnh Bình Dương | Điều 13 |
| Người ký bên đối tác có giấy uỷ quyền | Ghi số, ngày giấy uỷ quyền trong phần thông tin Bên B | Phần đầu |

## Xử lý tình huống đặc biệt

| Tình huống | Cách xử lý |
|---|---|
| Đối tác gửi sẵn mẫu hợp đồng của họ | Không soạn lại từ đầu; đề nghị người dùng dùng skill rà soát hợp đồng. Nếu người dùng vẫn muốn soạn mẫu của bên mình để đàm phán: soạn bình thường, ghi chú các điểm khác mẫu đối tác |
| Chỉ có báo giá và vài dòng tin nhắn, cần ký trong ngày | Soạn ngay với phương án [CB], liệt kê giả định ở đầu; ưu tiên hỏi 3 điểm: bên mình là bên nào, quy cách đo được, thanh toán |
| Nhập khẩu, đối tác nước ngoài, cần song ngữ | Soạn bản tiếng Việt trước, thêm Incoterms 2020, đồng tiền, luật áp dụng; ghi "bản tiếng Việt/tiếng Anh ưu tiên khi có khác biệt"; đánh dấu pháp chế cho trọng tài, luật áp dụng, L/C. Dịch sang tiếng Anh bằng công cụ dịch có sẵn sau khi bản tiếng Việt đạt kiểm tra |
| Giá theo USD nhưng thanh toán VNĐ | Ghi rõ tỷ giá (bán ra của ngân hàng nào, ngày nào), ai chịu chênh lệch tỷ giá; `[PHÁP CHẾ DUYỆT: thanh toán ngoại tệ]` |
| Người ký không phải người đại diện theo pháp luật | Ghi số, ngày giấy uỷ quyền trong phần thông tin bên đó; nhắc người dùng xin bản sao giấy uỷ quyền và kiểm tra phạm vi, thời hạn uỷ quyền |
| Hộ kinh doanh / cá nhân bán hàng (không phải doanh nghiệp) | Thông tin bên đó dùng họ tên, số CCCD, địa chỉ; nhắc kế toán về chứng từ thay hoá đơn; `[PHÁP CHẾ DUYỆT: chủ thể không phải thương nhân]` |
| Người dùng yêu cầu điều khoản rất bất lợi cho đối tác (phạt 20%, không giới hạn) | Soạn phương án hợp lệ gần nhất, giải thích rủi ro bị vô hiệu hoặc đối tác từ chối; giữ yêu cầu gốc nếu người dùng nhất quyết, kèm đánh dấu pháp chế |
| Đơn hàng nhỏ, lặp lại hằng tháng | Đề xuất hợp đồng nguyên tắc + đơn đặt hàng thay vì ký nhiều hợp đồng mua bán |
| Hàng hoá thuộc diện quản lý chuyên ngành (hoá chất, thực phẩm, thiết bị y tế) | Thêm nghĩa vụ cung cấp giấy phép, công bố, kiểm tra chuyên ngành; đánh dấu pháp chế; không tự liệt kê văn bản chuyên ngành khi chưa chắc |

## Định dạng đầu ra

- Hợp đồng: đúng thứ tự và tiêu đề trong `assets/hop-dong-mua-ban-template.md`; Điều là tiêu đề cấp 2 dạng `## Điều N. Tên điều`; khoản đánh số `N.1.`, điểm `(a)`.
- Tiền: `4.217.400.000 đồng (Bằng chữ: Bốn tỷ hai trăm mười bảy triệu bốn trăm nghìn đồng)`; ngày: `dd/mm/yyyy`; số ngày viết 2 chữ số: `05 ngày làm việc`.
- Văn phong: trang trọng, câu ngắn, chủ ngữ rõ ("Bên B phải..."), không dùng từ mơ hồ ("sớm nhất", "hợp lý" không kèm tiêu chí).
- Trong chat, trình bày theo thứ tự: (1) Giả định đang dùng và việc cần xác nhận, (2) Phân tích thanh toán, (3) Bản dự thảo, (4) Ghi chú trình Pháp chế, (5) Kết quả kiểm tra.

## Tự kiểm tra trước khi bàn giao

- [ ] `scripts/check_contract.py` báo ĐẠT; cảnh báo còn lại đã giải thích.
- [ ] Bên A/Bên B đúng vai trò; tên công ty viết giống nhau ở phần thông tin, các Điều và phần ký.
- [ ] Mỗi sự cố người dùng từng gặp đều có điều khoản xử lý tương ứng.
- [ ] Thời hạn hợp lý với nhau: thời gian đổi hàng ngắn hơn khoảng cách giữa hai lô; hạn thanh toán tính sau nghiệm thu; hạn khiếu nại không ngắn hơn thời gian kiểm tra.
- [ ] Có quyền chấm dứt cho bên mình khi đối tác vi phạm nghiêm trọng, có quyết toán tạm ứng khi chấm dứt.
- [ ] Bất khả kháng có danh sách loại trừ (biến động giá, thiếu vốn, nhà cung cấp của một bên vi phạm).
- [ ] Mọi điểm trong mục 11 `references/kien-thuc-phap-ly.md` có mặt trong hợp đồng đều có `[PHÁP CHẾ DUYỆT]`.
- [ ] Không còn `[CẦN XÁC NHẬN]` chưa được liệt kê ở đầu kết quả.
- [ ] File Word mở được, Quốc hiệu và tên hợp đồng căn giữa, bảng hiển thị đủ cột.

## Khi người dùng sửa sau bản đầu

| Nếu người dùng | Thì |
|---|---|
| Đổi số lượng, đơn giá, số lô | Tính lại bảng hàng hoá, Điều Giá trị, chạy lại `payment_schedule.py`, sửa bằng chữ, chạy lại `check_contract.py` |
| Thêm hoặc bỏ một Điều | Đánh lại số Điều, rà mọi tham chiếu "khoản x.y Điều x" (script báo tham chiếu tới Điều không tồn tại) |
| Đối tác phản hồi muốn đổi điều khoản | Đề xuất phương án lùi trong thư viện ([MUA] → [CB]), giải thích bên mình mất gì; điều khoản sống còn (chất lượng, mốc thanh toán) không lùi khi chưa hỏi người dùng |
| Pháp chế trả lại góp ý | Sửa theo góp ý, xoá ký hiệu `[PHÁP CHẾ DUYỆT]` ở điểm đã duyệt, giữ ở điểm chưa duyệt |

## Bàn giao

Trả cho người dùng:
1. Danh sách **Giả định đang dùng / cần xác nhận** (đặt đầu tiên).
2. Bảng phân tích phương án thanh toán và khuyến nghị.
3. Bản dự thảo hợp đồng (Markdown) và file `.docx`.
4. Ghi chú trình Pháp chế (Markdown, `.docx` nếu cần).
5. Kết quả chạy `check_contract.py`.

Lời nhắc bắt buộc ở cuối: "Đây là bản dự thảo phục vụ đàm phán. Các căn cứ pháp luật cần đối chiếu văn bản hiện hành; Pháp chế/người có thẩm quyền phải duyệt toàn bộ hợp đồng, đặc biệt các điểm đánh dấu [PHÁP CHẾ DUYỆT], trước khi gửi đối tác hoặc ký."

Ví dụ hoàn chỉnh để đối chiếu: đầu vào `references/examples/dau-vao-ghi-chu-thu-mua.md` → hợp đồng `references/examples/hop-dong-mua-ban-hat-nhua.md` → ghi chú trình `references/examples/ghi-chu-gui-phap-che-hat-nhua.md`.

## Tài nguyên

- `assets/hop-dong-mua-ban-template.md`: mẫu hợp đồng mua bán hàng hoá đủ 14 Điều với `{chỗ_điền}`.
- `assets/phieu-thong-tin-hop-dong.md`: phiếu dữ kiện cần thu thập trước khi soạn (các bên, hàng hoá, giao hàng, thanh toán, chế tài).
- `assets/ghi-chu-gui-phap-che-template.md`: mẫu ghi chú trình Pháp chế duyệt.
- `references/bo-cuc-va-the-thuc.md`: bố cục chuẩn, danh sách Điều cho hợp đồng mua bán / dịch vụ / nguyên tắc, văn phong, ký hiệu, lỗi hay gặp.
- `references/thu-vien-dieu-khoan.md`: thư viện điều khoản mẫu theo vị thế bên mua / cân bằng / bên bán và bảng chọn phương án.
- `references/phuong-an-thanh-toan.md`: so sánh phương án thanh toán (trả trước, trả sau, tạm ứng, bảo lãnh, L/C, nhờ thu), quy tắc chọn theo vị thế.
- `references/kien-thuc-phap-ly.md`: căn cứ pháp lý nền (phạt 8%, bồi thường, lãi chậm trả, bất khả kháng, đặt cọc, thời hạn khiếu nại, Incoterms) và danh sách điểm bắt buộc pháp chế duyệt.
- `references/examples/dau-vao-ghi-chu-thu-mua.md`: ví dụ đầu vào thô của phòng Thu mua.
- `references/examples/hop-dong-mua-ban-hat-nhua.md`: ví dụ hợp đồng hoàn chỉnh (đạt kiểm tra).
- `references/examples/ghi-chu-gui-phap-che-hat-nhua.md`: ví dụ ghi chú trình Pháp chế kèm phân tích thanh toán.
- `scripts/payment_schedule.py`: lập lịch thanh toán theo đợt, đọc số tiền thành chữ, phân tích rủi ro dòng tiền.
- `scripts/check_contract.py`: kiểm tra bản dự thảo (Điều bắt buộc, chỗ điền, mức phạt, ngày, số tiền bằng chữ, bảng hàng hoá, lịch thanh toán, tham chiếu).
- `scripts/md_to_docx.py`: chuyển Markdown sang Word (thêm tuỳ chọn `--center-top` để căn giữa phần đầu hợp đồng).
