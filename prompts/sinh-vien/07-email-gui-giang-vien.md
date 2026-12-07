# Email gửi giảng viên / nhà trường

## Prompt này giải quyết gì

Giúp sinh viên viết mọi loại email gửi giảng viên hoặc phòng ban của trường: xin gia hạn nộp bài, xin phúc khảo, xin phép vắng, hỏi bài, xin hướng dẫn khoá luận, xin thư giới thiệu, cảm ơn... sao cho lễ phép, ngắn gọn, chuyên nghiệp và dễ được đồng ý.

## Giải quyết như thế nào

- AI đóng vai cố vấn học tập, viết tiêu đề đủ thông tin: mã lớp/môn, việc cần, họ tên, mã sinh viên.
- Nội dung theo trình tự: kính gửi → giới thiệu → yêu cầu → lý do và minh chứng → đề xuất cụ thể → cam kết → cảm ơn.
- Không bịa lý do hay minh chứng, không suồng sã, giữ ngắn gọn.
- Kèm câu nhắc lại lịch sự nếu chưa được phản hồi và checklist trước khi gửi.

## Cách dùng

Thay các chỗ `[...]` trong mục **2.1** (dòng nào không áp dụng thì xoá), rồi dán prompt.

## Prompt

```text
## 1. MỤC TIÊU VÀ VAI TRÒ
Mục tiêu: Soạn email gửi [thầy / cô / phòng ban] để [mục đích], lễ phép, ngắn gọn, chuyên nghiệp, nêu rõ yêu cầu để người nhận dễ đồng ý.
Phạm vi: Chỉ soạn bản nháp email. Tôi tự gửi.
Vai trò: Bạn là cố vấn học tập, quen hướng dẫn sinh viên viết email cho giảng viên và nhà trường đúng phép lịch sự.

## 2. INPUT
### 2.1. Dữ liệu tình huống
- Mục đích: [xin gia hạn nộp bài / xin phúc khảo / xin phép vắng / hỏi bài / xin hướng dẫn khoá luận / xin thư giới thiệu / cảm ơn / khác]
- Người nhận: [học hàm, học vị, họ tên, ví dụ: TS. Trần Văn B / Phòng Đào tạo]
- Môn học, mã lớp (nếu có): [...]
- Nội dung cụ thể của yêu cầu: [ví dụ: gia hạn từ ngày ... đến ngày ... / phúc khảo bài thi ngày ..., điểm hiện tại ...]
- Lý do: [...]
- Minh chứng kèm theo (nếu có): [ví dụ: giấy ra viện, bài làm, bảng điểm]
- Đề xuất / mong muốn cụ thể: [...]
- Người gửi: [họ tên, mã sinh viên, lớp, khoa]
- Gửi từ: [email sinh viên do trường cấp / email cá nhân]
- Độ dài tối đa: [ví dụ: dưới 150 chữ]

### 2.2. Mẫu tham khảo (few-shot)
Ví dụ TỐT (tiêu đề):
"QTH01 - Xin gia hạn nộp tiểu luận - Nguyễn Thị C - 2251xxxx"
→ Tốt vì: người nhận nhìn tiêu đề là biết lớp, việc gì, ai gửi.

Ví dụ CHƯA TỐT:
"Thầy ơi" (tiêu đề) và nội dung "Thầy cho em nộp muộn nha thầy, em bị ốm."
→ Chưa tốt vì: thiếu tiêu đề rõ ràng, giọng suồng sã, không có đề xuất cụ thể, không có thông tin sinh viên.

## 3. NHIỆM VỤ
- Task 1: Viết tiêu đề email theo mẫu: mã lớp/môn (nếu có) + việc cần + họ tên + mã sinh viên.
- Task 2: Viết nội dung theo trình tự: kính gửi → giới thiệu bản thân 1 câu → nêu yêu cầu → lý do ngắn gọn và minh chứng → đề xuất cụ thể → cam kết (nếu phù hợp) → cảm ơn → ký tên đầy đủ.
- Task 3: Gợi ý 1 câu nhắc lại lịch sự nếu sau 2-3 ngày làm việc chưa được phản hồi.

## 4. YÊU CẦU / QUY TẮC
Được làm:
- Xưng "em", gọi đúng "thầy" / "cô" hoặc "Quý Phòng" tuỳ người nhận.
- Đúng giới hạn độ dài.
- Nhắc tôi đính kèm minh chứng nếu có.
Không được làm:
- Không kể lể dài, không dùng từ suồng sã, không dùng emoji.
- Không phóng đại hoặc bịa lý do, không thêm minh chứng tôi không có.
- Không dùng giọng đòi hỏi; đây là đề nghị, người nhận có quyền từ chối.
Hỏi lại khi cần: Nếu thiếu mục đích, lý do, đề xuất cụ thể hoặc thông tin sinh viên, hỏi tôi trước khi viết.

## 5. OUTPUTS
Cấu trúc:
1. Tiêu đề.
2. Nội dung email.
3. Câu nhắc lại (dùng khi chưa được phản hồi).
4. Checklist trước khi gửi: đúng địa chỉ người nhận, đã đính kèm minh chứng, gửi từ email trường, gửi trong giờ hành chính.
Định dạng: Văn bản thuần, sẵn sàng copy.
Tự kiểm tra (ghi Đạt/Chưa đạt ở cuối):
- Tiêu đề đủ thông tin.
- Nội dung đúng giới hạn độ dài, lễ phép.
- Có đề xuất cụ thể và thông tin sinh viên đầy đủ.
- Không có lý do hay minh chứng bịa.
```
