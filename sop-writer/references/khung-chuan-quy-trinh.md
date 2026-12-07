# Khung chuẩn để viết một quy trình (SOP) dùng được

Tài liệu tra cứu khi soạn SOP: cấp độ tài liệu, SIPOC, RACI, cách viết bước, điểm kiểm soát và chống sai, thời gian tối đa, KPI, mã hoá và kiểm soát phiên bản, lỗi hay gặp.

## 1. SOP nằm ở đâu trong hệ thống tài liệu

| Cấp | Tên | Trả lời câu hỏi | Ví dụ | Ai duyệt |
|---|---|---|---|---|
| 1 | Chính sách / Quy định | Làm gì, vì sao, giới hạn nào | Chính sách đổi trả 7 ngày | Giám đốc / Chủ doanh nghiệp |
| 2 | Quy trình (SOP) | Ai làm, theo thứ tự nào, bao lâu, chuyển cho ai | Quy trình đổi trả tại cửa hàng | Trưởng bộ phận chủ quy trình |
| 3 | Hướng dẫn công việc | Một người làm một việc cụ thể như thế nào | Cách tạo phiếu trả hàng trên phần mềm | Trưởng nhóm |
| 4 | Biểu mẫu / Hồ sơ | Ghi lại bằng chứng đã làm | Phiếu đổi trả BM-01 | Theo quy trình |

Quy tắc chọn cấp:
- Nội dung chỉ một người làm, không chuyển giao, dưới 10 thao tác → viết **hướng dẫn công việc**, không viết SOP.
- Có từ 2 vai trò trở lên, có chuyển giao, có phê duyệt hoặc có tiền/hàng đi qua → viết **SOP**.
- Câu "không được", "tối đa", "chỉ áp dụng khi" là **chính sách**. Ghi vào SOP ở dạng điều kiện của điểm quyết định hoặc tiêu chí kiểm soát, đồng thời ghi tên chính sách gốc nếu có.

## 2. SIPOC - nhìn quy trình từ trên cao trước khi viết bước

| Cột | Câu hỏi | Lỗi hay gặp |
|---|---|---|
| S - Nhà cung cấp | Ai/hệ thống nào đưa đầu vào? | Quên hệ thống (phần mềm, ngân hàng) |
| I - Đầu vào | Cần có gì thì mới bắt đầu được? | Quên chứng từ bắt buộc (hoá đơn, số tài khoản) |
| P - Quy trình | 5-7 khối việc lớn, mỗi khối 2-4 chữ | Viết chi tiết quá sớm |
| O - Đầu ra | Kết quả cụ thể, kiểm được | Ghi chung chung "xử lý xong" |
| C - Khách hàng | Ai nhận đầu ra (cả nội bộ) | Chỉ nghĩ khách bên ngoài, quên kế toán/kho |

Dùng SIPOC để chốt **điểm bắt đầu** (sự kiện kích hoạt) và **điểm kết thúc** (trạng thái cuối). Hai điểm này ghi vào mục Phạm vi.

## 3. RACI - ai làm, ai chịu trách nhiệm

| Chữ | Nghĩa | Quy tắc |
|---|---|---|
| R | Người thực hiện | Mỗi bước ít nhất 1 R. Người làm ghi ở bảng bước phải là R (hoặc R/A) ở bước đó. |
| A | Chịu trách nhiệm cuối cùng | **Mỗi bước đúng 1 A.** Người có quyền nói "đạt" hoặc "làm lại". |
| C | Được hỏi ý kiến | Trao đổi hai chiều trước khi làm. Nhiều C làm chậm quy trình. |
| I | Được thông báo | Một chiều, sau khi làm. |

Quy tắc kiểm tra bảng RACI:
- Cột là **vai trò/chức danh** (Kế toán, Cửa hàng trưởng), không phải tên người. Tên người đổi, vai trò ở lại.
- Một bước có 2 R thì hỏi lại: ai làm chính? Thường nên tách thành 2 bước.
- Một vai trò có A ở mọi bước → người đó đang ôm việc, quy trình sẽ tắc khi họ vắng. Đề xuất giao quyền theo hạn mức.
- Một vai trò toàn I → có thật cần trong quy trình không?
- Bước có tiền ra (chi, hoàn, giảm giá) phải có A khác R (tách người làm và người duyệt).

## 4. Viết một bước cho đúng (5W1H rút gọn)

Mỗi dòng trong bảng các bước trả lời 6 câu:

| Câu hỏi | Cột | Cách viết |
|---|---|---|
| Làm gì (What) | Việc cần làm | Bắt đầu bằng **động từ**: Tra, Kiểm tra, Lập, Gửi, Duyệt, Chuyển, Lưu. Tối đa ~25 chữ. |
| Ai (Who) | Người làm | Đúng **một** vai trò có trong RACI. |
| Bao lâu (When) | Thời gian tối đa | Số + đơn vị: phút / giờ / ngày làm việc. Không ghi "nhanh", "sớm", "ngay". |
| Bằng gì (How/With) | Công cụ / Biểu mẫu | Tên phần mềm, mã biểu mẫu. Không có ghi "Không có". |
| Ra gì (Output) | Kết quả đầu ra | Danh từ kiểm được: "phiếu có chữ ký", "đơn ở trạng thái Đã duyệt". |
| Đạt khi nào (Check) | Điểm kiểm soát | Tiêu chí đạt cụ thể, ai nhìn vào cũng đánh giá giống nhau. |
| Rồi sao (Next) | Tiếp theo | B.., D.. hoặc Kết thúc. |

Động từ nên dùng và nên tránh:

| Nên | Tránh (mơ hồ) |
|---|---|
| Tra, đối chiếu, kiểm đếm, đo | Xem xét, nắm bắt |
| Lập, điền, nhập | Làm, xử lý |
| Gửi, chuyển, bàn giao (cho ai, qua kênh nào) | Báo, thông tin |
| Duyệt, ký, từ chối có lý do | Cho ý kiến, chỉ đạo |
| Lưu (ở đâu) | Quản lý |

Kích thước bước: một bước = một người làm liên tục, không phải chờ ai khác. Có chờ (chờ duyệt, chờ hàng về) là có ranh giới bước. Quy trình 5-12 bước là dễ đọc; trên 15 bước thì tách quy trình con.

## 5. Điểm quyết định

- Câu hỏi dạng **Có/Không**, kèm **tiêu chí đo được**: "Số tiền hoàn dưới 2.000.000 đ?" thay vì "Số tiền lớn?".
- Mỗi nhánh trỏ tới một bước có thật hoặc "Kết thúc"; không để nhánh "treo".
- Nhiều lựa chọn (3 kênh, 4 mức) → tách thành chuỗi câu hỏi Có/Không, hoặc chuyển thành bảng tra trong Hướng dẫn chi tiết.
- Ghi **Người quyết định**: người có quyền chọn nhánh.
- Câu "tuỳ trường hợp", "linh động" trong lời sếp là dấu hiệu có điểm quyết định chưa có tiêu chí → hỏi lại, hoặc đưa vào Ngoại lệ "xin ý kiến [vai trò]".

## 6. Điểm kiểm soát và chống sai (poka-yoke)

Đặt điểm kiểm soát ở chỗ sai sót tốn kém nhất: trước khi tiền/hàng ra khỏi tay, trước khi chuyển giao cho bộ phận khác, trước khi gửi khách.

| Kiểu chống sai | Ví dụ trong văn phòng / cửa hàng |
|---|---|
| Không cho làm tiếp nếu thiếu | Phần mềm bắt buộc nhập số tài khoản mới lưu được phiếu |
| Danh sách kiểm (checklist) in sẵn | 6 ô kiểm điều kiện đổi trả trên phiếu |
| Hai người, hai chữ ký | Người lập phiếu khác người duyệt chi |
| Đối chiếu số lượng | Số phiếu trong ngày = số đơn trả trên phần mềm |
| Tách vật lý | Thùng "HÀNG LỖI" riêng, không để chung kệ |
| Mẫu có sẵn | Mẫu tin nhắn, mẫu email trả lời khách |

Điểm kiểm soát tốt: có **tiêu chí đạt**, có **người kiểm** (thường là A của bước), có **việc làm khi không đạt** (quay lại bước nào).

## 7. Đặt thời gian tối đa

- Hỏi người làm giỏi nhất: "Bình thường mất bao lâu? Lâu nhất mà vẫn chấp nhận được là bao lâu?" → thời gian tối đa = mức "chấp nhận được", không phải mức nhanh nhất.
- Phân biệt **thời gian làm** (10 phút) và **thời gian chờ** (đợi duyệt 4 giờ). Bước có chờ ghi thời gian tính từ lúc nhận việc tới lúc xong.
- Việc liên quan khách đang đứng chờ: tính bằng phút. Việc nội bộ: giờ làm việc / ngày làm việc. Ghi rõ "ngày làm việc" nếu không tính thứ Bảy, Chủ nhật, ngày lễ.
- Không có số liệu → đặt tạm, ghi "(giả định)" và đưa vào Điểm cần xác nhận; sau 1 tháng đo thực tế thì chỉnh.
- Tổng thời gian tối đa của đường đi dài nhất phải phù hợp cam kết với khách (ví dụ cam kết hoàn tiền 3 ngày thì tổng các bước hoàn tiền không quá 3 ngày).

## 8. Ngoại lệ

Ngoại lệ là chỗ quy trình hay vỡ nhất. Luôn hỏi đủ các nhóm:

| Nhóm | Câu hỏi |
|---|---|
| Người vắng | Người duyệt / người làm chính nghỉ thì ai thay? |
| Hệ thống lỗi | Phần mềm, mạng, máy in hỏng thì làm tay thế nào, nhập bù khi nào? |
| Khách đặc biệt | Khách VIP, khách khó tính, khách nước ngoài? |
| Vượt ngưỡng | Số tiền, số lượng, thời gian vượt mức bình thường? |
| Thiếu đầu vào | Thiếu hoá đơn, thiếu chứng từ, thông tin mâu thuẫn? |
| Lặp lại bất thường | Cùng lỗi xảy ra nhiều lần trong ngày? |

Mỗi ngoại lệ ghi: tình huống - cách xử lý - người xử lý / báo cho ai. Không viết "xử lý linh hoạt".

## 9. KPI cho quy trình

Chọn 3-6 chỉ số, mỗi chỉ số có công thức, chỉ tiêu, tần suất, người theo dõi. Phủ đủ 4 góc:

| Góc | Chỉ số mẫu | Công thức mẫu |
|---|---|---|
| Tốc độ | Tỷ lệ xong đúng hạn | Số việc xong trong thời gian tối đa / tổng số việc |
| Chất lượng | Tỷ lệ làm đúng ngay lần đầu | Số hồ sơ không phải sửa / tổng hồ sơ |
| Khách hàng | Số khiếu nại liên quan | Đếm theo tháng |
| Chi phí / rủi ro | Chênh lệch đối soát | Số tiền chênh lệch giữa chứng từ và sổ sách |

Chưa có số liệu nền thì chỉ tiêu ghi dạng "Đo tháng đầu làm mốc, tháng sau giảm X%" và đưa vào Điểm cần xác nhận. Không bịa con số "ngành".

## 10. Mã hoá, phê duyệt, phiên bản (kiểm soát tài liệu)

- Mã gợi ý: `QT-[bộ phận]-[số]`, biểu mẫu `BM-[số]` hoặc `QT-BH-03/BM-01`. Thống nhất một kiểu trong công ty.
- Phiên bản: 0.x = bản nháp; 1.0 = ban hành; sửa nhỏ 1.1; đổi bước/vai trò 2.0.
- Mỗi lần sửa ghi Lịch sử phiên bản: ngày, nội dung thay đổi, người soạn, người duyệt.
- Bản ban hành phải có người phê duyệt có thẩm quyền và ngày hiệu lực. Bản AI soạn luôn là **bản nháp**.
- Phân phối: ghi nơi lưu bản gốc (thư mục chung), bản in dán ở đâu; thu hồi bản cũ khi ban hành bản mới.
- Rà soát định kỳ (6-12 tháng) hoặc khi đổi phần mềm, đổi chính sách, đổi người phụ trách, có sự cố lặp lại.

Doanh nghiệp đang theo hệ thống quản lý chất lượng ISO 9001: các yêu cầu trên tương ứng với kiểm soát "thông tin dạng văn bản" (nhận diện, phê duyệt, phân phối, lưu giữ, kiểm soát thay đổi). Không cần nêu điều khoản cụ thể trong SOP.

## 11. Lỗi hay gặp khi viết SOP

| Lỗi | Dấu hiệu | Cách sửa |
|---|---|---|
| Viết như văn xuôi | Đoạn văn dài, không có bảng bước | Đưa về bảng 8 cột |
| Người làm là "bộ phận liên quan" | Không ai chịu | Ghi một vai trò cụ thể |
| Thiếu thời gian | "Xử lý kịp thời" | Số + đơn vị |
| Bước gộp nhiều người | "Kế toán và kho kiểm tra" | Tách 2 bước |
| Chỉ có đường thuận | Không có nhánh từ chối | Thêm điểm quyết định và nhánh Không |
| Sơ đồ vẽ tay lệch bảng | Sơ đồ 9 bước, bảng 11 bước | Sinh sơ đồ từ bảng bằng script |
| Chép nguyên lời sếp | "Nói khéo với khách", "linh động" | Chuyển thành hành động + tiêu chí |
| Thiếu bước lưu hồ sơ / bàn giao | Kế toán không nhận được chứng từ | Thêm bước tổng hợp, gửi, lưu |
| Bịa chính sách | Thêm điều kiện sếp không nói | Chỉ ghi điều có trong nguồn; đề xuất thì đưa vào Điểm cần xác nhận |
