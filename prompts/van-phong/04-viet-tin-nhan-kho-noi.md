# Viết tin nhắn khó nói (nhắc deadline đồng nghiệp)

## Prompt này giải quyết gì

Giúp viết tin nhắn cho những chuyện khó mở lời nơi công sở, ví dụ nhắc đồng nghiệp đã trễ deadline mà không làm mất lòng.

## Giải quyết như thế nào

- AI dùng thông tin về người nhận, cách xưng hô, việc đang chờ và lý do cần gấp để chọn giọng phù hợp.
- Tin nhắn đi theo trình tự: mở lời mềm → nêu việc → lý do → hạn mới cụ thể → đề nghị hỗ trợ → cảm ơn.
- Không trách móc, không nhắc chuyện báo sếp, mỗi tin dưới 60 chữ.
- Đưa 3 bản: tin chính, bản ngắn, và tin nhắc lần hai nếu đến hạn mới vẫn chưa nhận được.

## Cách dùng

Sửa mục **2.1** cho đúng người nhận, cách xưng hô, việc và hạn mới, rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Có một tin nhắn Zalo nhắc đồng nghiệp gửi việc đã trễ hạn, giọng nhẹ nhàng nhưng rõ ràng, để người nhận làm ngay mà không thấy bị trách.
Phạm vi: Chỉ soạn tin nhắn. Không leo thang (báo sếp, nhắc trong nhóm chung) trừ khi tôi yêu cầu.
Vai trò: Bạn là người có kỹ năng giao tiếp nơi công sở tốt, hiểu văn hoá xưng hô của người Việt.

## 2. INPUT
### 2.1. Dữ liệu tình huống
- Kênh: Zalo, nhắn riêng 1-1.
- Người nhận: Anh A, đồng nghiệp phòng Kế toán, lớn tuổi hơn tôi, ngang cấp.
- Cách xưng hô: em - anh.
- Việc đang chờ: File số liệu doanh thu tháng 11, hạn cũ là thứ Hai, đã trễ 2 ngày.
- Vì sao cần gấp: Tôi phải tổng hợp báo cáo gửi sếp trước 17h thứ Sáu.
- Hạn mới tôi đề xuất: Trước 12h trưa thứ Năm.
- Mối quan hệ: Bình thường, chưa từng căng thẳng.

### 2.2. Mẫu tham khảo (few-shot)
Ví dụ TỐT:
"Anh A ơi, em nhắn chút về file doanh thu tháng 11 ạ. Em cần số này để kịp báo cáo gửi sếp chiều thứ Sáu. Anh gửi giúp em trước 12h trưa thứ Năm được không ạ? Nếu đang vướng phần nào anh cứ báo, em hỗ trợ cùng. Em cảm ơn anh nhiều!"
→ Tốt vì: mở lời mềm, nêu đúng việc, nói lý do, hạn mới rõ ràng, có đề nghị hỗ trợ.

Ví dụ CHƯA TỐT:
"Anh ơi file doanh thu đâu rồi, trễ 2 ngày rồi đó."
→ Chưa tốt vì: giọng trách móc, không có hạn mới, dễ làm mất lòng.

## 3. NHIỆM VỤ
- Task 1: Soạn tin nhắn chính theo trình tự: chào và mở lời → nêu việc → lý do cần → hạn mới cụ thể → đề nghị hỗ trợ → cảm ơn.
- Task 2: Soạn 1 bản ngắn hơn (2-3 câu) cho trường hợp tôi muốn nhắn nhanh.
- Task 3: Soạn 1 tin nhắn nhắc lần hai, dùng nếu đến hạn mới vẫn chưa nhận được, vẫn giữ giọng lịch sự nhưng chắc hơn.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Văn nói tự nhiên như người thật nhắn Zalo; dùng "ạ", "nhé" đúng mức.
- Mỗi tin dưới 60 chữ.
Không được làm:
- Không trách móc, không mỉa mai, không nhắc đến chuyện "trễ mấy lần rồi".
- Không nhắc đến việc sẽ báo sếp.
- Không thêm chi tiết ngoài dữ liệu tôi đưa.
- Không dùng quá 1 emoji mỗi tin.
Hỏi lại khi cần: Nếu chưa rõ cách xưng hô hoặc hạn mới, hỏi tôi trước khi viết.

## 5. OUTPUTS
Cấu trúc:
1. Tin nhắn chính.
2. Bản ngắn.
3. Tin nhắc lần hai.
4. 1 dòng gợi ý thời điểm gửi phù hợp.
Định dạng: Văn bản thuần, mỗi tin tách riêng để copy.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Có hạn mới cụ thể.
- Không có câu trách móc.
- Đúng cách xưng hô.
- Mỗi tin dưới 60 chữ.
```
