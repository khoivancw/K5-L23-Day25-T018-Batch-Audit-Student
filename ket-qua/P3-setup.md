> Ghi chú bàn giao lịch sử lo2. Hiện nhóm đã có T1; P3 sửa bổ sung lo1 và kiểm QC lại11/11 OK. Xem P3-lo1-supplement.md, decision.md và báo cáo nhóm cho trạng thái hiện tại.

# Bàn giao P3 — lo2

- T018 / BuildPhaseA; tài khoản `manhdung28`; task64/job77: http://localhost:8080/tasks/64/jobs/77.
- `lo2_fixed.json`: 6 frame, 132 box; nguồn145. Xóa14, thêm1 Car, đổi4 Truck→Car, 7 thay đổi yaw>90°, cùng chỉnh nhẹ hình học. Đã đọc lại API và xuất bằng công cụ gốc.
- Người dùng xác nhận kiểm ngay trong lúc gán/sửa. Các số `UI:n` trong audit giữ theo lời báo; chưa ánh xạ một-một mọi UI ID sang nguồn. Fix log có vị trí nguồn và ID lưu thực.
- Chuẩn hóa roll/pitch 2 shape về0, giữ yaw/tâm/kích thước/class; có sao lưu local. Chưa kiểm trực quan sau riêng bước này.
- Báo cáo sau sửa dùng lo2 local và lo3/lo4 của nhóm: lo2/lo3/lo4/lo5 L-NONE, lo1 L-XY, lo6 L-Z.
- Nhật ký ghi23 lượt, vượt phân bổ lo2 ban đầu8 lượt. P1 cần ghi thay đổi và tổng hợp toàn nhóm trong40 lượt; không tự kết luận số còn lại toàn nhóm.
- T1 thiếu frame/CSV v1 được chỉ định; chưa đủ ID hai box độc lập xác minh sau sửa; chưa chốt QC ngẫu nhiên T6, decision/diagnosis, tag hoặc LMS.
- Python riêng SDK2.83, NumPy2.2.6; pip check đạt. CVAT2.82 chưa đạt ngưỡng2.83 của đề; nạp/đọc/xuất đã chạy thực tế, không hạ ngưỡng kiểm trong code.
- Không đưa ảnh, LiDAR, gói dữ liệu hay mật khẩu lên Git.

Chi tiết: `report/team/202603197_NguyenManhDung.md`.
