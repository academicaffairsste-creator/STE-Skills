# Từ khoá và tín hiệu trong báo cáo tuần tiếng Việt

Script `collect_reports.py` quét các nhóm từ khoá dưới đây để đánh dấu dòng cần đọc kỹ. Quét từ khoá chỉ là lưới an toàn: **vẫn phải đọc toàn văn**, vì vướng mắc có thể được viết rất nhẹ nhàng hoặc nằm trong bảng.

## 1. Tín hiệu vướng mắc

| Nhóm | Từ / cụm thường gặp | Lưu ý |
|---|---|---|
| Chậm, trễ | chậm, trễ, lùi, dời lịch, không kịp, quá hạn | "lùi" có thể là rủi ro (sắp xảy ra) hoặc vấn đề (đã xảy ra) |
| Chờ người khác | đang chờ, chờ duyệt, chưa nhận, chưa có, chưa chốt, chưa phản hồi | Thường là phụ thuộc chéo → kiểm tra báo cáo của nhóm bị chờ |
| Thiếu nguồn lực | thiếu người, nghỉ việc, nghỉ sinh, nghỉ phép dài, quá tải, làm thêm giờ, trực thêm ca | Làm thêm giờ nhiều tuần liền là vướng mắc, dù người viết coi là bình thường |
| Sự cố | lỗi, sự cố, hỏng, bảo trì, mất dữ liệu, không truy cập được, bị khoá | |
| Khó khăn chung | vướng, khó khăn, tồn tại, trở ngại, hạn chế, bất cập | Tên mục chuẩn của báo cáo |

## 2. Tín hiệu rủi ro (chưa xảy ra)

nếu ... thì, có thể, nguy cơ, rủi ro, em lo, ảnh hưởng tới, hết (tiền/hàng/ngân sách), tăng phí, bị phạt, khiếu nại, đánh giá thấp, không đảm bảo.

Cách đọc: câu "Nếu X thì Y" → rủi ro Y, điều kiện X. Ghi cả hai, kèm thời điểm nếu có.

## 3. Tín hiệu cần quyết định

xin ý kiến, xin chị/anh duyệt, cần chị/anh chốt, nhờ chị/anh, đề xuất, kiến nghị, mong chị/anh xem xét, phê duyệt, chọn phương án, trước ngày ... để kịp.

Câu "đang chờ chị chốt" trong mục **Khó khăn** cũng là việc cần quyết định, dù không nằm trong mục Đề xuất.

## 4. Tín hiệu nhận định

em nghĩ, theo em, có lẽ, chắc là, có thể do, dường như, cảm thấy, em đánh giá, dự kiến, ước tính, khoảng, nghe nói, hình như.

Người viết tự ghi "(nhận định)" hoặc "chưa kiểm chứng" → giữ nguyên nhãn đó.

## 5. Tín hiệu điểm sáng

vượt mục tiêu, kỷ lục, cao nhất, gấp ... lần, tăng ... so với, được khách khen, đề xuất ghi nhận/khen thưởng, lần đầu tiên.

Điểm sáng có tên một người cụ thể (nhất là nhân viên mới) nên giữ tên: quản lý cần biết để ghi nhận.

## 6. Cụm từ che giấu hoặc làm mềm tin xấu

Gặp trong báo cáo gốc → đọc kỹ, đưa câu hỏi vào mục 7. **Không dùng** trong bản tóm tắt (script kiểm tra cảnh báo).

| Cụm từ | Thường có nghĩa là | Câu hỏi lại |
|---|---|---|
| "cơ bản hoàn thành", "về cơ bản" | Chưa xong, còn phần chưa nói | "Còn phần nào chưa xong, khi nào xong?" |
| "sắp xong", "đã xong 90%" (nhiều tuần) | Phần khó nhất chưa làm | "Ngày nào bàn giao được?" |
| "đang tích cực triển khai", "đang cố gắng" | Không có kết quả đo được | "Tuần này xong được việc gì cụ thể?" |
| "hơi chậm một chút", "chậm không đáng kể" | Chậm, chưa rõ bao nhiêu | "Chậm bao nhiêu ngày so với kế hoạch?" |
| "do khách quan" | Nguyên nhân chưa được nêu | "Nguyên nhân cụ thể là gì, đã xử lý thế nào?" |
| "nhìn chung ổn", "tương đối ổn" | Có điểm không ổn | "Điểm nào chưa ổn?" |
| Không có mục khó khăn | Có thể thật sự không có, hoặc ngại nói | Đối chiếu với báo cáo nhóm khác có nhắc tên nhóm này không |

## 7. Tên mục chuẩn của báo cáo tuần

Script nhận diện mục theo các từ trong dòng tiêu đề (dòng ngắn, có số thứ tự, viết hoa, bắt đầu bằng # hoặc kết thúc bằng dấu hai chấm):

| Mục chuẩn | Tên hay gặp |
|---|---|
| Kết quả | Kết quả công việc, Công việc đã làm, Đã hoàn thành, Tiến độ, Số liệu, Tóm tắt, Tình hình thực hiện |
| Khó khăn / vướng mắc | Khó khăn, Vướng mắc, Tồn tại, Vấn đề, Trở ngại, Hạn chế |
| Kế hoạch tuần tới | Kế hoạch tuần tới, Kế hoạch tuần sau, Việc sắp tới, Dự kiến tuần ... |
| Đề xuất / xin ý kiến | Đề xuất, Kiến nghị, Xin ý kiến, Cần hỗ trợ, Đề nghị |

Báo cáo không có tiêu đề mục (viết liền một đoạn, tin nhắn Zalo) sẽ bị script báo "thiếu mục": đọc thủ công, nếu nội dung thật sự có đủ thì không ghi vào mục 6.
