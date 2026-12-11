# Báo cáo nhóm · Day 25 · Nhóm T018

- **Mã nhóm / Lớp:** `T018` · `BuildPhaseA` (`K5-L23`)
- **Phân công chi tiết:** xem [TEAM.md](../../TEAM.md) (`P1` Lê Văn Khởi, `P2` Hoàng Quốc Mạnh, `P3` Nguyễn Mạnh Dũng, `P4` Vũ Hoàng Nam, `P5` Vũ Tiến Vinh).
- **Toàn bộ bằng chứng nộp:** xem thư mục [ket-qua/](../../ket-qua/).

---

## 1. Đo mốc đối chiếu pre-label (T1)

Trên frame Day 24 `s04f22` (`27` box pre-label PointPillars vs `36` box bản khóa `day24_v1.csv` = `r2_L4_K2.csv`):
- **Pre-label → bản sửa đầu (`r1_L4_T.csv`):** giữ `27`, sửa `0`, xóa `0`, thêm `9` → công sửa `9,0` (tiết kiệm **`75,0%`** so với `36` công vẽ từ đầu).
- **Pre-label → bản v1 (`r2_L4_K2.csv`):** giữ `23`, sửa `4`, xóa `0`, thêm `9` → công sửa `11,0` (tiết kiệm **`69,4%`**).
- **Chi tiết:** [prelabel_report.md](../../ket-qua/prelabel_report.md).

## 2. Bảng tổng hợp 6 batch (chẩn đoán ban đầu, phép sửa, QC và quyết định)

Seed rút mẫu QC: `random.seed("T018")` · Tổng mẫu hợp lệ: **`60/60` box** (`lo1=11, lo2=11, lo3=11, lo4=10, lo5=8, lo6=9`), sổ T4 trước đợt sửa bổ sung ghi **33 lượt**. Đợt P3 sửa toàn job lo1 chưa có nhật ký mở đầy đủ nên không kết luận tổng thực tế vẫn33/40. Mẫu lo1 được rút lại bằng `random.Random("T018").sample(pool_lo1,11)` sau sửa;49 mẫu các lô khác giữ nguyên.

| Batch | Chẩn đoán gốc (`batch_report.json`) | Phép sửa giữ lại (`fix_log.csv`) | Sau sửa (`batch_report_sau_sua.json`) | Kết quả QC (`qc.csv`) | Quyết định (`diagnosis.json`) | Tệp cuối |
|---|---|---|---|---|---|---|
| **lo1** | `L-XY` ban đầu | P2 dịch XY; P3 sửa tiếp 190→75 box: xóa126, thêm11, chỉnh14 | `L-NONE` | **11/11 OK**, mẫu mới đúng hash, P3 kiểm trực tiếp | **Release** | `lo1_fixed.json` (75 box) |
| **lo2** | `L-NONE` (nguồn khác, không `pp_score`) | Sửa tay CVAT (xóa `14` box ma, thêm `1` Car, đổi `4` Truck→Car, chỉnh yaw `7` box) | `L-NONE` | `11` box: `9 OK`, `2 E6 chinh` (`18,2%`) | **Release** | `lo2_fixed.json` |
| **lo3** | `L-YAW` (`Cyclist`: `7/17 = 41,2%` ngược hướng Car `<8m`) | `--class Cyclist --dyaw 3.14159` (`38` box) | `L-NONE` (`opp_rate = 0,176`) | `11` box: `4 OK` (`2/2` Cyclist `OK`), `6 E6 chinh`, `1 E1 chinh` | **Release** | `lo3_fixed.json` |
| **lo4** | `L-SIZE` (`Car`: `0/135 = 0%` trong Bảng 4.3, co ~`0,85×`) | `--class Car --scale-l/w/h 1.1765 --keep-base` (`135` box) | `L-NONE` (`64,4%` trong Bảng 4.3, `E3: 48→1`) | `10` box: `1 OK`, `0 E3`, `1 E2 chinh`, `8 E6 chinh` | **Release** | `lo4_fixed.json` |
| **lo5** | `L-NONE` (sạch; `Pedestrian n=10` trên vỉa hè) | Không sửa cả lô | `L-NONE` | `8` box: `2 OK`, `1 E8 nhe`, `5 E6 chinh` | **Release** | *(giữ gốc)* |
| **lo6** | `L-Z` (toàn lô: `gdiff_car = +0,518 m`, `Cyclist = +0,555 m`) | `--dz -0.45` (`192` box) | `L-NONE` (`gdiff_car = +0,068 m`, `E2: 135→73`) | `9` box: `4 OK` (`4/4` xe thật `OK`), `5 E6 chinh` | **Release** | `lo6_fixed.json` |

## 3. Dẫn chứng chính trong `ket-qua/`

- **Kế hoạch & ngân sách:** [audit_plan.md](../../ket-qua/audit_plan.md) (đã khóa trước mốc kế hoạch và ghi nhận thay đổi điều chuyển ngân sách), [audit_log.csv](../../ket-qua/audit_log.csv) (33 lượt lịch sử đã ghi; chưa kiểm kê đủ lượt đợt sửa bổ sung lo1).
- **Script & báo cáo cả lô:** [src/batch_checks.py](../../src/batch_checks.py) (`17/17` unit test đạt), [batch_report.json](../../ket-qua/batch_report.json), [flags.csv](../../ket-qua/flags.csv) (`516` cờ ban đầu; bản hiện tại có `299` cờ box, không cờ cả lô), [script_note.md](../../ket-qua/script_note.md), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json).
- **Nhật ký sửa & bản cuối:** [fix_log.csv](../../ket-qua/fix_log.csv), `lo1_fixed.json`, `lo2_fixed.json`, `lo3_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`.
- **Lỗi model & phiếu lỗi:** [model_defect_report.md](../../ket-qua/model_defect_report.md) và 4 phiếu lỗi [TK-1.md](../../ket-qua/tickets/TK-1.md) (`lo6 L-Z`), [TK-2.md](../../ket-qua/tickets/TK-2.md) (`lo4 L-SIZE`), [TK-3.md](../../ket-qua/tickets/TK-3.md) (`lo3 L-YAW`), [TK-4.md](../../ket-qua/tickets/TK-4.md) (`E6` box ma nền cây/rào xuyên suốt các lô PointPillars).
- **QC, Quyết định & Trình bày:** [qc.csv](../../ket-qua/qc.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json), [present.pdf](../../ket-qua/present.pdf).

## 4. Kết luận sau phản biện và điều nhóm bỏ sót

- **Quyết định giữ nguyên sau đối chiếu:** Cả 4 lỗi hệ thống cấp lô (`lo1: L-XY`, `lo3: L-YAW`, `lo4: L-SIZE`, `lo6: L-Z`) đã được xác nhận và sửa triệt để (`batch_report_sau_sua.json` về `L-NONE` trên 6/6 lô), còn 2 lô `lo2`, `lo5` là sạch (`L-NONE`). Nhóm giữ nguyên phán quyết `Release` cho cả 6 lô vì mã `E6` lặp cao ở `lo3–lo6` là lỗi false-positive nền cây cố hữu của model PointPillars (đã tách thành `TK-4.md`), không phải lỗi hệ thống riêng từng lô.
- **Điều nhóm bỏ sót / cần cải thiện:**
  1. Ở giai đoạn đầu, `P3` mở quá phân bổ kế hoạch cho riêng `lo2` (`23` so với dự kiến `8` lượt) do sửa tay từng lỗi lẻ trước khi rà hết các lô lỗi hệ thống; nhóm phải điều chuyển ngân sách dự phòng từ các lô khác để giữ tổng `33/40`.
  2. Luật `rule_points (< 5 điểm)` không bắt được nhóm box ma (`E6`) trùm lên tán cây/rào chắn chứa `200–1.200` điểm LiDAR; phải đối chiếu ảnh camera trong QC mới phát hiện mức độ nghiêm trọng của lỗi nền cây này.
  3. Luật `batch_rule_base` ban đầu bị nhạy với `Cyclist` đậu trên vỉa hè cao (`lo1_fixed` có `gdiff = +0,452 m` dù `top - p95 = +0,255 m`); nhóm đã phải bổ sung kiểm tra khoảng trống đỉnh `top - p95 > 0,40 m` mới tránh được cảnh báo nhầm.


## 5. Kết quả mới nhất sau P3 sửa lo1

Lo1 hiện75 box, đủ6 frame; xóa126, thêm11 và chỉnh14 box từ bản190 box của P2. Người làm xác nhận lý do xóa/thêm; thống kê lấy từ ID ổn định trong API. 11 mẫu lo1 mới được P3 kiểm từng box và trả lời OK; tổng QC60/60 hợp lệ đúng phiên bản, phân bố11/11/11/10/8/9. Cỡ mẫu Cyclist8 và Pedestrian5 trong lo1 thấp hơn ngưỡng12 của một số luật, nên không dùng việc hết cờ cả lô thay cho QC. Snapshot và QC cũ lưu ở `submit-d25-original`; tag chuẩn chốt bản mới theo yêu cầu người dùng. Xem [báo cáo bổ sung P3](../../ket-qua/P3-lo1-supplement.md).

## 6. Xác nhận bản nộp đã chốt lại

Mốc khóa bổ sung `lock-d25` là commit `ef361d263e39b4da138e6b946c068291e77b4213`, gồm nhãn75 box lo1 và QC60/60 đúng phiên bản. Sau mốc này chỉ thêm xác nhận báo cáo, không đổi dữ liệu đã khóa. Tag `submit-d25` chốt commit báo cáo cuối; các tag hậu tố `-original` giữ nguyên snapshot cũ để đối chiếu. Bộ kiểm tra tự động57/57 tests đạt. URL nộp và giới hạn bằng chứng ghi tại [READY_TO_SUBMIT.md](../../READY_TO_SUBMIT.md).
