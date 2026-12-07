# Tiêu chí đánh giá trạng thái Xanh / Vàng / Đỏ và cách quản lý rủi ro - vấn đề

Tài liệu này là "luật chơi" để mọi báo cáo tiến độ đánh giá trạng thái giống nhau, tuần nào cũng vậy, ai lập cũng vậy. Khi khách hỏi "vì sao tuần này Vàng?", người lập phải trỏ được vào đúng một dòng tiêu chí dưới đây.

## 1. Ý nghĩa ba màu

| Màu | Ý nghĩa với khách | Khách cần làm gì |
|---|---|---|
| **Xanh** | Đúng kế hoạch, các vấn đề nhỏ đội dự án tự xử lý được | Không cần làm gì thêm ngoài các việc đã hẹn |
| **Vàng** | Có nguy cơ ảnh hưởng mốc/chi phí/chất lượng, nhưng đã có hướng xử lý và còn kiểm soát được | Theo dõi; thường cần khách hỗ trợ hoặc quyết định một việc cụ thể đúng hạn |
| **Đỏ** | Mốc quan trọng, ngân sách hoặc phạm vi sẽ bị ảnh hưởng nếu không có can thiệp | Cần họp/quyết định ở cấp cao hơn, chấp nhận điều chỉnh kế hoạch |

Nguyên tắc: **màu phản ánh rủi ro với kết quả cuối cùng, không phản ánh mức cố gắng của đội**. Đội làm thêm giờ nhiều nhưng vẫn chậm thì vẫn là Vàng/Đỏ.

## 2. Tiêu chí cho từng khía cạnh

| Khía cạnh | Xanh | Vàng | Đỏ |
|---|---|---|---|
| **Tiến độ** (thực tế - kế hoạch) | Chậm không quá 5 điểm %, không có việc đang vướng | Chậm trên 5 đến 15 điểm %; hoặc có việc đang vướng/chờ đầu vào; hoặc trên 20% số việc chưa xong đã quá hạn | Chậm trên 15 điểm % |
| **Mốc quan trọng** | Mọi mốc đúng hạn hoặc sớm | Có mốc "Có nguy cơ trễ" hoặc dự kiến lùi 1-7 ngày, còn bù được trước mốc vận hành | Có mốc dự kiến lùi trên 7 ngày, hoặc mốc vận hành/bàn giao chắc chắn lùi |
| **Phạm vi** | Không có thay đổi yêu cầu, hoặc thay đổi đã được duyệt kèm điều chỉnh kế hoạch | Có yêu cầu thay đổi đang chờ đánh giá/duyệt | Thay đổi đã làm nhưng chưa được duyệt, hoặc khối lượng tăng trên 10% mà kế hoạch không đổi |
| **Chất lượng** | Kết quả kiểm tra đạt, góp ý của khách ở mức chỉnh sửa nhỏ | Lỗi nghiêm trọng còn mở nhưng có kế hoạch sửa trước mốc; khách góp ý quá 2 vòng | Sản phẩm bị khách từ chối nghiệm thu, hoặc lỗi nghiêm trọng không có hướng sửa |
| **Nguồn lực / chi phí** | Đủ người, chi phí trong ngân sách | Thiếu người ngắn hạn, chi phí dự báo vượt đến 10% | Thiếu người chủ chốt không thay được, chi phí dự báo vượt trên 10% |
| **Rủi ro / vấn đề** | Không có mục mức Cao | Có rủi ro hoặc vấn đề mức Cao đã có hướng xử lý và người phụ trách | Vấn đề mức Cao chưa có hướng xử lý, hoặc phụ thuộc vào quyết định của khách đã quá hạn |

Ngưỡng 5 và 15 điểm % là mặc định. Dự án ngắn (dưới 6 tuần) có thể siết lại 3 và 10; khi đổi ngưỡng phải ghi rõ trong báo cáo và dùng `--nguong-vang`, `--nguong-do` cho cả hai script.

## 3. Quy tắc gộp ra trạng thái tổng

1. Trạng thái tổng **không được tốt hơn** màu xấu nhất của các khía cạnh Tiến độ và Mốc quan trọng.
2. Có bất kỳ rủi ro/vấn đề mức Cao → tối thiểu Vàng.
3. Hai khía cạnh trở lên cùng Vàng → cân nhắc Đỏ nếu chúng cộng hưởng (ví dụ thiếu người + chậm tiến độ trên cùng một mốc).
4. Được phép đánh giá nghiêm khắc hơn tiêu chí (ví dụ số liệu Xanh nhưng biết chắc tuần sau mất người chủ chốt) nhưng phải nêu lý do trong câu tóm tắt.
5. **Không được tô hồng**: không hạ Đỏ xuống Vàng vì "sợ khách lo", không ghi Xanh khi có mốc đã trễ.
6. Đổi màu so với tuần trước phải giải thích ngắn: "Chuyển từ Xanh sang Vàng do...". Nếu báo cáo tuần trước là Đỏ, tuần này về Xanh phải nêu điều gì đã thay đổi.

Hiện tượng cần tránh - **báo cáo "dưa hấu"**: ngoài xanh trong đỏ. Dấu hiệu: nhiều tuần liền Xanh rồi đột ngột Đỏ ngay trước mốc; % hoàn thành đứng ở 80-90% nhiều tuần; việc "đang làm" mãi không chuyển "xong". Khi thấy dấu hiệu này trong dữ liệu, nêu trung thực và hạ màu.

## 4. Cách tính tiến độ thực tế và kế hoạch

- **Trọng số**: dùng cột ngày công / giờ / điểm ước lượng nếu có; không có thì mỗi việc như nhau. Dòng mốc (milestone) để trọng số 0 vì mốc là thời điểm, không phải khối lượng.
- **Tiến độ thực tế** = Σ(trọng số × % hoàn thành) / Σ trọng số. Việc "Xong" tính 100%. Việc đang làm không có % thì tính 0% (thận trọng) và cảnh báo.
- **Tiến độ kế hoạch** đến ngày báo cáo = Σ(trọng số × phần lẽ ra phải xong) / Σ trọng số. Việc có ngày bắt đầu và hạn: phần lẽ ra phải xong tăng đều theo ngày; việc chỉ có hạn: đến hạn mới tính 100%.
- **Chênh lệch** = thực tế - kế hoạch, đơn vị "điểm %". Âm là chậm.
- **% của một mốc** = tiến độ có trọng số của các việc dẫn tới mốc đó (thường là cùng hạng mục).
- Không làm tròn để đẹp số: 38% không ghi "khoảng 40%".

Ví dụ: 3 việc trọng số 4, 6, 10 ngày công; % lần lượt 100, 50, 0 → thực tế = (4 + 3 + 0)/20 = 35%. Kế hoạch đến hôm nay: việc 1 và 2 đã đến hạn, việc 3 mới qua 2/10 ngày → (4 + 6 + 2)/20 = 60%. Chênh lệch -25 điểm % → Đỏ.

## 5. Trạng thái mốc

| Trạng thái | Khi nào dùng |
|---|---|
| Đã xong | Đã hoàn thành, có xác nhận (khách ký/duyệt nếu là mốc nghiệm thu) |
| Đúng hạn | Ngày dự kiến bằng hoặc sớm hơn ngày kế hoạch, không có vướng mắc lớn |
| Có nguy cơ trễ | Ngày dự kiến vẫn giữ hoặc lùi ít, nhưng phụ thuộc một điều kiện chưa chắc chắn (đầu vào từ khách, rủi ro mức Cao) |
| Trễ | Đã qua ngày kế hoạch mà chưa xong, hoặc chắc chắn lùi |

Ngày dự kiến muộn hơn ngày kế hoạch thì không được ghi "Đúng hạn".

## 6. Rủi ro và vấn đề (theo cách ghi sổ RAID)

Sổ theo dõi dự án nên có 4 loại: **R**ủi ro (Risk), **G**iả định (Assumption), **V**ấn đề (Issue), **P**hụ thuộc (Dependency). Báo cáo tuần gửi khách chỉ cần Rủi ro và Vấn đề; giả định sai hoặc phụ thuộc chưa có thì chuyển thành rủi ro/vấn đề tương ứng.

| | Rủi ro | Vấn đề |
|---|---|---|
| Định nghĩa | Điều **có thể** xảy ra, chưa xảy ra | Điều **đã** xảy ra, đang gây ảnh hưởng |
| Câu mô tả | "Nếu ... thì ..." | "Hiện ... dẫn đến ..." |
| Hướng xử lý | Phòng ngừa (giảm khả năng) + phương án dự phòng | Khắc phục ngay + ngăn tái diễn |

### Mức độ (ma trận 3 x 3)

| Khả năng xảy ra \ Ảnh hưởng | Thấp (lùi dưới 3 ngày, không ảnh hưởng mốc) | Trung bình (lùi 3-7 ngày hoặc ảnh hưởng 1 mốc phụ) | Cao (ảnh hưởng mốc vận hành, chi phí, phạm vi) |
|---|---|---|---|
| **Cao** (trên 60%) | Trung bình | Cao | Cao |
| **Trung bình** (30-60%) | Thấp | Trung bình | Cao |
| **Thấp** (dưới 30%) | Thấp | Thấp | Trung bình |

Vấn đề (đã xảy ra) có khả năng 100%: mức độ = mức ảnh hưởng.

### Mỗi dòng rủi ro/vấn đề phải có

1. Mô tả cụ thể (cái gì, từ khi nào, con số).
2. Mức độ: Cao / Trung bình / Thấp.
3. Ảnh hưởng: mốc nào, bao nhiêu ngày, chi phí bao nhiêu (nếu biết).
4. Hướng xử lý: hành động cụ thể bắt đầu bằng động từ - không ghi "theo dõi thêm", "cố gắng".
5. Người phụ trách: một họ tên cụ thể (có thể là người phía khách), không ghi "cả đội", "hai bên".
6. Hạn xử lý: dd/mm/yyyy.

Vấn đề phụ thuộc vào khách → có dòng tương ứng ở mục "Cần quý khách quyết định / hỗ trợ".

## 7. Khi nào báo ngay, không chờ báo cáo tuần

- Mốc vận hành/bàn giao chắc chắn lùi.
- Phát sinh chi phí ngoài hợp đồng.
- Sự cố an toàn dữ liệu, mất dữ liệu.
- Mất nhân sự chủ chốt.

Gọi điện/nhắn tin cho đầu mối phía khách trong ngày, sau đó ghi lại trong báo cáo tuần ("Đã thông báo qua điện thoại ngày ...").

## 8. Lỗi hay gặp

| Lỗi | Sửa |
|---|---|
| Ghi Xanh vì "đội vẫn kiểm soát được" dù đã chậm 12 điểm % | Theo tiêu chí là Vàng; "kiểm soát được" thể hiện ở hướng xử lý |
| Rủi ro chung chung: "Có thể chậm tiến độ" | Nêu nguyên nhân + mốc bị ảnh hưởng + số ngày |
| Hướng xử lý: "Theo dõi sát" | Hành động cụ thể: "Họp 30 phút với kế toán trưởng ngày 07/12 để lấy tài liệu" |
| Người phụ trách: "Hai bên" | Một người cụ thể, nếu là việc của khách thì ghi tên/bộ phận phía khách |
| % hoàn thành đứng yên nhiều tuần | Chia nhỏ việc, đánh giá lại %, hạ màu nếu cần |
| Màu tuần này khác tuần trước mà không giải thích | Thêm một câu lý do vào phần tóm tắt |
