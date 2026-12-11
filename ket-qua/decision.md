# Quyết định cho 6 batch · Nhóm T018

Seed QC: `random.seed("T018")`; riêng mẫu lo1 mới dùng `random.Random("T018").sample(pool_lo1, 11)` trên population hiện tại trong50m, sắp theo frame/vị trí JSON · lệnh: `python scripts/qc_sample.py draw data --group T018 --fixed ket-qua --out ket-qua/qc.csv` · số box đã kiểm hợp lệ: `60` (`lo1=11, lo2=11, lo3=11, lo4=10, lo5=8, lo6=9`; mỗi lô đều `≥ 8`, 0 dòng trùng/trống).

| Batch | Quyết định | Lỗi hàng loạt (gốc → sau sửa) | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | **Release** | `L-XY` → `L-NONE` (`lo1_fixed.json`, 75 box) | 0/11 | 0 | quy trình (đã sửa) | P2 dịch XY; P3 sửa bổ sung 190→75 box (xóa126, thêm11, chỉnh14). QC mới đúng hash: **11/11 OK**, reviewer P3; thay toàn bộ11 mẫu cũ. |
| lo2 | **Release** | `L-NONE` → `L-NONE` (`lo2_fixed.json`) | 2/11 (`E6` 2/11 = 18,2%) | 0 | — (không có lỗi cả lô) | `9/11` box QC đạt `OK`; `P3` đã sửa tay xóa `14` box ma, thêm `1` Car, đổi `4` Truck→Car; `batch_report_sau_sua.json = L-NONE`; chỉ còn `2` box ma lẻ (`E6`). |
| lo3 | **Release** | `L-YAW` (`Cyclist`) → `L-NONE` (`lo3_fixed.json`) | 7/11 (`E6` 6/11, `E1` 1/11) | 0 | quy trình (đã sửa) | Đã xoay `+180°` cho `38` `Cyclist`, giảm `opp_rate` `0,412 → 0,176`; `2/2` `Cyclist` trong QC + `2/2` box xác minh Vòng 3 đều `OK`; `6` lỗi `E6` là box ma nền cây/bụi cỏ cố hữu của model PointPillars (xem `TK-4`). |
| lo4 | **Release** | `L-SIZE` (`Car`) → `L-NONE` (`lo4_fixed.json`) | 9/10 (`E6` 8/10, `E2` 1/10) | 0 | quy trình (đã sửa) | Đã phóng `scale=1,1765 --keep-base` cho `135` `Car`, đưa tỉ lệ trong Bảng 4.3 từ `0,0% → 64,4%`, cờ `E3` giảm `48 → 1`, `0/10` lỗi `E3` trong QC; `8/10` là `E6` nền cây cố hữu của model PointPillars (xem `TK-4`). |
| lo5 | **Release** | `L-NONE` → `L-NONE` (giữ gốc) | 5/8 (`E6` 5/8) | 0 | — (không có lỗi cả lô) | `batch_report.json` và `batch_report_sau_sua.json` đều `L-NONE`; `5/8` lỗi `chinh` trong QC đều là `E6` (box ma trên rào chắn/bồn cây — lỗi cố hữu chung của model trên cả `lo3–lo6`), không có lỗi hệ thống riêng của lô. |
| lo6 | **Release** | `L-Z` (toàn lô) → `L-NONE` (`lo6_fixed.json`) | 5/9 (`E6` 5/9) | 0 | cảm biến (đã sửa) | Đã hạ `--dz -0.45` cho toàn bộ `192` box: `median_gdiff_car` `+0,518 → +0,068 m`, `Cyclist` `+0,555 → +0,105 m`, cờ `E2` giảm `135 → 73`; `4/4` xe thật trong mẫu QC đều chuyển sang `OK` (`-0,02` đến `+0,17 m`); `5` lỗi còn lại đều là `E6` nền cây của model (xem `TK-4`). |

**Luật quyết định nhóm dùng:** Giữ đúng luật trong `README.md` (xét lô **sau khi đã sửa**):
1. `batch_report_sau_sua.json` xác nhận **cả 6 lô đều không còn lỗi cả lô (`L-NONE`)** sau khi đã sửa 4 lỗi hệ thống (`lo1:L-XY`, `lo3:L-YAW`, `lo4:L-SIZE`, `lo6:L-Z`) và làm sạch lỗi lẻ ở `lo2`.
2. Mặc dù `qc_sample.py summary` gợi ý `Rework` cho `lo3, lo4, lo5, lo6` do mã `E6` lặp `> 30%`, toàn bộ các ca `E6` này đều là **box ma trên cây xanh, bụi cỏ, rào chắn ven đường xuất hiện đồng đều trên tất cả các lô cùng chạy model PointPillars** (`lo3: 6/11`, `lo4: 8/10`, `lo5: 5/8`, `lo6: 5/9`). Theo quy tắc của `README.md` (*"Các lô khác của cùng model cũng lệch y như vậy → Đó là lỗi của model: ghi vào báo cáo lỗi model, lô vẫn Release"*), nhóm giữ quyết định **Release** cho cả 6 lô và lập phiếu lỗi chuyên biệt `TK-4.md` + báo cáo `model_defect_report.md` gửi đội model.
3. Với `lo1`, kết luận hiện tại dùng bản75 box sau P3 sửa bổ sung và mẫu mới **11/11 OK**, 0 lỗi chính/nặng. Các ca E2/E8 trong mẫu190 box cũ chỉ còn là lịch sử tại tag cũ, không dùng lại cho bản mới.

## Cập nhật sau sửa bổ sung lo1

Mẫu11 box lo1 cũ đã được thay vì hash không còn khớp. Giữ nguyên49 dòng của5 lô khác; tổng hiện tại60/60 hợp lệ. Hash lo1 hiện tại: `96a81ac3b6ce95b13c62fae6d2be9b1f969e0e71afab36a111300d68c57981bb`. Mốc cũ lưu ở `lock-d25-original`/`submit-d25-original`; tag chuẩn chốt lại bản đã sửa và QC theo yêu cầu người dùng. Lượt QC T6 không tính vào ngân sách40. Sổ T4 lịch sử ghi33 lượt; chưa có số lượt đầy đủ của đợt P3 sửa toàn job, không khẳng định tổng thực tế vẫn33/40.
