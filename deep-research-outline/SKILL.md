---
name: "deep-research-outline"
description: "Dùng cho nghiên cứu so sánh/benchmark nhiều đối tượng có tên cụ thể (sản phẩm, bài báo, công ty, công cụ) cần dàn ý có cấu trúc, đào sâu song song từng đối tượng và báo cáo dạng bảng markdown — không dùng cho một bản tóm tắt dạng văn xuôi đơn lẻ."
---

# Deep Research Outline (Nghiên cứu sâu theo dàn ý)

Phỏng theo https://github.com/Weizhena/Deep-Research-skills (MIT). Được chuyển từ phiên bản Claude Code CLI (dùng tệp `~/.claude`, subagent `web-search-agent` tùy biến và tệp dàn ý YAML) sang chạy trong phiên Claude được lưu trữ, dùng công cụ `Agent` và thư mục làm việc hiện tại để lưu trữ.

Skill này chạy qua bốn giai đoạn. Mỗi giai đoạn kết thúc bằng một điểm kiểm tra — hãy xác nhận với người dùng (dùng AskUserQuestion, hoặc văn bản thường nếu công cụ đó không có) trước khi sang giai đoạn kế tiếp, trừ khi người dùng yêu cầu chạy một mạch không cần giám sát.

## Giai đoạn 1 — Xây dựng dàn ý

1. Từ chủ đề được cung cấp, dùng kiến thức của bạn để soạn nháp:
   - Danh sách các đối tượng chính cần nghiên cứu trong lĩnh vực này.
   - Bộ trường thông tin đề xuất cần thu thập cho mọi đối tượng (chia thành vài nhóm, ví dụ "Thông tin cơ bản", "Tính năng kỹ thuật", "Hiệu năng", "Thông tin kinh doanh").
2. Cho người dùng xem bản nháp này và xác nhận: có đối tượng nào cần thêm/bớt không? Khung trường thông tin đã đúng chưa? Hỏi khoảng thời gian cần tập trung khi tìm kiếm web (ví dụ "6 tháng gần đây", "từ 2024", "không giới hạn").
3. Khởi chạy một agent nghiên cứu chạy nền (công cụ `Agent`, `subagent_type: "general-purpose"` hoặc `"fork"`, chạy nền) với prompt:
   - Nêu chủ đề, ngày hiện tại và toàn bộ khung nháp ở bước 1.
   - Yêu cầu agent (a) kiểm tra không thiếu đối tượng quan trọng nào, (b) bổ sung đối tượng mới tìm được qua tìm kiếm web trong khoảng thời gian đã cho, (c) đề xuất thêm trường thông tin, và (d) trả về nguồn tham khảo.
   - Yêu cầu kết quả dạng văn bản có cấu trúc (đối tượng + lý do, trường + lý do, nguồn) thay vì ghi ra tệp.
4. Gộp kết quả của agent với bản nháp ở bước 1, cùng với danh sách trường mà người dùng đã có (hỏi xem họ có danh sách để dán hoặc đính kèm không).
5. Ghi hai tệp trong thư mục làm việc hiện tại, dưới `./{topic_slug}/`:
   - `outline.yaml`: `topic`, `items` (danh sách {name, category, description}), `execution` ({batch_size, items_per_agent, output_dir: ./results}).
   - `fields.yaml`: các nhóm trường, mỗi trường gồm `name`, `description`, `detail_level` (brief/moderate/detailed), kèm danh sách `uncertain` còn trống.
   Có thể lấy mẫu khởi đầu từ `assets/outline-template.yaml` và `assets/fields-template.yaml`.
6. Cho người dùng xem cả hai tệp để xác nhận trước khi tiếp tục.

## Giai đoạn 2 — Thêm đối tượng hoặc trường (tùy chọn, lặp lại được)

Nếu người dùng muốn thêm đối tượng hoặc trường sau giai đoạn 1 (hoặc sau khi xem kết quả giai đoạn 3):
- **Thêm đối tượng**: hỏi cần thêm gì (tên cụ thể và/hoặc "tìm thêm trên web"); khởi chạy agent nghiên cứu nếu cần tìm kiếm web; gộp đối tượng mới vào `outline.yaml`, tránh trùng lặp; xác nhận với người dùng trước khi lưu.
- **Thêm trường**: hỏi người dùng muốn tự nhập trường mới hay để agent đề xuất các trường phổ biến của lĩnh vực qua tìm kiếm web; xác nhận trường nào được thêm cùng nhóm/detail_level của chúng; nối vào `fields.yaml`.

## Giai đoạn 3 — Nghiên cứu sâu (song song, theo từng đối tượng)

1. Đọc `outline.yaml` để lấy danh sách đối tượng và cấu hình `execution`; đọc `fields.yaml` để lấy định nghĩa trường.
2. Kiểm tra `{output_dir}` (mặc định `./results`) xem có tệp `{item_slug}.json` nào đã hoàn thành thì bỏ qua đối tượng đó (hỗ trợ chạy tiếp).
3. Xử lý các đối tượng còn lại theo từng lô `batch_size`. Với mỗi đối tượng trong lô, khởi chạy một lệnh gọi `Agent` chạy nền (subagent_type `general-purpose`, run_in_background: true) với prompt:
   - Cung cấp đầy đủ thông tin đối tượng (name, category, description) và yêu cầu agent nghiên cứu kỹ (tìm kiếm web) rồi xuất một đối tượng JSON có cấu trúc bao phủ mọi trường định nghĩa trong `fields.yaml`.
   - Yêu cầu đánh dấu mọi trường không xác định được một cách chắc chắn bằng chuỗi nguyên văn `[uncertain]`, và thêm mảng `uncertain` liệt kê tên các trường đó ở cuối JSON.
   - Yêu cầu ghi JSON vào `{output_dir}/{item_slug}.json` (slug hóa: khoảng trắng → `_`, bỏ ký tự đặc biệt) và giữ giá trị các trường cùng một ngôn ngữ (theo ngôn ngữ của chủ đề, ví dụ tiếng Việt nếu người dùng nghiên cứu bằng tiếng Việt).
4. Dùng TaskCreate/TaskUpdate (nếu có) để hiển thị một tác vụ cho mỗi đối tượng/lô, giúp người dùng theo dõi tiến độ mà bạn không cần tường thuật từng bước.
5. Sau khi một lô hoàn thành, kiểm tra nhanh: JSON có phân tích được không và có đủ các trường mong đợi không? Nếu kết quả của một đối tượng bị thiếu hoặc sai định dạng, thử lại một lần, sau đó ghi nhận là thất bại thay vì thử mãi.
6. Chờ người dùng xác nhận trước khi chạy lô tiếp theo, trừ khi được yêu cầu chạy tất cả các lô không cần giám sát.
7. Khi tất cả hoàn tất, tóm tắt: đã xong bao nhiêu đối tượng, đối tượng nào (nếu có) thất bại hoặc có nhiều `[uncertain]`, và thư mục kết quả nằm ở đâu.

## Giai đoạn 4 — Tạo báo cáo

1. Xác định `outline.yaml` (topic, output_dir) và `fields.yaml` (cấu trúc trường). Đọc mọi tệp `{output_dir}/*.json`.
2. Quét các tệp JSON để tìm một vài trường ngắn, so sánh được, phù hợp làm tóm tắt trong mục lục (ví dụ ngày phát hành, điểm số, số sao, giá). Hỏi người dùng muốn hiển thị trường nào cạnh tên từng đối tượng trong mục lục (đưa các tên trường tìm được làm lựa chọn).
3. Tạo `{topic}/report.md`:
   - Mục lục: mỗi đối tượng một dòng, đánh số, liên kết tới neo, kèm các trường tóm tắt do người dùng chọn (ví dụ `1. [GitHub Copilot](#github-copilot) — Phát hành: 2021-06 | Sao: 10k`).
   - Một phần chi tiết cho mỗi đối tượng, các trường được nhóm theo danh mục (khớp với các nhóm trong `fields.yaml`).
   - Xử lý được cả JSON phẳng (`{"name": ...}`) lẫn JSON lồng (`{"basic_info": {"name": ...}}`) — tìm từng trường ở cấp cao nhất trước, rồi trong các đối tượng con theo nhóm.
   - Bỏ qua mọi trường có giá trị chứa `[uncertain]`, null/rỗng, hoặc có tên nằm trong mảng `uncertain` của đối tượng đó.
   - Gom các trường JSON không định nghĩa trong `fields.yaml` vào mục "Thông tin khác" ở cuối mỗi đối tượng (nhưng không bao giờ hiển thị các trường nội bộ như `_source_file` hay chính `uncertain` ở đó).
   - Định dạng các trường dạng danh sách dict thành một dòng cho mỗi phần tử (`khóa: giá trị | khóa: giá trị`); định dạng danh sách dài hoặc văn bản dài bằng các dấu xuống dòng cho dễ đọc.
4. Ghi `report.md`, sau đó xuất bản thành Artifact (loại Docs nếu có) hoặc đề nghị gửi dưới dạng tệp, vì đây là sản phẩm hoàn chỉnh mà người dùng nhiều khả năng sẽ giữ lại hoặc chia sẻ.
5. Báo cho người dùng: báo cáo bao phủ bao nhiêu đối tượng, các khoảng trống/đối tượng không chắc chắn nên nghiên cứu lại, và vị trí của báo cáo.

## Ghi chú
- Giữ mỗi prompt của Agent chạy nền độc lập hoàn toàn (agent không nhớ gì về cuộc trò chuyện này) — hãy nêu chủ đề, thông tin đầy đủ của đối tượng, danh sách trường chính xác hoặc đường dẫn để đọc `fields.yaml`, đường dẫn đầu ra chính xác, và các quy tắc định dạng đầu ra ở trên.
- Ưu tiên chạy các agent theo từng đối tượng của Giai đoạn 3 với `run_in_background: true` và gửi trong một tin nhắn duy nhất cho mỗi lô để chúng chạy song song; không xem trước các tệp đầu ra khi agent đang chạy.
- Nếu người dùng chỉ muốn một báo cáo nghiên cứu dạng văn xuôi thay vì bảng so sánh nhiều đối tượng có cấu trúc, hãy dùng skill `deep-research` thông thường thay cho skill này.
