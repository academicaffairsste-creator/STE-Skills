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

## Cấu trúc thư mục

```
STE-Skills/
├── README.md                          # Tài liệu này
├── dist/                              # File .zip sẵn để tải lên Claude
│   ├── smart-email-composer.zip
│   ├── interview-coach.zip
│   └── deep-research-outline.zip
├── smart-email-composer/              # Mã nguồn đã giải nén của từng skill
│   ├── .claude-plugin/
│   │   └── plugin.json                # Tên và mô tả skill
│   └── skills/
│       └── smart-email-composer/
│           └── SKILL.md               # Nội dung hướng dẫn chính của skill
├── interview-coach/                   # (cấu trúc tương tự)
└── deep-research-outline/             # (cấu trúc tương tự)
```

Bên trong file `.zip` của mỗi skill:

![Cấu trúc file zip của một skill](docs/images/zip-structure.svg)

Hai tệp quan trọng trong mỗi skill:

- `.claude-plugin/plugin.json`: khai báo tên (`name`) và mô tả (`description`) của skill.
- `skills/<tên-skill>/SKILL.md`: nội dung hướng dẫn mà Claude đọc và làm theo. Phần đầu tệp (frontmatter giữa hai dòng `---`) gồm `name` và `description`; Claude dựa vào `description` để quyết định khi nào dùng skill.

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

> Lưu ý: giữ nguyên file `.zip`, **không giải nén** khi tải lên. Bên trong zip phải có thư mục `skills/` và `.claude-plugin/` ở ngay gốc (các file trong `dist/` đã đúng cấu trúc này).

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
cp -r smart-email-composer/skills/smart-email-composer ~/.claude/skills/

# Hoặc chỉ dùng cho một dự án
mkdir -p .claude/skills
cp -r smart-email-composer/skills/smart-email-composer .claude/skills/
```

Lặp lại với `interview-coach` và `deep-research-outline` nếu cần. Khởi động lại Claude Code, rồi gõ `/` để xem skill trong danh sách.

## Cách dùng từng skill

### Smart Email Composer
Nói với Claude nội dung email bạn cần, ví dụ: *"Soạn email nhắc khách hàng thanh toán hóa đơn quá hạn"*. Claude sẽ hỏi tối đa hai lượt về người nhận, giọng văn (trang trọng, thân thiện, ấm áp, ngắn gọn), mức khẩn, độ dài, số phương án; sau đó soạn bản nháp và chạy checklist trước khi gửi.

![Ví dụ minh họa dùng Smart Email Composer](docs/images/example-email.svg)

### Interview Coach
Bắt đầu bằng *"kickoff"* để Claude lập hồ sơ của bạn, hoặc gọi thẳng lệnh cần dùng: `stories`, `decode`, `prep`, `practice`, `mock`, `analyze`, `hype`, `thankyou`, `resume`, `linkedin`, `salary`, `negotiate`... Gõ `help` để xem danh sách lệnh. Vì chat không lưu trạng thái, cuối mỗi buổi Claude sẽ xuất một khối "Coaching State"; hãy lưu lại và dán vào đầu buổi sau.

### Deep Research Outline
Nêu chủ đề so sánh, ví dụ: *"So sánh các nền tảng LMS cho doanh nghiệp"*. Skill chạy 4 giai đoạn: (1) lập dàn ý và danh sách trường thông tin, (2) bổ sung đối tượng/trường nếu cần, (3) nghiên cứu sâu song song từng đối tượng, (4) xuất `report.md`. Mỗi giai đoạn đều dừng để bạn xác nhận. Skill này cần môi trường có công cụ `Agent` và tìm kiếm web (ví dụ Claude Code).

## Cập nhật hoặc thêm skill mới

1. Sửa nội dung trong `SKILL.md` của skill tương ứng (hoặc tạo thư mục mới theo đúng cấu trúc ở trên).
2. Đóng gói lại thành file zip, đứng **bên trong** thư mục skill để `.claude-plugin/` và `skills/` nằm ở gốc zip:

```bash
cd smart-email-composer
zip -r ../dist/smart-email-composer.zip .claude-plugin skills
```

3. Tải bản zip mới lên Claude theo hướng dẫn ở trên (xóa bản cũ trước nếu Claude báo trùng tên).

## Nguồn gốc

- *Deep Research Outline* phỏng theo [Weizhena/Deep-Research-skills](https://github.com/Weizhena/Deep-Research-skills) (giấy phép MIT).
- *Interview Coach* rút gọn từ [noamseg/interview-coach-skill](https://github.com/noamseg/interview-coach-skill).
- *Smart Email Composer* do STE xây dựng.
