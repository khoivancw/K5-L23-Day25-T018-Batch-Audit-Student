# TK-4 · Box ma cố hữu của model PointPillars trên cây xanh, bụi cỏ và rào chắn ven đường (`E6`)

- **Mã:** TK-4
- **Batch:** lo3, lo4, lo5, lo6 (và rải rác ở lo2)
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** Model PointPillars sinh tỉ lệ box ma (`E6`) rất cao trên các cấu trúc tĩnh ven đường (hàng cây, bụi cỏ, bồn hoa, rào chắn công trường, cột tiêu) xuyên suốt mọi lô dùng chung model: trong mẫu QC (`ket-qua/qc.csv`), `E6` xuất hiện `6/11` ở `lo3`, `8/10` ở `lo4`, `5/8` ở `lo5`, `5/9` ở `lo6` (và `2/11` ở `lo2`, ngoài `14` box ma P3 đã xóa tay trên `lo2`).
- **Bằng chứng:** `ket-qua/qc.csv` (26 dòng gắn mã `E6` mức `chinh` do `P4` và `P5` xác nhận qua đối chiếu ảnh `Cam01/Cam05/Cam06/Cam07/Cam08/Cam09` và hình thái cụm điểm LiDAR); `ket-qua/audit_log.csv` (`P4` xác nhận `lo4 s03f52:p4` `pp_id=702` có `203` điểm LiDAR nhưng trên `Cam08` là hàng cây sau rào chắn; `P5` xác nhận `lo5 s02f33:p9`, `lo5 s01f18:p9`, `lo6 s02f34:p7` là hàng cây/khoảng trống; `P3` xóa `14` box ma trên bụi cây/tường ở `lo2`).
- **Ví dụ:** `lo4 s03f52:p4` (`pp_id=702`, `Car`, `203` điểm trên bụi cây sau rào), `lo3 s01f33:p21` (`pp_id=624`, `Car`, `311` điểm trên tán cây dải phân cách), `lo5 s04f13:p6` (`pp_id=625`, `Car`, tấm chắn công trường), `lo6 s03f57:p11` (`pp_id=94`, `Car`, dải cây thấp).
- **Tác động:** Dù không phải lỗi cài đặt riêng từng lô (xuất hiện đồng đều trên mọi lô cùng model), lượng box ma chứa nhiều điểm LiDAR (`20–1.200` điểm từ tán cây/rào) khiến luật lọc ít điểm (`< 5` điểm) bỏ sót và tốn nhiều công xóa thủ công (`0,3` công/box) nếu người gán phải tự dọn toàn bộ.
- **Đề nghị:** Đội model bổ sung hard-negative mining cho vật tĩnh ven đường (cây xanh, bồn hoa, rào công trường) vào tập huấn luyện PointPillars, nâng ngưỡng lọc `pp_score` (hiện có `20–25` box/lô có `pp_score < 0,30`), hoặc kết hợp kiểm tra phân loại nền bằng camera/bản đồ vùng chạy xe (*drivable area*) trước khi xuất pre-label.
- **Đã làm:** Nhóm đã ghi nhận đây là lỗi cố hữu của model (không chọn `Rework` oan chỉ vì lỗi chung của model), xóa thủ công `14` box ma ở `lo2_fixed.json` và `30` box nhiễu ở `lo1_fixed.json`, đồng thời báo cáo đầy đủ trong `model_defect_report.md` để đội model xử lý ở phiên bản kế tiếp.
