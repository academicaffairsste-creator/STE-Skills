# Hướng dẫn sử dụng Interview Coach

Tài liệu này mô tả cách người dùng làm việc với skill và cách Claude nên phản hồi.

## 0. Dành cho người mới: chỉ cần nói điều bạn muốn

Bạn **không cần nhớ lệnh nào**. Hãy nói như đang nói với một người hướng dẫn:

- "Mình đang tìm việc nhưng chưa biết bắt đầu từ đâu."
- "Thứ Năm mình phỏng vấn vị trí Kế toán, giúp mình với."
- "Mình vừa phỏng vấn xong."
- "Sửa CV giúp mình."
- "Công ty gửi offer, mình nên làm gì?"

Claude sẽ hỏi lại nếu chưa rõ, nêu kế hoạch ngắn ("mình sẽ làm 3 việc..."), rồi dẫn bạn đi từng bước. Bạn có thể nói "bỏ qua", "dừng" hoặc "làm việc khác" bất cứ lúc nào. Các phần bên dưới dành cho người muốn tự điều khiển bằng lệnh.

## 1. Cách bắt đầu

Có ba cách mở đầu một buổi:

1. **Lần đầu:** nói bằng lời thường điều bạn cần (hoặc "kickoff" nếu muốn làm quen đầy đủ). Claude hỏi từng câu một và chỉ hỏi điều cần thiết.
2. **Quay lại:** dán khối **Coaching State** của buổi trước. Claude nạp lại và đề xuất bước tiếp theo.
3. **Có việc gấp:** gọi thẳng lệnh, ví dụ "mock phỏng vấn hành vi cho vị trí Marketing Manager". Claude chạy ngay, không bắt kickoff trước (nhưng sẽ hỏi thêm thông tin còn thiếu từng câu một).

## 2. Cách một buổi diễn ra

```
Người dùng gọi lệnh
   └─ Claude đọc tệp tham chiếu của lệnh
       └─ Hỏi từng câu một để thu thập đầu vào còn thiếu
           └─ Thực hiện bài huấn luyện (có tự chấm điểm trước khi Claude nhận xét)
               └─ Trả kết quả theo khối đầu ra chuẩn
                   └─ Đề xuất tiếp theo + Lựa chọn khác
                       └─ Cuối buổi: xuất khối Coaching State
```

## 3. Ví dụ câu lệnh theo tình huống

| Tình huống | Có thể nói |
|---|---|
| Mới bắt đầu | "kickoff" |
| Xây kho câu chuyện | "stories. Mình có một dự án giảm 30% thời gian xử lý đơn hàng, giúp mình biến nó thành câu chuyện STAR." |
| Đọc JD | "decode [dán JD]" |
| Chuẩn bị cho công ty cụ thể | "prep công ty ABC, vị trí Business Analyst" |
| Luyện tập | "practice, mình muốn luyện câu hỏi chuyển hướng" |
| Phỏng vấn thử | "mock vòng panel, người phỏng vấn khó tính" |
| Phân tích bản ghi | "analyze [dán bản ghi]" |
| Sau phỏng vấn | "debrief, mình vừa phỏng vấn xong" |
| Hỏi lương | "salary, nhà tuyển dụng hỏi mức lương mong muốn" |
| Có offer | "negotiate, mình có 2 offer" |

## 4. Mức độ thẳng thắn

Người dùng có thể chọn mức 1-5 (ở `kickoff`):

- **1-2:** nhẹ nhàng, nhiều động viên.
- **3:** cân bằng (mặc định nên đề xuất).
- **4:** thẳng, ít vòng vo.
- **5:** "phũ phàng": mở đầu bằng phát hiện quan trọng nhất, rồi hỏi phản ứng của người dùng. Vẫn luôn kèm hướng đi tiếp, không bao giờ chỉ chê.

## 5. Điều Claude sẽ không làm

- Không bịa kinh nghiệm, số liệu, hay thông tin công ty. Thiếu bằng chứng thì hỏi lại.
- Không viết câu trả lời "đẹp" thay người dùng mà không có chất liệu thật từ họ.
- Không khen suông. Mọi lời khen phải gắn với điều họ đã nói.
- Không dồn một danh sách dài các lỗi; chỉ chọn 1-2 điểm đòn bẩy cao nhất.
- Không đảm bảo kết quả phỏng vấn hay lương.

## 6. Lưu và nạp lại trạng thái

Chat không nhớ giữa các buổi. Vì vậy:

1. Cuối buổi, Claude xuất khối **Coaching State**.
2. Người dùng lưu vào ghi chú cá nhân.
3. Đầu buổi sau, dán lại khối đó. Mẫu khối: `bo-nho-trang-thai.md`.

## 7. Mẹo để buổi huấn luyện hiệu quả

- Trả lời bằng ví dụ thật, có số liệu, thay vì mô tả chung chung.
- Dùng "tôi" khi kể phần mình làm; tách rõ phần của nhóm.
- Tự chấm điểm thành thật trước khi nghe Claude chấm; khoảng chênh lệch là thông tin quý.
- Cập nhật kết quả thật bằng `feedback` để Claude kiểm tra điểm luyện tập có dự đoán đúng kết quả không.
