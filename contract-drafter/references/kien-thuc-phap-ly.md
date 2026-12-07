# Kiến thức pháp lý nền khi soạn hợp đồng (Việt Nam)

> Tài liệu tóm tắt để người soạn **biết chỗ nào phải cẩn thận**, không thay thế tư vấn pháp lý. Mọi điều luật dưới đây phải **đối chiếu văn bản hiện hành, pháp chế duyệt** trước khi dùng làm căn cứ trong hợp đồng. Không trích điều luật nào không có trong danh sách này khi chưa được pháp chế xác nhận.

## 1. Văn bản áp dụng chính

| Văn bản | Áp dụng khi | Ghi chú cho người soạn |
|---|---|---|
| Bộ luật Dân sự 2015 (số 91/2015/QH13) | Mọi hợp đồng | Luật chung: giao kết, hiệu lực, phạt vi phạm, bồi thường, đặt cọc, chấm dứt |
| Luật Thương mại 2005 (số 36/2005/QH11) | Ít nhất một bên là thương nhân và hoạt động nhằm mục đích sinh lợi (mua bán hàng hoá, dịch vụ thương mại) | Ưu tiên áp dụng các quy định riêng về mua bán hàng hoá, chế tài thương mại |
| Luật Trọng tài thương mại 2010 | Khi chọn trọng tài giải quyết tranh chấp | Thoả thuận trọng tài phải ghi rõ tên trung tâm trọng tài |
| Luật Doanh nghiệp 2020 | Xác định người ký, con dấu | Người ký phải là người đại diện theo pháp luật hoặc người được uỷ quyền hợp lệ |
| Luật Giao dịch điện tử 2023 | Ký hợp đồng bằng chữ ký số, trao đổi qua email | Thoả thuận rõ hình thức ký, giá trị của thông báo qua email |
| Nghị định 123/2020/NĐ-CP | Hoá đơn điện tử | Điều kiện thanh toán thường gắn với "hoá đơn GTGT hợp lệ" |
| Incoterms 2020 (Phòng Thương mại Quốc tế) | Mua bán quốc tế (nhập khẩu, xuất khẩu) | Chỉ có hiệu lực khi hợp đồng dẫn chiếu, ghi đủ "FOB Cảng Hải Phòng, Incoterms 2020" |

Hợp đồng chuyên ngành (xây dựng, bảo hiểm, vận tải, tín dụng, lao động...) có luật riêng với mức phạt và thủ tục khác: **đánh dấu `[PHÁP CHẾ DUYỆT: luật chuyên ngành]`** và không tự áp ngưỡng của Luật Thương mại.

## 2. Phạt vi phạm

| Nội dung | Quy định | Hệ quả khi soạn |
|---|---|---|
| Phạt vi phạm là gì | BLDS 2015 Điều 418; LTM 2005 Điều 300 | Chỉ phạt được khi hợp đồng **có thoả thuận** phạt |
| Mức phạt hợp đồng thương mại | LTM 2005 Điều 301: tổng mức phạt cho một vi phạm hoặc nhiều vi phạm **không quá 8% giá trị phần nghĩa vụ hợp đồng bị vi phạm** (trừ trường hợp giám định) | Mặc định ngưỡng của `check_contract.py` là 8%. Không viết "phạt 10% giá trị hợp đồng" |
| Căn cứ tính | "Giá trị phần nghĩa vụ bị vi phạm", không phải toàn bộ hợp đồng | Viết "8% giá trị phần hàng giao chậm / không đạt", không viết "8% giá trị hợp đồng" nếu chỉ một lô vi phạm |
| Phạt theo ngày | Không bị cấm nhưng tổng cộng dồn vẫn phải trong 8% | Luôn kèm "tổng mức phạt không vượt quá 8% giá trị phần nghĩa vụ bị vi phạm" |
| Hợp đồng dân sự (không phải thương mại) | BLDS 2015 Điều 418: mức phạt do các bên thoả thuận, trừ luật liên quan có quy định khác | Vẫn nên giữ mức hợp lý; đánh dấu pháp chế nếu vượt 8% |

## 3. Bồi thường thiệt hại

- BLDS 2015 Điều 419: thiệt hại được bồi thường do vi phạm hợp đồng; Điều 351: trách nhiệm dân sự do vi phạm nghĩa vụ.
- LTM 2005 Điều 302: giá trị bồi thường gồm **tổn thất thực tế, trực tiếp** và **khoản lợi trực tiếp đáng lẽ được hưởng**.
- LTM 2005 Điều 303: phải có đủ 3 căn cứ: có hành vi vi phạm, có thiệt hại thực tế, vi phạm là nguyên nhân trực tiếp gây thiệt hại. Bên yêu cầu phải **chứng minh** tổn thất.
- LTM 2005 Điều 305: bên bị vi phạm phải áp dụng biện pháp hợp lý để **hạn chế tổn thất**, nếu không bên vi phạm được giảm bồi thường.
- LTM 2005 Điều 307 (quan hệ phạt và bồi thường): nếu **không thoả thuận phạt** thì chỉ được đòi bồi thường; nếu **có thoả thuận phạt** thì được áp dụng **cả phạt và bồi thường**. → Muốn vừa phạt vừa đòi bồi thường, hợp đồng phải ghi rõ "Ngoài tiền phạt, Bên vi phạm còn phải bồi thường thiệt hại thực tế...".

Mẹo soạn: liệt kê sẵn các loại thiệt hại hay phát sinh (chi phí mua hàng thay thế, chênh lệch giá, chi phí dừng máy, chi phí vận chuyển trả hàng, chi phí giám định) để giảm tranh cãi khi chứng minh.

## 4. Chậm thanh toán

- LTM 2005 Điều 306: bên chậm thanh toán phải trả **tiền lãi trên số tiền chậm trả** theo **lãi suất nợ quá hạn trung bình trên thị trường** tại thời điểm thanh toán tương ứng với thời gian chậm trả, trừ khi có thoả thuận khác.
- BLDS 2015 Điều 357 và Điều 468: lãi do chậm trả tiền theo thoả thuận nhưng **không vượt 20%/năm**; không thoả thuận thì tính theo mức 10%/năm (áp dụng cho quan hệ dân sự - đối chiếu khi không phải hợp đồng thương mại).
- Khuyến nghị: ghi một lãi suất cụ thể, dễ tính (ví dụ "lãi suất cho vay quá hạn của Ngân hàng X công bố tại thời điểm thanh toán") và đánh dấu pháp chế.

## 5. Bất khả kháng và miễn trách nhiệm

- BLDS 2015 Điều 156: sự kiện bất khả kháng là sự kiện xảy ra **khách quan, không thể lường trước và không thể khắc phục** được mặc dù đã áp dụng mọi biện pháp cần thiết và khả năng cho phép.
- LTM 2005 Điều 294: các trường hợp miễn trách nhiệm (trường hợp đã thoả thuận, bất khả kháng, lỗi hoàn toàn của bên kia, quyết định của cơ quan nhà nước mà các bên không thể biết khi giao kết). Bên vi phạm có **nghĩa vụ chứng minh**.
- Khi soạn cần có: định nghĩa, ví dụ loại trừ (biến động giá nguyên liệu, thiếu vốn, đình công nội bộ **không** phải bất khả kháng), thời hạn thông báo (ví dụ 03 ngày làm việc), chứng từ chứng minh (xác nhận của cơ quan có thẩm quyền), nghĩa vụ hạn chế thiệt hại, và quyền chấm dứt nếu kéo dài (ví dụ quá 30 ngày).

## 6. Đặt cọc, tạm ứng, bảo lãnh

- Đặt cọc (BLDS 2015 Điều 328): bên đặt cọc từ chối giao kết/thực hiện thì **mất cọc**; bên nhận cọc từ chối thì **trả lại cọc và một khoản tương đương** (trừ thoả thuận khác). Dùng khi muốn ràng buộc chặt việc ký/thực hiện.
- Tạm ứng: chỉ là trả trước một phần giá, không có chế tài mất cọc; cần ghi rõ điều kiện hoàn trả và cách khấu trừ.
- Bảo lãnh ngân hàng (bảo lãnh thực hiện hợp đồng, bảo lãnh hoàn tạm ứng, bảo lãnh thanh toán): ngân hàng cam kết trả thay; điều kiện, thời hạn và mẫu thư bảo lãnh phải **pháp chế và ngân hàng** xem.

Không dùng lẫn "đặt cọc" và "tạm ứng" trong cùng một khoản tiền.

## 7. Mua bán hàng hoá - các điểm Luật Thương mại hay dùng

| Nội dung | Điểm cần nhớ khi soạn |
|---|---|
| Chuyển rủi ro, chuyển quyền sở hữu | Ghi rõ thời điểm (thường: khi Bên mua ký biên bản giao nhận tại địa điểm giao hàng). Không ghi thì áp dụng quy định mặc định của luật - dễ tranh cãi |
| Kiểm tra hàng trước khi giao | Ghi rõ ai kiểm tra, ở đâu, theo tiêu chuẩn nào, chi phí ai chịu, thời hạn thông báo khiếm khuyết |
| Hàng không phù hợp hợp đồng | Quy định quyền: từ chối nhận, yêu cầu đổi, sửa chữa, giảm giá, mua thay thế; thời hạn bên bán khắc phục |
| Thời hạn khiếu nại (LTM 2005 Điều 318) | Nếu hợp đồng không thoả thuận: **3 tháng** từ ngày giao hàng về số lượng; **6 tháng** từ ngày giao hàng về chất lượng; hàng có bảo hành thì **3 tháng** từ ngày hết thời hạn bảo hành. Bên mua nên tự ghi thời hạn dài hơn nếu cần |
| Thời hiệu khởi kiện | LTM 2005 Điều 319: **2 năm** (tranh chấp thương mại); BLDS 2015 Điều 429: **3 năm** (hợp đồng dân sự) |
| Chế tài (LTM 2005 Điều 292, 297, 310-312) | Buộc thực hiện đúng hợp đồng, phạt, bồi thường, tạm ngừng, đình chỉ, huỷ bỏ hợp đồng. Hợp đồng nên ghi điều kiện "vi phạm cơ bản" để được huỷ |

## 8. Chấm dứt, huỷ bỏ

- BLDS 2015 Điều 423 (huỷ bỏ hợp đồng) và Điều 428 (đơn phương chấm dứt): được đơn phương chấm dứt/huỷ bỏ khi bên kia **vi phạm nghiêm trọng** hoặc trường hợp các bên đã thoả thuận/luật quy định; **phải thông báo ngay** cho bên kia, không thông báo mà gây thiệt hại thì phải bồi thường.
- Khi soạn: liệt kê cụ thể các trường hợp được chấm dứt (giao trễ quá X ngày, hàng không đạt lặp lại Y lần, chậm thanh toán quá Z ngày, phá sản/giải thể), thời gian báo trước, thời hạn khắc phục, quyết toán khi chấm dứt (hàng đã giao, tiền đã tạm ứng).

## 9. Hình thức, chủ thể, ký kết

- Người ký: người đại diện theo pháp luật (kiểm tra trên giấy chứng nhận đăng ký doanh nghiệp) hoặc người được uỷ quyền bằng văn bản - **ghi số, ngày giấy uỷ quyền** trong phần thông tin các bên.
- Chi nhánh không có tư cách pháp nhân: ký theo uỷ quyền của công ty, ghi tên công ty là chủ thể.
- Con dấu: Luật Doanh nghiệp 2020 cho doanh nghiệp tự quyết định; nếu điều lệ/đối tác yêu cầu đóng dấu thì ghi vào phần ký và đóng dấu giáp lai.
- Ngôn ngữ: hợp đồng song ngữ phải ghi bản nào ưu tiên khi có khác biệt.
- Số bản: ghi số bản mỗi bên giữ và giá trị pháp lý như nhau.

## 10. Mua bán quốc tế (nhập khẩu nguyên liệu)

- Bắt buộc ghi điều kiện giao hàng Incoterms kèm địa điểm và phiên bản: "CIF Cảng Cát Lái, TP. Hồ Chí Minh, Incoterms 2020". Incoterms chỉ quy định giao hàng, chuyển rủi ro, chi phí, thủ tục; **không** quy định chuyển quyền sở hữu, thanh toán, phạt.
- Nhóm thường dùng: EXW, FCA, FOB, CFR, CIF, CPT, CIP, DAP, DPU, DDP. Bên mua Việt Nam nhập nguyên liệu bằng đường biển hay dùng CIF/CFR (bên bán thuê tàu) hoặc FOB (bên mua chủ động tàu, bảo hiểm).
- Chứng từ: hoá đơn thương mại, vận đơn, phiếu đóng gói, giấy chứng nhận xuất xứ (C/O - quyết định thuế ưu đãi), chứng nhận chất lượng/phân tích (CQ/COA), chứng thư bảo hiểm (CIF/CIP).
- Luật áp dụng, trọng tài nước ngoài, đồng tiền thanh toán, L/C theo quy tắc UCP 600: **đánh dấu `[PHÁP CHẾ DUYỆT]`** - đây là phần người không chuyên dễ sai nhất.

## 11. Danh sách bắt buộc đánh dấu `[PHÁP CHẾ DUYỆT: ...]`

1. Mức phạt, trần phạt, trần trách nhiệm bồi thường.
2. Lãi chậm thanh toán.
3. Đặt cọc, bảo lãnh, L/C, điều kiện hoàn tạm ứng.
4. Định nghĩa và hệ quả bất khả kháng.
5. Các trường hợp đơn phương chấm dứt, quyết toán khi chấm dứt.
6. Cơ quan giải quyết tranh chấp (toà án / trung tâm trọng tài), luật áp dụng (nhất là mua bán quốc tế).
7. Thuế suất GTGT và điều kiện hoá đơn (kế toán xác nhận).
8. Mọi điều khoản người dùng yêu cầu khác thông lệ hoặc có dấu hiệu bất lợi lớn cho bên mình.
