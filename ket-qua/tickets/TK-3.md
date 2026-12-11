# TK-3 · Lỗi đảo ngược hướng `180°` class `Cyclist` ở `lo3` (`L-YAW`)

- **Mã:** TK-3
- **Batch:** lo3
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** Toàn bộ `38` box `Cyclist` trong `lo3` bị xoay ngược `180°` (`+π` rad): `7/17` (`41,2%`) `Cyclist` trong bán kính `8 m` quanh `Car` quay ngược `> 135°` và chỉ `3/17` cùng chiều (`opp_among_aligned = 70,0%`, cao nhất trong 6 lô).
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_yaw` phát cờ `L-YAW` cho `lo3`); `ket-qua/audit_log.csv` (P4 xác minh trên ảnh `Cam01` ở 2 frame riêng biệt sau xoay `+180°` cho `s01f33:p9` và `s03f14:p17`); `ket-qua/qc.csv` (`2/2` mẫu `Cyclist` trong QC `lo3` là `s01f33:p23` và `s04f59:p14` đều đạt `OK` đúng đầu xe sau sửa).
- **Ví dụ:** `lo3` · `s03f14:p17` (`pp_id=101`, `Cyclist`, người đạp xe áo vàng trên `Cam01`: lệch yaw so với `Car` gần nhất giảm từ `177,1° → 2,9°`), `s01f33:p9` (`pp_id=861`, `Cyclist`, lệch yaw giảm `124,8° → 55,2°`), `s01f33:p23` (`pp_id=802`, `Cyclist`, xác nhận `OK` sau sửa trong QC).
- **Tác động:** Toàn bộ `38` box `Cyclist` bị ngược đầu–đuôi. Nếu `Release` bản gốc, bài toán dự đoán quỹ đạo/vận tốc xe máy–xe đạp của hệ thống tự lái sẽ ước lượng sai hoàn toàn chiều di chuyển.
- **Đề nghị:** Đội model/pipeline kiểm tra lại hàm chuyển đổi góc `yaw` từ hệ KITTI sang VF (`yaw_vf = yaw_kitti - π/2` hay cộng bù `π`) riêng cho nhánh `Cyclist` ở `lo3`; kiểm tra thêm cả lỗi `E1` ngược hướng lẻ trên `Car` ở xa (như `lo3 s04f59:p18` ở `35,6 m`).
- **Đã làm:** Nhóm đã chạy `fix_lot.py --class Cyclist --dyaw 3.14159` trên `38` box `Cyclist` ra `ket-qua/lo3_fixed.json`. Sau sửa: `opp_rate` giảm từ `0,412` (`7/17`) xuống `0,176` (`3/17`), `opp_among_aligned` giảm `0,700 → 0,300`, `2/2` box xác minh + `2/2` box QC `Cyclist` đạt `OK` và `batch_report_sau_sua.json` chuyển về `L-NONE`.
