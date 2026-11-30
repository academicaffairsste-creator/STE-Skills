# Nhóm lệnh: Tìm việc

Gồm `jobs`. Mục tiêu: tìm tin tuyển dụng phù hợp, **chỉ đề xuất tin còn hạn**, và **thống kê riêng** các tin đã hết hạn.

---

## `jobs`: tìm việc phù hợp và kiểm tra hạn

- **Mục đích:** đưa cho người dùng danh sách tin tuyển dụng còn nộp được, xếp theo mức phù hợp và độ gấp; đồng thời cho biết có bao nhiêu tin đã quá hạn để họ không mất thời gian.
- **Khi nào dùng:** người dùng nói "tìm việc giúp mình", "có tin tuyển dụng nào phù hợp không", hoặc sau khi `kickoff`/`pitch` khi đã rõ mục tiêu.
- **Cần từ người dùng (hỏi từng câu một, chỉ hỏi điều còn thiếu):**
  1. Vị trí mong muốn (có thể vài tên gọi khác nhau).
  2. Địa điểm hoặc hình thức (tại chỗ / từ xa / kết hợp).
  3. Cấp bậc và ngành (nếu chưa biết từ hồ sơ).
  4. Mức lương mong muốn hoặc các điều kiện không thể thương lượng (nếu có).
  5. CV hoặc tóm tắt kinh nghiệm để đánh giá mức phù hợp (nếu có; xem `lenh-ho-so-ket-noi.md`).
- **Công cụ:** cần khả năng tìm kiếm web. Nếu không có, **nói rõ** và nhờ người dùng dán đường dẫn hoặc nội dung các tin họ tìm thấy để kiểm tra hạn và đánh giá. **Không bao giờ bịa tin tuyển dụng, công ty, đường dẫn hay ngày.**

## Quy tắc kiểm tra hạn (bắt buộc)

1. Xác định **ngày hôm nay** (từ ngữ cảnh hệ thống; nếu không chắc, hỏi người dùng) và dùng nó để so sánh.
2. Với **mỗi tin**, ghi lại: tên vị trí, công ty, địa điểm, **hạn nộp**, **ngày đăng**, nguồn (đường dẫn), ngày kiểm tra.
3. Phân loại vào **một** trong bốn trạng thái:

| Trạng thái | Điều kiện |
|---|---|
| **Còn hạn** | Có hạn nộp từ hôm nay trở đi; hoặc tin ghi đang nhận hồ sơ và đăng chưa quá 30 ngày |
| **Sắp hết hạn** | Còn hạn nhưng hạn nộp trong vòng 7 ngày tới (đánh dấu ưu tiên) |
| **Đã hết hạn** | Hạn nộp trước hôm nay; hoặc trang ghi "đã đóng", "ngừng nhận hồ sơ", "expired", "no longer accepting"; hoặc đường dẫn không còn tồn tại |
| **Chưa rõ hạn** | Không có hạn nộp và (không có ngày đăng, hoặc đăng quá 30 ngày) |

4. **Không đoán hạn.** Nếu không tìm thấy thông tin thì xếp "Chưa rõ hạn" và nói rõ lý do.
5. Ngưỡng 7 và 30 ngày là mặc định; người dùng có thể đổi.

## Cách trình bày kết quả

1. **Tóm tắt thống kê** (đầu tiên):

```
Đã tìm [N] tin | Còn hạn [a] (trong đó sắp hết hạn [b]) | Đã hết hạn [c] | Chưa rõ hạn [d]
Nguồn có nhiều tin hết hạn: [tên nguồn] ([x]/[y] tin)
```

2. **Danh sách đề xuất (chỉ tin Còn hạn và Sắp hết hạn):** bảng gồm số thứ tự, vị trí, công ty, địa điểm, hạn nộp (kèm "còn X ngày"), mức phù hợp (Cao / Trung bình / Thấp kèm lý do một dòng), đường dẫn. **Sắp xếp:** tin sắp hết hạn có mức phù hợp cao trước, rồi theo mức phù hợp giảm dần.
3. **Mục riêng: "Đã hết hạn (không đề xuất nộp)":** bảng ngắn gồm vị trí, công ty, hạn nộp, nguồn, lý do xếp hết hạn. Mục này **tách hẳn** khỏi danh sách đề xuất và chỉ để người dùng tham khảo (ví dụ xem mức lương, yêu cầu thị trường, hoặc công ty hay tuyển lại).
4. **Mục riêng: "Chưa rõ hạn":** liệt kê kèm gợi ý "nên xác nhận trên trang gốc trước khi nộp".
5. **Mức phù hợp:** chỉ đánh giá khi có CV hoặc tóm tắt kinh nghiệm; dựa trên yêu cầu của tin so với bằng chứng người dùng cung cấp, gắn nhãn độ tin cậy. Không có thông tin thì ghi "chưa đánh giá".

## Lưu ý

- **Mặc định không đưa tin hết hạn vào danh sách đề xuất.** Chỉ hiển thị chi tiết khi người dùng yêu cầu xem.
- Hạn nộp có thể thay đổi hoặc tin có thể bị đóng sớm. Luôn nhắc **xác nhận trên trang gốc trước khi nộp**.
- Nếu hầu hết tin tìm được đã hết hạn, nói thẳng và gợi ý mở rộng điều kiện tìm (đổi tên vị trí, nới địa điểm) thay vì đề xuất tin cũ.
- Nếu người dùng chỉ yêu cầu "lọc những tin hết hạn" hoặc "thống kê tin hết hạn", chỉ xuất phần thống kê và bảng hết hạn.
- Lưu các tin người dùng quan tâm vào **Nhật ký kết quả** (công ty, vị trí, hạn nộp, trạng thái) để theo dõi.
- **Tiếp theo:** với tin được chọn → đọc hiểu mô tả công việc (`decode`), chỉnh CV theo tin (`resume`), trả lời câu hỏi ứng tuyển (`apply`), hoặc tìm hiểu công ty (`research`).
