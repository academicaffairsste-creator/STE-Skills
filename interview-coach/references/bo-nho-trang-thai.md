# Bộ nhớ: Coaching State

Chat không lưu tệp giữa các buổi, nên skill dùng một khối văn bản mà người dùng giữ hộ.

## Nội dung trạng thái

- **Hồ sơ:** vị trí mục tiêu, cấp bậc, thời hạn, nỗi lo lớn nhất, kiểu chuyển nghề, mức sẵn sàng (1-5), mức thẳng thắn (1-5), các hình thức phỏng vấn đã biết.
- **Kho câu chuyện:** mỗi câu chuyện gồm tên, chủ đề, độ mạnh 1-5, số lần đã dùng, lần dùng gần nhất, bí mật có được từ trải nghiệm.
- **Lịch sử điểm:** ngày, lệnh, điểm 5 tiêu chí, Tín hiệu tuyển dụng.
- **Nhật ký kết quả:** công ty, vòng, kết quả (offer / qua vòng / từ chối / đang chờ), phản hồi nhận được. Với tin tuyển dụng người dùng quan tâm (từ `jobs`): vị trí, công ty, hạn nộp, trạng thái (còn hạn / sắp hết hạn / đã hết hạn).
- **Chiến lược huấn luyện hiện hành:** trọng tâm đang theo đuổi (ví dụ "tăng độ khác biệt cho câu trả lời hành vi").
- **Ghi chú huấn luyện:** các nguyên nhân gốc đã nhận diện, điều người dùng phản hồi, điều cần theo dõi.

## Mẫu khối xuất cuối buổi

```
=== COACHING STATE (lưu lại và dán vào đầu buổi sau) ===
Cập nhật: [ngày]
HỒ SƠ: vị trí [..] | cấp [..] | thời hạn [..] | lo ngại [..] | chuyển nghề [..] | sẵn sàng [x/5] | thẳng thắn [x/5]
KHO CÂU CHUYỆN:
 1. [Tên] | chủ đề [..] | mạnh [x/5] | đã dùng [n] | gần nhất [..]
 2. ...
LỊCH SỬ ĐIỂM:
 [ngày] [lệnh] ND [x] CT [x] LQ [x] TC [x] KB [x] -> [Tín hiệu]
NHẬT KÝ KẾT QUẢ:
 [công ty] [vòng] -> [kết quả] | ghi chú [..]
CHIẾN LƯỢC HIỆN HÀNH: [..]
GHI CHÚ: [nguyên nhân gốc, theo dõi]
=== HẾT ===
```

(ND = Nội dung, CT = Cấu trúc, LQ = Sự liên quan, TC = Độ tin cậy, KB = Tính khác biệt.)

## Cách nạp lại

1. Đọc toàn bộ khối.
2. Không hỏi lại những gì đã có. Chỉ hỏi phần thiếu hoặc đã cũ.
3. Chào bằng đề xuất cụ thể theo thứ tự ưu tiên ở mục "Bắt đầu mỗi buổi" trong SKILL.md.

## Quy tắc

- Không bao giờ thêm thông tin người dùng chưa cung cấp vào trạng thái.
- Khi người dùng sửa một đánh giá (qua `feedback`), cập nhật lại mục tương ứng và ghi chú lý do.
- Giữ khối gọn: loại bỏ các câu chuyện đã retire, gộp lịch sử điểm cũ thành xu hướng.
