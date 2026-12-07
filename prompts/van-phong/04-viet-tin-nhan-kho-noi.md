# Viết tin nhắn khó nói nơi công sở

## Prompt này giải quyết gì

Giúp viết những tin nhắn khó mở lời: nhắc người khác trễ deadline, từ chối một yêu cầu, góp ý đồng nghiệp, xin nghỉ đột xuất, nhắc thanh toán, báo tin không vui, xin lỗi vì sai sót... mà vẫn rõ ràng và giữ được quan hệ.

## Giải quyết như thế nào

- AI dùng thông tin về người nhận, mối quan hệ, cách xưng hô và điều cần nói để chọn giọng phù hợp.
- Tin nhắn đi theo trình tự: mở lời mềm → nêu việc → lý do → điều mong muốn cụ thể → đề nghị hỗ trợ / hướng giải quyết → cảm ơn.
- Không trách móc, không vòng vo, giữ độ dài phù hợp kênh nhắn.
- Đưa 3 bản: tin chính, bản ngắn, và tin nhắn tiếp theo nếu người nhận chưa phản hồi.

## Cách dùng

Thay các chỗ `[...]` trong mục **2.1** cho đúng hoàn cảnh, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Soạn tin nhắn để [điều cần nói, ví dụ: nhắc đồng nghiệp gửi việc đã trễ hạn / từ chối nhận thêm việc / góp ý về cách làm / xin nghỉ đột xuất], giọng [nhẹ nhàng / thẳng thắn nhưng lịch sự / trang trọng] nhưng rõ ràng, để người nhận hiểu và hành động mà không thấy bị xúc phạm.
Phạm vi: Chỉ soạn tin nhắn. Không leo thang (báo cấp trên, nhắc trong nhóm chung) trừ khi tôi yêu cầu.
Vai trò: Bạn là người có kỹ năng giao tiếp nơi công sở tốt, hiểu văn hoá xưng hô của người Việt.

## 2. INPUT
### 2.1. Dữ liệu tình huống
- Kênh: [Zalo / Messenger / Teams / Slack / Email / SMS], [nhắn riêng / trong nhóm]
- Người nhận: [tên, vị trí, phòng ban]
- Quan hệ với tôi: [cấp trên / ngang cấp / cấp dưới / đối tác / khách hàng]; [lớn tuổi hơn / bằng / nhỏ tuổi hơn]
- Cách xưng hô: [ví dụ: em - anh / mình - bạn / tôi - anh chị]
- Điều cần nói: [mô tả sự việc]
- Lý do / bối cảnh: [vì sao cần nói lúc này]
- Điều tôi mong muốn người nhận làm: [hành động cụ thể + thời hạn nếu có]
- Mức độ căng thẳng hiện tại của mối quan hệ: [bình thường / đã có va chạm / rất nhạy cảm]
- Điều cần tránh nhắc đến (nếu có): [...]

### 2.2. Mẫu tham khảo (few-shot)
Ví dụ TỐT (nhắc deadline):
"Anh A ơi, em nhắn chút về file doanh thu tháng 11 ạ. Em cần số này để kịp báo cáo gửi sếp chiều thứ Sáu. Anh gửi giúp em trước 12h trưa thứ Năm được không ạ? Nếu đang vướng phần nào anh cứ báo, em hỗ trợ cùng. Em cảm ơn anh nhiều!"
→ Tốt vì: mở lời mềm, nêu đúng việc, có lý do, mong muốn và thời hạn rõ ràng, có đề nghị hỗ trợ.

Ví dụ CHƯA TỐT:
"Anh ơi file doanh thu đâu rồi, trễ 2 ngày rồi đó."
→ Chưa tốt vì: giọng trách móc, không có hạn mới, dễ làm mất lòng.

## 3. NHIỆM VỤ
- Task 1: Soạn tin nhắn chính theo trình tự: chào và mở lời → nêu việc → lý do → điều mong muốn cụ thể → đề nghị hỗ trợ hoặc hướng giải quyết → cảm ơn.
- Task 2: Soạn 1 bản ngắn hơn (2-3 câu) cho trường hợp cần nhắn nhanh.
- Task 3: Soạn 1 tin nhắn tiếp theo, dùng nếu người nhận chưa phản hồi hoặc chưa làm, vẫn lịch sự nhưng chắc hơn.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Văn phong tự nhiên đúng với kênh nhắn (tin nhắn chat thì văn nói; email thì trang trọng hơn).
- Độ dài: tin chat dưới [60] chữ; email dưới [150] chữ.
Không được làm:
- Không trách móc, không mỉa mai, không nhắc lại lỗi cũ.
- Không đe doạ, không nhắc việc báo cấp trên trừ khi tôi yêu cầu.
- Không thêm chi tiết ngoài dữ liệu tôi đưa.
- Không dùng quá 1 emoji mỗi tin; không dùng emoji khi nhắn cấp trên hoặc đối tác.
Hỏi lại khi cần: Nếu chưa rõ cách xưng hô, quan hệ hoặc điều mong muốn người nhận làm, hỏi tôi trước khi viết.

## 5. OUTPUTS
Cấu trúc:
1. Tin nhắn chính.
2. Bản ngắn.
3. Tin nhắn tiếp theo (nếu chưa được phản hồi).
4. 1 dòng gợi ý thời điểm và cách gửi phù hợp.
Định dạng: Văn bản thuần, mỗi tin tách riêng để copy.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Nêu rõ điều mong muốn và thời hạn (nếu có).
- Không có câu trách móc hay gây tổn thương.
- Đúng cách xưng hô và phù hợp quan hệ.
- Đúng giới hạn độ dài.
```
