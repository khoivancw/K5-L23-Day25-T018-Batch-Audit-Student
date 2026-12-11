# Báo cáo cá nhân · Day 25 · Vũ Tiến Vinh

- **Họ và tên:** Vũ Tiến Vinh
- **MSSV:** `2A202603269` (mã số đối chiếu `labkit`: `202603269`)
- **Mã vai:** `P5`
- **Nhóm / Lớp:** `T018` · `BuildPhaseA`

## 1. Phần việc đã thực hiện

- **T4 · Soi trực tiếp `lo5` (task 46/job 46) và `lo6` (task 47/job 47) trên CVAT (`ket-qua/audit_log.csv`):**
  - Mở `2` box trên `lo5` (`s02f33:p9` `pp_id=810`, `s01f18:p9` `pp_id=338`): xác nhận cả 2 đều là box ma (`E6`, 0 điểm LiDAR, nằm giữa đường/hàng cây) — là lỗi lẻ của model, không có lỗi hệ thống cả lô trên `lo5`.
  - Mở `3` box trên `lo6` (`s02f34:p7` `pp_id=253`, `s01f43:p23` `pp_id=99`, `s03f57:p16` `pp_id=261`): xác nhận `s02f34:p7` là box ma trên hàng cây (`E6`), còn `2/2` đối tượng thật (`s01f43:p23` Cyclist bay cao `+0,55 m` và `s03f57:p16` Car bay cao `+0,53 m`) đều không chạm đất và cắt mất phần bánh xe → bằng chứng trực quan khẳng định `lo6` bị lỗi hệ thống **`L-Z`**.
- **T6 · Kiểm tra QC cho 3 lô `lo4`, `lo5`, `lo6` (`ket-qua/P5-qc-review.md`, `ket-qua/qc.csv`):**
  - Rà soát `30` mẫu (mỗi lô 10 box, seed `T018`) bằng đa góc nhìn Top, Side, End kết hợp phép chiếu camera `Cam01–Cam09` theo `calib.json` và đối chiếu mặt phẳng đất cục bộ.
  - Hoàn tất **`27` mẫu đủ bằng chứng** đưa vào `ket-qua/qc.csv` (`lo4`: `10` box — `1 OK, 1 E2, 8 E6`; `lo5`: `8` box — `2 OK, 1 E8, 5 E6`; `lo6`: `9` box — `4` xe thật ban đầu `E2` cao `+0,42..+0,62 m`, sau khi nhóm hạ `--dz -0.45` ra `lo6_fixed.json` cả `4/4` xe chuyển sang `OK` với độ lệch `-0,02..+0,17 m`, còn `5` box ma `E6` trên cây). Ghi rõ `3` mẫu bị che khuất/sát tâm LiDAR chưa đủ căn cứ trong `P5-qc-review.md` thay vì gán bừa `OK`.

## 2. Đóng góp Slide 4 (Quyết định thay đổi sau khi soi & đối chiếu camera)

- **Phân biệt box ma trên cây (`E6`) với lỗi độ cao (`L-Z`) và lỗi mặt đất (`E2`):**
  - Trên `lo5 s02f33:p12` (`pp_id=468`), thuật toán `ground_ring` báo lệch `+0,332 m` (vượt ngưỡng `0,30 m`), nhưng khi kiểm tra Side/End và mặt đường cục bộ cùng `Cam09`, xe trắng thực tế chỉ lệch `+0,120 m` → đổi từ nghi `E2` sang **`OK`**.
  - Trên `lo6 s03f57:p10, p11, p15, p25, p28` và `lo4` (`8/10` mẫu), khi đối chiếu `Cam06/07/08/09`, các cuboid đều trùm hàng cây/bồn cây/rào chắn chứ không có xe thật → phân tách rạch ròi đây là lỗi **`E6` cố hữu của model** (lập `TK-4.md`), không dùng box ma để ước lượng `L-Z` và không `Rework` oan các lô đã sửa sạch lỗi hệ thống.

## 3. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - **Lỗi cả lô (`L-*`)** là sai lệch đồng nhất lặp trên toàn bộ class hoặc cả lô (như cùng bị nâng cao trục `z`, co kích thước hay đảo ngược góc `yaw`), có thể đo bằng thống kê toàn lô và xử lý bằng một phép biến đổi chung. **Lỗi một box (`E1–E8`)** xảy ra rải rác ở từng mẫu riêng biệt (như box ma trên bụi cây `E6` ở `lo5 s04f13:p6` hay quên đánh dấu `occluded` `E8` ở `lo5 s01f40:p8`).
   - **Ví dụ xác minh (`L-Z` trên `lo6`):** Trong `ket-qua/batch_report.json`, toàn bộ `lo6` có `median_gdiff_car = +0,518 m` (`n = 128`) và `median_gdiff_cyclist = +0,555 m` (`n = 59`), và trên CVAT/Side-End cả 6 đối tượng thật `P5` kiểm tra (`s01f43:p23`, `s03f57:p16`, `s01f43:p19`, `s01f43:p26`, `s01f56:p19`, `s05f41:p7`) đều lơ lửng cao hơn mặt đường cục bộ `+0,42` đến `+0,62 m`.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Chỉ giữ phép sửa khi chỉ số thống kê sau sửa trong `batch_report_sau_sua.json` về vùng bình thường (tắt cờ lỗi, không làm tệ thêm chỉ số khác) đồng thời đối chiếu trên các box độc lập (chưa dùng để chọn tham số) xác nhận hình học khớp vật thật; nếu độ lệch tăng hoặc cắt mất vật thể thì phải hoàn tác.
   - **Ví dụ (`lo6` sửa `--dz -0.45`):** Trước sửa: `median_gdiff_car = +0,518 m`, `median_gdiff_cyclist = +0,555 m`, `E2 = 135/192` và `4/4` xe thật trong mẫu QC đều `E2` (`+0,42..+0,62 m`). Sau sửa (`ket-qua/lo6_fixed.json`): `median_gdiff_car = +0,068 m`, `median_gdiff_cyclist = +0,105 m`, `E2` giảm còn `73/192`, `batch_report_sau_sua.json = L-NONE`; xác minh trên 4 xe QC độc lập (`s01f43:p19` `+0,107 m`, `s01f43:p26` `+0,173 m`, `s01f56:p19` `-0,022 m`, `s05f41:p7` `+0,117 m`) đều chạm sát mặt đường (`OK`).

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Kiểm tra toàn bộ `7` box đó (script rút mẫu sẽ bù từ các lô khác cho đủ `60` box), chọn quyết định **`Hold`** và giữ nguyên `Hold` đến khi nộp, ghi lý do thiếu mẫu vào trường **`qc_shortfall`** kèm `root_cause` hợp lệ trong **`ket-qua/diagnosis.json`** và trình bày trong **`ket-qua/decision.md`**.
