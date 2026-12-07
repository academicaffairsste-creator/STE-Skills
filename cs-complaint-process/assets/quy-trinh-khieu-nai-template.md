# QUY TRÌNH XỬ LÝ KHIẾU NẠI KHÁCH HÀNG

| Mục | Nội dung |
|---|---|
| Đơn vị | {tên_doanh_nghiệp} |
| Mã quy trình | {mã_quy_trình} |
| Phiên bản | {số_phiên_bản} |
| Ngày hiệu lực | {dd/mm/yyyy} |
| Chủ quy trình | {vai_trò_chủ_quy_trình} |
| Người phê duyệt | {chức_danh_người_phê_duyệt} |

> Quy tắc điền mẫu: chỗ trong ngoặc nhọn là chỗ người soạn phải điền khi viết quy trình; mục nào không có nội dung thì ghi "Không có", không xoá mục. Chỗ trong ngoặc vuông như [Tên khách hàng] là trường nhân viên CSKH điền khi dùng mẫu câu cho từng ticket, được giữ nguyên trong quy trình.

## 1. Mục đích

{mục_đích_2_3_câu}

## 2. Phạm vi áp dụng

- **Áp dụng cho:** {loại_khiếu_nại_kênh_bộ_phận_áp_dụng}
- **Không áp dụng cho:** {phần_loại_trừ}

## 3. Định nghĩa và từ viết tắt

| Thuật ngữ | Giải thích |
|---|---|
| Khiếu nại | {định_nghĩa_khiếu_nại} |
| Ticket | {định_nghĩa_ticket} |
| Chủ ticket | {định_nghĩa_chủ_ticket} |
| SLA phản hồi đầu | {định_nghĩa} |
| Thời hạn giải quyết | {định_nghĩa} |
| Giờ làm việc | {khung_giờ_và_ngày_làm_việc} |
| Leo thang | {định_nghĩa} |

## 4. Nguyên tắc xử lý khiếu nại

- {nguyên_tắc_1_một_đầu_mối}
- {nguyên_tắc_2}
- {nguyên_tắc_3}

## 5. Vai trò và trách nhiệm (RACI)

R = Thực hiện, A = Chịu trách nhiệm cuối cùng (mỗi dòng đúng 1 A), C = Được hỏi ý kiến, I = Được thông báo.

| Hoạt động | {vai_trò_1} | {vai_trò_2} | {vai_trò_3} | {vai_trò_4} |
|---|---|---|---|---|
| {hoạt_động} | {R/A/C/I} | {R/A/C/I} | {R/A/C/I} | {R/A/C/I} |

## 6. Kênh tiếp nhận

| Kênh | Thời gian tiếp nhận | Người trực | Cách tạo ticket |
|---|---|---|---|
| {kênh} | {giờ_trực} | {vai_trò} | {cách_ghi_nhận} |

## 7. Phân loại mức độ và SLA

Giờ lịch = tính cả ngoài giờ, cuối tuần, ngày lễ. Giờ làm việc = chỉ tính trong {khung_giờ_làm_việc}.

| Mức | Tiêu chí | Ví dụ | Phản hồi đầu | Thời hạn giải quyết | Người chịu trách nhiệm | Điều kiện leo thang |
|---|---|---|---|---|---|---|
| P1 - Khẩn cấp | {tiêu_chí} | {ví_dụ} | {thời_gian} | {thời_gian} | {vai_trò} | {điều_kiện} |
| P2 - Cao | {tiêu_chí} | {ví_dụ} | {thời_gian} | {thời_gian} | {vai_trò} | {điều_kiện} |
| P3 - Trung bình | {tiêu_chí} | {ví_dụ} | {thời_gian} | {thời_gian} | {vai_trò} | {điều_kiện} |
| P4 - Thấp | {tiêu_chí} | {ví_dụ} | {thời_gian} | {thời_gian} | {vai_trò} | {điều_kiện} |

**Quy tắc nâng/hạ mức:** {quy_tắc_nâng_hạ_mức}

**Tạm dừng đồng hồ SLA:** {khi_nào_được_tạm_dừng}

## 8. Các bước xử lý

| Bước | Việc | Người làm | Thời gian tối đa | Công cụ/biểu mẫu | Kết quả đầu ra |
|---|---|---|---|---|---|
| 1 | {việc_bắt_đầu_bằng_động_từ} | {vai_trò} | {thời_gian} | {công_cụ} | {kết_quả} |

**Điểm quyết định:** {các_điểm_rẽ_nhánh_và_điều_kiện}

## 9. Ma trận leo thang

| Điều kiện kích hoạt | Loại | Chuyển từ | Chuyển lên | Người nhận phải phản hồi trong | Kênh báo |
|---|---|---|---|---|---|
| {điều_kiện} | {Theo thời gian / Theo mức độ / Theo yêu cầu khách / Theo số tiền} | {vai_trò} | {vai_trò} | {thời_gian} | {kênh} |

**Hồ sơ khi leo thang (bắt buộc gửi kèm):** {nội_dung_gói_leo_thang}

## 10. Quyền hạn đền bù

Hạn mức dưới đây do {chức_danh_người_phê_duyệt} phê duyệt; vượt hạn mức phải chuyển cấp trên.

| Cấp | Vai trò | Hạn mức tối đa mỗi ticket | Hình thức được phép |
|---|---|---|---|
| 1 | {vai_trò} | {số_tiền_VNĐ} | {hình_thức} |

## 11. Sơ đồ quy trình

```mermaid
{sơ_đồ_mermaid}
```

## 12. Mẫu phản hồi khách hàng

### 12.1 Xác nhận tiếp nhận

{mẫu_câu}

### 12.2 Cập nhật tiến độ

{mẫu_câu}

### 12.3 Đề xuất giải pháp

{mẫu_câu}

### 12.4 Từ chối có lý do

{mẫu_câu}

### 12.5 Xin lỗi

{mẫu_câu}

### 12.6 Đóng ticket

{mẫu_câu}

### 12.7 Khảo sát hài lòng

{mẫu_câu}

## 13. Đóng ticket và khảo sát hài lòng

- **Điều kiện đóng ticket:** {điều_kiện}
- **Khảo sát:** {cách_gửi_và_thang_điểm}
- **Mở lại ticket:** {điều_kiện_mở_lại}

## 14. Phân tích nguyên nhân gốc định kỳ

| Nội dung | Quy định |
|---|---|
| Tần suất | {tần_suất} |
| Người chủ trì | {vai_trò} |
| Dữ liệu đầu vào | {dữ_liệu} |
| Công cụ | {Pareto / 5 Whys / Xương cá} |
| Đầu ra | {đầu_ra} |

## 15. KPI theo dõi

| Chỉ số | Cách tính | Chỉ tiêu | Tần suất | Người theo dõi |
|---|---|---|---|---|
| {chỉ_số} | {công_thức} | {chỉ_tiêu_có_số} | {tần_suất} | {vai_trò} |

## 16. Biểu mẫu kèm theo

- {biểu_mẫu}

## 17. Lịch sử phiên bản

| Phiên bản | Ngày | Nội dung thay đổi | Người soạn | Người duyệt |
|---|---|---|---|---|
| {số} | {dd/mm/yyyy} | {nội_dung} | {vai_trò} | {vai_trò} |

## 18. Cần xác nhận

- {điểm_cần_người_có_thẩm_quyền_xác_nhận_hoặc_Không_có}
