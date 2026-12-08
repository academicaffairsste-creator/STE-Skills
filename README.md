# STE Skills

Kho lưu trữ **skill** và **prompt** của STE dành cho Claude, toàn bộ đã được Việt hóa.

| Hạng mục | Số lượng | Là gì | Đi tới |
|---|---|---|---|
| **Skill** | **19** | Bộ hướng dẫn cài vào Claude (thư mục có `SKILL.md`, kèm script, mẫu biểu, ví dụ), dùng cho việc lặp lại theo quy trình cố định: biên bản họp, văn bản hành chính, SOP, hợp đồng, proposal, báo cáo, nhận xét nhân sự, dùng AI an toàn... | [Danh sách skill](#danh-sách-skill) |
| **Prompt** | **20** | Câu lệnh mẫu tổng quát để copy - dán, dùng cho việc làm một lần, không cần cài đặt | [Bộ prompt](#bộ-prompt-ai-văn-phòng) |

Skill và prompt là hai bộ riêng, không tính gộp.

## Danh sách skill

Tổng cộng **19 skill**, mỗi skill có `SKILL.md` theo chuẩn Agent Skills của Anthropic. Phần lớn skill kèm script kiểm tra đầu ra, mẫu biểu cố định, ví dụ hoàn chỉnh và có thể xuất file Word.

### Việc văn phòng chung

| Skill | Thư mục | Dùng để làm gì |
|---|---|---|
| **Smart Email Composer** | [`skills/smart-email-composer/`](./skills/smart-email-composer/) | Soạn email chuyên nghiệp cho mọi ngữ cảnh; hỏi giọng văn, độ dài, mức khẩn, số phương án; thư viện 16 mẫu email và checklist trước khi gửi. |
| **Meeting Minutes** | [`skills/meeting-minutes/`](./skills/meeting-minutes/) | Biên bản họp theo mẫu cố định từ bản ghi / transcript / phụ đề: kết luận có căn cứ, kế hoạch hành động (việc - người - hạn cụ thể), vấn đề mở, mục cần xác nhận; quy đổi "thứ Sáu tuần sau" thành ngày; xuất Word. |
| **Document Translator** | [`skills/document-translator/`](./skills/document-translator/) | Dịch tài liệu dài Anh - Việt với bảng thuật ngữ lập trước, giữ cấu trúc và con số; rà điều khoản bất lợi Đỏ / Vàng / Xanh kèm câu chữ đề xuất sửa; bản song ngữ 2 cột. |
| **Safe AI Data Guard** | [`skills/safe-ai-data-guard/`](./skills/safe-ai-data-guard/) | Dùng AI an toàn: phân loại dữ liệu, ẩn danh họ tên, SĐT, email, CCCD, số tài khoản, MST, địa chỉ... bằng mã giả chạy trên máy, quét lại, khôi phục; quy tắc dùng AI 1 trang cho nhân viên. |
| **Admin Document Writer** | [`skills/admin-document-writer/`](./skills/admin-document-writer/) | Văn bản hành chính đúng thể thức (thông báo, quyết định, công văn, tờ trình, giấy mời, biên bản, kế hoạch): số ký hiệu, Quốc hiệu, nơi nhận; dựng file Word đúng bố cục. |
| **Project Status Report** | [`skills/project-status-report/`](./skills/project-status-report/) | Báo cáo tiến độ tuần gửi khách từ danh sách việc (CSV/Excel/Jira/Trello): trạng thái Xanh/Vàng/Đỏ theo tiêu chí, đã xong, tuần sau, rủi ro, việc cần khách quyết định. |
| **Team Report Digest** | [`skills/team-report-digest/`](./skills/team-report-digest/) | Gộp nhiều báo cáo tuần (Word, md, email) thành 1 trang cho quản lý: tiến độ, ai gặp khó, việc cần quyết định, phụ thuộc chéo, mâu thuẫn, có trích nguồn. |

### Quy trình và vận hành

| Skill | Thư mục | Dùng để làm gì |
|---|---|---|
| **SOP Writer** | [`skills/sop-writer/`](./skills/sop-writer/) | Viết quy trình chuẩn (SOP) hoặc chuyển lời hướng dẫn của sếp thành SOP: bước, người làm, thời gian tối đa, điểm quyết định, RACI, sơ đồ Mermaid, KPI. |
| **CS Complaint Process** | [`skills/cs-complaint-process/`](./skills/cs-complaint-process/) | Quy trình xử lý khiếu nại: phân mức P1-P4, SLA, ma trận leo thang, hạn mức đền bù, mẫu phản hồi; báo cáo SLA từ nhật ký ticket. |
| **Work Instruction Writer** | [`skills/work-instruction-writer/`](./skills/work-instruction-writer/) | Rút quy trình dài thành hướng dẫn công việc 1 trang dán cạnh máy: tối đa 8 bước, cảnh báo an toàn theo cấp, đồ bảo hộ; đối chiếu không bỏ sót cảnh báo của bản gốc. |

### Hợp đồng và pháp chế

| Skill | Thư mục | Dùng để làm gì |
|---|---|---|
| **Contract Drafter** | [`skills/contract-drafter/`](./skills/contract-drafter/) | Soạn khung hợp đồng (trọng tâm mua bán hàng hoá) theo vị thế bên mình: giao trễ, hàng lỗi, phạt và bồi thường, phương án thanh toán; kiểm tra số - chữ, mức phạt; ghi chú trình pháp chế. |
| **Contract Review** | [`skills/contract-review/`](./skills/contract-review/) | Rà soát hợp đồng đối tác gửi: 14 nhóm điều khoản, cờ Đỏ/Vàng/Xanh, điều khoản thiếu, redline (câu cũ → câu đề xuất → lý do → dự phòng), kiểm tra nhất quán, tóm tắt 1 trang cho người ký. |
| **Contract Compare** | [`skills/contract-compare/`](./skills/contract-compare/) | So sánh 2 phiên bản hợp đồng khi đối tác sửa mà không bật theo dõi thay đổi: bảng từng thay đổi kèm ảnh hưởng và đề xuất; file Word đánh dấu xoá / thêm. |

### Kinh doanh và nhân sự

| Skill | Thư mục | Dùng để làm gì |
|---|---|---|
| **Sales Proposal Writer** | [`skills/sales-proposal-writer/`](./skills/sales-proposal-writer/) | Từ ghi chú họp viết proposal 5 phần (vấn đề, giải pháp, lộ trình, chi phí, vì sao chọn chúng tôi); đọc file chuẩn công ty; tính bảng giá, VAT, tổng bằng chữ. |
| **Call Notes CRM** | [`skills/call-notes-crm/`](./skills/call-notes-crm/) | Chuyển ghi chú giọng nói sau cuộc gọi thành ghi chú CRM (nhu cầu, ngân sách, người quyết định, bước tiếp theo); xuất CSV/XLSX nhập CRM; danh sách việc ngày mai. |
| **Performance Review Writer** | [`skills/performance-review-writer/`](./skills/performance-review-writer/) | Nhận xét cuối năm hàng loạt từ KPI và ghi chú: 3 điểm mạnh, 2 điểm cần cải thiện theo SBI, mục tiêu SMART, xếp loại gợi ý; rà ngôn ngữ thiên kiến, hiệu chuẩn cả nhóm. |
| **Interview Coach** | [`skills/interview-coach/`](./skills/interview-coach/) | Huấn luyện phỏng vấn và tìm việc: câu chuyện STAR, giải mã JD, luyện tập, phỏng vấn thử, CV/LinkedIn, lương và đàm phán offer. |

### Sinh viên và nghiên cứu

| Skill | Thư mục | Dùng để làm gì |
|---|---|---|
| **Club Event Planner** | [`skills/club-event-planner/`](./skills/club-event-planner/) | Kế hoạch sự kiện CLB: chia việc theo ban, deadline ngược từ ngày sự kiện, cân tải theo lịch thi, kịch bản ngày D theo phút, ngân sách, rủi ro; xuất CSV Google Sheets và Word. |
| **Deep Research Outline** | [`skills/deep-research-outline/`](./skills/deep-research-outline/) | Nghiên cứu so sánh nhiều đối tượng: lập dàn ý, đào sâu song song, báo cáo dạng bảng. |

### Khi nào nên dùng skill nào?

- Viết email → [**Smart Email Composer**](./skills/smart-email-composer/); thông báo, quyết định, công văn có số, có dấu → [**Admin Document Writer**](./skills/admin-document-writer/)
- Họp xong cần biên bản, ai làm gì → [**Meeting Minutes**](./skills/meeting-minutes/)
- Khách hỏi dự án đến đâu → [**Project Status Report**](./skills/project-status-report/); quản lý đọc 6 báo cáo tuần → [**Team Report Digest**](./skills/team-report-digest/)
- Mỗi người làm một kiểu, cần quy trình chuẩn → [**SOP Writer**](./skills/sop-writer/); khiếu nại bị đẩy qua lại → [**CS Complaint Process**](./skills/cs-complaint-process/); công nhân mới không đọc nổi quy trình dài → [**Work Instruction Writer**](./skills/work-instruction-writer/)
- Cần soạn hợp đồng → [**Contract Drafter**](./skills/contract-drafter/); đối tác gửi hợp đồng cần ký gấp → [**Contract Review**](./skills/contract-review/); đối tác sửa hợp đồng không bật theo dõi → [**Contract Compare**](./skills/contract-compare/); hợp đồng tiếng Anh → [**Document Translator**](./skills/document-translator/)
- Khách cần đề xuất trong 24 giờ → [**Sales Proposal Writer**](./skills/sales-proposal-writer/); gọi 20 khách/ngày lười nhập CRM → [**Call Notes CRM**](./skills/call-notes-crm/)
- Viết nhận xét cuối năm cho cả team → [**Performance Review Writer**](./skills/performance-review-writer/)
- Sắp dán dữ liệu khách hàng vào AI → [**Safe AI Data Guard**](./skills/safe-ai-data-guard/)
- CLB tổ chức sự kiện → [**Club Event Planner**](./skills/club-event-planner/); phỏng vấn xin việc → [**Interview Coach**](./skills/interview-coach/); so sánh nhiều sản phẩm/công ty → [**Deep Research Outline**](./skills/deep-research-outline/)

## Bộ prompt "AI Văn phòng"

Ngoài skill, repo có thư mục [`prompts/`](./prompts/) chứa **20 prompt mẫu tổng quát** cho các việc làm một lần (không cần skill hay web app), chia theo nhóm người dùng. Mỗi prompt có các chỗ `[...]` để điền, dùng được cho nhiều tình huống trong cùng loại vấn đề:

| Nhóm | Thư mục | Prompt |
|---|---|---|
| Việc văn phòng | [`prompts/van-phong/`](./prompts/van-phong/) | Phản hồi khách hàng không hài lòng, Công thức Excel / Google Sheets, Tóm tắt tài liệu dài, Viết tin nhắn khó nói |
| Sinh viên | [`prompts/sinh-vien/`](./prompts/sinh-vien/) | Research tìm tài liệu, Phân tích dữ liệu khảo sát, Viết / tối ưu CV theo JD, Tóm tắt tài liệu trước giờ học, Trích dẫn tài liệu, Luyện phỏng vấn, Email gửi giảng viên |
| Nhân viên Sales | [`prompts/nhan-vien-sales/`](./prompts/nhan-vien-sales/) | Trả lời khách hỏi tư vấn, Kịch bản tư vấn online, Tìm hiểu khách trước khi gặp, Tìm danh sách khách tiềm năng, Luyện tập với khách ảo |
| Nhân viên Tài chính | [`prompts/nhan-vien-tai-chinh/`](./prompts/nhan-vien-tai-chinh/) | Tóm tắt xu hướng kinh tế, thị trường và tác động; Kế hoạch tài chính cho mở rộng, đầu tư |
| Nhân viên Vận hành | [`prompts/nhan-vien-van-hanh/`](./prompts/nhan-vien-van-hanh/) | Kế hoạch vận hành cho đợt triển khai; Ngân sách chi phí vận hành |

Mỗi prompt theo cấu trúc chuẩn 5 phần: **Mục tiêu và vai trò → Input → Nhiệm vụ → Yêu cầu / Quy tắc → Outputs** (có ví dụ tốt/chưa tốt và tiêu chí tự kiểm tra). Cách dùng: mở file, copy khối prompt, thay các chỗ `[...]` bằng thông tin của bạn rồi dán vào ChatGPT, Claude hoặc Gemini. Chi tiết xem [`prompts/README.md`](./prompts/README.md).

## Cấu trúc thư mục

Mỗi skill là **một thư mục** có cấu trúc chuẩn sau:

```
ten-skill/
├── SKILL.md              # Bắt buộc - tệp skill chính
├── scripts/              # Tùy chọn - mã thực thi
│   ├── process_data.py   # Ví dụ
│   └── validate.sh       # Ví dụ
├── references/           # Tùy chọn - tài liệu tham chiếu
│   ├── api-guide.md      # Ví dụ
│   └── examples/         # Ví dụ
└── assets/               # Tùy chọn - mẫu, tài nguyên
    └── report-template.md  # Ví dụ
```

### Giới thiệu từng thành phần

![Các thành phần của một skill](docs/images/skill-layout.svg)

| Thành phần | Bắt buộc? | Vai trò |
|---|---|---|
| `SKILL.md` | **Có** | Tệp chính. Đầu tệp là frontmatter (giữa hai dòng `---`) gồm `name` và `description`; Claude dựa vào `description` để quyết định khi nào dùng skill. Phần thân là quy trình, quy tắc Claude phải làm theo. |
| `scripts/` | Không | Mã thực thi (Python, Bash...) để Claude chạy cho các bước cần tính toán chính xác hoặc lặp lại, như xử lý dữ liệu, kiểm tra định dạng. |
| `references/` | Không | Tài liệu bổ sung, chỉ được đọc khi cần (hướng dẫn API, thư viện mẫu, ví dụ trong `examples/`). Giúp `SKILL.md` gọn, tiết kiệm bộ nhớ làm việc của Claude. |
| `assets/` | Không | Tệp mẫu hoặc tài nguyên dùng cho sản phẩm đầu ra (mẫu báo cáo, mẫu cấu hình, hình ảnh...). |

### Cấu trúc thực tế của repo này

```
STE-Skills/
├── README.md
├── skills/                  # 19 skill, mỗi skill một thư mục cùng một khuôn:
│   └── <ten-skill>/
│       ├── SKILL.md         #   quy trình từng bước, câu hỏi mẫu, quy tắc quyết định, tình huống đặc biệt
│       ├── scripts/         #   script Python: xử lý đầu vào, kiểm tra đầu ra, xuất Word (md_to_docx.py)
│       ├── references/      #   kiến thức chuyên môn, bảng tra, mẫu câu
│       │   └── examples/    #   ví dụ hoàn chỉnh: đầu vào thô → đầu ra chuẩn
│       └── assets/          #   mẫu biểu đầu ra có {chỗ_điền}
├── prompts/                 # 20 prompt mẫu tổng quát, chia thư mục theo nhóm người dùng
├── dist/                    # 19 file .zip sẵn để tải lên Claude (mỗi skill một file)
├── tools/                   # Công cụ cho người phát triển skill và prompt (xem cuối README)
└── docs/images/             # Hình minh họa cho README
```

Đi nhanh tới: [`skills/`](./skills/) (thư mục skill) · [`dist/`](./dist/) (file zip) · [`prompts/`](./prompts/) (bộ prompt) · [`tools/`](./tools/) (công cụ) · [`docs/images/`](./docs/images/) (hình minh họa).

Script viết bằng Python 3; đọc/xuất `.docx` cần `python-docx`, đọc `.xlsx` cần `openpyxl` (`pip install python-docx openpyxl`). Skill vẫn dùng được trên claude.ai khi không chạy script: Claude làm theo quy trình và mẫu biểu, phần kiểm tra tự động được thay bằng checklist trong `SKILL.md`.

Bên trong file `.zip` của mỗi skill (thư mục skill nằm ngay gốc zip):

![Cấu trúc file zip của một skill](docs/images/zip-structure.svg)


## Hướng dẫn tải về

### Cách 1: Tải file .zip của từng skill (đơn giản nhất)

1. Mở thư mục [`dist/`](./dist/) trên GitHub.
2. Bấm vào file `.zip` của skill cần dùng (ví dụ `smart-email-composer.zip`).
3. Bấm nút **Download raw file** (biểu tượng tải xuống ở góc phải) để lưu về máy.

### Cách 2: Tải toàn bộ repo

- Trên trang repo GitHub, bấm **Code** → **Download ZIP**, rồi giải nén; các file zip của từng skill nằm trong thư mục `dist/`.
- Hoặc dùng Git:

```bash
git clone https://github.com/academicaffairsste-creator/STE-Skills.git
cd STE-Skills
```

## Hướng dẫn tải skill lên Claude

> Lưu ý: giữ nguyên file `.zip`, **không giải nén** khi tải lên. Bên trong zip phải có một thư mục skill ở gốc, và trong đó có `SKILL.md` (các file trong `dist/` đã đúng cấu trúc này).

![Quy trình tải skill lên Claude](docs/images/upload-flow.svg)

### Trên Claude.ai (web / ứng dụng desktop)

1. Đăng nhập [claude.ai](https://claude.ai).
2. Vào **Settings** (Cài đặt) → **Capabilities** (Khả năng) → mục **Skills**.
3. Bấm **Upload skill** (Tải skill lên) và chọn file `.zip` (ví dụ `smart-email-composer.zip`).
4. Sau khi tải xong, bật công tắc của skill vừa thêm.
5. Mở một cuộc trò chuyện mới và thử dùng, ví dụ: *"Soạn giúp mình email xin lùi hạn nộp báo cáo cho sếp"*.

Tên các mục có thể thay đổi theo phiên bản giao diện; nếu không thấy, hãy tìm mục **Skills** hoặc **Customize** trong phần cài đặt. Một số gói (Free) có thể chưa hỗ trợ tải skill tùy chỉnh, và với gói Team/Enterprise có thể cần quản trị viên bật tính năng này.

### Trên Claude Code (dòng lệnh)

Giải nén thư mục skill (không dùng file zip) vào thư mục skills của Claude Code:

```bash
# Dùng cho mọi dự án (cá nhân)
mkdir -p ~/.claude/skills
cp -r skills/smart-email-composer ~/.claude/skills/

# Hoặc chỉ dùng cho một dự án
mkdir -p .claude/skills
cp -r skills/smart-email-composer .claude/skills/
```

Lặp lại với các skill khác cần dùng (mỗi skill là một thư mục). Muốn cài **tất cả** skill một lần (chạy trong thư mục repo đã clone):

```bash
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/
pip install python-docx openpyxl   # thư viện cho các script đọc/xuất Word, Excel
```

Khởi động lại Claude Code, rồi gõ `/` để xem skill trong danh sách.

## Cách dùng từng skill

### [Smart Email Composer](./skills/smart-email-composer/)
Nói với Claude nội dung email bạn cần, ví dụ: *"Soạn email nhắc khách hàng thanh toán hóa đơn quá hạn"*. Claude sẽ hỏi tối đa hai lượt về người nhận, giọng văn (trang trọng, thân thiện, ấm áp, ngắn gọn), mức khẩn, độ dài, số phương án; sau đó soạn bản nháp và chạy checklist trước khi gửi.

![Ví dụ minh họa dùng Smart Email Composer](docs/images/example-email.svg)

### [Interview Coach](./skills/interview-coach/)
Huấn luyện viên phỏng vấn đi cùng bạn qua 5 chặng:

| Chặng | Chuỗi lệnh |
|---|---|
| 1. Khởi động tìm việc | `kickoff` → `stories` → `pitch` → `resume` → `linkedin` → `jobs` → `outreach` |
| 2. Chuẩn bị cho một cơ hội | `decode` → `research` → `prep` → `concerns` → `questions` |
| 3. Luyện tập | `practice` → `mock` → `present` → `hype` |
| 4. Sau phỏng vấn | `debrief` → `thankyou` → `analyze` → `feedback` → `progress` |
| 5. Chốt và nhìn lại | `salary` → `negotiate` → `reflect` |

**Bạn không cần nhớ lệnh nào.** Chỉ cần nói điều bạn muốn, Claude tự chọn và nối các bước cho bạn. Ví dụ: *"Thứ Năm mình phỏng vấn vị trí Kế toán"*, *"Sửa CV giúp mình"*, *"Mình vừa phỏng vấn xong"*, *"Công ty gửi offer, mình nên làm gì?"*.

Cách dùng:
1. Nói mục tiêu bằng lời thường. Chưa rõ thì Claude hỏi lại đúng một câu.
2. Claude nêu kế hoạch ngắn (ví dụ "mình sẽ làm 3 việc...") và tự dẫn bạn đi từng bước; bạn có thể nói "bỏ qua" hoặc "dừng" bất cứ lúc nào.
3. Người đã quen vẫn có thể gõ thẳng lệnh, ví dụ `mock`, `decode [dán JD]`, `analyze [dán bản ghi]`, hoặc gõ `help`.
4. Mỗi bước chạy theo quy trình riêng: Claude hỏi từng câu một, bạn tự chấm điểm trước, rồi Claude chấm theo 5 tiêu chí (Nội dung, Cấu trúc, Sự liên quan, Độ tin cậy, Tính khác biệt) và chọn 1-2 điểm sửa quan trọng nhất.
5. Cuối mỗi bước Claude đưa **Đề xuất tiếp theo**. Cuối mỗi buổi Claude xuất khối **Coaching State**; vì chat không lưu trạng thái, hãy lưu lại và dán vào đầu buổi sau.

**Tìm việc (`jobs`):** khi bạn nhờ tìm việc, Claude kiểm tra hạn nộp từng tin, **chỉ đề xuất tin còn hạn**, đánh dấu tin sắp hết hạn (trong 7 ngày) để nộp trước, và **thống kê riêng** tin đã hết hạn cùng tin chưa rõ hạn. Tin hết hạn không nằm trong danh sách đề xuất.

Chi tiết từng lệnh nằm trong thư mục [`interview-coach/references/`](./skills/interview-coach/references/); xem `huong-dan-su-dung.md` để có thêm ví dụ.

### [Deep Research Outline](./skills/deep-research-outline/)
Nêu chủ đề so sánh, ví dụ: *"So sánh các nền tảng LMS cho doanh nghiệp"*. Skill chạy 4 giai đoạn: (1) lập dàn ý và danh sách trường thông tin, (2) bổ sung đối tượng/trường nếu cần, (3) nghiên cứu sâu song song từng đối tượng, (4) xuất `report.md`. Mỗi giai đoạn đều dừng để bạn xác nhận. Skill này cần môi trường có công cụ `Agent` và tìm kiếm web (ví dụ Claude Code).

### [Meeting Minutes](./skills/meeting-minutes/)
Dán hoặc tải bản ghi cuộc họp (transcript Zoom/Meet/Teams, file `.vtt`, `.srt`, `.docx`, ghi chú tay) và nói *"Soạn biên bản cuộc họp này"*. Claude hỏi một lượt các thông tin còn thiếu (đặc biệt **ngày họp** để quy đổi "thứ Sáu tuần sau" thành ngày cụ thể, danh sách người tham dự, loại cuộc họp), làm sạch bản ghi, trích xuất kết luận và việc cần làm kèm căn cứ, rà các quyết định bị thay đổi cuối buổi, rồi điền mẫu biên bản cố định. Việc không rõ người phụ trách hoặc hạn chót được ghi "Chưa rõ" / "Chưa xác định" và đưa vào mục **Cần xác nhận**, không tự đoán. Kết quả gồm biên bản đầy đủ, bản tin ngắn để gửi nhóm chat và file Word nếu cần. Script hỗ trợ: `clean_transcript.py` (làm sạch transcript/phụ đề, thống kê người nói), `resolve_dates.py` (quy đổi mốc thời gian, quét cả bản ghi), `check_minutes.py` (kiểm tra biên bản), `md_to_docx.py` (xuất Word). Ví dụ hoàn chỉnh: [`meeting-minutes/references/examples/`](./skills/meeting-minutes/references/examples/).

### [Document Translator](./skills/document-translator/)
Gửi tài liệu và nói *"Dịch hợp đồng này sang tiếng Việt, chỉ ra điều khoản bất lợi cho bên mình"*. Claude hỏi bạn là bên nào trong hợp đồng và mục đích dịch, lập bản đồ cấu trúc và **bảng thuật ngữ trước khi dịch**, dịch tuần tự từng phần (giữ thuật ngữ gốc trong ngoặc, giữ nguyên đánh số và con số), chạy script kiểm tra con số / đoạn sót / phần chưa dịch, rồi rà rủi ro theo 12 nhóm điều khoản với 3 mức 🔴 Đỏ / 🟡 Vàng / 🟢 Xanh, kể cả điều khoản bị thiếu. Có checklist riêng cho 7 loại hợp đồng và mẫu câu đề xuất sửa Anh - Việt để gửi đối tác. Script hỗ trợ: `split_sections.py` (bản đồ cấu trúc, chia phần), `extract_terms.py` (rút thuật ngữ kèm gợi ý dịch), `check_translation.py` (con số, đoạn sót, phần chưa dịch, thuật ngữ), `check_report.py` (kiểm tra báo cáo rủi ro), `build_bilingual_docx.py` (Word song ngữ 2 cột). Bản dịch phục vụ việc hiểu và đàm phán, không thay thế bản dịch công chứng hay tư vấn pháp lý.

### [Safe AI Data Guard](./skills/safe-ai-data-guard/)
Hỏi *"Dán file khách hàng này vào AI có sao không?"* hoặc *"Ẩn danh file này trước khi gửi AI"*. Claude phân loại dữ liệu (không được đưa / chỉ đưa sau khi ẩn danh / được đưa), rồi chạy script **trên máy bạn** để thay họ tên, số điện thoại, email, CCCD, số tài khoản, số thẻ, MST, địa chỉ, mật khẩu... bằng mã giả như `[TEN_001]`, `[SDT_001]` (cùng giá trị luôn cùng mã), xem trước, rà lần hai, quét lại phần sót. Sau khi AI trả lời, `restore.py` khôi phục giá trị thật. **Bảng đối chiếu mã → giá trị thật luôn giữ trên máy, không dán vào AI.** Có file Excel khách hàng thì `build_terms.py` tự tạo danh sách tên riêng (cả các cách gọi "chị Lan", tên công ty rút gọn); với bảng có thể giữ nguyên cột cần phân tích (`--keep-cols "Doanh số"`) hoặc ép ẩn cả cột (`--col-type "Mã KH=MAKH"`). Skill còn soạn được **quy tắc dùng AI an toàn 1 trang** để ban hành cho nhân viên. Cần môi trường chạy được Python (ví dụ Claude Code); nếu không, Claude hướng dẫn ẩn danh thủ công.

### [Admin Document Writer](./skills/admin-document-writer/)
Nói *"Soạn thông báo nghỉ Tết 2027 cho công ty"* hoặc *"Soạn quyết định khen thưởng nhân viên"*. Claude chọn loại văn bản, hỏi một lượt (tên cơ quan, số ký hiệu, người ký, nơi nhận...), điền mẫu, kiểm tra thể thức bằng script rồi dựng file Word đúng bố cục (Quốc hiệu - Tiêu ngữ, số ký hiệu, địa danh ngày tháng, phần ký và Nơi nhận). Lịch nghỉ lễ chỉ tính theo nguyên tắc của Bộ luật Lao động và luôn nhắc đối chiếu thông báo chính thức hằng năm.

### [Project Status Report](./skills/project-status-report/)
Gửi danh sách việc (xuất từ Google Sheets, Excel, Jira, Trello, Asana) và nói *"Viết báo cáo tiến độ tuần cho khách"*. Script phân loại việc đã xong / trễ / tuần sau, tính % thực tế so với kế hoạch và gợi ý màu trạng thái theo tiêu chí rõ ràng (không tô hồng). Báo cáo 7 mục kèm rủi ro có người phụ trách và việc cần khách quyết định có hạn, hệ quả nếu trễ.

### [Team Report Digest](./skills/team-report-digest/)
Gửi các báo cáo tuần của team (Word, md, email dán vào) và nói *"Gộp thành 1 trang cho tôi"*. Script gom file, gắn nhãn nguồn từng người, báo ai chưa nộp, báo cáo nào thiếu mục. Bản 1 trang gồm: tiến độ từng người, ai đang gặp khó, việc cần bạn quyết định (xếp theo hạn), phụ thuộc chéo, mâu thuẫn giữa các báo cáo, câu hỏi nên hỏi lại; phân biệt sự thật và nhận định.

### [SOP Writer](./skills/sop-writer/)
Mô tả quy trình hoặc gửi ghi âm / ghi chú sếp hướng dẫn một việc, nói *"Viết SOP cho quy trình đổi trả"*. Claude phỏng vấn làm rõ (có phiếu câu hỏi gửi người làm giỏi nhất), tìm bước bị ngầm hiểu, lập bảng bước (người làm, thời gian tối đa, kết quả, điểm kiểm soát), điểm quyết định, ngoại lệ, RACI, KPI; script sinh sơ đồ Mermaid từ bảng bước và kiểm tra SOP trước khi xuất Word.

### [CS Complaint Process](./skills/cs-complaint-process/)
Nói *"Xây quy trình xử lý khiếu nại, khiếu nại đang bị chuyển qua lại nhiều người"*. Kết quả: kênh tiếp nhận về một nhật ký ticket, phân mức P1-P4, SLA phản hồi và giải quyết theo mức, ma trận leo thang, hạn mức đền bù theo cấp, mẫu câu phản hồi từng giai đoạn, đóng ticket và khảo sát, phân tích nguyên nhân gốc hằng tháng. `sla_report.py` tính tỷ lệ đúng hạn từ file nhật ký ticket.

### [Work Instruction Writer](./skills/work-instruction-writer/)
Gửi quy trình gốc (Word, md) và nói *"Rút thành hướng dẫn 1 trang dán cạnh máy"*. Script trích mọi câu liên quan an toàn của bản gốc; Claude viết tối đa 8 bước ngắn, cảnh báo NGUY HIỂM / CẢNH BÁO / CHÚ Ý đặt trước bước liên quan, đồ bảo hộ, việc cấm, xử lý sự cố; bảng đối chiếu bắt buộc bảo đảm không cảnh báo nào của bản gốc bị bỏ sót. Xuất Word khổ A3 hoặc A4.

### [Contract Drafter](./skills/contract-drafter/)
Nói *"Soạn hợp đồng mua bán nguyên liệu, bên mình là bên mua"* và cung cấp thông tin thương mại. Claude hỏi một lượt, phân tích phương án thanh toán theo vị thế (`payment_schedule.py` tính các đợt, đọc số thành chữ), chọn điều khoản từ thư viện (giao trễ, hàng lỗi, nghiệm thu, phạt, bồi thường, bất khả kháng...), soạn theo bố cục hợp đồng Việt Nam, đánh dấu chỗ pháp chế cần duyệt; script kiểm tra đủ Điều, mức phạt, số khớp chữ, bảng tiền, tổng các đợt thanh toán.

### [Contract Review](./skills/contract-review/)
Gửi hợp đồng đối tác và nói *"Rà hợp đồng này, bên mình là bên B, cần ký trong ngày"*. Script kiểm tra nhất quán (số khác chữ, tham chiếu Điều không tồn tại, tên bên viết khác nhau, % phạt vượt ngưỡng). Claude rà 14 nhóm điều khoản, gắn cờ, chỉ ra điều khoản thiếu, viết redline kèm phương án dự phòng và mức ưu tiên, tóm tắt 1 trang cho người ký.

### [Contract Compare](./skills/contract-compare/)
Gửi 2 phiên bản hợp đồng và nói *"So 2 bản này, đối tác sửa gì?"*. Script ghép Điều theo nội dung (chịu được việc chèn Điều làm lệch số), phát hiện thêm / xoá / di chuyển / sửa câu, tách riêng thay đổi tiền, ngày, %; Claude điền ảnh hưởng, mức độ, đề xuất Chấp nhận / Đàm phán / Từ chối cho từng thay đổi; `redline_docx.py` tạo file Word đánh dấu xoá đỏ / thêm xanh.

### [Sales Proposal Writer](./skills/sales-proposal-writer/)
Gửi ghi chú cuộc họp với khách và nói *"Viết proposal gửi khách trong hôm nay"*. Điền trước [`assets/cau-hinh-cong-ty.md`](./skills/sales-proposal-writer/assets/cau-hinh-cong-ty.md) (năng lực, bảng giá, case study, chiết khấu tối đa, giọng văn, điều không được hứa) để proposal theo chuẩn công ty. Claude phân tích vấn đề của khách, hỏi lại chỗ thiếu, viết 5 phần cố định cùng trang bìa, tóm tắt điều hành, điều khoản, hiệu lực báo giá; `pricing.py` tính bảng giá và tổng bằng chữ, script kiểm tra mọi vấn đề của khách đều có giải pháp.

### [Call Notes CRM](./skills/call-notes-crm/)
Sau mỗi cuộc gọi, nói nhanh ghi chú bằng giọng nói rồi dán transcript, ví dụ *"Ghi chú 5 cuộc gọi sáng nay vào CRM"*. Claude tách từng khách, quy đổi ngày, đổi "trăm rưỡi củ" thành số, điền khung cố định; trường chưa hỏi ghi "Chưa hỏi" kèm câu hỏi lần sau; xếp Nóng / Ấm / Lạnh có lý do. `notes_to_crm.py` xuất CSV/XLSX nhập CRM, `daily_followup.py` lập danh sách việc ngày mai xếp ưu tiên.

### [Performance Review Writer](./skills/performance-review-writer/)
Gửi bảng KPI (CSV/Excel) và ghi chú của quản lý, nói *"Viết nhận xét cuối năm cho 10 bạn trong team"*. `kpi_score.py` tính % đạt, điểm có trọng số, mức gợi ý theo thang của công ty và tạo khung cho từng người. Claude viết 3 điểm mạnh và 2 điểm cần cải thiện có ví dụ cụ thể (SBI), mục tiêu SMART, xếp loại đề xuất; chỗ thiếu bằng chứng ghi "CẦN BỔ SUNG" thay vì bịa; script rà ngôn ngữ thiên kiến (tuổi, giới, gia đình, nhận xét tính cách) và độ nhất quán giữa các người.

### [Club Event Planner](./skills/club-event-planner/)
Nói *"CLB tổ chức talkshow 200 người ngày 20/12, có 15 thành viên, chia việc và lập deadline ngược giúp mình"*, kèm danh sách thành viên và lịch thi nếu có. `backward_schedule.py` tính ngày bắt đầu / hạn chót từng việc theo phụ thuộc, tìm đường găng, chia việc cân tải tránh lịch thi, xuất CSV cho Google Sheets. Kế hoạch 12 mục gồm kịch bản ngày D theo phút, checklist hậu cần, ngân sách, rủi ro, lịch họp. CLB có quy trình riêng thì thay [`assets/quy-trinh-clb-mau.md`](./skills/club-event-planner/assets/quy-trinh-clb-mau.md).

## Công cụ cho người phát triển skill và prompt

| Lệnh (chạy bằng `python`) | Tác dụng |
|---|---|
| [`tools/validate_skill.py`](./tools/validate_skill.py) `skills/<ten-skill>` (hoặc `skills/*`) | Kiểm tra skill theo chuẩn: frontmatter, tên trùng thư mục, mô tả dưới 1024 ký tự, chỉ dùng `scripts/` `references/` `assets/`, mọi file được nhắc trong `SKILL.md` đều tồn tại và ngược lại, script biên dịch và chạy `--help` được |
| [`tools/package_skills.py`](./tools/package_skills.py) `--all` | Đóng gói mọi skill vào `dist/` (thư mục skill ở gốc zip, bỏ `__pycache__`) |
| [`tools/md_to_docx.py`](./tools/md_to_docx.py) `file.md -o file.docx` | Bản gốc của công cụ chuyển Markdown sang Word mà các skill chép vào `scripts/` |
| [`tools/check_prompt.py`](./tools/check_prompt.py) `prompts/` | Kiểm tra mọi prompt theo khuôn chuẩn: đủ 4 mục mô tả, khối prompt đủ 5 phần, có chỗ điền `[...]`, ví dụ TỐT / CHƯA TỐT, tự kiểm tra |
