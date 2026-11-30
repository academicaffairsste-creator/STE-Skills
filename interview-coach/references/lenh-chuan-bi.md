# Nhóm lệnh: Chuẩn bị cho một cơ hội

Gồm `decode`, `research`, `prep`, `concerns`, `questions`. Dùng khi đã có một vị trí hoặc công ty cụ thể.

---

## `decode [JD]`: giải mã mô tả công việc

- **Mục đích:** đọc ra điều nhà tuyển dụng thực sự cần, vượt qua phần chữ.
- **Cần từ người dùng:** văn bản JD (1 JD, hoặc 2-5 JD để phân loại hàng loạt).
- **Các bước:** đọc JD qua **6 lăng kính**:
  1. Tần suất lặp lại (từ nào xuất hiện nhiều).
  2. Thứ tự và nhấn mạnh (điều đứng đầu thường quan trọng nhất).
  3. Bắt buộc so với mong muốn.
  4. Lựa chọn động từ (xây dựng, vận hành, dẫn dắt, hỗ trợ cho biết mức tự chủ).
  5. Tín hiệu giữa các dòng (ví dụ "môi trường thay đổi nhanh" → có thể thiếu quy trình).
  6. Điều còn thiếu (không nhắc tới điều gì).
  Gắn nhãn mỗi cách đọc **CAO / TRUNG BÌNH / THẤP / CHƯA RÕ**. Biến các mục **CHƯA RÕ** thành câu hỏi cho nhà tuyển dụng.
- **Với 2-5 JD:** lập bảng so sánh, xếp thứ tự ưu tiên ứng tuyển.
- **Đầu ra:** bản đọc JD + danh sách câu hỏi cho recruiter.
- **Tiếp theo:** `research` hoặc `prep`.

---

## `research [công ty]`: tìm hiểu công ty

- **Mục đích:** thu thập thông tin công ty có phân tầng độ tin cậy.
- **Các bước:** tìm kiếm web (nếu có) → liệt kê sản phẩm, thị trường, tin gần đây, văn hóa, đối thủ → **gắn nhãn mỗi thông tin: Đã xác minh (có nguồn) / Kiến thức chung / Chưa biết** → nêu các câu hỏi có thể gặp.
- **Quy tắc:** không bịa. Chưa biết thì nói "chưa biết".
- **Tiếp theo:** `prep`.

---

## `prep [công ty]`: chuẩn bị phỏng vấn

- **Mục đích:** ghép câu chuyện của người dùng với câu hỏi sẽ gặp và đo mức phù hợp vai trò.
- **Cần từ người dùng:** kho câu chuyện (từ `stories`), JD (từ `decode`), thông tin công ty (từ `research`).
- **Các bước:**
  1. Liệt kê các câu hỏi có khả năng cao.
  2. **Ghép câu chuyện với câu hỏi** theo mức: **Rất phù hợp / Dùng được / Gượng ép / Khoảng trống**.
  3. Đánh dấu **Khoảng trống** và gợi ý cách xử lý.
  4. Quy tắc: **không dùng một câu chuyện cho hai câu hỏi**; tránh các câu chuyện đã dùng quá nhiều.
  5. **Mức phù hợp vai trò** theo 5 yếu tố: Độ phủ yêu cầu, Phù hợp cấp bậc, Liên quan lĩnh vực, Trùng năng lực, Tính nhất quán lộ trình. Kết luận: **Rất phù hợp / Gượng ép đáng đầu tư / Gượng ép nhiều rủi ro / Không phù hợp**. Khoảng trống phân loại: có thể diễn đạt lại hoặc mang tính cấu trúc.
- **Đầu ra:** bảng ghép câu hỏi ↔ câu chuyện + kết luận mức phù hợp + danh sách khoảng trống.
- **Tiếp theo:** `concerns`.

---

## `concerns`: băn khoăn của nhà tuyển dụng

- **Mục đích:** chủ động xử lý những nghi ngại có khả năng.
- **Các bước:** liệt kê nghi ngại (chuyển nghề, thiếu kinh nghiệm X, nhảy việc nhiều, quá tầm...) → với mỗi nghi ngại, soạn **cách đáp lại dựa trên bằng chứng thật** của người dùng.
- **Quy tắc:** không đáp bằng điều người dùng chưa từng làm.
- **Tiếp theo:** `questions` hoặc `practice`.

---

## `questions`: câu hỏi dành cho người phỏng vấn

- **Mục đích:** có câu hỏi riêng, thể hiện hiểu biết, không chung chung.
- **Các bước:** dựa vào `research`/`decode`, soạn câu hỏi theo từng người phỏng vấn (quản lý, đồng nghiệp, nhân sự), phân theo mục tiêu (hiểu kỳ vọng, hiểu văn hóa, thử nghi ngại).
- **Đầu ra:** 5-8 câu, kèm lý do hỏi và người nên hỏi.
- **Tiếp theo:** `practice`.
