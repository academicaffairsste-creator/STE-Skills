# Kiểm tra nhất quán nội bộ hợp đồng

Lỗi nhất quán không làm hợp đồng "bất lợi" theo nghĩa thương mại, nhưng là nguồn tranh chấp phổ biến: khi số bằng số và bằng chữ khác nhau, khi tham chiếu sai điều, hai bên sẽ hiểu theo hướng có lợi cho mình. Sửa lỗi này trước khi ký là việc dễ được đối tác chấp nhận nhất.

## Phần script làm (scripts/extract_contract.py)

| Kiểm tra | Mức | Cách xử lý trong báo cáo |
|---|---|---|
| Số tiền bằng số khác bằng chữ | LỖI | Ghi cả hai giá trị; đề xuất sửa theo con số khớp với các điều khoản khác (đơn giá × số lượng, phí tháng × số tháng) |
| Ô "Tổng cộng" trong bảng khác tổng các dòng | LỖI | Tính lại, ghi chênh lệch |
| Ngày không tồn tại (31/04, 29/02 năm không nhuận) | LỖI | Hỏi đối tác ngày đúng, không tự đoán |
| Tham chiếu "Điều x", "khoản y Điều x", "Điều x.y" không có | LỖI | Đề xuất điều đúng theo nội dung nếu rõ ràng, nếu không thì hỏi |
| Số Điều trùng hoặc nhảy cóc | LỖI | Thường do đối tác xoá/chèn điều từ mẫu cũ: hỏi điều bị xoá là gì |
| Tỷ lệ phạt vượt ngưỡng | CẢNH BÁO | Đưa vào nhóm Phạt vi phạm (mục 3), không đưa vào mục 6 |
| Phụ lục được nhắc nhưng không có trong file | CẢNH BÁO | Yêu cầu đối tác gửi; nếu phụ lục chứa tiêu chí nghiệm thu, giá → điều khoản thiếu mức Đỏ |
| Tên bên viết khác nhau | CẢNH BÁO | Đối chiếu Giấy chứng nhận đăng ký doanh nghiệp; đề xuất dùng tên gọi tắt "Bên A/Bên B" |
| "Bên X" dùng nhưng chưa định nghĩa | CẢNH BÁO | Thường do ghép từ mẫu khác (Bên Mua/Bên A lẫn lộn) |

Script chỉ đọc được văn bản có cấu trúc "Điều 1.", "1.1.", "khoản 1"; tham chiếu tới luật ("Điều 301 Luật Thương mại") được bỏ qua. Kết quả "Điểm nóng" là danh sách dòng cần đọc kỹ, không phải kết luận.

## Phần Claude phải tự kiểm tra (script không làm được)

1. **Số tiền giữa các điều**: giá tại điều Giá có khớp tổng phụ lục, tổng giá trị = đơn giá × số lượng / phí tháng × số tháng không; thuế GTGT đã gồm hay chưa được ghi thống nhất.
2. **Thời hạn**: ngày hiệu lực, ngày hết hạn, số tháng ghi bằng chữ có khớp; mốc thanh toán, giao hàng nằm trong thời hạn hợp đồng; ngày ký không sau ngày bắt đầu thực hiện mà không có giải thích.
3. **Tên gọi và thông tin các bên**: tên, mã số doanh nghiệp, người đại diện ở phần đầu khớp phần chữ ký; người ký có giấy uỷ quyền còn hiệu lực.
4. **Thuật ngữ định nghĩa**: dùng cùng một nghĩa trong toàn văn ("Hàng hoá" có lúc là toàn bộ, có lúc là một lô).
5. **Mâu thuẫn nội dung**: hai điều quy định khác nhau cho cùng việc (ví dụ thời hạn thanh toán ở Điều 3 là 30 ngày, ở phụ lục là 45 ngày); quy tắc ưu tiên giữa hợp đồng và phụ lục.
6. **Song ngữ**: số liệu, ngày, tên bên ở bản tiếng Anh và tiếng Việt khớp nhau; điều khoản ngôn ngữ ưu tiên.
7. **Số bản và chữ ký**: số bản mỗi bên giữ hợp lý; có chỗ ký nháy từng trang nếu cần.

## Cách ghi vào mục 6 của báo cáo

Mỗi lỗi một dòng: Vị trí (Điều, khoản hoặc phụ lục) | Vấn đề (nêu cả giá trị sai) | Đề xuất xử lý (giá trị đúng, hoặc "hỏi đối tác"). Mọi LỖI script phát hiện phải có dòng tương ứng; `scripts/check_review.py --contract` sẽ đếm và báo nếu thiếu.
