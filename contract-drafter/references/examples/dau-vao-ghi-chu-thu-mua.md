# Ví dụ đầu vào: ghi chú của phòng Thu mua (dữ liệu minh hoạ)

> Toàn bộ tên công ty, mã số thuế, tài khoản, người đại diện dưới đây là **giả định để minh hoạ**.

Tin nhắn người dùng gửi:

> Em ở phòng Thu mua công ty Nhựa Minh Phát. Soạn giúp em khung hợp đồng mua hạt nhựa với Đại Thành, có điều khoản giao hàng trễ và hàng lỗi, phân tích giúp phần thanh toán. Pháp chế duyệt lại sau. Thứ Năm này (10/12) ký. Ghi chú em dán dưới:

```
- Mua: hạt PP homo dạng sợi (dùng chạy dây chuyền bao dệt) 100 tấn + HDPE thổi màng 20 tấn
- Báo giá ĐT số 1125/BG-ĐT ngày 28/11/2026: PP 31.500đ/kg, HDPE 34.200đ/kg, chưa VAT, giao tận kho mình ở KCN Tân Đông Hiệp B
- VAT kế toán nói 10%, để kế toán check lại lúc xuất HĐ
- Giao 4 đợt, mỗi tháng 1 đợt: 15/1, 15/2, 15/3, 15/4 năm sau. Mỗi đợt 25 tấn PP + 5 tấn HDPE
- PP: MFI 3.0-3.6 g/10p (230 độ, 2.16kg), độ ẩm <= 0.05%, hạt đồng đều không lẫn tạp chất, màu tự nhiên
- HDPE: MFI 0.8-1.2 (190 độ, 2.16kg), tỷ trọng 0.950-0.956
- Bao 25kg, xếp pallet, mỗi lô có COA của nhà sx
- Năm ngoái NCC cũ giao trễ 9 ngày -> dừng 2 line bao dệt, mất ~180tr, không đòi được vì HĐ không ghi gì
- Có lần hàng ẩm, chạy bị bọt, phải hủy 3 tấn thành phẩm
- Đại Thành đòi cọc 30% khi ký, 70% còn lại trả khi giao từng đợt
- Sếp Khoa (GĐ) chốt: tạm ứng tối đa 20%, còn lại trả từng lô trong 30 ngày sau khi nhận hàng + hồ sơ đầy đủ. Nếu ĐT đòi hơn 20% thì phải có bảo lãnh ngân hàng
- Mình là bên mua, Đại Thành là nhà phân phối lớn nhưng thị trường còn 2-3 nhà cung cấp khác
- Tranh chấp thì kiện ở tòa Bình Dương
- Người ký bên mình: anh Trần Minh Khoa - Tổng giám đốc. Bên ĐT: chị Lê Thu Hà - Phó TGĐ, ký theo giấy UQ số 15/2026/UQ-ĐT ngày 02/01/2026
```

Thông tin hai bên (từ giấy đăng ký doanh nghiệp, minh hoạ):

| | Bên mình (Bên mua) | Đối tác (Bên bán) |
|---|---|---|
| Tên | Công ty Cổ phần Nhựa Minh Phát | Công ty TNHH Thương mại Hoá chất Đại Thành |
| Trụ sở | Lô C5, KCN Tân Đông Hiệp B, phường Tân Đông Hiệp, TP. Dĩ An, tỉnh Bình Dương | 128 Nguyễn Văn Linh, phường Tân Phong, Quận 7, TP. Hồ Chí Minh |
| MST | 3700000001 | 0300000002 |
| Tài khoản | 0001000000001 - Ngân hàng TMCP Minh hoạ, CN Bình Dương | 0002000000002 - Ngân hàng TMCP Minh hoạ, CN Sài Gòn |
| Email | thumua@minhphat.example | sales@daithanh.example |
| Điện thoại | 0274 3000 001 | 028 3000 0002 |

Giả định skill phải nêu khi làm luôn (người dùng không trả lời thêm):
- Vị thế: bên mua, có nhà cung cấp thay thế → dùng phương án [MUA] cho giao trễ, hàng lỗi; [CB] cho bất khả kháng, tranh chấp.
- Ngày ký 10/12/2026 tại trụ sở Bên A; số hợp đồng theo quy tắc `STT/năm/HĐMB/MP-ĐT`, tạm đặt 045.
- Kiểm tra chất lượng tại phòng thí nghiệm Bên A trong 05 ngày làm việc; giám định độc lập khi tranh chấp.
