# Báo cáo lỗi model · Nhóm T018

## 1. Tóm tắt

Trong 6 lô pre-label (`lo1`–`lo6`, tổng 1.061 box trong bán kính ngang 50 m trước sửa), script và kiểm tra trực quan phát hiện **4 lô mắc lỗi hệ thống cấp lô** và **2 lô sạch (`lo2`, `lo5`)**:
- **`lo1` (`L-XY`, toàn lô — 220 box):** Toàn bộ box bị dịch ngang khoảng `(+0,40, -0,40 m)` so với cụm điểm LiDAR (`xy_norm_cyclist = 0,321 m`, `E6 = 18`). Sau khi sửa `--dx -0.4 --dy 0.4`, `xy_norm_cyclist` giảm xuống `0,021 m`, `E6` giảm còn `5`.
- **`lo3` (`L-YAW`, `Cyclist` — 38 box):** Class `Cyclist` bị quay ngược `180°` (`7/17 = 41,2%` ngược hướng `Car` gần nhất trong 8 m, `70%` trong các cặp song song). Sau khi xoay `--class Cyclist --dyaw 3.14159`, tỉ lệ ngược hướng giảm còn `3/17 = 17,6%`.
- **`lo4` (`L-SIZE`, `Car` — 135 box):** 100% box `Car` (`0/135` trong Bảng 4.3) bị thu nhỏ đều ~`0,85×` (`3,54 × 1,49 × 1,27 m`) và giữ nguyên đáy (`E3 = 48`). Sau khi phóng đại `--class Car --scale-l 1.176 --scale-w 1.176 --scale-h 1.176 --keep-base`, kích thước về `4,16 × 1,75 × 1,50 m`, tỉ lệ trong Bảng 4.3 tăng lên `63,7%`, `E3` giảm từ `48` xuống `1`.
- **`lo6` (`L-Z`, toàn lô — 192 box):** Toàn lô bay cao hơn mặt đất ~`+0,45 m` (`median_gdiff_car = +0,518 m`, `median_gdiff_cyclist = +0,555 m`, `E2 = 135`). Sau khi hạ `--dz -0.45`, `median_gdiff` về `+0,068 m` (`Car`) và `+0,105 m` (`Cyclist`), `E2` giảm còn `73`.
- **`lo2` và `lo5` (`L-NONE`):** Không có lỗi cả lô; các cờ tồn đọng là lỗi lẻ/nhiễu nền cố hữu của model và hiện tượng địa hình vỉa hè.

## 2. Lỗi theo class × khoảng cách × batch

Bảng thống kê tỉ lệ box bị gắn ít nhất 1 cờ (`E2` / `E3` / `E6`) trên pre-label gốc (bán kính ≤ 50 m, nguồn: `ket-qua/flags.csv`):

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 (34%) | 22/55 (40%) | 24/57 (42%) | flags.csv |
| lo1 | Cyclist | 7/9 (78%) | 23/35 (66%) | 8/25 (32%) | flags.csv |
| lo1 | Pedestrian | 0/1 (0%) | 2/3 (67%) | 4/5 (80%) | flags.csv |
| lo2 | Car | 1/17 (6%) | 3/17 (18%) | 4/27 (15%) | flags.csv |
| lo2 | Cyclist | 0/3 (0%) | 5/16 (31%) | 4/11 (36%) | flags.csv |
| lo2 | Pedestrian | 1/3 (33%) | 0/5 (0%) | 1/5 (20%) | flags.csv |
| lo2 | Truck | 0/3 (0%) | 1/3 (33%) | 0/2 (0%) | flags.csv |
| lo2 | Bus | 0/0 | 0/0 | 1/2 (50%) | flags.csv |
| lo3 | Car | 4/31 (13%) | 6/43 (14%) | 23/64 (36%) | flags.csv |
| lo3 | Cyclist | 4/9 (44%) | 5/15 (33%) | 6/14 (43%) | flags.csv |
| lo3 | Pedestrian | 0/0 | 1/3 (33%) | 2/4 (50%) | flags.csv |
| lo4 | Car | 17/28 (61%) | 24/51 (47%) | 24/56 (43%) | flags.csv |
| lo4 | Cyclist | 3/4 (75%) | 10/16 (62%) | 1/10 (10%) | flags.csv |
| lo4 | Pedestrian | 0/0 | 2/2 (100%) | 2/3 (67%) | flags.csv |
| lo5 | Car | 8/29 (28%) | 17/36 (47%) | 16/58 (28%) | flags.csv |
| lo5 | Cyclist | 3/4 (75%) | 9/24 (38%) | 6/21 (29%) | flags.csv |
| lo5 | Pedestrian | 2/2 (100%) | 3/6 (50%) | 2/2 (100%) | flags.csv |
| lo6 | Car | 29/32 (91%) | 32/51 (63%) | 32/45 (71%) | flags.csv |
| lo6 | Cyclist | 9/9 (100%) | 25/31 (81%) | 6/19 (32%) | flags.csv |
| lo6 | Pedestrian | 0/0 | 2/3 (67%) | 2/2 (100%) | flags.csv |

**Phân bố cờ còn lại sau khi sửa 4 lô lỗi hệ thống** (`394` cờ trên `1.061` box):
- `< 15 m` (`n=216`): `E2 = 66 (30,6%)`, `E3 = 2 (0,9%)`, `E6 = 3 (1,4%)`.
- `15–30 m` (`n=411`): `E2 = 149 (36,3%)`, `E3 = 8 (1,9%)`, `E6 = 20 (4,9%)`.
- `30–50 m` (`n=434`): `E2 = 130 (30,0%)`, `E3 = 9 (2,1%)`, `E6 = 7 (1,6%)`.

Nhận xét xu hướng:
- **Lỗi cố hữu của model PointPillars (xuyên suốt `lo1, lo3, lo4, lo5, lo6`):**
  1. **Box ma (`E6`) trên cây xanh, bụi cỏ và rào chắn ven đường (xem `TK-4.md`):** Khi đối chiếu ảnh camera trong QC (`ket-qua/qc.csv`), tỉ lệ `E6` nền cây/bụi cỏ/rào công trường xuất hiện đồng đều ở mọi lô PointPillars (`lo3: 6/11`, `lo4: 8/10`, `lo5: 5/8`, `lo6: 5/9`). Đáng chú ý, nhiều box ma trên tán cây chứa hàng trăm điểm LiDAR (`203–1.223` điểm) nên luật lọc `< 5` điểm không bắt được.
  2. **Kích thước `Car` hơi nhỏ so với chuẩn VF:** Trung vị `Car` của PointPillars (~`4,02 × 1,73 × 1,50 m`) ngắn/hẹp hơn nhãn chuẩn VF (`4,42 × 1,80 × 1,55 m`), khiến `30–47%` box `Car` rơi sát mép dưới Bảng 4.3.
  3. **Thiếu hẳn class `Truck` và `Bus`** trên cả 5 lô PointPillars (chỉ `lo2` từ nguồn khác có `Truck`/`Bus`, nhưng ngay cả ở `lo2` `P3` cũng phát hiện `4` xe `Car` bị gán nhầm sang `Truck` — `E4`).
  4. **Nhiễu điểm tin cậy thấp (`pp_score < 0,3`):** Mỗi lô PointPillars đều có `20–25` box điểm thấp tập trung ở `15–50 m`.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | `quy trình` (hoặc `cảm biến`) | Toàn bộ 3 class (`Car`, `Cyclist`, `Pedestrian`) cùng dịch đồng loạt `(+0,40, -0,40 m)` theo hệ tọa độ toàn cục — dấu hiệu sai lệch bước chuyển đổi hệ tọa độ/calib đầu vào-ra giữa LiDAR và pre-label. |
| lo2 | `L-NONE` (không có lỗi cả lô) | Không chỉ số nào vượt ngưỡng (`Car` `4,39 × 1,83 × 1,56 m`, `gdiff = +0,079 m`, `E6 = 0%`). Nguồn pre-label khác (`pp_score` trống, có `Truck`/`Bus`), mẫu `Bus` nhỏ (`n=2`). |
| lo3 | `quy trình` (hậu xử lý yaw theo class) | Chỉ riêng class `Cyclist` bị lệch `+π` (`180°`), trong khi `Car` cùng lô đúng hướng (`y < -1,5`: Car `25 E / 6 W`, Cyclist `1 E / 9 W`). Dấu hiệu sai quy ước chuyển góc `yaw` KITTI ↔ VF cho nhánh `Cyclist`. |
| lo4 | `quy trình` / `model` (hệ số scale class `Car`) | Chỉ riêng `Car` (`n=135`) bị co đồng đều `~0,85×` ở cả 3 chiều (`3,54 × 1,49 × 1,27 m`) mà giữ nguyên đáy (`gdiff = +0,091 m`), còn `Cyclist` (`1,90 × 0,68 × 1,77 m`) bình thường. |
| lo5 | `L-NONE` (không có lỗi cả lô) | `Car` và `Cyclist` khớp mặt đất (`+0,143 m` / `+0,026 m`), kích thước và hướng bình thường. Chỉ có lỗi lẻ của model (`E6`, `pp_score < 0,3`) và `Pedestrian` (`n=10`) đứng trên vỉa hè. |
| lo6 | `cảm biến` / `quy trình` (offset trục Z) | Toàn bộ các class (`Car`, `Cyclist`, `Pedestrian`) cùng dịch cao `+0,45 m` so với mặt đất cục bộ (`gdiff` `+0,518 m` / `+0,555 m`, `top - p95` cũng tăng `+0,34 m`). Dấu hiệu lệch chiều cao lắp đặt LiDAR hoặc offset trục `z` khi xuất pre-label. |

## 4. So với Day 24

- **Khác biệt lớn nhất:** Ở Day 24 (người gán tay từng box), lỗi chủ yếu mang tính **cục bộ và ngẫu nhiên** từng box (như kéo thiếu chiều dài xe bị che khuất, ước lượng sai độ cao đáy trên đường dốc, hoặc quên đổi cờ `occluded`). Ở Day 25 (pre-label từ model + pipeline xử lý lô), lỗi nguy hiểm nhất là **lỗi hệ thống cấp lô (`L-XY`, `L-YAW`, `L-SIZE`, `L-Z`)** lặp lại giống hệt nhau trên hàng trăm box — nếu sửa tay từng box sẽ tốn công cực lớn, nhưng phát hiện bằng thống kê thì sửa cả lô chỉ bằng một phép biến đổi.
- **Hai điểm yếu chung/lặp lại so với Day 24:**
  1. **Độ cao đáy box (`E2`) và vật ở rìa/vỉa hè:** Tương tự Day 24 hay bị lệch đáy box khi chỉ nhìn BEV mà không bật góc nhìn bên (side view), pre-label PointPillars cũng thường lệch nhẹ trục `z` ở đường dốc/vỉa hè (tỉ lệ cờ `E2` nền vẫn ~`30%` sau khi đã sửa `lo6`).
  2. **Hướng đầu–đuôi (`E1`) ở vật nhỏ (`Cyclist`) và vật ở xa `30–50 m`:** Ở Day 24 nhóm hay nhầm hướng đầu xe máy/xe đạp khi chỉ nhìn point cloud thưa mà không đối chiếu ảnh camera; sang Day 25 PointPillars cũng có nhiễu yaw khá cao trên `Cyclist` (ngay cả các lô sạch vẫn còn `13–37%` cặp `Cyclist`–`Car` lệch `> 135°`) và giảm độ chính xác rõ rệt ngoài `30 m` (nhiều `E6`/box thiếu điểm và không dự đoán được `Truck`/`Bus`).

## 5. Chưa xem

- **Box ngoài bán kính ngang `50 m`:** Toàn bộ `batch_checks.py` và QC chỉ xét box trong bán kính `≤ 50 m` (ví dụ `lo2` có `31` box nằm ngoài `50 m` và `lo1` có `1` box ngoài `50 m` chưa được kiểm tra chi tiết).
- **Class mẫu nhỏ `Bus` (`n=2`) và `Truck` (`n=8`) trong `lo2`:** Cỡ mẫu quá nhỏ để kiểm định thống kê cấp lô tin cậy, cần giữ lưu ý trong kiểm tra QC thủ công.
- **Lỗi thiếu box (`E5`) và đánh dấu che khuất (`E8`) trên toàn bộ 36 frame:** Với ngân sách 40 lượt mở box, nhóm chỉ kiểm tra có chọn lọc các box đại diện và 60 box QC, chưa thể quét toàn bộ 36 frame để đếm đủ mọi vật bị model bỏ sót (`E5`) hoặc sai nhãn `occluded` (`E8`).
- **Tác động của ngưỡng điểm tin cậy (`pp_score < 0,3`):** Các lô `lo1, lo3, lo5, lo6` có `20–25` box điểm thấp (`< 0,3`), nhóm chưa mở kiểm tra hết toàn bộ nhóm box điểm thấp này để tách chính xác tỉ lệ box ma (`E6`) so với xe bị che khuất thật.


## Cập nhật lo1 sau kiểm chéo P3

Bản190 box chỉ dịch XY vẫn còn nhiều false positive. P3 xóa126 box ma, thêm11 vật thật và chỉnh14 box cũ; bản cuối75 box. QC ngẫu nhiên mới11/11 OK, đúng hash. Các số liệu lo1 trước đợt sửa bổ sung trong báo cáo là lịch sử; không suy rằng mọi box đều đúng từ11 mẫu hoặc từ việc hết cờ cả lô.
