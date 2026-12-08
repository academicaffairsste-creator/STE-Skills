# Tìm hiểu khách hàng doanh nghiệp trước buổi gặp

## Prompt này giải quyết gì

Giúp nhân viên kinh doanh chuẩn bị nhanh trước khi gặp, gọi điện hay họp online với một khách hàng doanh nghiệp mới: công ty đó làm gì, quy mô ra sao, gần đây có tin tức gì, người sắp gặp là ai, họ có thể đang gặp vấn đề gì mà sản phẩm của mình giúp được. Dùng cho mọi ngành, mọi quy mô khách, kể cả khi chỉ còn vài giờ trước buổi gặp.

## Giải quyết như thế nào

- AI đóng vai chuyên viên nghiên cứu khách hàng, dùng tìm kiếm web để thu thập thông tin công khai về công ty và người sắp gặp.
- Tổng hợp theo khung: hồ sơ công ty → tin tức gần đây → bối cảnh ngành → giả thuyết vấn đề (theo khung BANT để đánh giá cơ hội) → câu hỏi nên hỏi trong buổi gặp.
- Mọi thông tin đều kèm link nguồn thật và ngày truy cập; thông tin không tìm được ghi rõ "Không tìm thấy", phần suy luận ghi rõ là giả thuyết.
- Đầu ra là bản tóm tắt 1 trang đọc trong 5 phút, kèm câu mở lời và câu hỏi khai thác.

## Cách dùng

Bật chế độ tìm kiếm web (hoặc dùng công cụ AI có truy cập Internet), thay các chỗ `[...]` trong mục **2.1** và **2.2**, mỗi lần một khách. Kiểm tra lại các link quan trọng trước buổi gặp; không dán thông tin nội bộ nhạy cảm của công ty mình (giá vốn, hợp đồng khách khác) vào AI.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Chuẩn bị bản tóm tắt về [tên công ty khách] để tôi tự tin bước vào buổi [gặp trực tiếp / gọi điện / họp online] với [chức danh người sắp gặp], hiểu họ đang cần gì và dẫn dắt cuộc trò chuyện về phía [sản phẩm / dịch vụ của tôi].
Phạm vi: Chỉ dùng thông tin công khai tìm được trên web. Không đoán thông tin cá nhân riêng tư, không tìm thông tin đời tư của người sắp gặp.
Vai trò: Bạn là chuyên viên nghiên cứu khách hàng B2B có kinh nghiệm hỗ trợ đội kinh doanh trong ngành [ngành của tôi, ví dụ: phần mềm / logistics / vật tư công nghiệp / dịch vụ marketing] tại Việt Nam.

## 2. INPUT
### 2.1. Thông tin khách
- Tên công ty khách: [tên đầy đủ hoặc tên thương mại]
- Website / trang mạng xã hội (nếu biết): [...]
- Mã số thuế hoặc địa chỉ (nếu biết, để tránh nhầm công ty trùng tên): [...]
- Người sắp gặp: [họ tên, chức danh] hoặc [chưa biết]
- Thời gian buổi gặp: [dd/mm/yyyy, giờ]
- Cách biết khách: [khách tự liên hệ / được giới thiệu / tôi chủ động gọi / gặp ở sự kiện]

### 2.2. Thông tin của tôi
- Sản phẩm / dịch vụ tôi bán: [...]
- Vấn đề sản phẩm của tôi thường giải quyết: [ví dụ: giảm chi phí vận chuyển / quản lý kho / tăng khách hàng mới]
- Mục tiêu buổi gặp: [tìm hiểu nhu cầu / demo sản phẩm / báo giá / chốt hợp đồng]
- Khoảng thời gian tin tức cần tìm: [6 tháng / 12 tháng gần nhất]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT (một dòng tin tức):
"12/03/2026 - Công ty công bố mở thêm kho tại Long An, nâng tổng diện tích kho lên khoảng 20.000 m2. Nguồn: (link đầy đủ của bài báo), truy cập 08/12/2026. → Gợi ý: nhu cầu quản lý tồn kho đa điểm có thể đang tăng (giả thuyết, cần hỏi xác nhận)."
→ Tốt vì: có ngày, sự kiện cụ thể, link nguồn và ngày truy cập, tách rõ sự thật và giả thuyết, gắn với cơ hội bán hàng.

Ví dụ CHƯA TỐT:
"Công ty đang phát triển mạnh, doanh thu khoảng 500 tỷ, chắc chắn đang cần phần mềm quản lý."
→ Chưa tốt vì: không có nguồn, con số không kiểm chứng được, khẳng định nhu cầu như sự thật.

## 3. NHIỆM VỤ
- Task 1: Xác định đúng công ty (đối chiếu tên, địa chỉ, mã số thuế nếu có); nếu có nhiều công ty trùng tên thì liệt kê và hỏi tôi chọn.
- Task 2: Lập hồ sơ công ty: lĩnh vực, sản phẩm chính, khách hàng mục tiêu, năm thành lập, quy mô (nhân sự, chi nhánh, nhà máy), thị trường, đối thủ chính - chỉ ghi những gì tìm được nguồn.
- Task 3: Tìm 3-7 tin tức trong khoảng thời gian ở mục 2.2 (mở rộng, tuyển dụng nhiều, ra sản phẩm mới, thay đổi lãnh đạo, giải thưởng, sự cố) và thông tin công khai về người sắp gặp (vai trò, chuyên môn) nếu có.
- Task 4: Đưa ra 3 giả thuyết vấn đề khách có thể đang gặp, mỗi giả thuyết dựa trên bằng chứng ở Task 2-3 và gắn với sản phẩm của tôi; đánh giá sơ bộ theo BANT (Ngân sách - Người quyết định - Nhu cầu - Thời điểm), mục nào chưa biết thì ghi "Cần hỏi".
- Task 5: Soạn 1 câu mở lời cá nhân hoá và 6-8 câu hỏi khai thác để kiểm chứng giả thuyết trong buổi gặp.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Ưu tiên nguồn đáng tin: website chính thức của công ty, báo chí chính thống, cổng thông tin doanh nghiệp, trang tuyển dụng, trang LinkedIn công khai.
- Mỗi thông tin kèm link nguồn thật và ngày truy cập (dd/mm/yyyy).
- Ghi rõ nhãn "Sự thật có nguồn" hoặc "Giả thuyết" cho từng nhận định.
Không được làm:
- Không bịa số liệu (doanh thu, số nhân viên), tin tức, link hay tên người. Không tìm được thì ghi "Không tìm thấy" hoặc "Cần kiểm tra lại".
- Không dùng nguồn quá cũ mà không ghi năm; không trộn thông tin của công ty trùng tên.
- Không thu thập thông tin đời tư (gia đình, địa chỉ nhà, tài chính cá nhân) của người sắp gặp.
Hỏi lại khi cần: Nếu không xác định chắc được công ty, không rõ sản phẩm của tôi hoặc mục tiêu buổi gặp, hỏi tôi tối đa 3 câu trước khi tìm kiếm.

## 5. OUTPUTS
Cấu trúc:
1. Tóm tắt 3 dòng: công ty là ai, điều đáng chú ý nhất gần đây, cơ hội lớn nhất cho tôi.
2. Hồ sơ công ty: bảng Hạng mục | Thông tin | Nguồn (link) | Ngày truy cập.
3. Tin tức gần đây: bảng Ngày | Sự kiện | Ý nghĩa với tôi | Nguồn.
4. Người sắp gặp: vai trò, mối quan tâm có thể có (nếu tìm được).
5. Ba giả thuyết vấn đề và đánh giá BANT.
6. Câu mở lời và câu hỏi khai thác.
7. Danh sách thông tin chưa tìm được, cần hỏi trực tiếp.
Định dạng: Bảng và gạch đầu dòng, toàn bộ đọc được trong 5 phút; không dùng emoji.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Mọi số liệu và tin tức đều có link nguồn thật và ngày truy cập.
- Tin tức nằm trong khoảng thời gian yêu cầu, có ghi ngày.
- Sự thật và giả thuyết được tách nhãn rõ ràng.
- Có đủ 3 giả thuyết, mỗi giả thuyết gắn với sản phẩm của tôi.
- Không có thông tin đời tư hoặc thông tin bịa.
```
