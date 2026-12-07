# STE Skills

Kho lưu trữ các **skill** của STE dành cho Claude. Mỗi skill là một bộ hướng dẫn giúp Claude thực hiện tốt một loại công việc cụ thể (soạn email, huấn luyện phỏng vấn, nghiên cứu so sánh...). Toàn bộ nội dung đã được Việt hóa.

## Danh sách skill

| Skill | Thư mục | Dùng để làm gì |
|---|---|---|
| **Smart Email Composer** | `smart-email-composer/` | Soạn email chuyên nghiệp cho mọi ngữ cảnh (công việc nội bộ, khách hàng, đối tác, kỹ thuật). Claude hỏi giọng văn, độ dài, mức khẩn, số phương án trước khi soạn, có thư viện 16 mẫu email và checklist trước khi gửi. |
| **Interview Coach** | `interview-coach/` | Huấn luyện phỏng vấn và tìm việc: kho câu chuyện STAR, giải mã JD, chuẩn bị theo công ty, luyện tập, phỏng vấn thử, phân tích bản ghi, CV/LinkedIn, thư cảm ơn, lương và đàm phán offer. |
| **Deep Research Outline** | `deep-research-outline/` | Nghiên cứu so sánh/benchmark nhiều đối tượng (sản phẩm, công ty, công cụ, bài báo): lập dàn ý, đào sâu song song từng đối tượng, xuất báo cáo dạng bảng markdown. |

### Khi nào nên dùng skill nào?

- Cần viết email, không biết mở đầu hay chọn giọng văn thế nào → **Smart Email Composer**
- Sắp phỏng vấn, cần sửa CV, hoặc chuẩn bị đàm phán lương → **Interview Coach**
- Cần so sánh 10-30 sản phẩm/công ty/công cụ theo cùng một bộ tiêu chí → **Deep Research Outline**

## Bộ prompt "AI Văn phòng"

Ngoài skill, repo có thư mục [`prompts/`](./prompts) chứa **12 prompt mẫu tổng quát** cho các việc làm một lần (không cần skill hay web app), chia theo nhóm người dùng. Mỗi prompt có các chỗ `[...]` để điền, dùng được cho nhiều tình huống trong cùng loại vấn đề:

| Nhóm | Thư mục | Prompt |
|---|---|---|
| Việc văn phòng | `prompts/van-phong/` | Phản hồi khách hàng không hài lòng, Công thức Excel / Google Sheets, Tóm tắt tài liệu dài, Viết tin nhắn khó nói |
| Sinh viên | `prompts/sinh-vien/` | Research tìm tài liệu, Phân tích dữ liệu khảo sát, Viết / tối ưu CV theo JD, Tóm tắt tài liệu trước giờ học, Trích dẫn tài liệu, Luyện phỏng vấn, Email gửi giảng viên |
| Nhân viên Sales | `prompts/nhan-vien-sales/` | Trả lời khách hỏi tư vấn sản phẩm / dịch vụ |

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
├── dist/                              # File .zip sẵn để tải lên Claude
│   ├── smart-email-composer.zip
│   ├── interview-coach.zip
│   └── deep-research-outline.zip
├── docs/images/                       # Hình minh họa cho README
├── prompts/                           # 12 prompt riêng lẻ "AI Văn phòng"
│   ├── README.md                      # Danh sách, cấu trúc chuẩn và cách dùng
│   ├── van-phong/                     # 4 prompt việc văn phòng chung
│   ├── sinh-vien/                     # 7 prompt cho sinh viên
│   └── nhan-vien-sales/               # 1 prompt cho nhân viên kinh doanh
├── smart-email-composer/
│   ├── SKILL.md                       # Quy trình soạn email, bảng chỉnh giọng, checklist
│   └── references/
│       └── thu-vien-mau.md            # Thư viện 16 mẫu email (A1-D4)
├── interview-coach/
│   ├── SKILL.md                       # Quy tắc, quy trình 5 chặng, bảng lệnh
│   └── references/
│       ├── dinh-tuyen-tu-dong.md      # Gói bước tự động theo nhu cầu, cách nói với người mới
│       ├── huong-dan-su-dung.md       # Hướng dẫn dùng và ví dụ câu nói
│       ├── bo-nho-trang-thai.md       # Mẫu khối Coaching State
│       ├── quy-tac-cham-diem.md       # Thang điểm và nguyên nhân gốc
│       ├── lenh-khoi-dong.md          # kickoff, stories, pitch
│       ├── lenh-chuan-bi.md           # decode, research, prep, concerns, questions
│       ├── lenh-luyen-tap.md          # practice, mock, present, hype
│       ├── lenh-sau-phong-van.md      # debrief, thankyou, analyze, feedback, progress, reflect
│       ├── lenh-tim-viec.md           # jobs: tìm việc, loại/tách tin hết hạn
│       ├── lenh-ho-so-ket-noi.md      # resume, linkedin, outreach, apply
│       └── lenh-luong-dam-phan.md     # salary, negotiate
└── deep-research-outline/
    ├── SKILL.md                       # 4 giai đoạn nghiên cứu theo dàn ý
    └── assets/
        ├── outline-template.yaml      # Mẫu dàn ý outline.yaml
        └── fields-template.yaml       # Mẫu khung trường fields.yaml
```

Hiện chưa skill nào cần `scripts/`, nên thư mục này chưa được tạo.

Bên trong file `.zip` của mỗi skill (thư mục skill nằm ngay gốc zip):

![Cấu trúc file zip của một skill](docs/images/zip-structure.svg)

## Hướng dẫn tải về

### Cách 1: Tải file .zip của từng skill (đơn giản nhất)

1. Mở thư mục [`dist/`](./dist) trên GitHub.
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
cp -r smart-email-composer ~/.claude/skills/

# Hoặc chỉ dùng cho một dự án
mkdir -p .claude/skills
cp -r smart-email-composer .claude/skills/
```

Lặp lại với `interview-coach` và `deep-research-outline` nếu cần. Khởi động lại Claude Code, rồi gõ `/` để xem skill trong danh sách.

## Cách dùng từng skill

### Smart Email Composer
Nói với Claude nội dung email bạn cần, ví dụ: *"Soạn email nhắc khách hàng thanh toán hóa đơn quá hạn"*. Claude sẽ hỏi tối đa hai lượt về người nhận, giọng văn (trang trọng, thân thiện, ấm áp, ngắn gọn), mức khẩn, độ dài, số phương án; sau đó soạn bản nháp và chạy checklist trước khi gửi.

![Ví dụ minh họa dùng Smart Email Composer](docs/images/example-email.svg)

### Interview Coach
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

Chi tiết từng lệnh nằm trong thư mục `interview-coach/references/`; xem `huong-dan-su-dung.md` để có thêm ví dụ.

### Deep Research Outline
Nêu chủ đề so sánh, ví dụ: *"So sánh các nền tảng LMS cho doanh nghiệp"*. Skill chạy 4 giai đoạn: (1) lập dàn ý và danh sách trường thông tin, (2) bổ sung đối tượng/trường nếu cần, (3) nghiên cứu sâu song song từng đối tượng, (4) xuất `report.md`. Mỗi giai đoạn đều dừng để bạn xác nhận. Skill này cần môi trường có công cụ `Agent` và tìm kiếm web (ví dụ Claude Code).
