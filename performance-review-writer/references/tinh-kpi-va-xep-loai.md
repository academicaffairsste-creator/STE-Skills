# Tính kết quả KPI và gợi ý xếp loại

## 1. Chuẩn bị bảng KPI

Script `kpi_score.py` đọc bảng **dạng dài**: mỗi dòng là một chỉ tiêu của một người.

| Mã NV | Họ tên | Chức danh | Phòng ban | Chỉ tiêu | Đơn vị | Chiều | Trọng số | Kế hoạch | Thực tế |
|---|---|---|---|---|---|---|---|---|---|
| KD02 | Trần Quốc Bảo | Nhân viên kinh doanh | Phòng KD | Doanh số thuần | triệu VNĐ | Cao hơn tốt | 40 | 6.000 | 6.540 |
| KD02 | Trần Quốc Bảo | Nhân viên kinh doanh | Phòng KD | Thời gian phản hồi khiếu nại | giờ | Thấp hơn tốt | 10 | 24 | 20 |

Cột bắt buộc: Họ tên, Chỉ tiêu, Kế hoạch, Thực tế. Nên có Mã NV (tránh trùng tên), Trọng số, Chiều.

Tên cột chấp nhận nhiều cách gọi: "Kế hoạch" / "Chỉ tiêu giao" / "Mục tiêu" / "Target"; "Thực tế" / "Kết quả" / "Thực hiện" / "Actual"; "Trọng số" / "Tỷ trọng"...

**Bảng dạng rộng** (mỗi người 1 dòng, mỗi chỉ tiêu 2-3 cột KH/TT) rất phổ biến ở doanh nghiệp Việt Nam. Khi gặp, chuyển sang dạng dài trước khi chạy script: với mỗi người, mỗi chỉ tiêu tạo 1 dòng. Báo người dùng đã chuyển và cho xem 3 dòng đầu để xác nhận.

**Số kiểu Việt Nam:** script hiểu "1.250.000" (dấu chấm phân cách hàng nghìn), "95,5" (dấu phẩy thập phân), "98%". Với số mơ hồ như "1.250" trong cột tỷ lệ, kiểm tra lại với người dùng.

## 2. Công thức

| Loại chỉ tiêu | Ví dụ | % đạt |
|---|---|---|
| Cao hơn là tốt | Doanh số, số khách mới, tỷ lệ thu hồi nợ, điểm hài lòng | Thực tế / Kế hoạch x 100 |
| Thấp hơn là tốt | Tỷ lệ lỗi, thời gian xử lý, chi phí, số khiếu nại, tỷ lệ nghỉ việc | Kế hoạch / Thực tế x 100 |
| Đạt / Không đạt | Hoàn thành dự án, có chứng chỉ | Quy ước 100 / 0 (ghi Kế hoạch = 1, Thực tế = 1 hoặc 0) |

- **Trần**: mỗi chỉ tiêu tối đa 150% (đổi bằng `--cap`). Không có trần, một chỉ tiêu vượt 300% có thể che hết các chỉ tiêu chưa đạt. Nhiều công ty dùng trần 120% hoặc 130%; hỏi người dùng nếu quy chế có quy định.
- **Điểm KPI có trọng số** = tổng (trọng số x % đạt đã áp trần) / tổng trọng số.
- Tổng trọng số khác 100%: script vẫn tính theo tỷ lệ và cảnh báo. Không có cột trọng số: chia đều và cảnh báo.
- Kế hoạch = 0 với chỉ tiêu "cao hơn tốt": không tính được, script cảnh báo; hỏi người dùng cách quy đổi.
- Thực tế = 0 với chỉ tiêu "thấp hơn tốt" (ví dụ 0 khiếu nại): tính bằng mức trần.

## 3. Thang xếp loại

**Luôn ưu tiên thang của công ty.** Hỏi người dùng thang gồm những mức nào và ngưỡng điểm bao nhiêu. Ghi vào file CSV theo mẫu `assets/thang-xep-loai-mau.csv`:

```
Mức,Từ (%),Mô tả
Xuất sắc,110,...
Tốt,100,...
```

Các dạng thang thường gặp ở doanh nghiệp Việt Nam:

| Dạng | Ví dụ mức |
|---|---|
| Chữ cái | A+ / A / B / C / D |
| Mô tả 5 mức | Xuất sắc / Tốt / Đạt / Cần cải thiện / Không đạt |
| Mô tả 4 mức | Hoàn thành xuất sắc / Hoàn thành tốt / Hoàn thành / Không hoàn thành nhiệm vụ |
| Số | 5 / 4 / 3 / 2 / 1 |

Thang mặc định trong script chỉ là ví dụ để chạy thử; khi dùng phải ghi rõ trong nhận xét "(thang: thang ví dụ mặc định ...)" và nhắc người dùng thay.

Một số công ty có **phân bố bắt buộc** (ví dụ tối đa 15-20% Xuất sắc). Script in bảng phân bố để quản lý đối chiếu; không tự hạ mức của ai để khớp phân bố - đó là quyết định của hội đồng đánh giá.

## 4. Từ điểm KPI đến mức đề xuất

Mức gợi ý theo KPI là **điểm xuất phát**, không phải kết luận. Quản lý có thể điều chỉnh khi:

| Nếu ... | Thì ... |
|---|---|
| Có đóng góp lớn ngoài KPI (cải tiến quy trình, kèm người mới, dự án đặc biệt) có bằng chứng | Có thể nâng 1 mức; ghi lý do và bằng chứng ở "Điều chỉnh ngoài KPI" |
| Vi phạm nội quy đã có biên bản xử lý | Theo quy chế công ty; ghi số biên bản/quyết định, không mô tả cảm tính |
| Yếu tố khách quan làm KPI thấp (mất khách vì chính sách giá công ty, thay đổi địa bàn giữa năm) | Ghi ở "Bối cảnh cần lưu ý"; điều chỉnh mức nếu quy chế cho phép |
| Nhân viên mới, làm chưa đủ kỳ | Kiểm tra chỉ tiêu đã điều chỉnh theo thời gian làm việc chưa; nếu chưa, hỏi người dùng |
| Nghỉ theo chế độ dài ngày | Chỉ tiêu phải tương ứng thời gian làm việc thực tế; không dùng thời gian nghỉ làm lý do hạ mức |
| Điểm KPI nằm sát ngưỡng (chênh dưới 1 điểm) | Nêu rõ trong bảng hiệu chuẩn để quản lý cân nhắc, không tự làm tròn lên/xuống |

Mọi điều chỉnh phải ghi lý do; script `check_review.py` báo lỗi nếu mức đề xuất khác mức gợi ý mà mục "Điều chỉnh ngoài KPI" ghi "Không có".

## 5. Lỗi dữ liệu hay gặp

| Lỗi | Dấu hiệu | Cách xử lý |
|---|---|---|
| Trùng tên | Hai "Nguyễn Văn Nam" khác phòng | Dùng Mã NV; script báo nếu một mã gắn với 2 tên |
| Dòng tổng cộng lẫn trong bảng | Dòng "Tổng" / "Cộng" ở cột Họ tên | Xoá dòng trước khi chạy |
| Ô gộp (merge) trong Excel | Họ tên chỉ ghi ở dòng đầu, các dòng dưới trống | Điền xuống (fill down) rồi lưu lại |
| Phần trăm lưu dạng 0,95 thay vì 95 | % đạt ra 1% hoặc 10.000% | Thống nhất một kiểu cho cả Kế hoạch và Thực tế |
| Đơn vị khác nhau | Kế hoạch theo tỷ, thực tế theo triệu | Quy về cùng đơn vị |
| Công thức Excel chưa tính | Ô trống khi đọc bằng script | Mở Excel, lưu lại (script đọc giá trị đã tính) |
