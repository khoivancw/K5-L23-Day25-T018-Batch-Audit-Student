# TK-2 · Lỗi thu nhỏ kích thước hàng loạt class `Car` ở `lo4` (`L-SIZE`, ~0,85×)

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** Toàn bộ `135/135` (`100%`) box `Car` trong `lo4` bị co nhỏ đồng đều khoảng `0,85×` trên cả 3 chiều (`3,540 × 1,486 × 1,274 m`, `0,0%` nằm trong Bảng 4.3, `48` cờ `E3`), trong khi đáy box giữ nguyên và class `Cyclist` (`n=30`, `96,7%` trong Bảng 4.3) vẫn bình thường.
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_size` phát cờ `L-SIZE` riêng cho `Car` ở `lo4`); `ket-qua/audit_log.csv` (P4 mở 2 xe thật `s02f06:p5` `pp_id=976` và `s02f27:p7` `pp_id=739` trên góc nhìn Side/End và `Cam05`, xác nhận cuboid cắt cụt nóc và hai bên sườn xe).
- **Ví dụ:** `lo4` · `s02f06:p5` (`pp_id=976`, `Car`, gốc `4,00 × 1,49 × 1,20 m` chỉ chứa `58` điểm LiDAR → sau scale chứa `202` điểm), `s02f27:p7` (`pp_id=739`, `Car`, gốc `3,98 × 1,50 × 1,27 m` chứa `184` điểm → sau scale chứa `558` điểm).
- **Tác động:** Toàn bộ `135` box `Car` của `lo4` có biên 3D quá nhỏ so với thân xe thật. Nếu `Release` bản gốc, mô hình học sai kích thước chuẩn ô tô và gây nguy hiểm ước lượng khoảng cách an toàn.
- **Đề nghị:** Đội model/pipeline rà soát cấu hình hệ số nhân kích thước (`anchor size` / hậu xử lý `scale`) riêng cho class `Car` khi sinh pre-label lô `lo4`; bật cổng tự động kiểm tỉ lệ box nằm trong Bảng 4.3 theo từng class.
- **Đã làm:** Nhóm đã chạy `fix_lot.py --class Car --scale-l 1.1765 --scale-w 1.1765 --scale-h 1.1765 --keep-base` trên toàn bộ `135` box `Car` ra `ket-qua/lo4_fixed.json`. Sau sửa: trung vị `Car` về `4,165 × 1,749 × 1,499 m`, tỉ lệ trong Bảng 4.3 tăng từ `0,0%` lên `64,4%` (`87/135`), cờ `E3` giảm `48 → 1` và `batch_report_sau_sua.json` chuyển về `L-NONE`.
