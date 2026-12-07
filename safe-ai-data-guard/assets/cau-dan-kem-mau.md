# Câu dặn mẫu khi dán dữ liệu đã ẩn danh vào AI

Dán câu dặn **trước** dữ liệu. Thay phần {…} theo việc cần làm.

## Mẫu 1. Phân tích bảng số liệu

```
Dữ liệu dưới đây đã được ẩn danh: các mã dạng [TEN_001], [SDT_001], [CONGTY_001], [MAKH_001] thay cho thông tin thật.
Yêu cầu:
- Giữ nguyên các mã này trong câu trả lời, không tự tạo mã mới, không đoán thông tin thật.
- Cùng một mã là cùng một đối tượng.
Việc cần làm: {ví dụ: phân nhóm khách hàng theo doanh số năm 2026 thành 3 nhóm, nêu tiêu chí và danh sách mã khách trong từng nhóm}.
Dữ liệu:
{dán bảng đã ẩn danh}
```

## Mẫu 2. Soạn thư / tin nhắn trả lời

```
Nội dung dưới đây đã được ẩn danh: [TEN_xxx] là tên người, [CONGTY_xxx] là tên công ty, [SDT_xxx] là số điện thoại, [STK_xxx] là số tài khoản.
Hãy soạn {thư trả lời khiếu nại / tin nhắn} giữ nguyên các mã ở đúng vị trí cần điền, ví dụ "Kính gửi anh [TEN_002]".
Không nhắc lại số điện thoại hay số tài khoản trong thư trừ khi cần.
Nội dung gốc:
{dán nội dung đã ẩn danh}
```

## Mẫu 3. Tóm tắt / rà soát văn bản

```
Văn bản dưới đây đã được ẩn danh, các mã dạng [LOAI_001] thay cho thông tin thật.
Hãy {tóm tắt các điểm chính / chỉ ra điều khoản bất lợi cho bên [CONGTY_002]}.
Khi nhắc tới các bên, dùng đúng mã. Không suy đoán danh tính thật.
Văn bản:
{dán văn bản đã ẩn danh}
```

## Sau khi nhận kết quả

- Lưu câu trả lời của AI ra file `.txt`.
- Chạy `python scripts/restore.py ket_qua_ai.txt --map <bang_doi_chieu.json> -o ket_qua_that.txt`.
- Nếu script báo "mã không tìm thấy", AI đã tự tạo mã mới: kiểm tra và sửa tay.
