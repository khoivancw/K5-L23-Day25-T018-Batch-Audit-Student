# Ghi chú script · Nhóm T018

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

Đã triển khai 4 quy tắc cấp lô (`batch_rule_*`) trong `src/batch_checks.py` (chạy trên toàn bộ box trong bán kính ngang 50 m, kèm 3 quy tắc cấp box `E2`, `E3`, `E6` xuất `ket-qua/flags.csv` với 516 cờ box):

| Quy tắc | Mã lỗi | Chỉ số đo & ngưỡng cảnh báo | Lô bị cảnh báo & số liệu thực tế |
|---|---|---|---|
| `batch_rule_xy` | `L-XY` | Độ lệch ngang trung vị `(x_box - median(x_pts), y_box - median(y_pts))` trong `ctx.points_in` của `Cyclist` (`n ≥ 12`, ngưỡng norm `> 0,25 m`) và kiểm chứng trên cửa sổ mở rộng `±1,2 m` | **`lo1`**: `Cyclist` (`n=65`) lệch `dx=+0,213 m, dy=-0,240 m` (`norm=0,321 m`); cửa sổ mở rộng `Cyc+Ped` lệch `(+0,184, -0,374 m)`; tối ưu điểm LiDAR trong box cho thấy cả lô dịch khoảng `(+0,40, -0,40 m)` (cần sửa `--dx -0.4 --dy 0.4`). Các lô khác `norm ≤ 0,092 m`. |
| `batch_rule_yaw` | `L-YAW` | Tỉ lệ `Cyclist` quay ngược (`|Δyaw| > 135°`) so với `Car` gần nhất trong `8 m` (`ctx.neighbors`), ngưỡng: `n ≥ 10`, `opp_rate ≥ 0,40` và `opp / (opp + same) ≥ 0,60` | **`lo3`**: `7/17` (`41,2%`) `Cyclist` ngược hướng `Car` gần nhất, chỉ `3/17` cùng chiều (`opp_among_aligned = 0,700`). Cần mở ảnh camera CVAT ≥ 2–3 box để xác nhận `Cyclist` quay ngược `180°`. |
| `batch_rule_size` | `L-SIZE` | Trung vị `(l, w, h)` và tỉ lệ nằm trong Bảng 4.3 theo class (`n ≥ 12`), ngưỡng: `in_table_4_3 < 0,25` hoặc ≥ 2 cạnh có trung vị lệch ra ngoài Bảng 4.3 `> 5%` | **`lo4`**: `Car` (`n=135`) có trung vị `(3,54, 1,49, 1,27 m)` và `0,0%` nằm trong Bảng 4.3 (so với mặt bằng `lo1/lo3/lo5/lo6` là `~4,05 × 1,73 × 1,49 m`, tức bị co ~`0,85×` trên cả 3 chiều). |
| `batch_rule_base` | `L-Z` | Trung vị độ lệch đáy box so với mặt đất cục bộ `(z - h/2) - ctx.ground_z(box)` theo class (`n ≥ 12`, ít nhất 10 box có `ground_z`), ngưỡng `median_gdiff < -0,35 m` hoặc (`median_gdiff > +0,35 m` **và** `median(top - p95_pts) > 0,40 m` để loại bỏ hiệu ứng vỉa hè) | **`lo6`**: toàn bộ class chủ đạo bay cao — `Car` (`n=128`) `median_gdiff = +0,518 m`, `top-p95 = +0,537 m`; `Cyclist` (`n=59`) `median_gdiff = +0,555 m`, `top-p95 = +0,601 m`, lệch cao hơn các lô sạch khoảng `+0,45 m`. |

Hai lô còn lại (**`lo2`** và **`lo5`**) không có quy tắc cấp lô nào vượt ngưỡng (`L-NONE`).

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

1. **`lo1` và `lo4` bị starter `batch_rule_base` báo nhầm `L-Z` trên `Cyclist`:**
   - Starter chỉ so `median_base` với hằng số toàn cục `REF_BASE["Cyclist"] = -1,56 m`, nên báo nhầm `lo1` (`-1,183 m`) và `lo4` (`-1,139 m`).
   - Khi đối chiếu với mặt đất cục bộ `ctx.ground_z(box)`, `median_gdiff` của `Cyclist` ở `lo1` (`+0,209 m`) và `lo4` (`+0,213 m`) đều bình thường — nguyên nhân là độ dốc/cao độ mặt đường của frame cao hơn `-1,7 m`, không phải lỗi nâng độ cao cả lô.
2. **`lo5` `Pedestrian` (`n=10`) có `median_gdiff = +0,494 m` và `in_table_4_3 = 0,20`:**
   - Kiểm tra `zmin` điểm LiDAR bên trong từng box `Pedestrian` cho thấy đáy box khớp sát chân người (`zmin ≈ base`), còn `ground_z` thấp hơn vì người đi bộ đứng trên vỉa hè/bục cao hơn mặt đường. Hơn nữa `n=10` nhỏ và `Car` (`+0,143 m`), `Cyclist` (`+0,026 m`) đều bình thường → nâng ngưỡng cỡ mẫu lên `n ≥ 12` giúp tránh báo oan `lo5`.
3. **`lo2` `Car` có `xy_offset_car = [+0,554, +0,042]` và `Bus` (`n=2`) có `in_table_4_3 = 0,50`:**
   - Với `Car` dài `~4,4 m`, LiDAR chỉ quét được mặt hướng về xe ego nên tâm điểm LiDAR trong box luôn lệch về phía gần ego (thiên lệch che khuất một mặt), không phải lỗi `L-XY` (bằng chứng: `Cyclist` nhỏ hơn trong `lo2` có `xy_norm = 0,092 m`).
   - `Bus` trong `lo2` chỉ có `n = 2` trong bán kính 50 m (1 box dài `9,36 m < 10,0 m`) — mẫu quá nhỏ, không đủ kết luận lỗi cả lô.
4. **`lo6` `Cyclist vs Car (<8m)` có `opp_rate = 0,370` (10/27):**
   - Gần chạm ngưỡng `0,40`, nhưng số `Cyclist` cùng chiều `Car` (`same = 11`) vẫn nhiều hơn ngược chiều (`opp = 10`, `opp_among_aligned = 0,476`), phản ánh đường hai chiều/nhiễu yaw lẻ của model hơn là lỗi đảo 180° cả class như `lo3` (`opp=7, same=3`). Nhóm vẫn sẽ kiểm ảnh camera trên cả `lo3` và `lo6` để xác nhận chắc chắn.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Hướng đầu–đuôi chính xác (`E1` / `L-YAW`):** So `Cyclist` với `Car` gần nhất chỉ là dấu hiệu gián tiếp (dễ nhiễu ở đường hai chiều, xe đậu ngược chiều, hoặc nếu cả `Car` lẫn `Cyclist` cùng bị quay ngược 180° thì góc tương đối vẫn bằng 0°). **Cách bù:** Mở ≥ 2–3 box `Cyclist` ở `lo3` (và kiểm tra chéo ở `lo6`, `lo2`, `lo5`) trên **ảnh camera** trong CVAT để nhìn trực tiếp đầu xe/người đi xe đạp.
- **Thiếu box (`E5`) và sai class (`E4`):** Script chỉ kiểm tra các box có sẵn trong `prelabel.json`, không phát hiện được vật thật bị model bỏ sót hoặc gán nhầm `Cyclist`/`Pedestrian`/`Car`. **Cách bù:** Khi mở các frame ở Vòng 2 & QC, quan sát toàn cảnh BEV + ảnh camera xung quanh box đang soi để ghi nhận `E4`/`E5` vào phiếu lỗi `TK-*.md`.
- **Phân biệt box ma (`E6`) với vật bị che khuất/ở xa:** Cờ `E6` (`< 5` điểm LiDAR) bắt cả xe ở xa 35–50 m bị khuất sau xe khác. **Cách bù:** Đối chiếu ảnh camera khi mở box bị gắn cờ `E6` trước khi kết luận là box ma.
- **Biên độ chính xác của lỗi hệ thống (`dx, dy, dz, scale`) và lỗi đánh dấu che khuất (`E8`):** Thống kê điểm LiDAR có thể lệch nhẹ vài cm do che khuất mặt sau. **Cách bù:** Ở Vòng 2 mở 2–3 box/lô nghi ngờ để nhìn trực tiếp **góc nhìn bên (side view)** cho `L-Z`/`L-SIZE` và **góc nhìn trên (BEV)** cho `L-XY`, rồi sau khi chạy `fix_lot.py` mở thêm **2 box khác** ở Vòng 3 để xác minh phép sửa làm box khớp thật.
