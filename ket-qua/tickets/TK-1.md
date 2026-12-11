# TK-1 · Lỗi dịch cao độ hệ thống cả lô `lo6` (`L-Z`, +0,45 m)

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ `192` box trong bán kính `50 m` của `lo6` bị nâng cao hơn mặt đất cục bộ khoảng `+0,45 m` (`Car` `n=128` có `median_gdiff = +0,518 m`, `median_top_p95 = +0,537 m`; `Cyclist` `n=59` có `median_gdiff = +0,555 m`, `median_top_p95 = +0,601 m`; `135/192` box dính cờ `E2`).
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_base` phát cờ `L-Z` cho `lo6`); `ket-qua/audit_log.csv` (P5 kiểm tra CVAT trực tiếp trên `s01f43:p23` và `s03f57:p16` thấy box lơ lửng bỏ sót phần bánh xe); `ket-qua/P5-qc-review.md` (`4/4` xe thật trong mẫu QC gồm `s01f43:p19`, `s01f43:p26`, `s01f56:p19`, `s05f41:p7` đều có đáy box cao hơn mặt đường `+0,42` đến `+0,62 m`, cắt ngang bánh xe ở góc nhìn Side/End).
- **Ví dụ:** `lo6` · `s01f43:p19` (`pp_id=996`, `Car`, bay cao `+0,52–0,56 m`), `s01f43:p23` (`pp_id=99`, `Cyclist`, bay cao `+0,55 m`), `s03f57:p16` (`pp_id=261`, `Car`, bay cao `+0,53 m`), `s05f41:p7` (`pp_id=500`, `Car`, bay cao `+0,50–0,57 m`).
- **Tác động:** Ảnh hưởng toàn bộ `192` box thuộc cả 3 class (`Car`, `Cyclist`, `Pedestrian`). Nếu `Release` bản gốc không sửa, model train trên nhãn này sẽ dự đoán sai cao độ 3D, cắt mất phần bánh xe và làm tụt mạnh 3D IoU.
- **Đề nghị:** Đội model/pipeline kiểm tra lại hằng số chiều cao lắp đặt LiDAR hoặc bước chuyển trục `z` (ground offset) khi xuất pre-label cho `lo6`; thêm kiểm tra tự động `median(base - ground_z)` và `median(top - p95)` trước khi xuất lô.
- **Đã làm:** Nhóm đã chạy `fix_lot.py --dz -0.45` trên toàn bộ `192` box ra `ket-qua/lo6_fixed.json`. Sau sửa: `median_gdiff_car` giảm `+0,518 → +0,068 m`, `median_gdiff_cyclist` giảm `+0,555 → +0,105 m`, cờ `E2` giảm `135 → 73`, cả 4 xe QC + 2 box audit đều chạm đất (`-0,02` đến `+0,17 m`) và `batch_report_sau_sua.json` chuyển về `L-NONE`.
