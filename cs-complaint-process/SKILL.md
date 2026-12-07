---
name: "cs-complaint-process"
description: "Xây quy trình xử lý khiếu nại khách hàng theo khuôn cố định: kênh tiếp nhận, một chủ ticket xuyên suốt, phân loại mức P1-P4, ai nhận, SLA phản hồi đầu và thời hạn giải quyết theo mức, ma trận leo thang (khi nào chuyển lên ai), quyền hạn đền bù theo cấp, mẫu câu phản hồi từng giai đoạn, đóng ticket và khảo sát hài lòng, phân tích nguyên nhân gốc định kỳ, KPI, sơ đồ; kiểm tra bằng script và xuất Word. Dùng khi người dùng nói 'khiếu nại chuyển qua lại nhiều người', 'vẽ quy trình xử lý khiếu nại', 'ai nhận, bao lâu phải trả lời, khi nào chuyển lên quản lý', 'quy trình CSKH', 'SLA khiếu nại', 'quy định đền bù cho khách', 'báo cáo khiếu nại tháng'."
---

# CS Complaint Process (Quy trình xử lý khiếu nại khách hàng)

Biến cách xử lý khiếu nại "ai trực thì người đó lo" thành một quy trình chuẩn: khách được trả lời đúng hạn, mỗi khiếu nại có một người theo đến cùng, ai cũng biết khi nào phải chuyển lên ai và được đền bù tới đâu. Đầu ra là văn bản quy trình theo mẫu cố định, đọc 5 phút là làm được, kèm số liệu để cải tiến hằng tháng. Mặc định tiếng Việt.

**Nguyên tắc không được vi phạm**

- **Một khiếu nại, một chủ ticket.** Quy trình nào cũng phải có nguyên tắc chủ ticket; không thiết kế bước nào mà khách phải tự liên hệ bộ phận khác hay kể lại từ đầu.
- **Không bịa con số của doanh nghiệp.** SLA, hạn mức đền bù, ngưỡng P1 mà người dùng chưa nêu thì đề xuất từ bảng tham khảo, ghi rõ "đề xuất" và đưa vào mục Cần xác nhận.
- **An toàn của khách luôn là P1**, tính giờ lịch, có người trực khẩn cấp.
- **Hạn mức đền bù và nội dung bồi thường phải do người có thẩm quyền duyệt.** Căn cứ pháp lý chỉ nêu khi chắc chắn và luôn kèm "đối chiếu văn bản hiện hành".
- **Mọi vai trò xuất hiện trong quy trình phải có trong bảng RACI**, mỗi hoạt động đúng một người chịu trách nhiệm cuối cùng (A).

## Đầu vào chấp nhận

- Mô tả hiện trạng bằng lời, ghi chú gạch đầu dòng, tin nhắn than phiền của quản lý (kiểu "khách chửi trên fanpage, không ai nhận").
- Quy trình, chính sách đổi trả, bảo hành, sơ đồ tổ chức đang có (dán chữ, `.docx`, `.pdf`, ảnh chụp).
- Nhật ký khiếu nại dạng bảng (Google Sheet, Excel, `.csv`) để đo hiện trạng và phân tích nguyên nhân.
- Transcript cuộc họp bàn về khiếu nại, ghi âm sếp hướng dẫn xử lý một ca.

## Đầu ra

1. Văn bản **quy trình xử lý khiếu nại** (markdown trong chat) theo mẫu `assets/quy-trinh-khieu-nai-template.md`, đủ 18 mục.
2. File **.docx** để in, ký duyệt, phát hành khi người dùng cần.
3. Tuỳ nhu cầu: phiếu tiếp nhận khiếu nại, mẫu nhật ký ticket, báo cáo SLA/KPI và Pareto nguyên nhân từ dữ liệu thật, mẫu báo cáo phân tích nguyên nhân gốc tháng.

Bản đồ mục của văn bản đầu ra và bước tạo ra nó:

| Mục trong văn bản | Tạo ở bước |
|---|---|
| Thông tin văn bản, 1. Mục đích, 2. Phạm vi, 3. Định nghĩa | Bước 1, 4 |
| 4. Nguyên tắc (có nguyên tắc chủ ticket) | Bước 2 |
| 5. RACI, 6. Kênh tiếp nhận | Bước 3 |
| 7. Phân loại mức độ và SLA | Bước 4 |
| 8. Các bước xử lý, 11. Sơ đồ | Bước 5 |
| 9. Ma trận leo thang, 10. Quyền hạn đền bù | Bước 6 |
| 12. Mẫu phản hồi | Bước 7 |
| 13. Đóng ticket và khảo sát, 14. Phân tích nguyên nhân gốc, 15. KPI | Bước 8 |
| 16. Biểu mẫu, 17. Lịch sử phiên bản, 18. Cần xác nhận | Bước 9 |

## Quy trình

### Bước 1. Thu thập hiện trạng (tối đa 1 lượt hỏi)

Đọc hết những gì người dùng đưa, đánh dấu thông tin đã có. Chỉ hỏi phần còn thiếu, gộp trong **một** lượt, tối đa 7 câu:

| Thông tin | Câu hỏi mẫu | Dùng cho |
|---|---|---|
| Loại hình, quy mô | "Bên anh/chị bán gì, khoảng bao nhiêu đơn và bao nhiêu khiếu nại mỗi ngày (ngày thường, ngày sale)?" | Chọn bảng SLA tham khảo, số người trực |
| Kênh | "Khách đang phàn nàn qua những kênh nào: hotline, Zalo OA, fanpage, email, sàn TMĐT, cửa hàng?" | Mục 6 |
| Con người | "Đội CSKH có mấy người, làm ca mấy giờ; trên đó là ai; bộ phận nào hay phải phối hợp (kho, kỹ thuật, kế toán)?" | RACI, ma trận leo thang |
| Giờ làm việc | "SLA tính theo giờ hành chính mấy giờ, những ngày nào? Ngoài giờ có ai trực ca khẩn cấp không?" | Mục 3, 7 |
| Hạn mức | "Nhân viên, trưởng nhóm, quản lý được tự quyết đền bù tối đa bao nhiêu tiền? Trên mức đó ai duyệt?" | Mục 10 |
| Chính sách | "Chính sách đổi trả, bảo hành hiện tại thế nào (số ngày, điều kiện)?" | Từ chối có lý do, đền bù |
| Phê duyệt | "Ai sẽ phê duyệt và là chủ quy trình này?" | Đầu văn bản, lịch sử phiên bản |

Câu mở đầu gợi ý: "Để quy trình dùng được ngay, em cần thêm vài thông tin. Anh/chị trả lời ngắn từng ý, ý nào chưa có cứ ghi 'chưa có', em sẽ đề xuất."

| Nếu | Thì |
|---|---|
| Người dùng muốn làm luôn, không trả lời | Dùng bảng tham khảo trong `references/phan-loai-va-sla.md` và `references/leo-thang-va-den-bu.md`, ghi từng giả định vào mục 18 Cần xác nhận |
| Người dùng gửi nhật ký khiếu nại | Chạy `scripts/sla_report.py` (Bước 8) ngay để có số liệu hiện trạng trước khi đặt SLA |
| Doanh nghiệp rất nhỏ (1-2 người làm mọi việc) | Gộp vai trò: chủ shop là Quản lý; vẫn giữ ít nhất 2 vai trò trong RACI và 3 mức độ |
| Có nhiều chi nhánh, nhiều đội | Hỏi thêm: mỗi chi nhánh tự xử lý hay đổ về một đội CSKH trung tâm |
| Người dùng chỉ cần một phần (ví dụ chỉ ma trận leo thang) | Làm phần đó theo đúng mục tương ứng của mẫu, nhắc phần còn thiếu để hoàn thiện sau |

### Bước 2. Chẩn đoán chỗ khiếu nại bị "chuyền bóng"

Trước khi viết quy trình mới, lập bảng hiện trạng ngắn để người dùng thấy vì sao cần thay đổi:

| Điểm gãy | Biểu hiện trong ghi chú | Mục của quy trình sẽ xử lý |
|---|---|---|
| ... | ... | ... |

Đối chiếu với danh sách nguyên nhân thường gặp ở mục 1 của `references/leo-thang-va-den-bu.md`: không có nơi ghi nhận chung, không có người chịu trách nhiệm cuối, cấp trên không có hạn phản hồi, mỗi người đền bù một kiểu, bàn giao bằng miệng, dừng SLA sai khi chờ nội bộ.

Tìm thêm **bước bị ngầm hiểu**: ai tạo ticket khi khách đến cửa hàng, ai nhận hàng hoàn và báo lại, ai hoàn tiền và trong bao lâu, ai trả lời bình luận công khai, ai phát ngôn khi có khủng hoảng. Bước nào ghi chú không nói thì đưa vào Cần xác nhận, không tự gán người.

### Bước 3. Vai trò, RACI và kênh tiếp nhận

1. Liệt kê vai trò (dùng **tên vai trò**, không dùng tên người): ví dụ CSKH tuyến 1, Trưởng nhóm CSKH, Quản lý CSKH, Trưởng kho, Kế toán, Giám đốc vận hành.
2. Lập bảng RACI cho các hoạt động chính: tiếp nhận, phân loại, xác minh, quyết định phương án, xử lý P1, duyệt đền bù lớn, hoàn tiền, đóng ticket, phân tích nguyên nhân gốc.
3. Mỗi dòng **đúng một A**, ít nhất một R. Người A ở dòng "Tiếp nhận" thường là trưởng nhóm; người A ở dòng "Xử lý P1" là quản lý.
4. Lập bảng kênh tiếp nhận: kênh, giờ tiếp nhận, người trực, cách tạo ticket. Mọi kênh phải đổ về **một nơi ghi nhận** (bảng tính chung hoặc phần mềm ticket).

| Nếu | Thì |
|---|---|
| Doanh nghiệp chưa có phần mềm ticket | Dùng Google Sheet theo cột của `assets/nhat-ky-ticket-template.csv` + `assets/phieu-tiep-nhan-khieu-nai.md`; mã ticket dạng KN-yymmdd-STT |
| Có cửa hàng/showroom | Nhân viên cửa hàng điền phiếu tiếp nhận, chuyển CSKH tạo ticket trong thời hạn ngắn (ví dụ 30 phút); cửa hàng không tự hứa đền bù ngoài hạn mức |
| Có bình luận công khai trên fanpage | Thêm dòng kênh riêng: trả lời công khai 1-2 câu, mời nhắn riêng, tạo ticket |
| Bán trên sàn TMĐT | Ghi "thời hạn của sàn áp dụng nếu ngắn hơn"; đề nghị người dùng kiểm tra quy định hiện hành trong trang quản lý người bán, không tự ghi con số của sàn |
| Một người kiêm nhiều vai trò | Vẫn tách cột vai trò trong RACI; ghi chú "do cùng một người đảm nhiệm" ở mục 3 |

### Bước 4. Phân loại mức độ và SLA

1. Dùng ma trận **tác động × độ lan** trong `references/phan-loai-va-sla.md` để viết tiêu chí từng mức P1-P4, mỗi mức 2-3 ví dụ lấy từ chính sản phẩm của doanh nghiệp.
2. P1 luôn gồm: an toàn tính mạng, sức khoẻ, tài sản; lộ thông tin cá nhân; khủng hoảng mạng xã hội; báo chí, cơ quan nhà nước, khách doạ kiện.
3. Mỗi mức có đủ 4 ô: **phản hồi đầu, thời hạn giải quyết, người chịu trách nhiệm, điều kiện leo thang**.
4. Ghi thời gian bằng số + đơn vị rõ ràng: "30 phút (giờ lịch)", "2 giờ làm việc", "3 ngày làm việc". Không ghi "sớm nhất có thể", "trong ngày".
5. Kiểm tra hợp lý: phản hồi đầu ngắn hơn thời hạn giải quyết; P1 ≤ P2 ≤ P3 ≤ P4; tổng thời gian các bước nội bộ (kho kiểm hàng, kế toán hoàn tiền) không vượt thời hạn giải quyết.
6. Viết quy tắc nâng/hạ mức và quy tắc tạm dừng đồng hồ SLA (chỉ dừng khi chờ khách).

| Nếu | Thì |
|---|---|
| Không có ai trực ngoài giờ | Không cam kết P1 theo giờ lịch; ghi tin nhắn tự động hướng dẫn an toàn + số điện thoại khẩn cấp, và đưa việc bố trí trực vào Cần xác nhận |
| Người dùng muốn SLA rất ngắn cho mọi mức | Hỏi lại nhân lực; đề xuất SLA đạt được ≥ 90% thời gian rồi rút ngắn dần theo số liệu |
| Bộ phận hỗ trợ cần lâu hơn thời hạn giải quyết | Đặt thời hạn nội bộ cho bộ phận đó trong bảng các bước, hoặc nới thời hạn của mức; không để quy trình hứa điều không làm được |
| Khách doanh nghiệp có hợp đồng ghi SLA riêng | SLA hợp đồng ưu tiên; thêm dòng ghi chú ở mục 7 |

### Bước 5. Các bước xử lý, điểm quyết định và sơ đồ

1. Dựng bảng các bước theo chuỗi chuẩn: tiếp nhận và tạo ticket → kiểm tra trùng, phân loại → phản hồi đầu → (P1: báo khẩn cấp) → xác minh → chọn phương án trong hạn mức hoặc leo thang → gửi phương án, xác nhận khách đồng ý → thực hiện (đổi hàng, hoàn tiền) → xác nhận, đóng ticket, khảo sát → phân tích định kỳ.
2. Mỗi bước có: việc (bắt đầu bằng động từ), **người làm** (vai trò trong RACI), **thời gian tối đa**, công cụ/biểu mẫu, **kết quả đầu ra** kiểm tra được.
3. Ghi các **điểm quyết định** thành câu "Nếu ... thì ...": P1 hay không; lỗi do công ty hay không; trong hạn mức hay không; khách đồng ý hay không; khách liên hệ lại trong thời hạn mở lại.
4. Vẽ sơ đồ Mermaid `flowchart TD`, nhóm các nút theo người làm bằng `subgraph` (kiểu làn bơi), nút quyết định dạng `{...}`, nhãn nhánh "Có/Không". Đánh số nút trùng số bước trong bảng để đối chiếu.

| Nếu | Thì |
|---|---|
| Quy trình hơn 12 bước | Gộp bước nhỏ cùng người làm; chuyển chi tiết sang biểu mẫu |
| Có bước do đối tác ngoài làm (vận chuyển, hãng bảo hành) | Vẫn để chủ ticket là người làm bước "theo dõi và báo khách"; đối tác chỉ ghi ở cột công cụ/ghi chú |
| Sơ đồ quá rối | Tách sơ đồ chính (luồng thường) và sơ đồ phụ cho P1 |

### Bước 6. Ma trận leo thang và quyền hạn đền bù

1. Ma trận leo thang cần đủ **4 loại kích hoạt**: theo thời gian, theo mức độ, theo yêu cầu khách, theo số tiền. Mỗi dòng: điều kiện đo được, chuyển từ ai, chuyển lên ai, người nhận phải phản hồi trong bao lâu, kênh báo.
2. Ghi **hồ sơ bắt buộc khi leo thang** (mẫu trong mục 4 của `references/leo-thang-va-den-bu.md`) để không ai chuyển lên chỉ một câu "anh xem giúp".
3. Bảng quyền hạn đền bù: cấp, vai trò, hạn mức tối đa mỗi ticket (VNĐ, tăng dần), hình thức được phép. Nói rõ đổi trả, bảo hành đúng chính sách không tính vào hạn mức.
4. Dòng cuối thường là "Trên X đ" cho cấp cao nhất.

| Nếu | Thì |
|---|---|
| Người dùng chưa có hạn mức | Gợi ý theo bảng quy mô ở mục 5.1 của `references/leo-thang-va-den-bu.md`, ghi "ví dụ, cần duyệt" và đưa vào Cần xác nhận |
| Có bồi thường thiệt hại tài sản, sức khoẻ | Chỉ cấp cao nhất quyết, có văn bản thoả thuận; nhắc đối chiếu Luật Bảo vệ quyền lợi người tiêu dùng 2023, Bộ luật Dân sự 2015 và văn bản hiện hành, cần pháp chế hoặc giám đốc duyệt |
| Leo thang vượt cấp được yêu cầu cho mọi ca | Giải thích rủi ro quá tải cấp cao; chỉ cho vượt cấp với P1 |
| Khách đòi gặp giám đốc ngay | Theo ma trận: chuyển lên từng cấp với thời hạn ngắn; P1 mới chuyển thẳng |

### Bước 7. Mẫu phản hồi theo giai đoạn

Soạn đủ **7 mẫu**: xác nhận tiếp nhận, cập nhật tiến độ, đề xuất giải pháp, từ chối có lý do, xin lỗi, đóng ticket, khảo sát hài lòng. Dùng giọng văn và xưng hô trong `references/mau-cau-phan-hoi.md`:

- Bản chat ngắn (Zalo, sàn, fanpage) là mặc định; thêm bản email nếu khách B2B hoặc doanh nghiệp dùng email nhiều.
- Trường điền cho từng ticket viết trong ngoặc vuông: [Tên khách hàng], [Mã ticket], [giờ, ngày]. Không dùng ngoặc nhọn (ngoặc nhọn là chỗ trống của mẫu, script sẽ báo lỗi).
- Mẫu xác nhận tiếp nhận luôn có mã ticket và mốc giờ trả lời; ca an toàn có câu hướng dẫn ngừng sử dụng.
- Mẫu từ chối luôn có căn cứ (điều khoản chính sách), phương án thay thế và đường leo thang.

| Nếu | Thì |
|---|---|
| Thương hiệu có giọng riêng (trẻ trung, sang trọng) | Giữ cấu trúc bắt buộc của từng mẫu, chỉ đổi từ ngữ |
| Khách hàng chủ yếu lớn tuổi | Câu ngắn, ít từ tiếng Anh, ưu tiên gọi điện thay vì nhắn dài |
| Khiếu nại công khai | Thêm mẫu trả lời bình luận 1-2 câu và quy định ai được phát ngôn |

### Bước 8. Đóng ticket, khảo sát, phân tích nguyên nhân gốc và KPI

1. Mục 13: điều kiện đóng ticket (có chứng từ thực hiện, hoặc khách không phản hồi sau số lần nhắc quy định), cách gửi khảo sát (1 câu, thang 1-5), điều kiện mở lại ticket.
2. Mục 14: nhịp phân tích (hằng tháng + sau mỗi ca P1), người chủ trì, dữ liệu, công cụ (Pareto, 5 Whys, xương cá), đầu ra. Tham khảo `references/rca-va-kpi.md`.
3. Mục 15: tối thiểu 5 KPI, mỗi KPI có cách tính, **chỉ tiêu bằng con số**, tần suất, người theo dõi. Bộ gợi ý: phản hồi đầu đúng SLA, giải quyết đúng hạn, FCR, CSAT, tỷ lệ mở lại, tỷ lệ leo thang.
4. Nếu người dùng có nhật ký khiếu nại, đo hiện trạng:

```bash
python scripts/sla_report.py nhat_ky.csv --quy-trinh quy_trinh.md -o bao_cao_sla.md
```

Tuỳ chọn: `--gio-lam-viec 08:00-17:30`, `--ngay-lam-viec 2-7` (2 = thứ Hai, 8 = Chủ nhật), `--ngay-nghi 01/01/2027,02/01/2027`, `--ngay-bao-cao "31/12/2026 17:30"`. Cột CSV theo `assets/nhat-ky-ticket-template.csv`; thời điểm dạng dd/mm/yyyy HH:MM.

Đọc kết quả: bảng tỷ lệ đạt SLA theo mức, KPI khác, Pareto nhóm nguyên nhân (dòng cuối nêu nhóm chiếm khoảng 80%), Pareto sản phẩm, danh sách ticket vi phạm. Script báo `LỖI` theo từng dòng CSV sai định dạng (mã thoát 1). Cách diễn giải số liệu: mục 8 của `references/rca-va-kpi.md`. Báo cáo tháng điền vào `assets/bao-cao-nguyen-nhan-goc-template.md`.

| Nếu | Thì |
|---|---|
| Chưa có dữ liệu | Đặt chỉ tiêu tháng đầu là "đo hiện trạng" kèm con số tham khảo, hẹn rà lại sau 1 tháng |
| Dữ liệu cho thấy SLA hiện tại không đạt được | Đề xuất SLA thực tế hơn hoặc bổ sung nhân lực; nêu cả hai phương án cho người dùng chọn |
| Nhóm nguyên nhân để trống nhiều | Thêm quy định "ghi nhóm nguyên nhân trước khi đóng ticket" vào mục 13 |

### Bước 9. Lắp vào mẫu và kiểm tra

Điền `assets/quy-trinh-khieu-nai-template.md` theo đúng thứ tự 18 mục. Mục nào không có nội dung ghi "Không có", không xoá mục. Mọi giả định, con số đề xuất, việc chưa có người nhận đưa vào mục 18 Cần xác nhận.

Lưu ra file markdown rồi chạy:

```bash
python scripts/check_complaint_process.py quy_trinh.md
```

Script kiểm tra: đủ mục bắt buộc; không còn chỗ trống `{...}`; RACI mỗi dòng đúng 1 A và có R; mỗi mức có phản hồi đầu, thời hạn giải quyết, người chịu trách nhiệm, điều kiện leo thang; SLA đọc được, phản hồi đầu ngắn hơn giải quyết, SLA không giảm từ P1 xuống P4; mỗi bước có người làm, thời gian tối đa, kết quả đầu ra; mọi vai trò ở bảng mức, bảng bước, ma trận leo thang, bảng đền bù có trong RACI; ma trận leo thang đủ 4 loại kích hoạt (cảnh báo); hạn mức đền bù tăng dần; có sơ đồ Mermaid; đủ 7 mẫu phản hồi; KPI có chỉ tiêu bằng số; "Chưa rõ" thì phải có mục Cần xác nhận.

Đọc kết quả: `LỖI` phải sửa hết; `CẢNH BÁO` xem xét và giải thích với người dùng nếu giữ nguyên. Sửa và chạy lại đến khi `Kết quả: ĐẠT`.

### Bước 10. Xuất Word

Khi người dùng cần file để in, ký duyệt:

```bash
python scripts/md_to_docx.py quy_trinh.md -o Quy_trinh_xu_ly_khieu_nai.docx --landscape
```

Dùng `--landscape` vì bảng mức độ và ma trận leo thang có 6-7 cột. Thêm `--title-upper` nếu muốn tiêu đề in hoa; `--font`, `--size` nếu doanh nghiệp có quy định trình bày. Trong file Word, khối Mermaid hiện dưới dạng mã: hướng dẫn người dùng dán mã vào công cụ vẽ Mermaid (nhiều trình soạn thảo, phần mềm ghi chú hỗ trợ) để xuất ảnh và chèn thay vào, hoặc dùng bảng các bước để in.

## Xử lý tình huống đặc biệt

| Tình huống | Cách xử lý |
|---|---|
| Đang có khủng hoảng ngay lúc người dùng hỏi (bài đăng đang lan) | Ưu tiên giúp xử lý ca P1 trước: soạn câu trả lời công khai 1-2 câu, kịch bản gọi khách, việc cần làm trong 1 giờ đầu; xây quy trình sau |
| Shop nhỏ, chủ shop tự làm CSKH | Rút gọn còn 3 mức, 2-3 vai trò; vẫn giữ mã ticket, SLA và mẫu câu; hạn mức đền bù có thể chỉ 2 cấp |
| Bán chủ yếu trên sàn TMĐT | SLA nội bộ không dài hơn thời hạn của sàn; quy trình nêu rõ ai theo dõi chỉ số shop; không tự ghi con số quy định của sàn, đề nghị kiểm tra trang quản lý người bán |
| Khách doạ "bóc phốt", đòi bồi thường cao | P1 hoặc P2 tuỳ mức lan; không tranh cãi công khai; chuyển theo ma trận số tiền; mọi thoả thuận lớn bằng văn bản, người có thẩm quyền duyệt |
| Khiếu nại về nhân viên (thái độ, gian lận) | Chủ ticket không phải chính nhân viên bị khiếu nại; quản lý trực tiếp xác minh; thông tin nhân sự không ghi chi tiết trong nhóm chat chung |
| Khiếu nại liên quan dữ liệu cá nhân bị lộ | P1; hạn chế số người xem ticket; không chép dữ liệu khách vào nhóm chat; nhắc người dùng đối chiếu quy định hiện hành về bảo vệ dữ liệu cá nhân và báo người có thẩm quyền |
| Nhiều khách cùng báo một lỗi (lỗi lô hàng) | Tạo ticket "sự cố chung", gắn ticket con; một người điều phối; mẫu thông báo chung cho mọi khách; cân nhắc tạm dừng bán lô đó (quyết định của cấp cao nhất) |
| Khách quốc tế hoặc nhắn tiếng Anh | Giữ quy trình; thêm bản tiếng Anh cho 7 mẫu câu nếu tần suất đáng kể |
| Doanh nghiệp đã có quy trình nhưng không ai làm theo | Hỏi vì sao (quá dài, SLA không thực tế, thiếu công cụ); rút gọn, đo bằng `scripts/sla_report.py`, đề xuất buổi phổ biến 30 phút với 3 ca mẫu |

## Định dạng đầu ra

- Văn bản theo `assets/quy-trinh-khieu-nai-template.md`; ví dụ hoàn chỉnh: `references/examples/vi-du-dau-ra-gia-dung.md` (đầu vào tương ứng: `references/examples/vi-du-dau-vao-gia-dung.md`).
- Bảng thông tin văn bản ở đầu: đơn vị, mã quy trình, phiên bản, ngày hiệu lực (dd/mm/yyyy), chủ quy trình, người phê duyệt.
- Số tiền viết dạng `300.000 đ`, `5.000.000 đ` hoặc `2 triệu đ`; thời gian viết dạng `30 phút`, `4 giờ làm việc`, `3 ngày làm việc`.
- Văn phong: câu ngắn, mệnh lệnh rõ ("Tạo ticket", "Gọi điện cho Quản lý CSKH"), dùng tên vai trò, không dùng tên người. Không viết lý thuyết dài; lý do đặt quy định chỉ nêu khi cần thuyết phục người làm.
- Mẫu câu khách hàng: xưng "em" - "anh/chị", mở "Dạ", kết "ạ" cho kênh chat; trang trọng hơn cho email, B2B.

## Tự kiểm tra trước khi bàn giao

- [ ] `python scripts/check_complaint_process.py quy_trinh.md` báo `Kết quả: ĐẠT`.
- [ ] Đọc lại theo vai **nhân viên mới ca tối**: nhận một khiếu nại "ấm điện bốc khói" lúc 21:00, quy trình có nói rõ làm gì, gọi ai, nhắn khách câu gì không?
- [ ] Đọc lại theo vai **khách hàng**: có lúc nào khách phải tự liên hệ bộ phận khác, kể lại từ đầu, hoặc chờ mà không biết đến khi nào không?
- [ ] Mọi bước nội bộ (kho, kế toán) có thời hạn và tổng không vượt thời hạn giải quyết của mức.
- [ ] Không còn con số tự đặt mà chưa ghi vào Cần xác nhận; không có tên người thật do mình tự thêm.
- [ ] Nội dung pháp lý (nếu có) kèm "đối chiếu văn bản hiện hành".
- [ ] File .docx (nếu xuất) mở được, bảng không vỡ.

## Bàn giao

Trả cho người dùng theo thứ tự:
1. **Cần xác nhận** (đặt đầu tiên): danh sách giả định và con số đề xuất cần người có thẩm quyền chốt, đặc biệt hạn mức đền bù và SLA P1 ngoài giờ.
2. Bảng chẩn đoán điểm gãy ngắn (Bước 2) để người dùng thấy quy trình mới sửa được gì.
3. Quy trình hoàn chỉnh (markdown) và file .docx nếu cần.
4. Gợi ý triển khai 3 bước: tạo bảng ticket chung theo `assets/nhat-ky-ticket-template.csv`, phổ biến cho đội 30 phút với 3 ca mẫu (P1, P2, từ chối có lý do), sau 1 tháng chạy `scripts/sla_report.py` và họp phân tích nguyên nhân.

Lời nhắc cuối: "Quy trình này là bản nháp. Hạn mức đền bù, SLA và nội dung liên quan bồi thường cần [Giám đốc/người có thẩm quyền] phê duyệt trước khi ban hành; các nội dung pháp lý cần đối chiếu văn bản hiện hành."

## Tài nguyên

- `assets/quy-trinh-khieu-nai-template.md`: mẫu quy trình xử lý khiếu nại 18 mục cố định.
- `assets/phieu-tiep-nhan-khieu-nai.md`: phiếu tiếp nhận và theo dõi một ticket (cửa hàng, điện thoại, khi chưa có phần mềm).
- `assets/nhat-ky-ticket-template.csv`: dòng tiêu đề chuẩn của nhật ký ticket, dùng làm cột Google Sheet và đầu vào cho `sla_report.py`.
- `assets/bao-cao-nguyen-nhan-goc-template.md`: mẫu báo cáo phân tích nguyên nhân gốc hằng tháng.
- `references/phan-loai-va-sla.md`: ma trận tác động × độ lan, tín hiệu nhận biết trong lời khách, bảng SLA tham khảo theo loại hình, giờ lịch / giờ làm việc, nâng hạ mức.
- `references/leo-thang-va-den-bu.md`: nguyên nhân chuyền bóng, nguyên tắc chủ ticket, 4 loại leo thang, hồ sơ leo thang, hạn mức đền bù theo quy mô, lưu ý pháp lý.
- `references/mau-cau-phan-hoi.md`: xưng hô theo kênh, mẫu câu 7 giai đoạn, câu nên / không nên nói, xử lý kênh công khai, khung email.
- `references/rca-va-kpi.md`: danh mục nhóm nguyên nhân, nhịp phân tích, Pareto, 5 Whys, xương cá, bảng hành động, định nghĩa KPI, cách đọc báo cáo SLA.
- `references/examples/vi-du-dau-vao-gia-dung.md`: ví dụ đầu vào thô (ghi chú hiện trạng của doanh nghiệp đồ gia dụng online, câu hỏi bổ sung và trả lời).
- `references/examples/vi-du-dau-ra-gia-dung.md`: quy trình hoàn chỉnh tương ứng, đạt script kiểm tra.
- `references/examples/nhat-ky-ticket-mau.csv`: nhật ký 30 ticket mẫu để chạy thử `sla_report.py`.
- `scripts/check_complaint_process.py`: kiểm tra cấu trúc và tính nhất quán của quy trình (SLA, RACI, leo thang, đền bù, mẫu câu, KPI).
- `scripts/sla_report.py`: tính tỷ lệ đạt SLA theo giờ làm việc / giờ lịch, KPI và Pareto nguyên nhân từ nhật ký ticket.
- `scripts/md_to_docx.py`: chuyển quy trình markdown sang Word (.docx) khổ A4, có tuỳ chọn khổ ngang.
