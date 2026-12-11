# Báo cáo cá nhân Day 25 — Nguyễn Mạnh Dũng

> Trạng thái chốt cuối: lo1 đã sửa còn75 box và QC lại11/11 OK; toàn nhóm60/60 mẫu hợp lệ. Theo yêu cầu người dùng, cập nhật tag chuẩn cho bản mới và giữ mốc trước sửa ở `lock-d25-original`/`submit-d25-original`. Những đoạn tiến độ chưa đủ đầu vào/QC bên dưới là lịch sử, được thay bởi phần chốt cuối.

- MSSV: 2A202603197; vai P3; nhóm T018; lớp BuildPhaseA.
- Thực tế: đọc/tái kiểm số liệu lo4, chuẩn bị mẫu lo3, trực tiếp kiểm và sửa lo2 trên CVAT local. P3 xác nhận đã kiểm chất lượng ngay trong lúc gán/sửa; các nhận xét gửi là bằng chứng trực quan của người làm.
- Bản giao: `ket-qua/lo2_fixed.json`, `audit_log.csv`, `fix_log.csv`, `batch_report_sau_sua.json`.

## Kết quả lo2

Task 64/job77, owner/assignee `manhdung28`: http://localhost:8080/tasks/64/jobs/77. Theo xác nhận của người dùng, nhóm làm trên CVAT local này. Không đưa ảnh/LiDAR lên Git.

Nguồn có 145 box, 6 frame. Bản lưu xuất bằng `quality_3d.py fetch-job` có 132 box, đúng đủ 6 frame. So khớp nguồn/bản lưu theo frame và khoảng cách tâm <1 m: xóa 14 box, thêm 1 Car, đổi 4 Truck→Car, 7 box có thay đổi yaw >90°. Ngoài ra có chỉnh nhẹ tâm/kích thước; chi tiết `fix_log.csv`. Không đồng nhất số hiển thị UI với vị trí JSON.

| Frame | Trước | Sau | Xóa | Thêm |
| --- | ---: | ---: | ---: | ---: |
| s01f05 | 24 | 24 | 1 | 1 |
| s01f44 | 34 | 28 | 6 | 0 |
| s02f22 | 19 | 18 | 1 | 0 |
| s03f33 | 12 | 7 | 5 | 0 |
| s04f12 | 22 | 21 | 1 | 0 |
| s05f28 | 34 | 34 | 0 | 0 |
| Tổng | 145 | 132 | 14 | 1 |

| Frame | Số hiển thị CVAT | Nhận xét của P3 |
| --- | --- | --- |
| s01f05 | 5; 9; vật chưa có box | 5 sai hướng; 9 cỏ nhầm Cyclist; thiếu 1 Car |
| s01f44 | 45, 50; 27, 48; 36; 49 | Cỏ nhầm Cyclist; bụi cây nhầm Car; box thừa; gốc cây nhầm Pedestrian |
| s01f44 | 47; 28, 30, 31 | Truck phải là Car; 3 box sai hướng |
| s02f22 | 66 | Box thừa |
| s03f33 | 78, 80, 81, 84, 88; 87 | 5 box là bụi cây; 87 sai hướng |
| s04f12 | 97; 106; 109; 93 | Tường nhầm Truck; 106 Truck→Car và sai hướng; 109 Truck→Car hướng đúng; 93 Truck→Car và sai hướng |

Đã rút E1 của 109 theo đính chính của P3. Một box có hai mã lỗi vẫn chỉ đếm một lượt mở trong cùng lần kiểm. `UI:n` trong audit là số người làm báo; các nhóm nhiều box cùng lỗi chỉ được đối chiếu theo frame/loại thao tác, chưa có ánh xạ một-một mọi UI ID sang nguồn. Không tự điền class/độ nặng còn thiếu.

## Kiểm bản lưu, định dạng và QC

Đã đọc lại API thực. Xuất lần đầu bị chặn vì roll/pitch khác 0 ở shape 16851 và 16609. Đã sao lưu annotation local, đưa riêng roll/pitch về 0 để phù hợp box đứng, giữ nguyên yaw/class/tâm/kích thước; đọc lại và xuất bằng công cụ gốc thành công. Chưa có kiểm trực quan sau riêng thao tác chuẩn hóa này.

Sau đồng bộ bản lo3/lo4 từ nhóm tại commit `3c9c367`, chạy lại:

```text
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
python scripts/audit_report.py ket-qua/audit_log.csv
python -m labkit --checkpoint audit
```

Lo2/lo3/lo4/lo5 không có cờ cả lô; lo1 còn L-XY, lo6 còn L-Z. Lo2 không có cờ cả lô trước và sau sửa; kết quả này không chứng minh mọi box đúng. P3 bắt được nhiều lỗi lẻ qua kiểm bằng mắt mà script cấp lô không xác nhận được.

P3 đã xác nhận kiểm ngay khi gán/sửa. Chưa có ID hai box khác được mở lại độc lập sau sửa; không tự tạo lượt xác minh. Lượt kiểm đã báo không tự quy thành QC ngẫu nhiên T6 60 box, tối thiểu 8/lô, gắn hash đúng phiên bản. QC T6 do P4/P5 tổng hợp theo TEAM; không tuyên bố hoàn tất T6 hoặc Release chính thức ở đây.

## Ngân sách

Sổ P3 ghi 23 lượt mở được báo trên lo2, gồm 7 E1, 4 E4, 1 E5, 14 E6. Mã lỗi nhiều hơn lượt do một box có thể có hai mã và thiếu box được ghi trong cùng lượt xem frame. Chưa có sổ các thành viên khác và các lượt mở bình thường không được báo, nên không coi đây là kiểm kê đầy đủ toàn nhóm.

Kế hoạch cấp lo2 8 lượt; đã ghi vượt phân bổ 15 lượt. P1 cần ghi thay đổi phân bổ và tổng hợp trong 40 lượt, không sửa ngầm kế hoạch gốc. Không suy ra cả nhóm còn 17 lượt chỉ từ sổ P3.

## Đọc lo4, chuẩn bị lo3

Đã tái tính `batch_rule_size` khớp báo cáo lo4 gốc: 135 Car, trung vị 3,540 × 1,486 × 1,274 m; 0/135 đạt đủ Bảng4.3. Cyclist n=30, 1,901 × 0,684 × 1,769 m; 96,7% đạt bảng. Cảnh báo tập trung Car. Bản nhóm sửa có trung vị Car khoảng 4,16 × 1,75 × 1,50 m, không còn L-SIZE; P3 không tự nhận đã soi ảnh lo4.

Lo3 gốc: 7/17 Cyclist ngược >135° so Car gần nhất, 3/17 cùng chiều <45°. Đã chọn s01f33/pp_id802, s03f45/pp_id957, s03f14/pp_id787; chưa có quan sát trực quan P3 cho 3 mẫu. Task65/job78 local được tạo theo yêu cầu người dùng; bản sửa chính thức lấy từ nhóm, không coi annotation gốc trên task65 là bản sửa.

## T1

Nhóm đã bổ sung T1 trên frame Day24 s04f22: so pre-label với bản v1 có23 giữ,4 sửa,0 xóa,9 thêm; công11 so36 công vẽ mới, tiết kiệm69,4%. Nguồn là báo cáo nhóm `prelabel_report.md`; P3 không tự nhận đã trực tiếp thực hiện10 box T1.

## Exit ticket

1. Lỗi cả lô lặp có hệ thống trên nhiều box/class. Ví dụ lo4 nghi L-SIZE: 135 Car, trung vị 3,540 × 1,486 × 1,274 m, 0/135 đạt bảng. Lo2 không cờ cả lô nhưng có E1/E4/E5/E6; lỗi lẻ không đồng nghĩa lỗi cả lô.
2. Giữ/hoàn tác cần số liệu trước/sau và kiểm box khác. Lo2 145→132 do xóa14, thêm1; đổi4 Truck→Car. Giảm số box không tự chứng minh chất lượng. Đã kiểm API và xuất hợp lệ; kiểm độc lập hai box khác chưa đủ ID để ghi hoàn tất, QC T6 chưa được tổng hợp trong bàn giao này.
3. Nếu chỉ còn7 box đủ điều kiện QC: xem hết, chọn Hold, ghi `qc_shortfall` ở `diagnosis.json`, giải thích ở `decision.md`, giữ Hold đến khi nộp.

## Bàn giao

Push phần P3 để tích hợp; không đặt tag lock/submit hoặc tuyên bố đã nộp LMS. P1 cần xử lý ngân sách, đầu vào T1, tổng hợp QC và quyết định cuối. AI hỗ trợ đọc số liệu nhãn, tái tính và đọc lại API; kiểm bằng mắt dựa phản hồi của người làm, không nhận ảnh/LiDAR VF.

## Bổ sung sau khi nhóm đã nộp — P3 sửa lo1

P3 đã sửa trực tiếp toàn job79/task66 của lo1 và xác nhận các box xóa là vật không thuộc class cần gán, các box thêm là vật thật bị thiếu. So bản190 box của P2 với bản lưu75 box: xóa126, thêm11, chỉnh14 box cũ (2 đổi class, 13 đổi yaw, gồm11 đổi >90 độ). Đã xuất nhãn, chuẩn hóa ID cho11 box mới được sao chép và cập nhật fix_log từ số liệu API.

Bản sửa ban đầu nằm trên nhánh `p3/lo1-post-submit-corrections` vì nhóm đã tạo lock/submit tag trong lúc thực hiện; sau đó tích hợp vào main theo yêu cầu người dùng, giữ nguyên các tag lịch sử. Chi tiết trong `ket-qua/P3-lo1-supplement.md`. QC11 dòng lo1 cũ không khớp hash mới; chưa tự gán kết quả QC cho bản75 box. Các kết luận phiên bản trước trong báo cáo này là lịch sử, không phải phán quyết mới cho lo1.


## Chốt QC lại lo1 trên bản75 box

P3 đã trực tiếp kiểm và xác nhận từng mẫu: s01f29:p7; s01f59:p7,p11,p14; s03f21:p3,p4,p12,p14; s03f49:p4,p9; s04f15:p4. Kết quả11/11 OK, không lỗi chính/nặng, hash `96a81ac3b6ce95b13c62fae6d2be9b1f969e0e71afab36a111300d68c57981bb`. Mẫu mới thay11 dòng P2 cũ không khớp phiên bản;49 dòng lô khác giữ nguyên. TổngQC60/60 hợp lệ, lo1 Release. Các đoạn chưa đủ QC trước đó trong báo cáo là tiến độ lịch sử, được thay bởi kết quả kiểm từng mẫu này.
