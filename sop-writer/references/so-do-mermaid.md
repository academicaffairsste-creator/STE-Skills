# Sơ đồ quy trình bằng Mermaid

Sơ đồ giúp nhìn nhanh ai làm gì, chỗ rẽ nhánh và chỗ chuyển giao. Bảng bước (mục 7) vẫn là bản chính để in; sơ đồ phải khớp bảng.

## 1. Quy ước bắt buộc

| Thành phần | Cách viết | Ví dụ |
|---|---|---|
| Kiểu sơ đồ | `flowchart TB` (trên xuống) - dễ in khổ dọc; `flowchart LR` khi ít bước, in ngang | `flowchart TB` |
| Nút bắt đầu | Hình viên thuốc, mã `BD` | `BD(["Bắt đầu: Khách yêu cầu đổi trả"])` |
| Nút kết thúc | Hình viên thuốc, mã `KT` | `KT(["Kết thúc"])` |
| Bước | Hình chữ nhật, mã trùng bảng `B1..Bn` | `B1["B1. Tra đơn hàng gốc"]` |
| Điểm quyết định | Hình thoi, mã `D1..Dn`, câu hỏi Có/Không | `D1{"D1. Tìm thấy đơn gốc?"}` |
| Mũi tên | `-->`; nhánh có nhãn `-->|Có|`, `-->|Không|` | `D1 -->|Không| B10` |
| Làn (swimlane) | Mỗi vai trò một `subgraph`, mã làn ASCII `L1..`, nhãn tiếng Việt | `subgraph L1["Kế toán"]` ... `end` |
| Nhãn | Đặt trong dấu ngoặc kép; không dùng dấu `"` bên trong (thay bằng `'`) | `B2["B2. Kiểm tra 6 tiêu chí"]` |

Mã nút (B1, D1, L1, BD, KT) chỉ dùng chữ cái và số không dấu. Tiếng Việt chỉ nằm trong nhãn.

## 2. Sinh tự động từ bảng (khuyến nghị)

```bash
python scripts/steps_to_mermaid.py sop.md --start "Sự kiện kích hoạt" --write
```

Script đọc cột Bước, Việc cần làm, Người làm, Tiếp theo và bảng Điểm quyết định, rồi:
- tạo một làn cho mỗi vai trò theo thứ tự xuất hiện;
- đặt nút quyết định vào làn của Người quyết định (nếu người đó là một làn), nếu không thì làn của người làm bước chứa nó;
- vẽ mũi tên đúng cột Tiếp theo và nhánh Có/Không; tô màu vàng nhạt cho nút quyết định.

Sửa quy trình thì **sửa bảng rồi chạy lại script**, không sửa tay sơ đồ. Nhãn dài bị cắt bằng dấu "…" (đổi bằng `--max-label`).

## 3. Mẫu tối thiểu

```mermaid
flowchart TB
    BD(["Bắt đầu: Nhận đề nghị thanh toán"])
    KT(["Kết thúc"])
    subgraph L1["Nhân viên đề nghị"]
        B1["B1. Lập đề nghị thanh toán kèm chứng từ"]
    end
    subgraph L2["Kế toán"]
        B2["B2. Kiểm tra chứng từ"]
        D1{"D1. Chứng từ hợp lệ?"}
        B3["B3. Chuyển khoản thanh toán"]
    end
    BD --> B1
    B1 --> B2
    B2 --> D1
    D1 -->|Có| B3
    D1 -->|Không| B1
    B3 --> KT
```

## 4. Lỗi hay gặp

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| Mã nút có dấu tiếng Việt hoặc khoảng trắng | Sơ đồ không hiển thị | Mã ASCII, nhãn tiếng Việt trong ngoặc kép |
| Dấu `"` trong nhãn | Lỗi cú pháp | Thay bằng `'` |
| Dùng `end` làm mã nút | Trùng từ khoá đóng subgraph | Dùng `KT` |
| Nút quyết định chỉ có 1 nhánh | Người đọc không biết khi "Không" thì làm gì | Luôn đủ Có và Không |
| Sơ đồ và bảng lệch số bước | Nhân viên làm theo sơ đồ sai | Sinh lại bằng script; `check_sop.py` sẽ báo lệch |
| Quá nhiều làn (trên 6) | Sơ đồ rối, khó in | Gộp vai trò ít việc (chỉ có I) ra ngoài sơ đồ, hoặc tách quy trình con |

## 5. Xem và đưa sơ đồ vào tài liệu

- Trong chat Claude, khối ```mermaid``` thường hiển thị được thành hình; trên claude.ai có thể nhờ tạo artifact để xem và chụp ảnh.
- Nhiều công cụ ghi chú/wiki phổ biến (Notion, Obsidian, các trình soạn Markdown có hỗ trợ Mermaid) hiển thị trực tiếp khối mã này.
- File Word xuất bằng `scripts/md_to_docx.py` giữ sơ đồ ở dạng **mã** (chữ). Nếu cần hình trong Word: hiển thị sơ đồ ở công cụ trên, chụp/xuất ảnh PNG, rồi chèn vào mục 10 thay cho khối mã. Bảng bước ở mục 7 vẫn đủ để in dán.
- In khổ A4 dọc: tối đa ~12 bước và 5 làn mỗi trang; nhiều hơn thì in khổ ngang (`--landscape`) hoặc tách quy trình con.
