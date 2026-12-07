# Chi phí, thuế, thanh toán và điều khoản trong proposal

Phần này hướng dẫn trình bày giá trong proposal dịch vụ B2B tại Việt Nam. **Không phải tư vấn thuế hoặc pháp lý**; thuế suất và căn cứ pháp lý luôn cần kế toán/pháp chế xác nhận và **đối chiếu văn bản hiện hành**.

## 1. Cấu trúc bảng chi phí chuẩn

| STT | Mã | Hạng mục | Đơn vị | Số lượng | Đơn giá (VNĐ) | Thành tiền (VNĐ) |
|---|---|---|---|---|---|---|

Sau các dòng hạng mục là các dòng tổng theo đúng thứ tự:
1. **Cộng** = tổng Thành tiền.
2. **Chiết khấu x%** (nếu có) = Cộng x x%, ghi số âm.
3. **Cộng sau chiết khấu** = Cộng - Chiết khấu.
4. **Thuế GTGT y%** = Cộng sau chiết khấu x y% (hoặc "Thuế GTGT (không chịu thuế)" = 0).
5. **Tổng cộng** = Cộng sau chiết khấu + Thuế GTGT.
6. Dòng **Bằng chữ:** dưới bảng, viết hoa chữ đầu, kết thúc "đồng".

Quy ước số: dấu chấm phân cách hàng nghìn (146.740.000), đơn vị VNĐ ở tiêu đề cột, không ghi "đ" trong từng ô. Làm tròn đến đồng (làm tròn thông thường) ở chiết khấu và thuế. Mã hạng mục khớp bảng giá trong file cấu hình công ty để script đối chiếu.

Lệnh tạo bảng:
```bash
python scripts/pricing.py bang_gia.csv --chiet-khau 8 --vat 10 -o bang_chi_phi.md
python scripts/pricing.py --doc-so 146740000
```

## 2. Thuế giá trị gia tăng (GTGT) - lưu ý thực tế

- Thuế suất phổ biến cho dịch vụ tư vấn, triển khai: 10%. Nhà nước có thể áp dụng **giảm thuế GTGT theo từng thời kỳ** (ví dụ giảm 2% xuống 8% cho một số nhóm hàng hóa, dịch vụ theo nghị quyết của Quốc hội và nghị định hướng dẫn). Không tự áp 8%; hỏi kế toán thuế suất áp dụng tại thời điểm xuất hóa đơn.
- Một số dịch vụ có thể **không chịu thuế GTGT** theo Luật Thuế GTGT (ví dụ dạy học, dạy nghề theo quy định; sản phẩm, dịch vụ phần mềm). Việc một khóa đào tạo doanh nghiệp hay một gói phần mềm có thuộc diện không chịu thuế hay không phụ thuộc hồ sơ, giấy phép cụ thể → kế toán xác nhận.
- Hạng mục có thuế suất khác nhau trong cùng proposal: tách 2 bảng (hoặc 2 nhóm dòng) với dòng thuế riêng, rồi cộng Tổng cộng chung; ghi rõ trong Điều khoản.
- Luôn thêm câu: "Thuế GTGT áp dụng theo quy định tại thời điểm xuất hóa đơn."
- Khách hỏi "giá đã gồm VAT chưa": tổng trong tóm tắt điều hành ghi rõ "(đã gồm thuế GTGT)".

## 3. Chiết khấu

| Tình huống | Cách làm |
|---|---|
| Khách nêu trần ngân sách đã gồm thuế | Tính ngược: Tổng tối đa / (1 + thuế suất) = mức trước thuế tối đa; điều chỉnh phạm vi trước, chiết khấu sau |
| Muốn tạo động lực ký sớm | Chiết khấu có điều kiện: "áp dụng khi ký hợp đồng trong thời hạn hiệu lực báo giá" |
| Chiết khấu vượt mức sales được tự quyết (file cấu hình) | Không ghi vào proposal khi chưa có người có thẩm quyền duyệt; script báo lỗi |
| Giảm giá từng dòng | Tránh; nên chiết khấu tổng để giữ đơn giá niêm yết. Nếu bắt buộc, ghi đơn giá đã giảm và script sẽ cảnh báo "thấp hơn giá niêm yết" |
| Tặng kèm hạng mục | Ghi dòng riêng, đơn giá thật, rồi chiết khấu tương ứng (minh bạch giá trị) |

## 4. Phương án giá (khi chưa rõ ngân sách)

Chào 3 phương án giúp khách chọn "có hay không" thành "chọn cái nào":
- **Cơ bản:** xử lý 1-2 vấn đề ưu tiên cao nhất.
- **Khuyến nghị:** xử lý toàn bộ vấn đề (đánh dấu khuyến nghị).
- **Mở rộng:** thêm phạm vi/hỗ trợ dài hơn.
Mỗi phương án một bảng chi phí đầy đủ (chạy `pricing.py` cho từng phương án) và ghi rõ V nào được xử lý.

## 5. Tiến độ thanh toán

- Tổng các đợt = Tổng cộng (kiểm tra bằng phép cộng; đợt cuối lấy phần còn lại để tránh lệch do làm tròn).
- Gắn mỗi đợt với một sự kiện kiểm chứng được (ký hợp đồng, biên bản nghiệm thu, kết thúc hỗ trợ), kèm thời hạn ("trong 7 ngày làm việc kể từ ...").
- Mẫu thường gặp: 30-50% tạm ứng - phần lớn sau nghiệm thu - 5-10% sau bảo hành/hỗ trợ.

## 6. Điều khoản và giả định nên có

| Nhóm | Câu mẫu |
|---|---|
| Phạm vi | "Báo giá tính cho ... (số người/buổi/quy trình). Phát sinh thêm tính theo đơn giá tại mục 4." |
| Trách nhiệm khách | "Quý Công ty cung cấp dữ liệu mẫu, đầu mối và góp ý trong ... ngày làm việc; chậm góp ý có thể làm lùi các mốc sau tương ứng." |
| Địa điểm, đi lại | "Triển khai tại ...; ngoài ... tính chi phí đi lại theo thực tế/khoán." |
| Thuế, hóa đơn | "Thuế GTGT áp dụng theo quy định tại thời điểm xuất hóa đơn; xuất hóa đơn theo từng đợt thanh toán." |
| Bảo mật | "Hai bên ký thỏa thuận bảo mật trước khi trao đổi dữ liệu." |
| Sở hữu tài liệu | "Tài liệu bàn giao được sử dụng nội bộ tại Quý Công ty." |
| Loại trừ | "Không bao gồm: ..." (bản quyền phần mềm bên thứ ba, tích hợp hệ thống...) |
| Hợp đồng | "Các điều khoản chi tiết sẽ được thể hiện trong hợp đồng chính thức giữa hai bên." |

## 7. Hiệu lực báo giá - vì sao bắt buộc

Theo Bộ luật Dân sự 2015 (Điều 386 về đề nghị giao kết hợp đồng), bên đưa ra đề nghị có thể bị ràng buộc bởi đề nghị của mình; nêu rõ thời hạn hiệu lực giúp giới hạn ràng buộc này và tránh việc khách yêu cầu giữ giá cũ lâu dài. Quan hệ mua bán dịch vụ giữa doanh nghiệp còn chịu điều chỉnh của Luật Thương mại 2005. Proposal không thay thế hợp đồng. Đối chiếu văn bản hiện hành; điều khoản ràng buộc quan trọng cần pháp chế xem.

Mẫu: "Báo giá có hiệu lực đến hết ngày dd/mm/yyyy (30 ngày kể từ ngày đề xuất). Sau thời hạn này, ... sẽ xác nhận lại đơn giá và lịch triển khai."

## 8. Kiểm tra chéo trước khi gửi

- [ ] Mỗi mã hạng mục có trong bảng giá; đơn giá đúng niêm yết (hoặc đã được duyệt).
- [ ] Chiết khấu trong thẩm quyền.
- [ ] Thuế suất đã được kế toán xác nhận.
- [ ] Tổng cộng, bằng chữ, tổng các đợt thanh toán khớp nhau và khớp số trong tóm tắt điều hành.
- [ ] Hiệu lực báo giá có ngày cụ thể.
