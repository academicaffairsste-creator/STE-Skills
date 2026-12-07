# Lấy danh sách việc từ công cụ quản lý và cách script nhận diện cột

## 1. Xuất file từ các công cụ thường dùng

Tên menu có thể khác đôi chút theo phiên bản và gói dịch vụ; hướng dẫn người dùng tìm chữ "Export / Xuất / Tải xuống".

| Công cụ | Cách xuất | Lưu ý |
|---|---|---|
| Google Sheets | Tệp → Tải xuống → Giá trị được phân tách bằng dấu phẩy (.csv) cho trang tính đang mở | Mỗi lần chỉ xuất 1 trang tính; chọn đúng trang danh sách việc |
| Excel | Gửi thẳng file .xlsx (script đọc được) hoặc Lưu thành → CSV UTF-8 | Nếu file có nhiều sheet, dùng `--sheet "Tên sheet"` |
| Jira | Bộ lọc việc (Filters / Issues) → Export → CSV (các trường hiện tại) | Ngày thường dạng `12/Dec/26`; script đọc được. Cột trạng thái là "Status", hạn là "Due date" |
| Trello | Menu bảng → In, xuất và chia sẻ → Xuất CSV (gói trả phí) hoặc JSON (miễn phí) | Bản miễn phí chỉ có JSON: nhờ người dùng dán danh sách thẻ dạng văn bản hoặc chuyển sang Google Sheets. Cột "List Name" là trạng thái |
| Asana | Mở dự án → mũi tên cạnh tên dự án → Xuất/In → CSV | Cột "Section/Column" là trạng thái, "Completed At" là ngày hoàn thành, "Due Date" dạng yyyy-mm-dd |
| ClickUp, Monday, Notion | Tìm "Export → CSV" trong menu của danh sách/bảng | Kiểm tra cột ngày sau khi xuất |
| MS Project / Planner | Xuất sang Excel | Cột "% Complete" và "Finish" được nhận diện |

Khi người dùng chỉ **dán văn bản** (danh sách gạch đầu dòng, tin nhắn Zalo): không cần script, Claude tự lập bảng theo cấu trúc như kết quả script (đã xong / đang làm / trễ / tuần sau) và hỏi bổ sung hạn chót, người phụ trách nếu thiếu.

## 2. Tên cột script tự nhận diện

Không phân biệt hoa thường, có dấu hay không dấu. Tên cột khác thì dùng `--map "khoa=Tên cột"`.

| Khoá | Ý nghĩa | Tên cột nhận diện được (ví dụ) |
|---|---|---|
| `viec` | Tên việc (bắt buộc) | Tên công việc, Công việc, Nhiệm vụ, Đầu việc, Task, Task Name, Name, Summary, Title, Card Name |
| `nguoi` | Người phụ trách | Người phụ trách, Người thực hiện, PIC, Assignee, Owner, Assigned To, Members |
| `bat_dau` | Ngày bắt đầu | Ngày bắt đầu, Start Date, Start |
| `han` | Hạn chót | Hạn chót, Hạn, Deadline, Due Date, Ngày kết thúc, End Date, Target Date |
| `xong_ngay` | Ngày hoàn thành thực tế | Ngày hoàn thành, Completed At, Resolved, Done Date |
| `trang_thai` | Trạng thái | Trạng thái, Tình trạng, Status, List Name, Section/Column |
| `pct` | % hoàn thành | % hoàn thành, Tiến độ, Tỉ lệ hoàn thành, % Complete, Progress |
| `moc` | Đánh dấu mốc | Mốc, Mốc quan trọng, Milestone, Loại (giá trị "Mốc"/"Milestone"), Issue Type |
| `trong_so` | Trọng số | Trọng số, Ngày công, Ước lượng, Estimate, Story Points, Số giờ |
| `nhom` | Hạng mục | Hạng mục, Giai đoạn, Phase, Epic, Module, Phân hệ |
| `ghi_chu` | Ghi chú | Ghi chú, Mô tả, Notes, Description |

Dòng mốc cũng được nhận ra nếu tên việc bắt đầu bằng "[Mốc]", "Mốc" hoặc "Milestone".

## 3. Trạng thái được chuẩn hoá

| Nhóm | Giá trị nhận diện (ví dụ) |
|---|---|
| Xong | Xong, Hoàn thành, Đã xong, Đã nghiệm thu, Đã duyệt, Done, Completed, Closed, Resolved; hoặc % = 100; hoặc có ngày hoàn thành |
| Vướng / chờ | Vướng, Chờ khách, Chờ phản hồi, Tạm dừng, Blocked, On hold, Waiting |
| Đang làm | Đang làm, Đang thực hiện, Đang xử lý, Đang kiểm thử, Chờ duyệt, In Progress, Doing, Review, Testing |
| Chưa bắt đầu | Chưa bắt đầu, Chưa làm, Mới, To Do, Open, Backlog, Not started |

Giá trị bắt đầu bằng "Chưa..." (chưa xong, chưa hoàn thành) luôn được coi là chưa bắt đầu. Giá trị lạ được tạm coi là đang làm và có cảnh báo - hỏi lại người dùng.

## 4. Ngày tháng

- Đọc được: `04/12/2026`, `4/12/26`, `2026-12-04`, `04-12-2026`, `04.12.2026`, `12/Dec/26`, `Dec 4, 2026`, ô ngày của Excel.
- Mặc định hiểu là ngày/tháng (kiểu Việt Nam). Nếu thấy giá trị như `12/25/2026` (phần thứ hai lớn hơn 12) thì tự chuyển sang tháng/ngày. File xuất từ tài khoản cài đặt kiểu Mỹ mà toàn ngày nhỏ hơn 13 thì script không tự phân biệt được: hỏi người dùng hoặc thêm `--kieu-ngay mdy`.
- Kỳ báo cáo mặc định: thứ Hai đến ngày báo cáo của tuần chứa ngày báo cáo; "tuần sau" là thứ Hai đến Chủ nhật kế tiếp. Kỳ 2 tuần hoặc chốt giữa tuần: dùng `--tu`, `--den`.

## 5. Đọc kết quả script

| Phần kết quả | Dùng cho mục báo cáo |
|---|---|
| Chỉ số tiến độ + Gợi ý trạng thái | Mục 1 (bảng chỉ số, dòng trạng thái tổng) |
| Đã xong trong kỳ | Mục 2 (viết lại thành kết quả khách nhìn thấy được) |
| Trễ hạn, Đang vướng / chờ | Mục 5 (mỗi việc trễ/vướng xem có cần thành một dòng vấn đề không) và mục 6 nếu chờ khách |
| Kế hoạch tuần sau | Mục 3 |
| Mốc quan trọng | Mục 4 (bổ sung ngày dự kiến và % theo hạng mục) |
| Chưa có hạn chót, Cảnh báo dữ liệu | Hỏi người dùng trước khi viết |
| Theo người phụ trách | Phát hiện quá tải (một người nhiều việc trễ) - nội bộ, thường không đưa vào báo cáo khách |
