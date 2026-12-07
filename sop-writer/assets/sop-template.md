# QUY TRÌNH {tên_quy_trình}

## 1. Thông tin tài liệu

| Mục | Nội dung |
|---|---|
| Mã quy trình | {mã, ví dụ QT-VH-01} |
| Phiên bản | {1.0} |
| Đơn vị áp dụng | {phòng ban / cửa hàng / chi nhánh} |
| Chủ quy trình | {chức danh người chịu trách nhiệm cập nhật quy trình} |
| Người soạn | {họ tên - chức danh} |
| Người phê duyệt | {họ tên - chức danh, hoặc "Chưa xác định"} |
| Ngày hiệu lực | {dd/mm/yyyy hoặc "Chưa xác định"} |
| Chu kỳ rà soát | {ví dụ 6 tháng/lần, hoặc khi có thay đổi} |

## 2. Mục đích

{1-3 câu: quy trình giải quyết vấn đề gì, kết quả mong muốn đo được}

## 3. Phạm vi

- **Áp dụng cho:** {đối tượng, sản phẩm, kênh, địa điểm}
- **Không áp dụng cho:** {trường hợp loại trừ, quy trình khác xử lý}
- **Bắt đầu khi:** {sự kiện kích hoạt}
- **Kết thúc khi:** {kết quả cuối cùng}

## 4. Định nghĩa và từ viết tắt

| Thuật ngữ | Giải thích |
|---|---|
| {thuật ngữ / viết tắt} | {giải thích ngắn} |

## 5. Vai trò và trách nhiệm (RACI)

R = Người thực hiện · A = Người chịu trách nhiệm cuối cùng (mỗi bước đúng 1 A) · C = Người được hỏi ý kiến · I = Người được thông báo

| Bước | {vai trò 1} | {vai trò 2} | {vai trò 3} |
|---|---|---|---|
| B1 | {R/A/C/I} | {...} | {...} |

## 6. Đầu vào và đầu ra (SIPOC)

| Nhà cung cấp (S) | Đầu vào (I) | Quy trình (P) | Đầu ra (O) | Khách hàng (C) |
|---|---|---|---|---|
| {ai cung cấp} | {thông tin, vật tư, chứng từ} | {B1 → Bn, tóm tắt 1 dòng} | {kết quả, chứng từ} | {ai nhận} |

## 7. Các bước thực hiện

| Bước | Việc cần làm | Người làm | Thời gian tối đa | Công cụ / Biểu mẫu | Kết quả đầu ra | Điểm kiểm soát | Tiếp theo |
|---|---|---|---|---|---|---|---|
| B1 | {động từ + việc cụ thể} | {một vai trò có trong RACI} | {số + đơn vị} | {phần mềm, biểu mẫu} | {thứ tạo ra / trạng thái} | {kiểm tra gì, tiêu chí đạt} | {B2 / D1 / Kết thúc} |

### Hướng dẫn chi tiết

- **B1:** {cách làm cụ thể, mẹo, lỗi hay gặp - chỉ cho bước cần giải thích thêm; không có ghi "Không có"}

## 8. Điểm quyết định

| Mã | Tại bước | Câu hỏi | Nếu Có | Nếu Không | Người quyết định |
|---|---|---|---|---|---|
| D1 | {Bx} | {câu hỏi Có/Không, có tiêu chí rõ} | {Bx / Kết thúc} | {Bx / Kết thúc} | {vai trò} |

## 9. Ngoại lệ và xử lý

| Mã | Tình huống ngoại lệ | Cách xử lý | Người xử lý / Báo cho ai |
|---|---|---|---|
| NL1 | {tình huống} | {việc cần làm} | {vai trò} |

## 10. Sơ đồ quy trình

Sơ đồ chia làn theo người làm (sinh bằng `scripts/steps_to_mermaid.py`, không vẽ tay). Bản in dùng bảng ở mục 7.

```mermaid
flowchart TB
    BD(["Bắt đầu"])
```

## 11. KPI theo dõi

| Chỉ số | Cách tính | Chỉ tiêu | Tần suất đo | Người theo dõi |
|---|---|---|---|---|
| {tên chỉ số} | {công thức} | {con số mục tiêu} | {tuần/tháng} | {vai trò} |

## 12. Biểu mẫu kèm theo

| Mã biểu mẫu | Tên biểu mẫu | Dùng ở bước | Nơi lưu |
|---|---|---|---|
| {BM-01} | {tên} | {Bx} | {thư mục / phần mềm} |

## 13. Lịch sử phiên bản

| Phiên bản | Ngày | Nội dung thay đổi | Người soạn | Người duyệt |
|---|---|---|---|---|
| {1.0} | {dd/mm/yyyy} | Ban hành lần đầu | {họ tên} | {họ tên} |

## 14. Điểm cần xác nhận

- {mọi giả định, chỗ "Chưa rõ", bước nghi bị thiếu cần người có thẩm quyền xác nhận; không có thì ghi "Không có"}
