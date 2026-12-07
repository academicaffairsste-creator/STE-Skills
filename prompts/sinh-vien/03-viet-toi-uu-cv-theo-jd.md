# Viết / tối ưu CV theo JD

## Prompt này giải quyết gì

Giúp sinh viên và người mới đi làm biến hoạt động học tập, câu lạc bộ, dự án, việc làm thêm thành phần kinh nghiệm trong CV cho bất kỳ vị trí nào, hoặc tối ưu CV đã có cho khớp với JD.

## Giải quyết như thế nào

- AI đóng vai chuyên viên tuyển dụng của ngành, rút từ khoá quan trọng trong JD.
- Viết gạch đầu dòng theo công thức: động từ mạnh + việc đã làm + kỹ năng/công cụ + kết quả có số liệu.
- Nếu đã có CV, AI chỉ ra các điểm cần sửa nhất và viết lại; nếu chưa có, gợi ý bố cục CV phù hợp.
- Không bịa kinh nghiệm hay con số; thiếu số liệu thì để trống và nhắc bạn bổ sung.

## Cách dùng

Thay các chỗ `[...]` trong mục **2.1**, dán JD vào mục **2.2** (và CV đã có nếu muốn tối ưu), rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: [Viết mới phần kinh nghiệm / Tối ưu CV đã có] cho vị trí [tên vị trí] tại [tên công ty hoặc loại công ty], khớp với JD, giúp tôi qua vòng lọc hồ sơ.
Phạm vi: Chỉ viết lại các phần Kinh nghiệm / Hoạt động / Dự án / Kỹ năng và gợi ý từ khoá. Không thêm kinh nghiệm tôi không có.
Vai trò: Bạn là chuyên viên tuyển dụng mảng [ngành / lĩnh vực], mỗi năm đọc hàng trăm CV ứng viên cấp [thực tập / mới tốt nghiệp / ... năm kinh nghiệm].

## 2. INPUT
### 2.1. Thông tin của tôi
- Hiện tại: [sinh viên năm ... ngành ... / mới tốt nghiệp / đang đi làm ở vị trí ...]
- Kinh nghiệm, hoạt động, dự án (mỗi mục ghi: tên, thời gian, vai trò, việc đã làm, kết quả có số liệu nếu có):
  - [...]
  - [...]
- Kỹ năng và công cụ: [...]
- Thành tích, chứng chỉ (nếu có): [...]
- CV đã có (nếu muốn tối ưu): [dán nội dung CV, hoặc ghi "chưa có"]
- Số gạch đầu dòng mong muốn cho mỗi mục kinh nghiệm: [ví dụ: 3-4]

### 2.2. Mô tả công việc (JD)
[dán JD]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Lên kế hoạch nội dung và điều phối 5 cộng tác viên cho fanpage CLB Truyền thông, tăng lượt theo dõi 60% (3.000 → 4.800) trong 1 học kỳ."
→ Tốt vì: bắt đầu bằng động từ, có việc cụ thể, có con số kết quả, khớp từ khoá của JD.

Ví dụ CHƯA TỐT:
"Tham gia CLB Truyền thông, có trách nhiệm, chăm chỉ, học hỏi được nhiều điều."
→ Chưa tốt vì: không nói làm gì, không có kết quả, toàn tính từ chung chung.

## 3. NHIỆM VỤ
- Task 1: Phân tích JD, rút ra 5-7 kỹ năng/từ khoá nhà tuyển dụng cần nhất, đánh dấu cái nào tôi đã có bằng chứng, cái nào còn thiếu.
- Task 2: Viết gạch đầu dòng kinh nghiệm từ thông tin của tôi, mỗi gạch theo công thức: Động từ mạnh + việc đã làm + công cụ/kỹ năng + kết quả có số liệu; ưu tiên khớp từ khoá ở Task 1.
- Task 3: Nếu tôi có CV, chỉ ra 3 điểm cần sửa nhất và viết lại các phần đó; nếu chưa có, gợi ý bố cục và thứ tự các mục CV phù hợp với cấp độ của tôi.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Mỗi gạch đầu dòng tối đa 25 chữ.
- Diễn đạt lại cho chuyên nghiệp, dùng từ khoá của JD khi đúng với việc tôi đã làm.
- Viết CV bằng [Tiếng Việt / Tiếng Anh] theo yêu cầu của JD.
Không được làm:
- Không bịa thêm kinh nghiệm, chức danh, con số hay công cụ tôi không có. Thiếu số liệu thì để trống và ghi "Bạn bổ sung số liệu nếu có".
- Không dùng tính từ sáo rỗng (năng động, nhiệt huyết, chăm chỉ).
- Không đưa thông tin cá nhân nhạy cảm (CCCD, địa chỉ nhà chi tiết) vào CV.
Hỏi lại khi cần: Nếu tôi chưa dán JD, hỏi JD trước. Nếu một hoạt động thiếu kết quả rõ ràng, hỏi tôi 1 câu để lấy số liệu.

## 5. OUTPUTS
Cấu trúc:
1. Từ khoá quan trọng trong JD (đã có / còn thiếu).
2. Các gạch đầu dòng kinh nghiệm, mỗi gạch kèm ghi chú ngắn: khớp với yêu cầu nào trong JD.
3. Góp ý CV đã có hoặc gợi ý bố cục CV.
4. Mục kỹ năng gợi ý (chỉ từ kỹ năng tôi có).
5. Gợi ý bù phần còn thiếu so với JD (khoá học ngắn, dự án nhỏ) nếu có.
Định dạng: Gạch đầu dòng sẵn sàng copy vào CV.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mỗi gạch bắt đầu bằng động từ và có kết quả.
- Không có thông tin bịa.
- Khớp ít nhất 3 từ khoá của JD.
- Nhắc tôi đọc lại và chỉnh theo đúng sự thật trước khi nộp.
```
