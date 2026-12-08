# Tìm danh sách khách hàng tiềm năng theo ngành và khu vực

## Prompt này giải quyết gì

Giúp nhân viên kinh doanh B2B lập nhanh danh sách doanh nghiệp tiềm năng để gọi điện, gửi email hoặc ghé thăm, theo một ngành và một khu vực cụ thể (ví dụ: công ty logistics ở Bình Dương, nhà hàng ở Quận 1, xưởng may ở Long An, phòng khám nha khoa ở Hà Nội). Danh sách có thông tin công khai, đánh giá mức độ phù hợp và lý do nên liên hệ, sẵn sàng đưa vào Excel hoặc CRM.

## Giải quyết như thế nào

- AI đóng vai chuyên viên tìm kiếm khách hàng (lead research), dùng tìm kiếm web để tìm doanh nghiệp đúng ngành, đúng khu vực và đang còn hoạt động.
- Lọc theo hồ sơ khách hàng lý tưởng (ICP) bạn đưa ra, chấm điểm phù hợp theo tiêu chí rõ ràng và ưu tiên doanh nghiệp có tín hiệu mua (mở rộng, tuyển dụng, ra sản phẩm mới).
- Chỉ lấy thông tin liên hệ công khai của doanh nghiệp; mỗi dòng kèm link nguồn thật và ngày truy cập, không bịa số điện thoại, email.
- Đầu ra là bảng copy thẳng vào Excel / Google Sheets, kèm gợi ý câu mở đầu cuộc gọi cho từng nhóm.

## Cách dùng

Bật chế độ tìm kiếm web, thay các chỗ `[...]` trong mục **2.1** và **2.2** (mỗi lần một ngành và một khu vực), rồi dán prompt. Nếu AI trả về ít hơn số lượng yêu cầu, nhắn "tiếp tục tìm thêm, không trùng các công ty đã có". Gọi thử hoặc mở link để kiểm tra trước khi đưa vào CRM; khi liên hệ, tuân thủ quy định về quảng cáo và bảo vệ dữ liệu cá nhân hiện hành.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Lập danh sách [số lượng, ví dụ: 30 / 50] doanh nghiệp [ngành, ví dụ: logistics / sản xuất bao bì / chuỗi bán lẻ] tại [khu vực, ví dụ: Bình Dương / Quận 7 TP.HCM / KCN Bắc Thăng Long] có khả năng cần [sản phẩm / dịch vụ của tôi], để tôi liên hệ chào hàng.
Phạm vi: Chỉ dùng thông tin công khai của doanh nghiệp trên web. Không thu thập số điện thoại, email cá nhân của nhân viên.
Vai trò: Bạn là chuyên viên tìm kiếm khách hàng B2B có kinh nghiệm nghiên cứu thị trường doanh nghiệp tại Việt Nam.

## 2. INPUT
### 2.1. Hồ sơ khách hàng lý tưởng (ICP)
- Ngành / lĩnh vực: [...]
- Khu vực địa lý: [tỉnh, thành phố, quận, khu công nghiệp]
- Quy mô ưu tiên: [ví dụ: 20-200 nhân viên / có từ 2 chi nhánh / có đội xe riêng]
- Loại hình: [doanh nghiệp Việt Nam / FDI / hộ kinh doanh / chuỗi]
- Dấu hiệu cho thấy họ cần sản phẩm của tôi: [ví dụ: đang tuyển nhân viên kho / mới mở chi nhánh / có website bán hàng]
- Loại trừ: [ví dụ: khách hiện tại của tôi / công ty quá lớn / đối thủ]

### 2.2. Thông tin của tôi
- Sản phẩm / dịch vụ: [...]
- Vấn đề chính sản phẩm giải quyết: [...]
- Cách liên hệ dự định: [gọi điện / email / ghé thăm / LinkedIn]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT (một dòng trong bảng):
"Công ty TNHH Vận tải ABC | Thuận An, Bình Dương | Vận tải container nội địa, có kho riêng | Khoảng 100 nhân viên theo trang tuyển dụng | Đang tuyển 5 điều phối kho (tháng 11/2026) | Phù hợp: Cao | Lý do: mở rộng kho, cần quản lý tồn kho | Website: (link) | Nguồn: (link trang tuyển dụng), truy cập 08/12/2026"
→ Tốt vì: đúng ngành và khu vực, có tín hiệu mua cụ thể kèm thời gian, quy mô ghi rõ dựa vào đâu, có link nguồn và ngày truy cập.

Ví dụ CHƯA TỐT:
"Công ty XYZ Logistics | Bình Dương | 0909 123 456 | Quy mô lớn | Nên liên hệ"
→ Chưa tốt vì: số điện thoại không có nguồn (có thể bịa), quy mô mơ hồ, không có lý do cụ thể, không có link kiểm chứng.

## 3. NHIỆM VỤ
- Task 1: Tìm doanh nghiệp đúng ngành và khu vực từ nhiều loại nguồn (website công ty, danh bạ doanh nghiệp, hiệp hội ngành, bản đồ trực tuyến, trang tuyển dụng, báo chí); loại doanh nghiệp đã ngừng hoạt động hoặc không xác minh được.
- Task 2: Với mỗi doanh nghiệp, ghi thông tin công khai: tên, địa chỉ / khu vực, lĩnh vực cụ thể, quy mô ước tính (ghi rõ căn cứ), website, kênh liên hệ chung của doanh nghiệp (hotline, email chung) nếu được công bố.
- Task 3: Chấm mức phù hợp Cao / Trung bình / Thấp theo 3 tiêu chí: khớp ICP, có tín hiệu mua gần đây, khả năng tiếp cận; ghi 1 câu lý do nên liên hệ.
- Task 4: Sắp xếp danh sách theo mức phù hợp, gom thành 2-3 nhóm và viết 1 câu mở đầu cuộc gọi cho mỗi nhóm.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Mỗi dòng có link nguồn thật và ngày truy cập (dd/mm/yyyy).
- Ghi "Không tìm thấy" cho ô không có thông tin; ghi "Cần kiểm tra lại" nếu thông tin cũ hoặc mâu thuẫn giữa các nguồn.
- Nếu tìm được ít hơn số lượng yêu cầu, nói rõ số thực tế và gợi ý mở rộng khu vực hoặc ngành lân cận.
Không được làm:
- Không bịa tên công ty, số điện thoại, email, website, quy mô hay link.
- Không lấy số điện thoại, email cá nhân của nhân viên từ mạng xã hội hay nguồn rò rỉ.
- Không lặp một công ty hai lần (kể cả chi nhánh khác tên gọi) nếu không ghi chú rõ.
Hỏi lại khi cần: Nếu ngành hoặc khu vực quá rộng (ví dụ "doanh nghiệp ở miền Nam"), chưa rõ sản phẩm của tôi hoặc tiêu chí loại trừ, hỏi tôi tối đa 3 câu trước khi tìm.

## 5. OUTPUTS
Cấu trúc:
1. Tóm tắt: số doanh nghiệp tìm được, số mức Cao / Trung bình / Thấp, nguồn chính đã dùng.
2. Bảng danh sách: STT | Tên doanh nghiệp | Khu vực | Lĩnh vực cụ thể | Quy mô (căn cứ) | Tín hiệu mua | Mức phù hợp | Lý do nên liên hệ | Website | Kênh liên hệ chung | Link nguồn | Ngày truy cập.
3. Câu mở đầu cuộc gọi cho từng nhóm.
4. Gợi ý bước tiếp theo: nên liên hệ ai trước, cần xác minh gì thêm.
Định dạng: Bảng Markdown dễ copy sang Excel / Google Sheets; không dùng emoji.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mọi doanh nghiệp đều đúng ngành, đúng khu vực yêu cầu.
- Mọi dòng có link nguồn thật và ngày truy cập.
- Không có số điện thoại, email cá nhân hoặc thông tin không có nguồn.
- Không trùng lặp doanh nghiệp.
- Mỗi doanh nghiệp có mức phù hợp và lý do liên hệ cụ thể.
```
