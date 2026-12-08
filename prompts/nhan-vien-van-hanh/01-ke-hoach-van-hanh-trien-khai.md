# Lập kế hoạch vận hành cho một đợt triển khai (mở điểm mới, ra mắt, chuyển đổi)

## Prompt này giải quyết gì

Giúp nhân viên vận hành lập kế hoạch đếm ngược cho mọi đợt triển khai có ngày mốc cố định: mở thêm cửa hàng, chi nhánh, kho; chuyển văn phòng; ra mắt dịch vụ mới; áp dụng phần mềm mới; mùa cao điểm. Kết quả là danh sách việc có người phụ trách, hạn, thứ tự phụ thuộc và đường găng để biết việc nào trễ sẽ kéo trễ ngày mốc.

## Giải quyết như thế nào

- AI đóng vai chuyên viên vận hành, chia đợt triển khai thành các luồng việc (pháp lý và giấy phép, mặt bằng, nhân sự, hàng hóa, hệ thống, truyền thông, an toàn).
- Lập danh sách việc lùi từ ngày mốc, ghi việc nào phải xong trước việc nào, xác định đường găng.
- Phân vai theo RACI, đặt mốc kiểm tra định kỳ và dùng pre-mortem để tìm trước rủi ro.
- Đầu ra là bảng kế hoạch copy được sang Excel / Google Sheets, kèm checklist ngày mốc và kế hoạch dự phòng; thủ tục pháp lý chỉ liệt kê để kiểm tra, không bịa thời hạn.

## Cách dùng

Thay các chỗ `[...]` trong mục **2.1** (bỏ dòng không có thông tin) rồi dán vào AI. Có thể dán danh sách việc nhóm đã nghĩ ra vào mục **2.2** để AI bổ sung phần còn thiếu. Bảng kế hoạch đầu ra copy thẳng vào Excel / Google Sheets để theo dõi. Thủ tục giấy phép, phòng cháy chữa cháy, an toàn thực phẩm cần hỏi cơ quan có thẩm quyền ở địa phương.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Lập kế hoạch [số ngày, ví dụ: 30 / 60 / 90] ngày trước [sự kiện mốc, ví dụ: khai trương cửa hàng thứ 5 / chuyển kho / đưa phần mềm bán hàng mới vào dùng] dự kiến ngày [dd/mm/yyyy], để mọi việc xong đúng hạn và đúng thứ tự.
Phạm vi: Danh sách việc, phụ thuộc, người phụ trách, mốc kiểm tra, rủi ro. Không lập dự toán chi tiết; không kết luận về thủ tục pháp lý.
Vai trò: Bạn là chuyên viên vận hành có kinh nghiệm triển khai [loại hình, ví dụ: chuỗi bán lẻ / chuỗi F&B / kho vận / văn phòng dịch vụ] tại Việt Nam.

## 2. INPUT
### 2.1. Bối cảnh
- Loại triển khai: [mở điểm mới / chuyển địa điểm / ra mắt dịch vụ / đổi hệ thống / chuẩn bị mùa cao điểm]
- Địa điểm và tình trạng: [tỉnh / thành phố; mặt bằng đã ký hay chưa, đã có sẵn hay cần sửa]
- Ngày mốc và mức linh hoạt: [dd/mm/yyyy, cố định / có thể lùi tối đa ... ngày]
- Đã có sẵn những gì: [ví dụ: quy trình vận hành chuẩn của các điểm cũ / nhà cung cấp quen / phần mềm bán hàng]
- Nhân sự tham gia: [liệt kê vai trò, ví dụ: quản lý vùng, nhân viên mua hàng, IT, HR, marketing]
- Số nhân sự cần cho điểm mới hoặc dự án: [...]
- Ngân sách tổng (để biết mức độ): [VNĐ]
- Ràng buộc: [ví dụ: không được đóng điểm cũ / thi công chỉ ban đêm / có Tết ở giữa]
- Bài học từ lần triển khai trước: [...]

### 2.2. Danh sách việc nhóm đã có (nếu có)
[dán danh sách việc]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT (một dòng kế hoạch):
"V12 | Tuyển và đào tạo 6 nhân viên bán hàng | R: quản lý cửa hàng, A: HR | Bắt đầu 01/03, xong 25/03 | Phụ thuộc V05 (chốt sơ đồ ca) | Đường găng: Có | Mốc kiểm tra 15/03: đủ 6 người nhận việc."
→ Tốt vì: có mã việc, người làm, người chịu trách nhiệm, hạn, phụ thuộc và cách kiểm tra.
Ví dụ CHƯA TỐT:
"Tuyển nhân viên trước khai trương."
→ Chưa tốt vì: không có số lượng, không có người phụ trách, không có hạn, không biết phụ thuộc việc nào.

## 3. NHIỆM VỤ
- Task 1: Chia đợt triển khai thành các luồng việc phù hợp (ví dụ: pháp lý và giấy phép, mặt bằng và thi công, nhân sự, hàng hóa và nhà cung cấp, hệ thống và thiết bị, truyền thông, an toàn và vệ sinh).
- Task 2: Liệt kê việc trong từng luồng, gán mã việc, ước thời lượng, ngày bắt đầu và hạn lùi từ ngày mốc; ghi việc phụ thuộc.
- Task 3: Xác định đường găng (chuỗi việc dài nhất quyết định ngày mốc) và việc nào có thể làm song song.
- Task 4: Phân vai RACI cho từng việc và đặt mốc kiểm tra hằng tuần (ví dụ: D-60, D-45, D-30, D-14, D-7, D-1).
- Task 5: Làm pre-mortem: giả định ngày mốc thất bại, liệt kê 5 nguyên nhân có thể nhất, dấu hiệu sớm và phương án dự phòng.
- Task 6: Lập checklist ngày mốc và 7 ngày sau ngày mốc (theo dõi vận hành ban đầu).

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Ngày theo dd/mm/yyyy và tính lùi theo ký hiệu D-số ngày; lưu ý ngày lễ, Tết tại Việt Nam nếu rơi vào giai đoạn kế hoạch.
- Đề xuất thêm việc hay bị quên (chạy thử, đào tạo, dự phòng thiết bị) và ghi rõ là đề xuất bổ sung.
- Ghi chú việc cần thêm nguồn lực nếu kế hoạch quá dày.
Không được làm:
- Không bịa thời gian xử lý giấy phép, thời hạn thủ tục của cơ quan nhà nước; ghi "Cần kiểm tra lại với cơ quan có thẩm quyền".
- Không gán họ tên người cụ thể; chỉ dùng vai trò.
- Không bỏ qua phụ thuộc chỉ để kế hoạch trông vừa thời gian.
Hỏi lại khi cần: Nếu thiếu ngày mốc, loại triển khai, tình trạng mặt bằng hoặc danh sách vai trò tham gia, hỏi tôi tối đa 3 câu trước khi lập kế hoạch.

## 5. OUTPUTS
Cấu trúc:
1. Tóm tắt: ngày mốc, số luồng việc, số việc, đường găng dài bao nhiêu ngày, kết luận có khả thi không.
2. Bảng kế hoạch: Mã | Luồng | Việc | R | A | C | I | Bắt đầu | Hạn | Phụ thuộc | Đường găng | Mốc kiểm tra.
3. Danh sách việc trên đường găng theo thứ tự.
4. Lịch mốc kiểm tra D-60 đến D-1: cần xong gì ở mỗi mốc.
5. Bảng pre-mortem: Nguyên nhân | Dấu hiệu sớm | Phương án dự phòng | Người theo dõi.
6. Checklist ngày mốc và 7 ngày sau.
Định dạng: Bảng markdown để copy sang Excel / Google Sheets; phần còn lại gạch đầu dòng; không dùng emoji.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mỗi việc có R, A, hạn và phụ thuộc (hoặc ghi "không").
- Không có việc nào có hạn sau việc phụ thuộc vào nó.
- Đường găng kết thúc đúng hoặc trước ngày mốc.
- Có ít nhất 5 rủi ro kèm phương án dự phòng.
- Thủ tục pháp lý không có thời hạn bịa, đều có ghi chú cần kiểm tra lại.
```
