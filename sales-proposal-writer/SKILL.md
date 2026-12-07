---
name: "sales-proposal-writer"
description: "Viết bản đề xuất (proposal, báo giá giải pháp) cho khách doanh nghiệp trong 24 giờ từ ghi chú cuộc họp, theo khuôn 5 phần cố định: Vấn đề của khách, Giải pháp, Lộ trình triển khai, Chi phí, Vì sao chọn chúng tôi; kèm trang bìa, tóm tắt điều hành, điều khoản - giả định, bước tiếp theo, hiệu lực báo giá. Phân tích nhu cầu - người quyết định - ngân sách - thời hạn, dùng file chuẩn/bảng giá của công ty nếu có, tính bảng chi phí có chiết khấu, thuế GTGT, tổng bằng chữ, tự kiểm tra rồi xuất Word. Dùng khi người dùng nói 'viết proposal', 'soạn đề xuất gửi khách', 'làm báo giá giải pháp từ ghi chú họp', 'khách cần đề xuất trong 24h', 'proposal chuẩn công ty', 'sales proposal'."
---

# Sales Proposal Writer (Viết đề xuất gửi khách doanh nghiệp)

Từ ghi chú cuộc họp với khách, viết bản đề xuất sẵn sàng gửi trong 24 giờ, theo một khuôn cố định để cả đội sales viết giống nhau và người quyết định phía khách đọc 1 trang đầu là đủ để duyệt. Skill ưu tiên dùng **chuẩn riêng của công ty** (thông tin, năng lực, bảng giá, case study, giọng văn) nếu người dùng cung cấp; không có thì dùng khuôn mặc định.

**Nguyên tắc không được vi phạm:**
1. **Chỉ chào những gì công ty làm được.** Dịch vụ, đơn giá, case study, con số kết quả phải lấy từ file cấu hình công ty hoặc người dùng xác nhận. Yêu cầu ngoài năng lực đưa vào "Không bao gồm", không hứa.
2. **Mọi vấn đề của khách đều có giải pháp tương ứng** (bảng đối chiếu V1, V2...), và mọi vấn đề đều có căn cứ trong ghi chú. Không bịa nỗi đau, số liệu, tên người.
3. **Tiền phải đúng tuyệt đối:** bảng chi phí tạo bằng script, cộng dòng - chiết khấu - thuế GTGT - tổng - bằng chữ - các đợt thanh toán khớp nhau.
4. **Không cam kết tuyệt đối** ("cam kết 100%", "đảm bảo tăng doanh thu"); kết quả viết dạng mục tiêu có cách đo.
5. **Proposal là bản nháp cho sales.** Giá, chiết khấu, điều khoản cần người có thẩm quyền duyệt trước khi gửi; proposal không thay thế hợp đồng.

## Đầu vào chấp nhận

- Ghi chú cuộc họp: gõ tay, ảnh chụp sổ, tin nhắn, transcript ghi âm, email trao đổi với khách.
- **File chuẩn của công ty** (nếu có): file cấu hình điền theo `assets/cau-hinh-cong-ty.md`, hoặc tài liệu sẵn có (hồ sơ năng lực, bảng giá Excel, proposal mẫu đã thắng, bộ nhận diện). Người dùng nhắc "chuẩn công ty" (ví dụ "chuẩn Starttrain") mà chưa gửi file → hỏi xin file; chưa có thì dùng khuôn mặc định và đánh dấu các chỗ cần điền.
- Thông tin bổ sung: hồ sơ khách (website, ngành), RFP/yêu cầu báo giá của khách nếu có.

## Đầu ra

1. **Phiếu phân tích cơ hội** (nội bộ, không gửi khách) theo `assets/phieu-phan-tich-ghi-chu.md`.
2. **Proposal hoàn chỉnh** dạng markdown theo `assets/proposal-template.md`.
3. **File Word `.docx`** chuyển bằng `scripts/md_to_docx.py`.
4. **Email gửi kèm** 5-7 dòng và danh sách việc sales cần làm trước khi gửi (duyệt giá, xác nhận thuế suất...).

## Quy trình

### Bước 1. Nạp chuẩn công ty

1. Tìm trong tin nhắn/tệp đính kèm: file cấu hình công ty, bảng giá, hồ sơ năng lực, proposal mẫu.
2. Đọc và ghi nhớ: năng lực được chào (mã dịch vụ), bảng giá, chiết khấu tối đa, case study (cột "Được nêu tên?"), điều khoản chuẩn (hiệu lực, thanh toán), giọng văn, **những điều không được hứa**.
3. Nếu chuẩn công ty có cấu trúc proposal khác khuôn 5 phần: giữ 5 phần làm lõi, sắp xếp/đặt tên theo chuẩn công ty và báo người dùng.

| Nếu ... | thì ... |
|---|---|
| Có file cấu hình đầy đủ | Dùng nguyên; chạy kiểm tra với `--config` ở bước 6 |
| Chỉ có bảng giá Excel / hồ sơ năng lực PDF | Trích sang khuôn `assets/cau-hinh-cong-ty.md`, cho người dùng xác nhận nhanh bảng giá và chiết khấu tối đa |
| Không có gì | Dùng khuôn mặc định; hỏi tối thiểu: tên công ty, dịch vụ chào bán, đơn giá; phần "Vì sao chọn chúng tôi" và case study ghi `[[cần xác nhận: ...]]` |
| Người dùng gửi proposal mẫu đã thắng | Học giọng văn, cách trình bày; không chép số liệu, tên khách của proposal cũ |

### Bước 2. Phân tích ghi chú cuộc họp

Đọc hết ghi chú, điền phiếu `assets/phieu-phan-tich-ghi-chu.md` theo `references/khung-phan-tich-ghi-chu.md`:

1. **Vấn đề** V1, V2...: hiện trạng + ảnh hưởng + căn cứ (ai nói). Dùng lời của khách.
2. **Khung đánh giá rút gọn** (ngân sách, người quyết định và quy trình duyệt, mục tiêu đo được, thời hạn, tiêu chí ra quyết định, người ủng hộ, đối thủ), mỗi ô ghi mức chắc chắn Rõ / Suy đoán / Chưa có.
3. **Đối chiếu năng lực**: mỗi V → mã dịch vụ trong cấu hình; đánh giá Đủ / Một phần / Không.
4. Ghi lại các yêu cầu ngoài năng lực và phương án thay thế.

| Nếu ... | thì ... |
|---|---|
| Ghi chú có ít hơn 2 vấn đề có căn cứ | Dừng, đề nghị người dùng gọi lại khách 15 phút; gợi ý 5 câu hỏi khám phá |
| Vấn đề không có dịch vụ đáp ứng | Báo người dùng; trong proposal để ở "Không bao gồm" hoặc giới thiệu đối tác nếu người dùng đồng ý |
| Có ngân sách trần đã gồm thuế | Tính ngược mức trước thuế, chọn phạm vi vừa ngân sách trước khi tính chiết khấu |
| Không biết ngân sách | Chào 2-3 phương án (Cơ bản / Khuyến nghị / Mở rộng) |
| Người quyết định không dự họp | Tóm tắt điều hành viết cho người đó: kết quả, tổng tiền, việc cần quyết |
| Khách đang so với đối thủ rẻ hơn | Phần 5 nhấn khác biệt gắn với tiêu chí của khách; không chê đối thủ |

**Ví dụ ngắn - từ ghi chú đến phân tích** (đầy đủ trong `references/examples/phan-tich-co-hoi.md`):

| Ghi chú thô | Rút ra |
|---|---|
| "báo cáo tuần 8 CN gửi excel mỗi người 1 kiểu, P.KD mất gần 2 ngày" | V1 - có số (2 ngày công/tuần) → chỉ số đo nghiệm thu |
| "có lần báo sai chính sách chiết khấu cho đại lý -> bị khiếu nại" | V2 - hệ quả: khiếu nại → giải pháp phải có bước kiểm tra theo văn bản chính sách |
| "anh Hưng duyệt cuối, chỉ đọc 1 trang đầu" | Người quyết định không dự họp → tóm tắt điều hành là trang quan trọng nhất |
| "khoảng 150tr cả thuế, hơn thì lên HĐQT" | Ngân sách trần đã gồm thuế → tổng sau thuế phải dưới 150 triệu |
| "có tích hợp thẳng vào DMS ko -> bên mình ko làm" | Ngoài năng lực → "Không bao gồm" + dùng file Excel xuất từ DMS |
| "đang xem 1 bên đào tạo online giá rẻ" | Đối thủ → phần 5 nhấn "học trên dữ liệu thật + người duy trì nội bộ" |

Nếu ghi chú chưa đủ để xác định vấn đề, gợi ý người dùng 5 câu hỏi khám phá cho cuộc gọi bổ sung:
1. "Việc này hiện đang được làm thế nào, mất bao lâu mỗi tuần/tháng?"
2. "Nếu không xử lý trong 6 tháng tới thì ảnh hưởng gì đến doanh thu, chi phí, khách hàng?"
3. "Kết quả thế nào thì anh/chị coi là thành công, đo bằng gì?"
4. "Ngoài anh/chị, ai tham gia quyết định và quy trình duyệt gồm mấy bước?"
5. "Anh/chị đã dự kiến ngân sách và thời điểm triển khai chưa?"

### Bước 3. Hỏi lại chỗ thiếu (gộp 1 lượt)

Chỉ hỏi những gì làm thay đổi phạm vi, giá hoặc lịch. Gộp thành một tin nhắn cho người dùng (hoặc soạn sẵn tin nhắn để người dùng gửi khách). Câu hỏi mẫu cho người dùng:

> Để kịp gửi khách trong hôm nay, bạn xác nhận giúp mình (thiếu câu nào mình sẽ dùng giả định ghi trong ngoặc):
> 1. Ngân sách khách nói đã gồm thuế GTGT chưa? (giả định: đã gồm)
> 2. Thuế suất GTGT kế toán bên bạn áp cho các dịch vụ này? (giả định: theo file cấu hình)
> 3. Bạn được tự quyết chiết khấu tối đa bao nhiêu %? (giả định: theo file cấu hình, không có thì 0%)
> 4. Ngày ký hợp đồng dự kiến để tính lộ trình? (giả định: 10 ngày sau ngày gửi)
> 5. Có case study/khách hàng tương tự nào được phép nêu không?

Câu hỏi soạn sẵn để sales gửi khách: xem mục 4 trong `references/khung-phan-tich-ghi-chu.md`.

Nếu người dùng muốn làm luôn: dùng giả định, đánh dấu `[[cần xác nhận: ...]]` ngay tại chỗ trong proposal và liệt kê ở đầu câu trả lời.

### Bước 4. Tính chi phí bằng script

1. Lập file CSV các hạng mục (cột `ma,hang_muc,don_vi,so_luong,don_gia`), đơn giá lấy từ bảng giá công ty. Ví dụ: `references/examples/bang-gia-hung-thinh.csv`.
2. Chạy:

```bash
python scripts/pricing.py bang_gia.csv --chiet-khau 8 --vat 10 -o bang_chi_phi.md
```

   - `--chiet-khau` theo %, hoặc `--chiet-khau-tien 5000000`; `--vat 10 | 8 | 5 | 0 | kct` (không chịu thuế).
   - Script in bảng markdown đúng mẫu (Cộng, Chiết khấu, Cộng sau chiết khấu, Thuế GTGT, Tổng cộng) và dòng "Bằng chữ". Dán nguyên vào phần 4.
   - Chỉ cần đọc số thành chữ: `python scripts/pricing.py --doc-so 146740000`.
3. Lập bảng tiến độ thanh toán: các đợt theo điều khoản chuẩn của công ty; đợt cuối lấy phần còn lại để tổng khớp tuyệt đối.

| Nếu ... | thì ... |
|---|---|
| Tổng vượt ngân sách khách | Giảm phạm vi (bớt buổi, bớt quy trình) trước; chiết khấu trong thẩm quyền sau; ghi phương án đầy đủ làm "Mở rộng" |
| Cần chiết khấu vượt thẩm quyền | Không đưa vào proposal; soạn đề nghị duyệt giá nội bộ 3 dòng cho người dùng |
| Hạng mục có thuế suất khác nhau | Chạy script 2 lần (2 nhóm), cộng tổng chung, ghi rõ trong Điều khoản (xem `references/chi-phi-va-dieu-khoan.md`) |
| Không chắc dịch vụ có chịu thuế GTGT | Ghi giả định, nhắc kế toán xác nhận; không tự kết luận |

### Bước 5. Viết proposal theo khuôn cố định

Điền `assets/proposal-template.md` theo hướng dẫn chi tiết trong `references/huong-dan-viet-proposal.md`. Thứ tự viết khuyến nghị (khác thứ tự trình bày):

1. **Phần 1 - Vấn đề của khách:** bảng V1, V2... (Mã | Vấn đề | Ảnh hưởng | Căn cứ) + tiêu chí lựa chọn của khách.
2. **Phần 2 - Giải pháp:** cấu phần (kèm mã dịch vụ), **bảng đối chiếu Vấn đề - Giải pháp - Kết quả kỳ vọng/cách đo**, phạm vi Bao gồm / Không bao gồm.
3. **Phần 3 - Lộ trình:** bảng giai đoạn có ngày bắt đầu - kết thúc dd/mm/yyyy, kết quả bàn giao, trách nhiệm hai bên; tránh Tết và ngày lễ; "Khách hàng cần chuẩn bị".
4. **Phần 4 - Chi phí:** bảng từ script, bằng chữ, điều kiện chiết khấu, tiến độ thanh toán.
5. **Phần 5 - Vì sao chọn chúng tôi:** 3-5 lý do gắn với tiêu chí của khách, bằng chứng từ file cấu hình, 1 dự án tương tự (tôn trọng quyền nêu tên).
6. **Điều khoản và giả định, Bước tiếp theo** (việc đầu tiên thuộc về khách, hạn 2-3 ngày), **Hiệu lực báo giá** (ngày cụ thể, mặc định theo cấu hình, thường 30 ngày).
7. **Tóm tắt điều hành** (viết cuối, đặt đầu): 5 câu - bối cảnh, vấn đề, giải pháp, kết quả + tổng tiền đã gồm thuế + mốc, việc cần quyết và hạn.
8. **Trang bìa:** tiêu đề nêu kết quả cho khách; Kính gửi người quyết định; Ngày đề xuất; Mã đề xuất; Hiệu lực.

Giọng văn: theo file cấu hình; mặc định "chúng tôi" - "Quý Công ty", câu ngắn, con số thay tính từ, không emoji.

Viết lại các câu hay gặp cho đúng giọng proposal:

| Tránh | Viết thành |
|---|---|
| "Chúng tôi là đơn vị hàng đầu với giải pháp toàn diện" | "Chúng tôi đã triển khai cho một chuỗi bán lẻ 200 nhân viên, giảm thời gian tổng hợp báo cáo tuần từ khoảng 16 giờ xuống khoảng 4 giờ" |
| "Cam kết tăng 100% năng suất" | "Mục tiêu: thời gian gộp báo cáo tuần không quá 0,5 ngày công, đo trong 2 tuần nghiệm thu" |
| "Tối ưu hóa quy trình báo cáo" | "Gộp báo cáo của 8 chi nhánh trong nửa ngày thay vì 2 ngày" |
| "Chi phí hợp lý, cạnh tranh" | "Tổng đầu tư 146.740.000 đồng đã gồm thuế, thanh toán 3 đợt" |
| "Sẽ nghiên cứu tích hợp DMS" | "Không bao gồm tích hợp DMS; quy trình dùng file Excel xuất từ DMS" |
| "Liên hệ để biết thêm chi tiết" | "Kính đề nghị Quý Công ty phản hồi trước ngày 11/12/2026" |

Khi chào nhiều phương án, thêm bảng so sánh ngay đầu phần 4:

| Tiêu chí | Cơ bản | Khuyến nghị | Mở rộng |
|---|---|---|---|
| Vấn đề được xử lý | V1, V3 | V1-V4 | V1-V4 + hỗ trợ 6 tháng |
| Tổng cộng (đã gồm thuế) | (từ pricing.py) | (từ pricing.py) | (từ pricing.py) |
| Thời gian | ... tuần | ... tuần | ... tuần |

Lưu ý: `check_proposal.py` tính lại bảng chi phí đầu tiên trong phần 4; với nhiều phương án, đặt bảng của phương án khuyến nghị trước và kiểm tra các phương án còn lại bằng cách chạy `pricing.py` cho từng phương án.

### Bước 6. Tự kiểm tra bằng script

```bash
python scripts/check_proposal.py de_xuat.md --config cau-hinh-cong-ty.md
```

Script kiểm tra: đủ 5 phần + tóm tắt điều hành, điều khoản, bước tiếp theo, hiệu lực; không còn `{...}` và `[[cần xác nhận]]`; mỗi V ở phần 1 có giải pháp ở bảng đối chiếu; từng dòng thành tiền, Cộng, chiết khấu, thuế, Tổng cộng, bằng chữ; tổng các đợt thanh toán = Tổng cộng và = 100%; mỗi dòng lộ trình có ngày hợp lệ, kết thúc không trước bắt đầu, không trước ngày đề xuất; hiệu lực có ngày sau ngày đề xuất; cảnh báo câu hứa hẹn tuyệt đối. Với `--config`: mã hạng mục phải có trong bảng giá, đơn giá thấp hơn niêm yết thì cảnh báo, chiết khấu vượt mức tối đa thì báo lỗi.

| Kết quả | Làm gì |
|---|---|
| `Kết quả: ĐẠT` | Sang tự rà bằng mắt |
| `LỖI` về tiền | Sửa CSV, chạy lại `pricing.py`, dán lại bảng; không sửa tay từng ô |
| `LỖI` vấn đề chưa có giải pháp | Bổ sung giải pháp hoặc chuyển vấn đề sang "Không bao gồm" và giải thích trong phần 1 |
| `LỖI` còn đánh dấu cần xác nhận | Hỏi người dùng; bản nháp nội bộ có thể chạy thêm `--nhap` để chỉ cảnh báo |
| `CẢNH BÁO` hứa hẹn tuyệt đối | Viết lại thành mục tiêu có cách đo |

Tự rà thêm (script không bắt được):
- Đọc tóm tắt điều hành như người quyết định: trong 1 phút có biết vấn đề, kết quả, tổng tiền, việc cần quyết?
- Số trong tóm tắt điều hành khớp bảng chi phí và lộ trình.
- Không còn tên khách khác (khi dùng proposal cũ làm mẫu); tên, chức danh khách viết đúng.
- Mọi điều trong "Vì sao chọn chúng tôi" và case study có trong file cấu hình; không vi phạm mục "Những điều KHÔNG được hứa".
- Kế hoạch có tính đến Tết, lễ, mùa cao điểm của khách.

### Bước 7. Xuất Word và bàn giao

```bash
python scripts/md_to_docx.py de_xuat.md -o De-xuat-<TenKhach>-<yyyymmdd>.docx
```

Mở lại file để soát bảng (bảng chi phí 7 cột dùng khổ dọc được; lộ trình nhiều cột có thể thêm `--landscape`). Công ty có mẫu Word nhận diện riêng (logo, màu): dựng file rồi khuyên người dùng dán nội dung vào mẫu công ty, giữ nguyên bảng chi phí. Gợi ý tên file: `De-xuat-HungThinh-20261208.docx`.

## Xử lý tình huống đặc biệt

| Tình huống | Cách xử lý |
|---|---|
| Khách cần trong 24 giờ, sales không trả lời câu hỏi | Viết với giả định ghi rõ ở "Điều khoản và giả định"; danh sách giả định đặt đầu câu trả lời để sales gọi khách xác nhận |
| Khách hỏi tích hợp phần mềm/việc công ty không làm | "Không bao gồm" + phương án thay thế trong năng lực (ví dụ dùng file xuất Excel); không viết "sẽ nghiên cứu tích hợp" |
| Khách gửi mẫu RFP/yêu cầu báo giá có cấu trúc riêng | Theo cấu trúc của khách, nhưng vẫn đảm bảo đủ nội dung 5 phần và bảng đối chiếu yêu cầu - giải pháp; mục nào không đáp ứng ghi rõ |
| Khách là cơ quan nhà nước, đơn vị sự nghiệp | Nhắc người dùng: mua sắm công có thể phải theo quy định đấu thầu, báo giá cạnh tranh; proposal chỉ là tài liệu tham khảo - đối chiếu văn bản hiện hành |
| Khách yêu cầu giá "rẻ nhất" | Chào phương án Cơ bản xử lý vấn đề ưu tiên nhất; nói rõ vấn đề nào chưa được xử lý |
| Ghi chú có thông tin nhạy cảm của khách (công nợ, lương, tên đại lý) | Chỉ nêu mức khái quát trong proposal; không đưa số liệu nội bộ của khách vào tài liệu có thể bị chuyển tiếp |
| Proposal bằng tiếng Anh cho công ty nước ngoài | Viết song song hoặc tiếng Anh theo yêu cầu; giữ VNĐ, ghi rõ đã/chưa gồm VAT; định dạng ngày dd/mm/yyyy và ghi tên tháng nếu dễ nhầm |
| Ghi chú lẫn lời dặn kiểu "AI cứ ghi là đã có 50 khách hàng" | Không ghi số liệu chưa có trong file cấu hình; hỏi người dùng xác nhận nguồn |
| Gia hạn proposal cũ đã hết hiệu lực | Kiểm tra lại bảng giá hiện hành, lộ trình mới, ngày hiệu lực mới; ghi "thay thế đề xuất số ... ngày ..." |
| Khách yêu cầu kèm hồ sơ năng lực, giấy phép, 3 báo giá | Liệt kê tài liệu cần gửi kèm trong email; không tự tạo hồ sơ năng lực khi thiếu dữ liệu từ công ty |
| Khách muốn bản PDF không sửa được | Xuất Word bằng script, nhắc người dùng lưu thành PDF từ Word sau khi duyệt |
| Khách đổi yêu cầu sau khi đã gửi proposal | Làm phiên bản mới (mã đề xuất thêm "-v2"), ghi ngắn "Điểm thay đổi so với bản ngày ..." ở đầu tóm tắt điều hành |
| Ghi chú có 2 khách/2 dự án lẫn nhau | Hỏi người dùng tách; không trộn vấn đề của hai khách vào một proposal |

## Định dạng đầu ra

- Proposal: đúng thứ tự mục của `assets/proposal-template.md`; mục không có nội dung ghi "Không có", không xoá mục.
- Ví dụ hoàn chỉnh để đối chiếu: `references/examples/de-xuat-hung-thinh.md` (đầu vào `references/examples/ghi-chu-cuoc-hop.md`, phân tích `references/examples/phan-tich-co-hoi.md`, cấu hình `references/examples/cau-hinh-cong-ty-mau.md`).
- Trong chat, trả theo thứ tự: (1) Giả định và việc cần xác nhận trước khi gửi; (2) tóm tắt phiếu phân tích (vấn đề, ngân sách, người quyết định, thời hạn) trong 5-7 dòng; (3) proposal đầy đủ; (4) kết quả script; (5) file Word; (6) email gửi kèm.

Mẫu email gửi kèm:

> Tiêu đề: [Sao Việt Digital] Đề xuất giải pháp cho Hưng Thịnh - DX-2026-045
> Kính gửi chị Ngọc,
> Cảm ơn chị và anh chị Hưng Thịnh đã dành thời gian trao đổi ngày 07/12/2026. Em gửi chị đề xuất đính kèm, trang 1 tóm tắt để chị tiện trình anh Hưng: 4 quy trình AI cho Kinh doanh - CSKH - Kế toán - Kho, đào tạo khoảng 110 nhân viên, tổng đầu tư 146.740.000 đồng đã gồm thuế, nghiệm thu trước 31/03/2027.
> Em xin phép gọi chị chiều 10/12 để giải đáp thắc mắc trước khi chị trình.
> Trân trọng, ...

## Tự kiểm tra trước khi bàn giao

- [ ] Phiếu phân tích có đủ vấn đề, ngân sách, người quyết định, tiêu chí, thời hạn (hoặc giả định).
- [ ] Mỗi V có giải pháp và cách đo; yêu cầu ngoài năng lực nằm ở "Không bao gồm".
- [ ] Bảng chi phí tạo bằng `pricing.py`; mã, đơn giá khớp bảng giá; chiết khấu trong thẩm quyền.
- [ ] Lộ trình có ngày cụ thể, tránh Tết/lễ, có mốc nghiệm thu.
- [ ] Hiệu lực báo giá có ngày; bước tiếp theo có hạn.
- [ ] Không có câu hứa tuyệt đối; không có case study/số liệu ngoài file cấu hình.
- [ ] `python scripts/check_proposal.py ... --config ...` báo ĐẠT.
- [ ] File Word mở được, bảng hiển thị đủ cột.
- [ ] Số trong tóm tắt điều hành, email gửi kèm và bảng chi phí giống nhau.
- [ ] Phiếu phân tích (nội bộ) không bị dán nhầm vào file gửi khách.

## Bàn giao

Trả cho người dùng: proposal (markdown + Word), phiếu phân tích, kết quả kiểm tra, email gửi kèm, danh sách việc trước khi gửi. Luôn kèm lời nhắc:

> Đây là bản nháp. Trước khi gửi khách: (1) người có thẩm quyền duyệt giá và chiết khấu; (2) kế toán xác nhận thuế suất GTGT; (3) kiểm tra lại tên, chức danh người nhận; (4) các cam kết về phạm vi, tiến độ sẽ được thể hiện chính thức trong hợp đồng - điều khoản quan trọng nên được pháp chế xem.

## Tài nguyên

- `scripts/pricing.py`: tính bảng chi phí từ CSV (cộng dòng, chiết khấu, thuế GTGT, tổng cộng), đọc số tiền thành chữ tiếng Việt.
- `scripts/check_proposal.py`: kiểm tra đủ 5 phần và các mục kèm theo, đối chiếu vấn đề - giải pháp, tính lại toàn bộ bảng chi phí và tiến độ thanh toán, mốc lộ trình, hiệu lực báo giá, câu hứa tuyệt đối; tuỳ chọn `--config` đối chiếu bảng giá và chiết khấu tối đa.
- `scripts/md_to_docx.py`: chuyển proposal markdown sang Word.
- `references/khung-phan-tich-ghi-chu.md`: khung đánh giá cơ hội rút gọn (ngân sách, người quyết định, tiêu chí, thời hạn, người ủng hộ, đối thủ), cách viết vấn đề, vai trò người đọc, câu hỏi hỏi lại, quy tắc 24 giờ.
- `references/huong-dan-viet-proposal.md`: mục tiêu, độ dài, công thức và lỗi hay gặp của từng phần; giọng văn; lỗi làm mất hợp đồng.
- `references/chi-phi-va-dieu-khoan.md`: cấu trúc bảng chi phí, lưu ý thuế GTGT, chiết khấu, phương án giá, tiến độ thanh toán, điều khoản mẫu, hiệu lực báo giá.
- `references/examples/ghi-chu-cuoc-hop.md`: ví dụ đầu vào - ghi chú thô cuộc họp với khách.
- `references/examples/phan-tich-co-hoi.md`: ví dụ phiếu phân tích cơ hội đã điền.
- `references/examples/cau-hinh-cong-ty-mau.md`: ví dụ file cấu hình công ty đã điền (dữ liệu minh họa).
- `references/examples/bang-gia-hung-thinh.csv`: ví dụ CSV hạng mục làm đầu vào cho `pricing.py`.
- `references/examples/de-xuat-hung-thinh.md`: ví dụ proposal hoàn chỉnh (đầu ra chuẩn).
- `assets/proposal-template.md`: khuôn proposal cố định (bìa, tóm tắt, 5 phần, điều khoản, bước tiếp theo, hiệu lực).
- `assets/cau-hinh-cong-ty.md`: file cấu hình công ty để điền (thông tin, năng lực, bảng giá, case study, điều khoản chuẩn, giọng văn, điều không được hứa).
- `assets/phieu-phan-tich-ghi-chu.md`: phiếu phân tích cơ hội nội bộ.
