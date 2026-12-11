# Pre-label có tiết kiệm công không · Nhóm T018

Frame Day 24 đã đo: `s04f22` (phần việc L4 Day 24 của nhóm T018) · bản CSV sau khi sửa: `r1_L4_T.csv` (bản tác giả sửa lần đầu) và `day24_v1.csv` (`r2_L4_K2.csv`, bản khóa v1 Day 24) · lệnh:
- `python scripts/prelabel.py cost local/t1_pre.csv local/r1_L4_T.csv --frame s04f22`
- `python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s04f22`
- `python scripts/prelabel.py cost local/r1_L4_T.csv local/day24_v1.csv --frame s04f22`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa (`r1_L4_T.csv`) | 27 | 0 | 0 | 9 | 9,0 |
| pre-label → Day 24 v1 (`r2_L4_K2.csv`) | 23 | 4 | 0 | 9 | 11,0 |
| bản bạn sửa → Day 24 v1 | 29 | 7 | 0 | 0 | 3,5 |

Vẽ mới toàn bộ tốn `1 × 36 = 36,0` đơn vị công. Sửa từ pre-label tốn `11,0` so với bản v1 (`9,0` ở lượt sửa đầu), **tiết kiệm được `69,4%`** (giảm `25,0` đơn vị công so với vẽ từ đầu; riêng lượt T đầu tiết kiệm `75,0%`).

- **Một lỗi `checks.py` bắt được:** Box có đáy lệch mặt đất cục bộ (`E2`, `|base - ground_z| > 0,30 m`) và box kích thước vượt ngưỡng Bảng 4.3 (`E3`) trên các xe ở xa hoặc sát lề đường.
- **Một lỗi `checks.py` bỏ sót:** **Thiếu box (`E5`)** — model bỏ sót tới `9` vật thật trên `s04f22` (phải vẽ mới hoàn toàn, chiếm `9,0/11,0 = 81,8%` tổng công sửa), đồng thời `checks.py` cũng không bắt được lỗi đảo hướng `180°` (`E1`) nếu không đối chiếu ảnh camera.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s04f22 | p1 | Car | 0,952 | Gần cảm biến (`r = 13,4 m`), kích thước `4,21 × 1,71 × 1,43 m` nằm trọn Bảng 4.3, điểm tin cậy cao nhất frame, giữ nguyên không cần sửa ở cả `r1` và `v1`. |
| s04f22 | p3 | Car | 0,947 | Khoảng cách trung bình (`r = 22,5 m`), kích thước `4,43 × 1,71 × 1,48 m` rất sát Car chuẩn VF (`4,42 × 1,80 × 1,55 m`), giữ nguyên tới bản `v1`. |
| s04f22 | p4 | Car | 0,943 | Gần cảm biến (`r = 11,4 m`), điểm LiDAR dày, kích thước `4,67 × 1,83 × 1,56 m` ôm gọn thân xe, giữ nguyên tới bản `v1`. |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s04f22 | p27 | Car | 0,602 | Điểm tin cậy thấp nhất frame (`0,602`), chiều cao `1,87 m` và rộng `2,00 m` ở `r = 21,3 m` dễ trùm lệch sang vật cản/xe bên cạnh, phải kiểm tra lại bằng camera & góc nhìn bên. |
| s04f22 | p26 | Car | 0,715 | Xa (`r = 33,6 m`), điểm LiDAR thưa, bề rộng `1,58 m` nằm dưới ngưỡng Bảng 4.3 (`1,7–2,1 m`), dễ bị cắt hụt sườn xe hoặc lệch tâm. |
| s04f22 | p24 | Car | 0,805 | Rất xa (`r = 44,1 m`, sát rìa 50 m), điểm phản xạ ít nên dễ lệch chiều dài/độ cao và khó xác định hướng đầu–đuôi nếu không xem camera. |

**Kết luận tin cậy model:** Tôi tin model PointPillars ở **class `Car` trong bán kính `< 25 m` có `pp_score ≥ 0,90`** (trên `s04f22`, các box nhóm này khớp sát thực tế và giữ nguyên tới `v1`, giúp tiết kiệm ~`69,4%` công vẽ). Ngược lại, không tin tuyệt đối ở **vùng `> 30 m`**, **box `pp_score < 0,75`** và luôn phải quét tay để bù **vật bị model bỏ sót (`E5`: `9` box trên `s04f22`)**.
