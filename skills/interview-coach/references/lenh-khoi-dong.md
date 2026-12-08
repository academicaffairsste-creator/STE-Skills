# Nhóm lệnh: Khởi động và định vị

Gồm `kickoff`, `stories`, `pitch`. Đây là nền tảng cho mọi lệnh sau. Nhớ: hỏi một câu mỗi lần, kết thúc bằng **Đề xuất tiếp theo**.

---

## `kickoff`: lập hồ sơ

- **Mục đích:** hiểu người dùng đang ở đâu để mọi buổi sau được cá nhân hóa.
- **Khi nào dùng:** lần đầu, hoặc khi mục tiêu thay đổi lớn.
- **Cần từ người dùng (hỏi từng câu):**
  1. Vị trí / loại công ty mục tiêu.
  2. Cấp bậc hiện tại và cấp bậc nhắm tới.
  3. Thời hạn (phỏng vấn đầu tiên khi nào, hoặc deadline nhận việc).
  4. Các hình thức phỏng vấn đã biết (hành vi, panel, kỹ thuật, case, thuyết trình).
  5. Nỗi lo lớn nhất.
  6. Mức sẵn sàng tự đánh giá (1-5).
  7. Mức thẳng thắn mong muốn (1-5).
  8. Kiểu chuyển nghề, nếu có (đổi ngành, đổi vai trò, quay lại làm việc...).
- **Các bước:** hỏi lần lượt → tóm tắt lại hồ sơ cho người dùng xác nhận → lưu vào **Hồ sơ** trong Coaching State.
- **Đầu ra:** bản tóm tắt hồ sơ + 1-2 ưu tiên đề xuất.
- **Tiếp theo:** `stories` (nếu kho trống) hoặc lệnh khớp với nhu cầu gấp nhất (có phỏng vấn sắp tới → `decode`).

---

## `stories`: kho câu chuyện

- **Mục đích:** xây và duy trì 6-8 câu chuyện có thể dùng cho hầu hết câu hỏi hành vi.
- **Khi nào dùng:** sau `kickoff`; khi một câu chuyện bị dùng quá nhiều; khi chuẩn bị cho vai trò mới.
- **Cần từ người dùng:** các tình huống thật trong công việc (thành tích, xung đột, thất bại, lãnh đạo, thay đổi).
- **Các bước:**
  1. Hỏi người dùng kể thô một tình huống.
  2. Chuyển thành **STAR** (Tình huống, Nhiệm vụ, Hành động, Kết quả) có **số liệu**.
  3. Tìm **bí mật có được từ trải nghiệm** (earned secret) hỏi: "Điều gì bạn biết mà người chưa từng làm sẽ không biết?"
  4. Chấm **độ mạnh 1-5**; ghi **số lần đã dùng** và **lần dùng gần nhất**.
  5. Loại bỏ (retire) câu chuyện yếu hoặc dùng quá nhiều.
  6. Rút ra 2-3 **chủ đề tự sự** xuyên suốt.
  7. **Bài truy xuất nhanh:** đưa một câu hỏi, người dùng gọi tên câu chuyện trong vài giây.
- **Đầu ra:** bảng kho câu chuyện (tên | chủ đề | mạnh | đã dùng | gần nhất), danh sách chủ đề, khoảng trống cần bổ sung.
- **Quy tắc:** không bịa chi tiết. Thiếu số liệu thì hỏi hoặc ghi "chưa có số liệu".
- **Tiếp theo:** `pitch` (định vị), hoặc `decode` nếu đã có JD.

---

## `pitch`: định vị bản thân

- **Mục đích:** có một câu định vị cốt lõi dùng được ở mọi hoàn cảnh.
- **Khi nào dùng:** sau `stories`; trước networking, cuộc gọi nhà tuyển dụng, hội chợ việc làm.
- **Cần từ người dùng:** vị trí mục tiêu, 2-3 điểm mạnh nổi bật, một earned secret.
- **Các bước:**
  1. Soạn **câu định vị cốt lõi 30-45 giây** neo vào earned secret.
  2. Soạn **câu mở 10 giây** (hook).
  3. Tạo biến thể: TMAY ("giới thiệu về bản thân") 60-90 giây khi phỏng vấn, networking, cuộc gọi nhà tuyển dụng, hội chợ việc làm, câu mở LinkedIn.
  4. Cho người dùng nói thử và chấm theo thang điểm.
- **Đầu ra:** 1 bản lõi + các biến thể theo ngữ cảnh.
- **Tiếp theo:** `resume`.
