# Làm CV thực tập khi chưa có kinh nghiệm đi làm

## Prompt này giải quyết gì

Giúp sinh viên chưa có kinh nghiệm đi làm biến hoạt động câu lạc bộ, sự kiện, đồ án thành phần kinh nghiệm trong CV, khớp với JD vị trí thực tập.

## Giải quyết như thế nào

- AI đóng vai chuyên viên tuyển dụng, rút từ khoá quan trọng trong JD.
- Viết 4 gạch đầu dòng theo công thức: động từ mạnh + việc đã làm + kỹ năng/công cụ + kết quả có số liệu.
- Nếu đã có CV tự viết, AI chỉ ra 3 điểm cần sửa nhất và viết lại; nếu chưa có, gợi ý bố cục CV thực tập.
- Không bịa kinh nghiệm hay con số; thiếu số liệu thì để trống và nhắc bạn bổ sung.

## Cách dùng

Điền hoạt động của bạn vào mục **2.1** (hoặc dán CV đã tự viết), dán JD vào mục **2.2**, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Biến hoạt động câu lạc bộ và đồ án của tôi thành 4 gạch đầu dòng kinh nghiệm cho CV thực tập Marketing, khớp với JD; nếu tôi đã có CV tự viết thì tối ưu lại cho khớp JD.
Phạm vi: Chỉ viết lại phần Kinh nghiệm/Hoạt động và gợi ý từ khoá. Không thêm kinh nghiệm tôi không có.
Vai trò: Bạn là chuyên viên tuyển dụng mảng Marketing, mỗi năm đọc hàng trăm CV thực tập sinh.

## 2. INPUT
### 2.1. Hoạt động của tôi
- Câu lạc bộ Truyền thông của trường (9/2024 - nay), Phó ban Nội dung: lên kế hoạch bài đăng fanpage, quản lý 5 bạn viết bài; fanpage tăng từ 3.000 lên 4.800 lượt theo dõi trong 1 học kỳ.
- Sự kiện "Ngày hội việc làm" của khoa (3/2025): phụ trách truyền thông, 12 bài đăng, sự kiện có khoảng 600 sinh viên tham dự.
- Đồ án môn Marketing căn bản: lập kế hoạch marketing cho một quán cà phê gần trường, có khảo sát 150 sinh viên, đạt 9,0 điểm.
- Kỹ năng: Canva, CapCut, Google Sheets cơ bản, viết nội dung mạng xã hội.
- CV tự viết (nếu có): dán bên dưới; nếu không có thì bỏ qua.

### 2.2. Mô tả công việc (JD)
Dán JD vị trí Thực tập sinh Marketing ở đây.

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Lên kế hoạch nội dung và điều phối 5 cộng tác viên cho fanpage CLB Truyền thông, tăng lượt theo dõi 60% (3.000 → 4.800) trong 1 học kỳ."
→ Tốt vì: bắt đầu bằng động từ, có việc cụ thể, có con số kết quả, khớp từ khoá "content planning" của JD.

Ví dụ CHƯA TỐT:
"Tham gia CLB Truyền thông, có trách nhiệm, chăm chỉ, học hỏi được nhiều điều."
→ Chưa tốt vì: không nói làm gì, không có kết quả, toàn tính từ chung chung.

## 3. NHIỆM VỤ
- Task 1: Phân tích JD, rút ra 5-7 kỹ năng/từ khoá nhà tuyển dụng cần nhất.
- Task 2: Viết 4 gạch đầu dòng kinh nghiệm từ hoạt động của tôi, mỗi gạch theo công thức: Động từ mạnh + việc đã làm + công cụ/kỹ năng + kết quả có số liệu; ưu tiên khớp từ khoá ở Task 1.
- Task 3: Nếu tôi có dán CV tự viết, chỉ ra 3 điểm cần sửa nhất và viết lại các phần đó; nếu không có, gợi ý thứ tự sắp xếp các mục cho CV thực tập.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Mỗi gạch đầu dòng tối đa 25 chữ.
- Diễn đạt lại cho chuyên nghiệp, dùng từ khoá của JD khi đúng với việc tôi đã làm.
Không được làm:
- Không bịa thêm kinh nghiệm, chức danh, con số hay công cụ tôi không có. Thiếu số liệu thì để chỗ trống và ghi "Bạn bổ sung số liệu nếu có".
- Không dùng tính từ sáo rỗng (năng động, nhiệt huyết, chăm chỉ).
- Không đưa thông tin cá nhân nhạy cảm (CCCD, địa chỉ nhà) vào CV.
Hỏi lại khi cần: Nếu tôi chưa dán JD, hỏi JD trước. Nếu một hoạt động thiếu kết quả rõ ràng, hỏi tôi 1 câu để lấy số liệu.

## 5. OUTPUTS
Cấu trúc:
1. Từ khoá quan trọng trong JD.
2. 4 gạch đầu dòng kinh nghiệm, mỗi gạch kèm ghi chú ngắn: khớp với yêu cầu nào trong JD.
3. Góp ý CV tự viết hoặc gợi ý bố cục CV.
4. Mục kỹ năng gợi ý (chỉ từ kỹ năng tôi có).
Định dạng: Gạch đầu dòng sẵn sàng copy vào CV.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mỗi gạch bắt đầu bằng động từ và có kết quả.
- Không có thông tin bịa.
- Khớp ít nhất 3 từ khoá của JD.
- Nhắc tôi đọc lại và chỉnh theo đúng sự thật trước khi nộp.
```
