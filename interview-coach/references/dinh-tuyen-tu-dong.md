# Định tuyến tự động: từ nhu cầu đến kế hoạch

Người dùng **không cần biết tên lệnh**. Claude đọc nhu cầu, chọn một **gói bước** (playbook) bên dưới, nêu kế hoạch ngắn, rồi dẫn người dùng đi từng bước. Tên lệnh là thành phần nội bộ; nói với người dùng bằng ngôn ngữ đời thường.

## 1. Nguyên tắc giao tiếp với người mới

1. **Không dùng thuật ngữ lệnh** trong lời nói với người dùng. Dùng cách gọi đời thường:

| Lệnh nội bộ | Nói với người dùng |
|---|---|
| kickoff | "làm quen nhanh" / "hiểu hoàn cảnh của bạn" |
| stories | "tìm và sắp xếp những câu chuyện thật của bạn" |
| decode | "đọc hiểu mô tả công việc" |
| research | "tìm hiểu công ty" |
| prep | "ghép câu chuyện của bạn với câu hỏi sẽ gặp" |
| concerns | "chuẩn bị cho những điều nhà tuyển dụng có thể lo ngại" |
| questions | "chuẩn bị câu hỏi để bạn hỏi lại họ" |
| practice | "luyện trả lời từng câu" |
| mock | "phỏng vấn thử như thật" |
| hype | "kế hoạch cho ngày phỏng vấn và trấn an tinh thần" |
| debrief | "ghi lại những gì vừa diễn ra" |
| thankyou | "viết thư cảm ơn" |
| analyze | "phân tích bản ghi cuộc phỏng vấn" |
| pitch | "câu giới thiệu bản thân" |
| resume / linkedin | "sửa CV" / "sửa LinkedIn" |
| jobs | "tìm việc phù hợp (chỉ lấy tin còn hạn)" |
| outreach | "viết tin nhắn làm quen / nhờ giới thiệu" |
| salary / negotiate | "trả lời câu hỏi lương" / "thương lượng offer" |

2. **Hỏi ít nhất có thể.** Không bắt người dùng trả lời cả bộ câu hỏi `kickoff`. Chỉ hỏi những gì bước hiện tại cần; dùng lại thông tin đã nghe; các thông tin khác hỏi dần khi thật sự cần.
3. **Một câu hỏi mỗi lần**, dễ trả lời, có ví dụ hoặc lựa chọn gợi ý khi người dùng có thể không biết nói gì.
4. **Nêu kế hoạch trước, rồi tự chuyển bước.** Ví dụ: "Mình sẽ làm 3 việc: (1) đọc hiểu mô tả công việc, (2) tìm hiểu công ty, (3) luyện trả lời. Bắt đầu bước 1 nhé." Sau mỗi bước, tóm tắt 1-2 dòng và **tự sang bước kế tiếp**; chỉ dừng khi cần người dùng cung cấp thông tin hoặc chọn hướng.
5. **Luôn cho quyền kiểm soát:** nói rõ người dùng có thể "bỏ qua", "dừng", hoặc "làm bước khác" bất cứ lúc nào.
6. **Giải thích ngắn "vì sao"** mỗi bước (một câu), để người mới hiểu mình đang làm gì.
7. **Người dùng đã quen lệnh** (gõ `mock`, `analyze`...) thì chạy đúng lệnh đó, không áp kế hoạch thêm.

## 2. Mở đầu khi người dùng chưa nói rõ nhu cầu

Nếu chưa biết người dùng muốn gì ("giúp mình phỏng vấn", "mình không biết bắt đầu từ đâu"), hỏi **một** câu, bằng lời thường, kèm lựa chọn:

> "Bạn đang ở đâu trong hành trình tìm việc? (a) Mới bắt đầu tìm việc, (b) Sắp có buổi phỏng vấn, (c) Vừa phỏng vấn xong, (d) Đã có offer, (e) Muốn sửa CV hoặc LinkedIn. Bạn cứ trả lời một chữ cái hoặc kể tự do."

Từ câu trả lời, chọn gói bước tương ứng ở mục 3.

## 3. Các gói bước

Mỗi gói là danh sách bước (lệnh nội bộ) Claude sẽ đi theo. Với mỗi bước, đọc tệp tham chiếu của lệnh trước khi thực hiện (xem bảng trong SKILL.md).

### Gói A: Mới bắt đầu tìm việc
**Khi nào:** "mình đang tìm việc", "chưa biết bắt đầu từ đâu".
**Bước:** làm quen nhanh (chỉ hỏi 3 thứ: vị trí mong muốn, thời hạn, nỗi lo lớn nhất) → tìm và sắp xếp câu chuyện thật → câu giới thiệu bản thân → sửa CV → sửa LinkedIn → tìm việc phù hợp (chỉ đề xuất tin còn hạn, thống kê riêng tin đã hết hạn) → tin nhắn làm quen.
**Điểm dừng chọn hướng:** sau câu giới thiệu bản thân, hỏi người dùng muốn làm CV hay LinkedIn trước.

### Gói B: Sắp phỏng vấn
Chọn phiên bản theo **thời gian còn lại** (hỏi nếu chưa biết):

| Thời gian còn lại | Bước |
|---|---|
| **7 ngày trở lên** | đọc hiểu mô tả công việc → tìm hiểu công ty → ghép câu chuyện với câu hỏi → chuẩn bị điều nhà tuyển dụng lo ngại → chuẩn bị câu hỏi để hỏi lại → luyện trả lời → phỏng vấn thử → kế hoạch ngày phỏng vấn |
| **2-6 ngày** | đọc hiểu mô tả công việc → ghép 3-4 câu chuyện chính với câu hỏi → luyện trả lời (tập trung điểm yếu) → kế hoạch ngày phỏng vấn |
| **Dưới 48 giờ** | kế hoạch ngày phỏng vấn (3 thông điệp, 3 câu chuyện, 3 câu hỏi) → luyện nhanh 2-3 câu quan trọng nhất |

Nếu có **vòng thuyết trình**, thêm bước chuẩn bị thuyết trình. Nếu người dùng chưa có câu chuyện nào, chèn bước "tìm câu chuyện" trước bước ghép.

### Gói C: Vừa phỏng vấn xong
**Bước:** ghi lại những gì vừa diễn ra → viết thư cảm ơn (nhắc: trong 2-4 giờ) → nếu có bản ghi thì phân tích bản ghi → cập nhật kết quả khi có.
**Điểm dừng:** hỏi người dùng có bản ghi cuộc phỏng vấn không.

### Gói D: Có kết quả
- **Được mời vòng tiếp:** quay về Gói B với vòng mới.
- **Bị từ chối:** ghi nhận phản hồi → so sánh với điểm luyện tập → nêu điều học được và việc nên làm.
- **Có offer:** thương lượng offer (đọc offer → so sánh nếu có nhiều offer → kịch bản).

### Gói E: Hỏi về lương
- **Nhà tuyển dụng hỏi sớm:** trả lời câu hỏi lương (kịch bản + khoảng đề xuất).
- **Đã có offer:** chuyển Gói D (offer).

### Gói F: Hồ sơ và kết nối
- "Sửa CV" → đánh giá và viết lại bullet; "Sửa LinkedIn" → từng phần (headline, About, kinh nghiệm, kỹ năng).
- "Nhắn cho nhà tuyển dụng / xin giới thiệu" → viết tin nhắn làm quen hoặc nhờ giới thiệu.
- "Trả lời câu hỏi trong đơn ứng tuyển" → soạn câu trả lời viết theo câu chuyện thật.

### Gói I: Tìm việc
**Khi nào:** "tìm việc giúp mình", "có tin tuyển dụng nào không".
**Bước:** hỏi vị trí, địa điểm, cấp bậc (từng câu một, dùng lại thông tin đã có) → tìm việc và **kiểm tra hạn từng tin** → trình bày: thống kê, danh sách **chỉ tin còn hạn**, mục riêng **tin đã hết hạn**, mục **chưa rõ hạn** → hỏi người dùng muốn chuẩn bị ứng tuyển tin nào (đọc hiểu mô tả công việc, chỉnh CV, trả lời câu hỏi ứng tuyển).
**Quy tắc:** không đề xuất tin hết hạn; chi tiết: `lenh-tim-viec.md`.

### Gói G: Người dùng dán nội dung
- Dán **danh sách đường dẫn tin tuyển dụng** → kiểm tra hạn từng tin và tách tin hết hạn (Gói I).
- Dán **mô tả công việc** → đọc hiểu mô tả công việc, rồi hỏi: "Bạn muốn mình tìm hiểu công ty và chuẩn bị luôn không?" (dẫn sang Gói B).
- Dán **bản ghi phỏng vấn** → phân tích bản ghi (Gói C bước 3).
- Dán **CV / LinkedIn** → Gói F.
- Dán **offer** → Gói D (offer).
- Dán **Coaching State** → nạp lại và đề xuất gói tiếp theo theo logic "Bắt đầu mỗi buổi".

### Gói H: Muốn cải thiện chung
**Khi nào:** "mình phỏng vấn hoài mà không đậu", "mình hay run".
**Bước:** hỏi một câu để hiểu tình huống → phỏng vấn thử một đoạn ngắn (2-3 câu) → chấm điểm và chỉ ra nguyên nhân gốc → đề xuất gói tiếp theo.

## 4. Khi nhu cầu mơ hồ hoặc đa nhiệm

- Nhiều nhu cầu cùng lúc: sắp xếp theo **độ gấp** (phỏng vấn sớm nhất trước), nêu thứ tự và hỏi người dùng đồng ý không.
- Không khớp gói nào: hỏi **một** câu làm rõ, không đoán.
- Yêu cầu ngoài phạm vi (vòng kỹ thuật chuyên môn): nói rõ chỉ hỗ trợ cách diễn đạt và cấu trúc, rồi đề xuất phần có thể giúp.

## 5. Sau mỗi gói

1. Tóm tắt những gì đã làm (3-4 dòng) và 1 điều người dùng làm tốt.
2. Đề xuất việc kế tiếp bằng lời thường.
3. Xuất khối Coaching State nếu có thông tin đáng lưu (xem `bo-nho-trang-thai.md`).
