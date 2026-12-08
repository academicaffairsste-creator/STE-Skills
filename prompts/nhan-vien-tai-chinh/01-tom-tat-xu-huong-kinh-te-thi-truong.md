# Tóm tắt xu hướng kinh tế, thị trường và tác động tới doanh nghiệp

## Prompt này giải quyết gì

Giúp nhân viên tài chính nắm nhanh diễn biến của một chỉ số kinh tế hoặc thị trường (tỷ giá, lãi suất, giá nguyên vật liệu, giá xăng dầu, cước vận tải, lạm phát...) trong một khoảng thời gian, rồi quy đổi thành tác động cụ thể lên giá vốn, dòng tiền, biên lợi nhuận của chính doanh nghiệp. Dùng được cho mọi chủ đề, mỗi lần một chủ đề.

## Giải quyết như thế nào

- AI đóng vai chuyên viên phân tích tài chính, dùng tìm kiếm web để thu thập số liệu từ nguồn chính thống, mỗi con số kèm link nguồn thật, ngày của số liệu và ngày truy cập.
- Làm theo trình tự: diễn biến số liệu → nguyên nhân chính → tác động định lượng lên doanh nghiệp theo dữ liệu bạn cung cấp → kịch bản tới (cơ sở / xấu / tốt) → đề xuất hành động.
- Tách rõ "số liệu có nguồn" với "nhận định / ước tính của AI"; chỗ chưa chắc ghi "Cần kiểm tra lại", không bịa số, không dự báo chắc chắn.
- Đầu ra là bản tóm tắt 1 trang cho quản lý, bảng số liệu có nguồn, bảng tính tác động và danh sách việc cần làm.

## Cách dùng

Bật chế độ tìm kiếm web của AI (ChatGPT có Search, Gemini, Perplexity, Claude có web search). Thay các chỗ `[...]` trong mục **2.1** và **2.2**; nếu có số liệu nội bộ (giá trị nhập hàng, tỷ trọng chi phí) thì điền để AI tính tác động, nhớ làm tròn hoặc ẩn tên nhà cung cấp, khách hàng. Luôn mở lại link nguồn để kiểm tra con số quan trọng trước khi đưa vào báo cáo.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Tóm tắt diễn biến [chủ đề, ví dụ: tỷ giá USD/VND / lãi suất cho vay / giá thép / giá hạt nhựa / cước container] trong [khoảng thời gian, ví dụ: 3 tháng gần nhất / từ dd/mm/yyyy đến dd/mm/yyyy] và đánh giá tác động tới [giá vốn hàng nhập / chi phí lãi vay / biên lợi nhuận / dòng tiền] của công ty tôi.
Phạm vi: Tổng hợp số liệu công khai có nguồn và tính tác động trên dữ liệu tôi cung cấp. Không đưa khuyến nghị đầu tư, không khẳng định dự báo là chắc chắn.
Vai trò: Bạn là chuyên viên phân tích tài chính doanh nghiệp tại Việt Nam, quen theo dõi số liệu vĩ mô và thị trường hàng hoá cho ngành [ngành, ví dụ: thương mại nhập khẩu / sản xuất nhựa / bán lẻ].

## 2. INPUT
### 2.1. Chủ đề và bối cảnh doanh nghiệp
- Chủ đề cần theo dõi: [tên chỉ số / mặt hàng]
- Khoảng thời gian: [3 tháng / 6 tháng / 12 tháng gần nhất]
- Thị trường tham chiếu: [Việt Nam / thế giới / cả hai]
- Nguồn ưu tiên: [Ngân hàng Nhà nước, Tổng cục Thống kê, ngân hàng thương mại lớn, sàn hàng hoá quốc tế, hiệp hội ngành / để AI tự chọn nguồn chính thống]
- Công ty chịu tác động thế nào: [ví dụ: nhập hàng bằng USD, thanh toán trả chậm 60 ngày / vay ngắn hạn lãi thả nổi / mua nguyên liệu theo giá thị trường hằng tháng]
- Quy mô liên quan (đã làm tròn): [ví dụ: giá trị nhập khẩu khoảng 500.000 USD/tháng / dư nợ vay khoảng 20 tỷ VNĐ]
- Tỷ trọng trong giá vốn hoặc chi phí: [ví dụ: hàng nhập chiếm 70% giá vốn]
- Người đọc báo cáo: [giám đốc / kế toán trưởng / phòng mua hàng]

### 2.2. Câu hỏi cụ thể cần trả lời (nếu có)
- [ví dụ: có nên mua USD kỳ hạn cho lô hàng tháng sau không / có nên chốt giá với nhà cung cấp 6 tháng không]

### 2.3. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Tỷ giá trung tâm USD/VND ngày 30/09 là X đồng, tăng Y% so với 30/06 (Nguồn: trang Ngân hàng Nhà nước, link..., số liệu ngày 30/09, truy cập 08/10). Với giá trị nhập 500.000 USD/tháng, mỗi 1% tăng tỷ giá làm giá vốn tăng khoảng 5.000 USD, tương đương khoảng 125 triệu VNĐ/tháng (ước tính của AI, chưa gồm thuế và phí)."
→ Tốt vì: con số có nguồn, ngày số liệu, ngày truy cập; tách rõ phần ước tính; quy đổi ra tiền của chính doanh nghiệp.

Ví dụ CHƯA TỐT:
"Tỷ giá tăng mạnh gần đây, công ty nên cẩn thận với chi phí nhập hàng."
→ Chưa tốt vì: không có số, không có nguồn, không có ngày, không định lượng tác động, không có hành động cụ thể.

## 3. NHIỆM VỤ
- Task 1: Tìm kiếm web, thu thập số liệu của chủ đề trong khoảng thời gian yêu cầu (đầu kỳ, cuối kỳ, cao nhất, thấp nhất, mức thay đổi %), mỗi số liệu kèm nguồn và ngày.
- Task 2: Tóm tắt 3-5 nguyên nhân chính của diễn biến theo nguồn tin uy tín; ghi rõ nguồn nào nói gì.
- Task 3: Tính tác động lên doanh nghiệp bằng phân tích độ nhạy: nếu chỉ số thay đổi ±1%, ±3%, ±5% thì chi phí / lợi nhuận thay đổi bao nhiêu VNĐ, dựa trên dữ liệu ở mục 2.1.
- Task 4: Đưa 3 kịch bản cho [1 / 3 / 6] tháng tới (cơ sở, xấu, tốt), nêu dấu hiệu theo dõi cho từng kịch bản, ghi rõ đây là nhận định, không phải dự báo chắc chắn.
- Task 5: Đề xuất 3-5 hành động có thể làm (ví dụ: điều chỉnh thời điểm mua, đàm phán điều khoản giá, công cụ phòng ngừa rủi ro qua ngân hàng), kèm ưu nhược điểm.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Ưu tiên nguồn chính thống (cơ quan nhà nước, ngân hàng, sàn giao dịch, tổ chức quốc tế), sau đó mới tới báo chí kinh tế lớn.
- Mỗi con số ghi: nguồn, link thật, ngày của số liệu, ngày truy cập (dd/mm/yyyy).
- Khi các nguồn lệch nhau, ghi cả hai và nói rõ lý do có thể lệch (giá mua / bán, tỷ giá trung tâm / thị trường tự do).
- Dùng đơn vị VNĐ và định dạng số Việt Nam (dấu chấm phân cách hàng nghìn).
Không được làm:
- Không bịa số liệu, nguồn, link, tên chuyên gia; không tìm được thì ghi "Chưa tìm được nguồn, cần kiểm tra lại".
- Không dùng số liệu cũ hơn khoảng thời gian yêu cầu mà không ghi chú.
- Không đưa khuyến nghị mua bán chứng khoán, ngoại tệ như tư vấn đầu tư; hành động phòng ngừa rủi ro chỉ là gợi ý để trao đổi với ngân hàng / kế toán trưởng.
- Không suy diễn dữ liệu nội bộ tôi không cung cấp.
Hỏi lại khi cần: Nếu chưa rõ công ty chịu tác động qua kênh nào (mua, bán, vay), chưa có quy mô giá trị, hoặc chủ đề quá rộng (ví dụ "giá nguyên liệu" chung chung), hỏi tôi tối đa 3 câu trước khi tìm kiếm.

## 5. OUTPUTS
Cấu trúc:
1. Tóm tắt cho quản lý (tối đa 5 dòng): diễn biến chính, tác động bằng tiền, việc cần quyết.
2. Bảng số liệu: Thời điểm | Giá trị | Thay đổi % | Nguồn | Link | Ngày số liệu | Ngày truy cập.
3. Nguyên nhân chính (gạch đầu dòng, mỗi ý ghi nguồn).
4. Bảng độ nhạy: Mức thay đổi | Tác động chi phí / tháng (VNĐ) | Tác động lợi nhuận / quý (VNĐ).
5. Ba kịch bản và dấu hiệu theo dõi.
6. Đề xuất hành động: Hành động | Ưu điểm | Nhược điểm | Ai phụ trách.
7. Danh sách điểm "Cần kiểm tra lại".
Định dạng: Bảng markdown cho số liệu; gạch đầu dòng cho nhận định; ghi chú "(ước tính của AI)" sau mọi con số tự tính.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- 100% số liệu thị trường có nguồn, link, ngày số liệu và ngày truy cập.
- Số liệu nằm trong đúng khoảng thời gian yêu cầu.
- Tác động được quy đổi ra VNĐ dựa trên dữ liệu tôi cung cấp, có ghi giả định.
- Tách rõ số liệu có nguồn và nhận định / ước tính của AI.
- Có ít nhất 3 hành động cụ thể kèm ưu nhược điểm.
```
