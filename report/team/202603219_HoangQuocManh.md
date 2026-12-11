# Báo cáo cá nhân · Day 25 · Hoàng Quốc Mạnh

- **Họ và tên:** Hoàng Quốc Mạnh
- **MSSV:** `2A202603219` (mã số đối chiếu `labkit`: `202603219`)
- **Mã vai:** `P2`
- **Nhóm / Lớp:** `T018` · `BuildPhaseA`

## 1. Phần việc đã thực hiện

- **Giữ task CVAT `lo1` (Job #48) và công cụ kiểm tra nhãn (`src/qc_labels.py`):** Viết tiện ích `src/qc_labels.py` kiểm tra định dạng và cảnh báo nhanh các tệp nhãn 3D xuất từ CVAT/JSON của thành viên.
- **Sửa lỗi hệ thống `L-XY` trên `lo1` (`ket-qua/lo1_fixed.json`, `ket-qua/fix_log.csv`):**
  - Theo `batch_report.json`, `lo1` bị dịch ngang `L-XY` (`xy_norm_cyclist = 0,321 m`, offset `+0,213, -0,240 m`).
  - Áp dụng dịch `dx = -0,40 m, dy = +0,40 m` cho `186` box kế thừa pre-label, giữ `3` box `Car` đã chỉnh tay, thêm `1` `Truck` và loại `30` box nhiễu (`220 → 190` box khớp Job #48).
  - Sau sửa: độ lệch trung vị `Cyclist` giảm từ `0,323 m → 0,042 m`, tổng điểm LiDAR bên trong các box `Cyclist` tăng từ `3.536 → 6.435` điểm; trên 2 frame tách riêng tổng điểm tăng từ `2.164 → 4.199` điểm, hết hoàn toàn cờ `L-XY`.
- **Thực hiện QC T6 cho `lo1` (`ket-qua/qc.csv`, `ket-qua/lo1_qc_auto.md`):**
  - Kiểm tra đầy đủ **`11/11` box** trong mẫu QC seed `T018` trên Job CVAT #48 (`ServerID 9192–9339`), đối chiếu các góc nhìn Top, Side, Front và Perspective.
  - Kết quả: **`3` box `OK`** (`s03f21:p30`, `s03f49:p34`, `s03f49:p44`), **`6` box `E2`** (`5` `chinh`, `1` `nhe` với độ lệch âm/dương hỗn hợp từ `-0,725 m` đến `+0,464 m`), **`2` box `E8`** (`nhe`, bị xe phía trước chắn `38–41` tia LiDAR nhưng thuộc tính `occluded` đang tắt).

## 2. Đóng góp Slide 4 (Quyết định thay đổi sau khi soi & phân tích)

- **Trường hợp `lo1` sau sửa `L-XY`:** Báo cáo tự động ban đầu gắn cờ `E7` (`lệch tâm ngang > 0,30 m`) cho nhiều box `Car` (như `s03f49:p34`, `s03f49:p44`) và `batch_report_sau_sua` ban đầu cảnh báo `L-Z` trên `Cyclist` (`+0,452 m`). Khi đối chiếu trực tiếp trên CVAT (Top/Side/Perspective), `P2` nhận ra: (1) với `Car`, LiDAR chỉ quét một mặt hướng về xe ego nên trung vị điểm tự nhiên lệch tâm dù biên thân xe đã ôm đúng; (2) các ca `E2` ở `lo1` lệch cả âm lẫn dương (`-0,725 m` đến `+0,464 m`), không phải lỗi nâng độ cao đồng loạt như `lo6` → **không dịch trục `z` toàn lô `lo1`** để tránh làm hỏng các xe `Car` đang khớp sát mặt đường (`+0,089 m`).

## 3. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - **Lỗi cả lô (`L-*`)** là sai số đồng loạt xuất hiện trên rất nhiều box trong cùng một lô/class theo cùng một hướng hoặc tỉ lệ cố định, đo được bằng chỉ số trung vị cả lô và sửa được bằng một phép biến đổi chung. **Lỗi một box (`E1–E8`)** là lỗi đơn lẻ trên từng box cụ thể (ví dụ `E8` quên bật `occluded` ở `lo1 s03f21:p6` hay lệch đáy lẻ ở `s03f49:p24`).
   - **Ví dụ xác minh (`L-XY` ở `lo1`):** Trước khi sửa, chạy `src/batch_checks.py` trên `data/lo1/prelabel.json` cho `xy_offset_cyclist = [+0,213, -0,240]` (`xy_norm_cyclist = 0,321 m`, `n = 65`) và cửa sổ mở rộng `Cyc+Ped` lệch `[+0,184, -0,374 m]`, trong khi 5 lô còn lại đều có `xy_norm_cyclist ≤ 0,092 m`.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Giữ phép sửa khi chỉ số cấp lô giảm về vùng sạch (hết cờ lỗi), mật độ điểm LiDAR nằm trong box tăng rõ rệt, và kiểm chứng trực quan trên các box/frame tách riêng xác nhận khung 3D ôm đúng vật thể mà không gây tác dụng phụ; ngược lại nếu chỉ số xấu đi phải hoàn tác.
   - **Ví dụ (`lo1`, dịch `dx = -0,40 m, dy = +0,40 m`):** Độ lệch trung vị `Cyclist` giảm từ **`0,323 m → 0,042 m`**, tổng điểm LiDAR trong các box `Cyclist` tăng từ **`3.536 → 6.435`**; kiểm chứng trên 2 frame tách riêng (`s01f59:p3` `94 → 223` điểm, `s05f39:p4` `62 → 141` điểm) và đối chiếu 11 box QC trên Job #48 xác nhận hết lệch ngang `L-XY`.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Xem hết toàn bộ `7` box đủ điều kiện (lệnh `qc_sample.py draw` tự bù thêm từ các lô khác cho đủ `60` box), chốt quyết định **`Hold`** (giữ nguyên đến lúc nộp), ghi rõ lý do vào trường **`qc_shortfall`** cùng `root_cause` hợp lệ trong **`ket-qua/diagnosis.json`** và giải thích trong **`ket-qua/decision.md`**.
