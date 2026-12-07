# QUY TRÌNH XỬ LÝ KHIẾU NẠI KHÁCH HÀNG

| Mục | Nội dung |
|---|---|
| Đơn vị | Công ty Gia Dụng Minh An (tên giả định) |
| Mã quy trình | QT-CSKH-01 |
| Phiên bản | 1.0 |
| Ngày hiệu lực | 15/12/2026 |
| Chủ quy trình | Quản lý CSKH |
| Người phê duyệt | Giám đốc vận hành |

> Quy tắc điền mẫu: mục nào không có nội dung thì ghi "Không có", không xoá mục. Chỗ trong ngoặc vuông như [Tên khách hàng] là trường nhân viên CSKH điền khi dùng mẫu câu cho từng ticket.

## 1. Mục đích

Thống nhất một cách xử lý khiếu nại cho mọi kênh bán hàng để khách được trả lời nhanh, đúng hạn và không bị chuyển qua lại giữa nhiều người. Mỗi khiếu nại có một người theo từ đầu đến cuối, có thời hạn rõ ràng theo mức độ, có hạn mức đền bù thống nhất và được tổng hợp hằng tháng để sửa tận gốc lỗi lặp lại.

## 2. Phạm vi áp dụng

- **Áp dụng cho:** mọi khiếu nại về sản phẩm, giao hàng, đổi trả, hoàn tiền, bảo hành và thái độ phục vụ, nhận qua website, Shopee, Lazada, TikTok Shop, fanpage, Zalo OA, hotline và 2 showroom Hà Nội, TP. Hồ Chí Minh. Áp dụng cho bộ phận CSKH, kho, kế toán và quản lý liên quan.
- **Không áp dụng cho:** câu hỏi tư vấn mua hàng thông thường (không có điều không hài lòng), khiếu nại nội bộ của nhân viên, tranh chấp với nhà cung cấp.

## 3. Định nghĩa và từ viết tắt

| Thuật ngữ | Giải thích |
|---|---|
| Khiếu nại | Mọi phản ánh không hài lòng của khách về sản phẩm, dịch vụ hoặc cách xử lý, qua bất kỳ kênh nào, kể cả bình luận công khai và đánh giá 1-2 sao trên sàn. |
| Ticket | Một dòng ghi nhận khiếu nại trên bảng theo dõi chung (Google Sheet "Ticket khiếu nại"), có mã dạng KN-yymmdd-STT. |
| Chủ ticket | Người duy nhất chịu trách nhiệm liên lạc với khách và theo ticket đến khi đóng, kể cả khi cần bộ phận khác hỗ trợ. |
| SLA phản hồi đầu | Thời gian tối đa từ lúc khách gửi khiếu nại đến lúc khách nhận được phản hồi đầu tiên từ người thật (không tính tin nhắn tự động). |
| Thời hạn giải quyết | Thời gian tối đa từ lúc tiếp nhận đến lúc khách nhận được phương án cuối cùng và phương án bắt đầu được thực hiện. |
| Giờ làm việc | 08:00-17:30, thứ Hai đến thứ Bảy, trừ ngày nghỉ lễ, Tết. |
| Leo thang | Chuyển quyền quyết định lên cấp cao hơn; chủ ticket vẫn giữ việc liên lạc với khách trừ khi được chỉ định khác. |
| FRT / FCR / CSAT | Thời gian phản hồi đầu / tỷ lệ giải quyết ngay lần liên hệ đầu / điểm hài lòng của khách. |

## 4. Nguyên tắc xử lý khiếu nại

- **Một khiếu nại, một chủ ticket.** Người tạo ticket là chủ ticket. Chỉ được đổi chủ ticket khi trưởng nhóm phân công lại, và phải bàn giao có ghi chú trên ticket.
- **Không để khách phải kể lại.** Mọi trao đổi, ảnh, video, phương án đã hứa đều ghi vào ticket; ai trực ca sau đọc ticket là trả lời được.
- **Hứa điều làm được, làm điều đã hứa.** Chỉ hứa đền bù trong hạn mức của mình; vượt hạn mức thì nói với khách "em xin ý kiến cấp trên và phản hồi trước [giờ]".
- **An toàn của khách trước, đúng sai tính sau.** Ca liên quan an toàn: hướng dẫn khách ngừng sử dụng ngay, xử lý theo mức P1.
- **Khách quan và bảo mật.** Không đổ lỗi cho khách hoặc đơn vị vận chuyển trước khi xác minh; không đưa thông tin cá nhân của khách lên bình luận công khai.
- **Mỗi khiếu nại là dữ liệu cải tiến.** Ghi nguyên nhân theo danh mục chuẩn để phân tích hằng tháng.

## 5. Vai trò và trách nhiệm (RACI)

R = Thực hiện, A = Chịu trách nhiệm cuối cùng (mỗi dòng đúng 1 A), C = Được hỏi ý kiến, I = Được thông báo.

| Hoạt động | CSKH tuyến 1 | Trưởng nhóm CSKH | Quản lý CSKH | Trưởng kho | Kế toán | Giám đốc vận hành |
|---|---|---|---|---|---|---|
| Tiếp nhận, tạo ticket, phản hồi đầu | R | A | I | - | - | - |
| Phân loại mức độ, giao chủ ticket | R | A | I | - | - | - |
| Xác minh lỗi hàng, hàng hoàn | C | A | - | R | - | - |
| Quyết định phương án trong hạn mức | R | A | C | C | - | - |
| Xử lý ca P1 (an toàn, khủng hoảng) | R | C | A | C | - | I |
| Duyệt đền bù trên 5.000.000 đ | - | C | R | - | I | A |
| Hoàn tiền cho khách | I | A | - | - | R | - |
| Đóng ticket, gửi khảo sát | R | A | - | - | - | - |
| Phân tích nguyên nhân gốc hằng tháng | C | R | A | C | C | I |

## 6. Kênh tiếp nhận

| Kênh | Thời gian tiếp nhận | Người trực | Cách tạo ticket |
|---|---|---|---|
| Hotline 1900 | 08:00-22:00 hằng ngày | CSKH tuyến 1 (theo ca) | Tạo ticket ngay trong cuộc gọi, đọc lại mã ticket cho khách |
| Zalo OA, fanpage (tin nhắn) | 08:00-22:00 hằng ngày; ngoài giờ có tin nhắn tự động | CSKH tuyến 1 (theo ca) | Tạo ticket khi khách nêu điều không hài lòng, dán đường dẫn hội thoại |
| Bình luận công khai trên fanpage | 08:00-22:00 hằng ngày | CSKH tuyến 1 (theo ca) | Trả lời công khai 1 câu, mời khách nhắn tin riêng; tạo ticket ngay |
| Chat và đánh giá trên Shopee, Lazada, TikTok Shop | 08:00-22:00 hằng ngày | CSKH tuyến 1 phụ trách sàn | Tạo ticket, ghi mã đơn của sàn; thời hạn của sàn áp dụng nếu ngắn hơn quy trình này |
| Email cskh của công ty | Giờ làm việc | CSKH tuyến 1 (theo ca) | Tạo ticket, trả lời email kèm mã ticket |
| Showroom Hà Nội, TP. Hồ Chí Minh | Giờ mở cửa showroom | Nhân viên showroom báo CSKH tuyến 1 | Nhân viên showroom điền phiếu tiếp nhận, chụp gửi nhóm Zalo CSKH; CSKH tạo ticket trong 30 phút |

## 7. Phân loại mức độ và SLA

Giờ lịch = tính cả ngoài giờ, cuối tuần, ngày lễ. Giờ làm việc = chỉ tính trong 08:00-17:30, thứ Hai đến thứ Bảy.

| Mức | Tiêu chí | Ví dụ | Phản hồi đầu | Thời hạn giải quyết | Người chịu trách nhiệm | Điều kiện leo thang |
|---|---|---|---|---|---|---|
| P1 - Khẩn cấp | Nguy cơ an toàn tính mạng, sức khoẻ, tài sản; nguy cơ khủng hoảng truyền thông; báo chí, cơ quan nhà nước; khách nói sẽ khởi kiện | Ấm siêu tốc rò điện, nồi chiên bốc khói, bài đăng tố cáo đang lan nhanh | 30 phút (giờ lịch) | 24 giờ (giờ lịch) để có phương án xử lý | Quản lý CSKH | Báo Giám đốc vận hành ngay khi xác định P1; sau 4 giờ chưa có phương án tạm thời |
| P2 - Cao | Sản phẩm không dùng được; giao sai, thiếu; khách khiếu nại lần 2 cùng vấn đề; đơn từ 3.000.000 đ; đánh giá 1 sao trên sàn | Nồi cơm không vào điện sau 2 ngày, giao thiếu nắp máy xay | 2 giờ làm việc | 2 ngày làm việc | Trưởng nhóm CSKH | Quá 1 ngày làm việc chưa có phương án; cần đền bù trên 1.000.000 đ |
| P3 - Trung bình | Lỗi nhẹ vẫn dùng được; giao trễ; thái độ nhân viên; hoàn tiền chậm | Vỏ hộp móp, giao trễ 3 ngày, nhân viên showroom trả lời cộc | 4 giờ làm việc | 3 ngày làm việc | CSKH tuyến 1 | Quá thời hạn giải quyết; khách yêu cầu gặp quản lý |
| P4 - Thấp | Góp ý, đề nghị cải tiến, thắc mắc chính sách có kèm phàn nàn nhẹ | Hướng dẫn sử dụng khó hiểu, muốn thêm màu sản phẩm | 8 giờ làm việc | 5 ngày làm việc | CSKH tuyến 1 | Cùng góp ý lặp lại từ 5 khách trở lên trong tháng |

**Quy tắc nâng/hạ mức:** nâng 1 mức khi khách khiếu nại lần thứ 2 cùng vấn đề, khi quá thời hạn giải quyết, khi khách đăng công khai hoặc đánh giá 1 sao. Bất kỳ ai thấy dấu hiệu an toàn hoặc khủng hoảng đều được nâng thẳng lên P1, không cần chờ duyệt. Chỉ Trưởng nhóm CSKH được hạ mức và phải ghi lý do trên ticket. Khi phân vân giữa hai mức, chọn mức cao hơn.

**Tạm dừng đồng hồ SLA:** chỉ tạm dừng thời hạn giải quyết khi đang chờ khách gửi thông tin (ảnh, video, gửi hàng về) và đã nhắc khách ít nhất 1 lần; ghi rõ thời điểm dừng và chạy lại trên ticket. Không tạm dừng khi đang chờ bộ phận nội bộ.

## 8. Các bước xử lý

| Bước | Việc | Người làm | Thời gian tối đa | Công cụ/biểu mẫu | Kết quả đầu ra |
|---|---|---|---|---|---|
| 1 | Tiếp nhận khiếu nại, tạo ticket, ghi đủ thông tin bắt buộc | CSKH tuyến 1 | 15 phút từ khi nhận | Sheet Ticket khiếu nại; Phiếu tiếp nhận khiếu nại | Ticket có mã, kênh, mã đơn, mô tả, ảnh/video |
| 2 | Kiểm tra trùng và lịch sử khách, phân loại mức P1-P4 | CSKH tuyến 1 | 15 phút | Sheet Ticket khiếu nại (lọc theo SĐT, mã đơn) | Mức độ, nhóm nguyên nhân sơ bộ; ticket trùng được gộp |
| 3 | Gửi phản hồi đầu cho khách theo mẫu xác nhận tiếp nhận | CSKH tuyến 1 | Theo SLA phản hồi đầu của mức | Mẫu 12.1 | Khách nhận mã ticket và mốc hẹn trả lời |
| 4 | Báo ca P1 cho Quản lý CSKH qua điện thoại và nhóm Zalo khẩn cấp | CSKH tuyến 1 | 10 phút sau khi xác định P1 | Điện thoại; nhóm Zalo "CSKH khẩn cấp" | Quản lý CSKH xác nhận đã nhận ca |
| 5 | Xác minh nguyên nhân: đối chiếu đơn, ảnh, video; yêu cầu kho kiểm tra hàng hoàn nếu cần | CSKH tuyến 1 / Trưởng kho | 1 ngày làm việc (P1: 4 giờ) | Phiếu yêu cầu kiểm tra hàng; Sheet Ticket khiếu nại | Kết luận lỗi do sản phẩm / vận chuyển / sử dụng / chưa xác định |
| 6 | Chọn phương án theo chính sách đổi trả và hạn mức đền bù; leo thang nếu vượt quyền | CSKH tuyến 1 | 2 giờ làm việc sau khi có kết luận | Mục 9, mục 10 | Phương án được duyệt đúng thẩm quyền |
| 7 | Gửi phương án cho khách, xác nhận khách đồng ý | CSKH tuyến 1 | Trong thời hạn giải quyết của mức | Mẫu 12.3 hoặc 12.4, 12.5 | Khách đồng ý hoặc từ chối phương án (ghi lại) |
| 8 | Thực hiện phương án: đổi hàng, gửi linh kiện, hoàn tiền, cấp voucher | Trưởng kho / Kế toán | Đổi hàng: xuất kho trong 1 ngày làm việc; hoàn tiền: 1 ngày làm việc sau khi duyệt | Phiếu đổi hàng; Đề nghị hoàn tiền | Chứng từ xuất kho hoặc hoàn tiền ghi vào ticket |
| 9 | Xác nhận khách đã nhận, đóng ticket, gửi khảo sát hài lòng | CSKH tuyến 1 | 1 ngày làm việc sau khi thực hiện xong | Mẫu 12.6, 12.7 | Ticket trạng thái Đã đóng; điểm CSAT |
| 10 | Tổng hợp nguyên nhân, họp phân tích nguyên nhân gốc hằng tháng | Trưởng nhóm CSKH | Ngày làm việc thứ 5 của tháng sau | Mẫu báo cáo nguyên nhân gốc | Báo cáo Pareto và danh sách hành động khắc phục có người, hạn |

**Điểm quyết định:**
- Sau bước 2: là P1 → làm bước 4 song song bước 3; không phải P1 → bỏ qua bước 4.
- Sau bước 5: lỗi thuộc trách nhiệm công ty → phương án đổi, sửa, hoàn tiền, kèm lời xin lỗi (mẫu 12.5); không thuộc trách nhiệm công ty → từ chối có lý do (mẫu 12.4) và đề xuất hỗ trợ thay thế nếu có.
- Tại bước 6: đền bù trong hạn mức của mình → tự quyết; vượt hạn mức → leo thang theo mục 9.
- Tại bước 7: khách không đồng ý phương án → leo thang 1 cấp; khách đồng ý → bước 8.
- Sau bước 9: khách liên hệ lại cùng vấn đề trong 7 ngày → mở lại ticket cũ, nâng 1 mức.

## 9. Ma trận leo thang

| Điều kiện kích hoạt | Loại | Chuyển từ | Chuyển lên | Người nhận phải phản hồi trong | Kênh báo |
|---|---|---|---|---|---|
| Ticket P3, P4 quá thời hạn giải quyết | Theo thời gian | CSKH tuyến 1 | Trưởng nhóm CSKH | 2 giờ làm việc | Gắn tên trên Sheet + nhắn Zalo nhóm CSKH |
| Ticket P2 quá 1 ngày làm việc chưa có phương án | Theo thời gian | Trưởng nhóm CSKH | Quản lý CSKH | 2 giờ làm việc | Nhắn Zalo riêng + gắn tên trên Sheet |
| Ticket P1 quá 4 giờ chưa có phương án tạm thời | Theo thời gian | Quản lý CSKH | Giám đốc vận hành | 30 phút | Gọi điện |
| Xác định ca P1 (an toàn, khủng hoảng, báo chí, cơ quan nhà nước, doạ kiện) | Theo mức độ | CSKH tuyến 1 | Quản lý CSKH | 15 phút | Gọi điện + nhóm Zalo "CSKH khẩn cấp" |
| Quản lý CSKH xác nhận P1 | Theo mức độ | Quản lý CSKH | Giám đốc vận hành | 1 giờ | Gọi điện |
| Khách yêu cầu gặp quản lý hoặc không đồng ý phương án lần 1 | Theo yêu cầu khách | CSKH tuyến 1 | Trưởng nhóm CSKH | 4 giờ làm việc | Zalo nhóm CSKH |
| Khách không đồng ý phương án của Trưởng nhóm CSKH | Theo yêu cầu khách | Trưởng nhóm CSKH | Quản lý CSKH | 1 ngày làm việc | Zalo riêng |
| Cần đền bù trên 300.000 đ đến 1.000.000 đ | Theo số tiền | CSKH tuyến 1 | Trưởng nhóm CSKH | 2 giờ làm việc | Ghi đề xuất trên Sheet + Zalo |
| Cần đền bù trên 1.000.000 đ đến 5.000.000 đ | Theo số tiền | Trưởng nhóm CSKH | Quản lý CSKH | 4 giờ làm việc | Ghi đề xuất trên Sheet + Zalo |
| Cần đền bù trên 5.000.000 đ | Theo số tiền | Quản lý CSKH | Giám đốc vận hành | 1 ngày làm việc | Email đề xuất có số liệu |
| Hàng hoàn chưa được kho kiểm tra sau 1 ngày làm việc kể từ khi nhận | Theo thời gian | CSKH tuyến 1 | Trưởng nhóm CSKH | 2 giờ làm việc | Zalo nhóm CSKH, gắn tên Trưởng kho |

**Hồ sơ khi leo thang (bắt buộc gửi kèm):** mã ticket; tóm tắt 3 dòng (khách gặp gì, đã làm gì, đang vướng gì); mức độ và thời gian đã trôi qua so với SLA; ảnh, video, mã đơn; điều khách đang yêu cầu; đề xuất của người chuyển và số tiền cần duyệt. Không chuyển chỉ một câu "anh/chị xem giúp ca này".

## 10. Quyền hạn đền bù

Hạn mức dưới đây do Giám đốc vận hành phê duyệt; vượt hạn mức phải chuyển cấp trên. Đổi mới, bảo hành đúng chính sách (đổi mới trong 7 ngày nếu lỗi nhà sản xuất, bảo hành 12 tháng) không tính vào hạn mức.

| Cấp | Vai trò | Hạn mức tối đa mỗi ticket | Hình thức được phép |
|---|---|---|---|
| 1 | CSKH tuyến 1 | 300.000 đ | Miễn phí vận chuyển đổi trả; voucher; quà tặng phụ kiện |
| 2 | Trưởng nhóm CSKH | 1.000.000 đ | Như cấp 1 + hoàn tiền một phần; đổi sang mẫu khác chênh giá |
| 3 | Quản lý CSKH | 5.000.000 đ | Như cấp 2 + hoàn tiền toàn bộ đơn; đổi mới ngoài thời hạn 7 ngày |
| 4 | Giám đốc vận hành | Trên 5.000.000 đ | Mọi hình thức, kể cả bồi thường thiệt hại tài sản và thỏa thuận bằng văn bản |

## 11. Sơ đồ quy trình

```mermaid
flowchart TD
    subgraph CS1["CSKH tuyến 1"]
        A([Khách khiếu nại qua bất kỳ kênh nào]) --> B[1. Tạo ticket]
        B --> C[2. Kiểm tra trùng, phân loại P1-P4]
        C --> D[3. Phản hồi đầu theo SLA]
        D --> E[5. Xác minh nguyên nhân]
        E --> F{Lỗi do công ty?}
        F -- Có --> G{Trong hạn mức?}
        F -- Không --> H[7. Từ chối có lý do, đề xuất hỗ trợ]
        G -- Có --> I[7. Gửi phương án cho khách]
        I --> J{Khách đồng ý?}
        J -- Có --> L[9. Đóng ticket, gửi khảo sát]
        H --> J
    end
    subgraph LEAD["Trưởng nhóm CSKH / Quản lý CSKH"]
        C -- P1 --> P[4. Quản lý CSKH xử lý khẩn cấp]
        G -- Không --> M[6. Cấp trên duyệt theo hạn mức]
        J -- Không --> M
        M --> I
        L --> R[10. Phân tích nguyên nhân gốc hằng tháng]
    end
    subgraph SUP["Trưởng kho / Kế toán"]
        E -. cần kiểm tra hàng .-> K[Kiểm tra hàng hoàn]
        K -.-> E
        I --> X[8. Đổi hàng hoặc hoàn tiền]
        X --> L
    end
    subgraph GD["Giám đốc vận hành"]
        P --> Q[Quyết định phương án P1, đền bù trên 5 triệu]
        Q --> I
    end
```

## 12. Mẫu phản hồi khách hàng

### 12.1 Xác nhận tiếp nhận

> Dạ em chào anh/chị [Tên khách hàng], em là [Tên nhân viên] bên CSKH Gia Dụng Minh An. Em rất tiếc vì [sản phẩm/đơn hàng] đã làm anh/chị không hài lòng. Em đã ghi nhận phản ánh với mã [Mã ticket] và sẽ theo trực tiếp đến khi xong. Em xin phản hồi kết quả kiểm tra cho anh/chị trước [giờ, ngày] ạ.

Ca P1 có yếu tố an toàn, thêm ngay câu: "Để đảm bảo an toàn, anh/chị vui lòng rút điện và ngừng sử dụng sản phẩm, giữ nguyên hiện trạng giúp em. Quản lý bên em sẽ gọi cho anh/chị trong vòng 30 phút."

### 12.2 Cập nhật tiến độ

> Dạ em cập nhật ticket [Mã ticket] của anh/chị: bên em đã [việc đã làm, ví dụ: nhận hàng hoàn và đang kiểm tra kỹ thuật]. Bước tiếp theo là [việc tiếp theo], em sẽ báo kết quả trước [giờ, ngày]. Nếu anh/chị cần gấp, anh/chị cứ nhắn em ngay trong cuộc trò chuyện này ạ.

### 12.3 Đề xuất giải pháp

> Dạ sau khi kiểm tra, bên em xác định [kết luận ngắn gọn]. Em xin đề xuất phương án: [phương án cụ thể, thời gian thực hiện]. Ngoài ra, để bù cho sự bất tiện, bên em gửi anh/chị [đền bù nếu có]. Anh/chị đồng ý với phương án này thì em tiến hành ngay hôm nay ạ.

### 12.4 Từ chối có lý do

> Dạ em cảm ơn anh/chị đã gửi đầy đủ hình ảnh. Sau khi kiểm tra, sản phẩm bị [tình trạng] do [nguyên nhân có căn cứ], thuộc trường hợp [điều khoản cụ thể trong chính sách bảo hành/đổi trả] nên bên em chưa thể [đổi mới/hoàn tiền] được. Bên em có thể hỗ trợ anh/chị [phương án thay thế, ví dụ: sửa chữa có phí ưu đãi, tặng phụ kiện thay thế]. Nếu anh/chị chưa đồng ý, em xin chuyển quản lý của em xem xét lại và phản hồi trước [giờ, ngày] ạ.

### 12.5 Xin lỗi

> Dạ thay mặt Gia Dụng Minh An, em thành thật xin lỗi anh/chị vì [lỗi cụ thể bên em gây ra, ví dụ: giao thiếu nắp máy xay và để anh/chị chờ 3 ngày]. Đây là lỗi của bên em. Bên em đã [việc khắc phục cho khách] và [việc sửa để không lặp lại, ví dụ: bổ sung bước kiểm đủ phụ kiện trước khi đóng gói]. Mong anh/chị thông cảm và tiếp tục ủng hộ bên em ạ.

### 12.6 Đóng ticket

> Dạ em xác nhận [phương án] cho ticket [Mã ticket] đã hoàn tất ngày [dd/mm/yyyy]. Em xin phép đóng phản ánh này. Trong 7 ngày tới nếu sản phẩm còn vấn đề, anh/chị chỉ cần nhắn mã [Mã ticket], em sẽ mở lại và xử lý ngay, không cần kể lại từ đầu ạ.

### 12.7 Khảo sát hài lòng

> Dạ để bên em phục vụ tốt hơn, anh/chị chấm giúp em 1 câu: Anh/chị hài lòng thế nào với cách bên em xử lý phản ánh [Mã ticket]? Trả lời từ 1 sao (rất không hài lòng) đến 5 sao (rất hài lòng). Nếu có góp ý thêm, anh/chị cứ nhắn em nhé. Em cảm ơn anh/chị ạ.

## 13. Đóng ticket và khảo sát hài lòng

- **Điều kiện đóng ticket:** khách đã nhận phương án và phương án đã thực hiện xong (có chứng từ), hoặc khách không phản hồi sau 2 lần nhắc cách nhau 1 ngày làm việc (ghi "đóng do khách không phản hồi"). Ca P1 chỉ Quản lý CSKH được đóng.
- **Khảo sát:** gửi mẫu 12.7 qua đúng kênh khách đã dùng, trong 1 ngày làm việc sau khi đóng; thang 1-5 sao. Điểm 1-2 sao: Trưởng nhóm CSKH gọi lại trong 1 ngày làm việc để tìm hiểu, ghi vào ticket.
- **Mở lại ticket:** khách liên hệ lại cùng vấn đề trong 7 ngày sau khi đóng → mở lại ticket cũ (không tạo ticket mới), nâng 1 mức, giữ nguyên chủ ticket.

## 14. Phân tích nguyên nhân gốc định kỳ

| Nội dung | Quy định |
|---|---|
| Tần suất | Hằng tháng (ngày làm việc thứ 5); sau mỗi ca P1 trong vòng 3 ngày làm việc |
| Người chủ trì | Quản lý CSKH; Trưởng nhóm CSKH chuẩn bị số liệu |
| Dữ liệu đầu vào | Sheet Ticket khiếu nại của tháng: mức, kênh, nhóm nguyên nhân, sản phẩm, thời gian phản hồi, thời gian giải quyết, CSAT, số lần mở lại |
| Công cụ | Pareto theo nhóm nguyên nhân và sản phẩm; 5 Whys cho 3 nhóm nguyên nhân lớn nhất; sơ đồ xương cá cho ca P1 |
| Đầu ra | Báo cáo 1 trang: top 3 nguyên nhân, hành động khắc phục có người phụ trách và hạn chót, kết quả hành động tháng trước |

## 15. KPI theo dõi

| Chỉ số | Cách tính | Chỉ tiêu | Tần suất | Người theo dõi |
|---|---|---|---|---|
| Tỷ lệ phản hồi đầu đúng SLA | Số ticket phản hồi đầu đúng hạn / tổng ticket | ≥ 95% | Hằng tuần | Trưởng nhóm CSKH |
| Tỷ lệ giải quyết đúng hạn | Số ticket có phương án trong thời hạn / tổng ticket đã đóng | ≥ 90% | Hằng tuần | Trưởng nhóm CSKH |
| Giải quyết ngay lần đầu (FCR) | Ticket đóng mà không cần chuyển người khác / tổng ticket đã đóng | ≥ 60% | Hằng tháng | Quản lý CSKH |
| Điểm hài lòng (CSAT) | Số phiếu 4-5 sao / tổng phiếu trả lời | ≥ 85% | Hằng tháng | Quản lý CSKH |
| Tỷ lệ mở lại | Ticket mở lại / tổng ticket đã đóng | ≤ 5% | Hằng tháng | Trưởng nhóm CSKH |
| Tỷ lệ leo thang | Ticket phải leo thang / tổng ticket | ≤ 15% | Hằng tháng | Quản lý CSKH |
| Thời gian hoàn tiền | Trung bình số ngày làm việc từ duyệt đến khi khách nhận tiền | ≤ 2 ngày làm việc | Hằng tháng | Kế toán |

## 16. Biểu mẫu kèm theo

- BM-CSKH-01: Phiếu tiếp nhận khiếu nại (dùng tại showroom và khi nhận qua điện thoại).
- BM-CSKH-02: Sheet "Ticket khiếu nại" (cột theo phiếu tiếp nhận + trạng thái, chủ ticket, thời điểm phản hồi đầu, thời điểm đóng, CSAT).
- BM-CSKH-03: Phiếu yêu cầu kiểm tra hàng hoàn.
- BM-CSKH-04: Đề nghị hoàn tiền / đền bù (có chữ ký người duyệt theo hạn mức).
- BM-CSKH-05: Báo cáo phân tích nguyên nhân gốc hằng tháng.

## 17. Lịch sử phiên bản

| Phiên bản | Ngày | Nội dung thay đổi | Người soạn | Người duyệt |
|---|---|---|---|---|
| 1.0 | 15/12/2026 | Ban hành lần đầu | Quản lý CSKH | Giám đốc vận hành |

## 18. Cần xác nhận

- Thời hạn hoàn tiền 1 ngày làm việc sau khi duyệt (thay cho cách làm gom cuối tuần hiện nay): cần Kế toán xác nhận khả năng thực hiện.
- Ngưỡng "đơn từ 3.000.000 đ" để xếp P2 là đề xuất của người soạn, cần Quản lý CSKH xác nhận.
- Người được phát ngôn công khai khi có khủng hoảng mạng xã hội (Giám đốc vận hành hay người được uỷ quyền) chưa được nêu trong ghi chú.
- Thời hạn trả lời chat và xử lý trả hàng của từng sàn TMĐT: kiểm tra quy định hiện hành trong trang quản lý người bán của từng sàn và ghi vào mục 6 nếu ngắn hơn quy trình này.
- Hạn mức đền bù và nội dung bồi thường thiệt hại tài sản cần Giám đốc vận hành phê duyệt; đối chiếu Luật Bảo vệ quyền lợi người tiêu dùng 2023 và văn bản hướng dẫn hiện hành trước khi ban hành.
