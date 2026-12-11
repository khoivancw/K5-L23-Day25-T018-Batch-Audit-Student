# Kế hoạch kiểm định · Day 25

> Số liệu đầu vào trước khi soi box (`python check_setup.py --data data --counts`):
> - `lo1`: 6 frame — Car 142, Cyclist 69, Pedestrian 9 (220 box)
> - `lo2`: 6 frame — Car 82, Cyclist 34, Pedestrian 14, Truck 11, Bus 4 (145 box)
> - `lo3`: 6 frame — Car 138, Cyclist 38, Pedestrian 7 (183 box)
> - `lo4`: 6 frame — Car 135, Cyclist 30, Pedestrian 5 (170 box)
> - `lo5`: 6 frame — Car 123, Cyclist 49, Pedestrian 10 (182 box)
> - `lo6`: 6 frame — Car 128, Cyclist 59, Pedestrian 5 (192 box)

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` — sai độ cao cả lô):** Có ít nhất một lô bị lệch độ cao đồng loạt trên class chủ đạo (`Car` hoặc toàn lô) do sai lệch calib trục `z` hoặc hậu xử lý pre-label. **Bác bỏ nếu** mọi lô đều có trung vị độ lệch đáy box so với mặt đất cục bộ (`(z - h/2) - ground_z`) nằm trong `[-0,20 m, +0,20 m]` và chênh lệch trung vị `z - h/2` so với các lô còn lại nhỏ hơn `0,25 m` (trên class có `n ≥ 10`).
- **H2 (`L-SIZE` — sai kích thước cả lô):** Có ít nhất một lô bị co/giãn kích thước hệ thống trên class `Car` (hoặc `Cyclist`) do sai hệ số scale. **Bác bỏ nếu** mọi lô đều có trung vị dài × rộng × cao của `Car` nằm trong khoảng hợp lý Bảng 4.3 (`3,8–5,3 × 1,7–2,1 × 1,4–2,1 m`), chênh lệch dưới `10%` so với trung vị liên-lô, và tỉ lệ box `Car` ngoài Bảng 4.3 nhỏ hơn `25%`.
- **H3 (`L-XY` — lệch vị trí mặt bằng cả lô):** Có ít nhất một lô bị dịch ngang đồng loạt theo trục `x` hoặc `y` so với cụm điểm LiDAR bên trong box. **Bác bỏ nếu** mọi lô đều có trung vị độ lệch ngang `||(cx_box - cx_pts, cy_box - cy_pts)||` nhỏ hơn `0,25 m` và không có hướng dịch nhất quán (vector trung vị dịch chuyển `dx` hoặc `dy` đều dưới `0,20 m`) so với các lô còn lại.
- **H4 (`L-YAW` — ngược hướng cả class):** Có ít nhất một lô bị ngược hướng yaw trên class `Cyclist` (hoặc `Car`) do sai quy ước góc quay. **Bác bỏ nếu** mọi lô đều có tỉ lệ `Cyclist` lệch yaw `> 135°` so với `Car` gần nhất trong bán kính `8 m` nhỏ hơn `30%`, đồng thời khi mở kiểm tra bằng ảnh camera (≥ 2 box/lô nghi ngờ) đầu xe/người khớp đúng mũi tên yaw.
- **H5 (Mẫu nhỏ ở `lo2`):** Riêng `lo2` có `Bus` (`n = 4`) và `Truck` (`n = 11`), mẫu nhỏ dễ gây cảnh báo ảo. **Bác bỏ nếu** phân bố kích thước và độ cao của `Bus`/`Truck` nằm trong Bảng 4.3 và không lệch có hệ thống so với `Car` cùng lô.

## 2. Thống kê sẽ tính (script `src/batch_checks.py`)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (`z - h/2`) & độ lệch mặt đất `(z - h/2) - ground_z` | Car, Cyclist, Pedestrian, Truck, Bus (`n ≥ 10`) | Đáy tham chiếu README (Car `-1,74`, Truck `-1,65`, Bus `-1,73`, Cyclist `-1,56`, Ped `-1,46 m`) & `ctx.ground_z` | `|median((z - h/2) - ground_z)| > 0,25 m` hoặc lệch `> 0,25 m` so với trung vị các lô khác |
| Trung vị Dài × Rộng × Cao & tỉ lệ box nằm trong Bảng 4.3 | Car, Cyclist, Pedestrian, Truck, Bus (`n ≥ 10`) | Bảng 4.3 & trung vị liên-lô | Tỉ lệ ngoài Bảng 4.3 `> 30%` hoặc trung vị một cạnh lệch `> 12%` so với trung vị liên-lô |
| Vector lệch ngang `(cx_box - cx_pts, cy_box - cy_pts)` trong `ctx.points_in` | Car, Cyclist (`n ≥ 10`) | Tâm cụm điểm LiDAR bên trong box & các lô khác | Độ lớn vector trung vị `> 0,25 m` (hoặc lệch rõ `> 0,20 m` so với các lô khác) |
| Tỉ lệ `Cyclist` quay ngược (`|Δyaw| > 135°`) so với `Car` gần nhất trong `8 m` (`ctx.neighbors`) | Cyclist (`n ≥ 10`) | Hướng của `Car` lân cận & các lô khác | Tỉ lệ quay ngược `> 40%` (chỉ là cờ nghi ngờ, bắt buộc kiểm ảnh camera ≥ 2 box) |
| Tỉ lệ box bị cảnh báo theo từng mã lỗi `E1–E8` | Từng class & toàn lô | Trung bình/trung vị 6 lô | Tỉ lệ một mã `E*` vượt trội `≥ 2×` trung vị các lô còn lại và `> 25%` số box |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 1 | 6 |
| lo2 | 0 | 4 | 2 | 2 | 8 |
| lo3 | 0 | 3 | 2 | 1 | 6 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 2 | 7 |
| lo6 | 0 | 3 | 2 | 2 | 7 |
| **Cộng** | **0** | **19** | **12** | **9** | **40** |

*Ghi chú: T1 chạy trên 1 frame Day 24 nên không tiêu tốn lượt nào của 6 lô hôm nay (`T1 đã mở = 0`). Nếu một lô sạch không cần sửa, lượt Vòng 3 và Dự phòng của lô đó được giữ lại hoặc điều chuyển sang lô có cảnh báo mơ hồ; tổng `opened=Y` toàn nhóm tuyệt đối `≤ 40`.*

Cách rút box: Với mỗi lô bị script cảnh báo, ưu tiên mở tối đa **3 box** có mức lệch nặng nhất (chọn rải trên các frame khác nhau, trong bán kính `≤ 50 m`, ưu tiên class bị cảnh báo) để xác nhận; sau khi sửa lô, mở thêm **2 box khác** (chọn ngẫu nhiên theo seed cố định) để xác minh. Với lô không bị cảnh báo, chỉ mở **1–2 box** chọn ngẫu nhiên theo seed để kiểm tra chéo tránh bỏ sót.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:** Mở tối đa **3 box** (xem đủ cả góc nhìn bên *side view* cho `L-Z`/`L-SIZE`, góc nhìn trên *BEV* cho `L-XY` và ảnh camera cho `L-YAW`/class) để xác nhận bản chất lỗi và tham số sửa trước khi chạy `fix_lot.py` cho cả batch. Nếu 3/3 box cùng lặp một lỗi hệ thống → dừng mở thêm, tiến hành sửa cả lô rồi mở 2 box khác ở Vòng 3 để xác minh.
- **Coi batch không có lỗi hàng loạt khi:** `batch_report.json` không phát cờ trên class đủ mẫu (`n ≥ 10`), chỉ số phân bố tương đồng với mặt bằng các lô còn lại; vẫn mở ngẫu nhiên **1–2 box** để tránh bỏ sót (nếu các box mở ra bình thường hoặc chỉ có lỗi lẻ của model thì dừng, ghi `L-NONE`).
- **Kết luận là lỗi hàng loạt (`L-Z`, `L-SIZE`, `L-XY`, `L-YAW`) khi:** Đồng thời thỏa 3 điều kiện: (1) script cảnh báo trên class đủ mẫu (`n ≥ 10`) với độ lệch rõ hơn hẳn các lô khác; (2) mở kiểm tra trong CVAT (≥ 2–3 box, có đối chiếu góc nhìn bên/camera) xác nhận cùng một lỗi lặp theo đúng hướng/biên độ; (3) không phải lỗi chung mà mọi lô của model đều mắc. Nếu cảnh báo chỉ xuất hiện trên class mẫu quá nhỏ (ví dụ `Bus` `n = 4` ở `lo2`) hoặc bằng chứng mơ hồ → không vội kết luận lỗi cả lô, cân nhắc giữ `Hold`.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 12:35: điều chuyển phân bổ ngân sách từ dự phòng và các lô sạch/ít lượt (`lo1`, `lo3`, `lo4`, `lo5`, `lo6`) sang `lo2` vì `P3` mở kiểm tra trực tiếp 23 lượt trên `lo2` để xử lý 14 box ma (`E6`), 4 sai class (`E4`) và 7 lỗi hướng lẻ (`E1`). Tổng số lượt mở toàn nhóm (`opened=Y`) được giữ chặt ở mức `33/40` (`≤ 40`, còn dự phòng `7` lượt).
- thay đổi 12:45: cập nhật điều kiện `batch_rule_base` bổ sung đối chiếu khoảng trống đỉnh `median(top - p95_pts) > 0,40 m` khi `median_gdiff > +0,35 m` để tránh báo nhầm `L-Z` cho các `Cyclist` đậu trên vỉa hè cao sau khi `P2` xóa box ma trên `lo1_fixed.json`.
