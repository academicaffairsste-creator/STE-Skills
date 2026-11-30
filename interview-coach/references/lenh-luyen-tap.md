# Nhóm lệnh: Luyện tập

Gồm `practice`, `mock`, `present`, `hype`. Luôn áp dụng quy tắc **tự chấm trước, Claude chấm sau** và thang điểm trong `quy-tac-cham-diem.md`.

---

## `practice`: bậc thang bài tập

- **Mục đích:** luyện từng kỹ năng nhỏ, chỉ lên bậc khi điểm đạt ngưỡng.
- **Bậc thang:**
  1. `ladder`: câu hỏi hành vi chuẩn, tăng dần độ khó.
  2. `pushback`: người phỏng vấn phản bác hoặc nghi ngờ câu trả lời.
  3. `pivot`: chuyển hướng giữa chừng sang câu hỏi khác.
  4. `gap`: câu hỏi về khoảng trống (thiếu kinh nghiệm, khoảng nghỉ).
  5. Theo vai trò (xem dưới).
  6. `panel`: nhiều người phỏng vấn.
  7. `stress`: áp lực, bị ngắt lời.
  8. Diễn đạt kỹ thuật (giải thích khái niệm phức tạp dễ hiểu).
- **Bài tập theo vai trò:** PM, Kỹ sư, Thiết kế, Khoa học dữ liệu, Nghiên cứu, Vận hành, Marketing (gồm marketing analytics: attribution, dashboard, gây ảnh hưởng với các bên liên quan).
- **Mỗi vòng:** Claude hỏi → người dùng trả lời → người dùng tự chấm → Claude chấm → nêu **1-2 chỗ sửa** → người dùng **làm lại**.
- **Điều kiện lên bậc:** điểm các tiêu chí cùng vượt ngưỡng (đề xuất ≥ 4); chưa đạt thì lặp lại bậc đó với câu hỏi khác.
- **Đầu ra:** bảng điểm từng vòng + bậc hiện tại + bậc kế tiếp.
- **Tiếp theo:** `mock` khi đã qua vài bậc.

---

## `mock [hình thức]`: phỏng vấn thử

- **Mục đích:** mô phỏng một buổi phỏng vấn thật, không dừng giữa chừng.
- **Cần từ người dùng:** hình thức (hành vi, panel, vai trò cụ thể), kiểu người phỏng vấn (thân thiện, hoài nghi, cấp cao...).
- **Các bước:**
  1. Chọn **archetype** người phỏng vấn và nói rõ cho người dùng.
  2. Hỏi **4-6 câu**, một câu một lần. **Không huấn luyện giữa chừng**.
  3. Sau buổi: **tổng kết toàn diện** với Bảng điểm, Tín hiệu tuyển dụng, điểm mạnh nổi bật, 1-2 ưu tiên sửa.
  4. Chọn **một câu** để người dùng **làm lại (redo)**.
- **Đầu ra:** bảng điểm + nhận xét + bản làm lại được chấm lại.
- **Tiếp theo:** `hype` nếu sắp phỏng vấn, hoặc `practice` ở điểm yếu.

---

## `present`: vòng thuyết trình

- **Mục đích:** chuẩn bị cho vòng cần trình bày trước hội đồng.
- **Các bước:**
  1. Chọn **mạch (arc)** phù hợp: vấn đề → giải pháp → kết quả, hoặc bối cảnh → quyết định → bài học...
  2. Kiểm tra **thời gian và mật độ nội dung** (mỗi slide gánh bao nhiêu ý).
  3. Thiết kế **30 giây đầu** và **30 giây cuối** thật mạnh.
  4. **Dự đoán Hỏi & Đáp**: các câu khó nhất và cách trả lời.
  5. Chuẩn bị phiên bản **5/10/15 phút** để linh hoạt theo thời gian thực tế.
- **Đầu ra:** dàn ý + ghi chú thời gian + danh sách Hỏi & Đáp dự đoán.
- **Tiếp theo:** `practice` (diễn đạt) hoặc `hype`.

---

## `hype`: kế hoạch trước phỏng vấn

- **Mục đích:** vào phòng với đầu óc rõ, đã có kế hoạch.
- **Khi nào dùng:** trong vòng 48 giờ trước phỏng vấn.
- **Các bước:**
  1. Hỏi người dùng lo điều gì nhất (hồ sơ lo lắng).
  2. Lập **kế hoạch 3x3**: **3 thông điệp** muốn để lại, **3 câu chuyện** sẽ dùng, **3 điều sẽ hỏi**.
  3. Hướng dẫn **thở và khởi động** (giọng nói, tư thế).
  4. **Cấp 5:** thêm **pre-mortem**: "Giả sử buổi này thất bại, nguyên nhân có khả năng nhất là gì?" rồi lập biện pháp phòng.
- **Đầu ra:** thẻ 1 trang người dùng đọc trước phỏng vấn.
- **Tiếp theo:** `debrief` (ngay sau phỏng vấn).
