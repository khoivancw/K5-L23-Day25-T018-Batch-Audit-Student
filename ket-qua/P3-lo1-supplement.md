# P3 sửa bổ sung lo1 sau kiểm chéo

Đây là bản sửa bổ sung ban đầu trên nhánh `p3/lo1-post-submit-corrections`, sau đó được đưa vào `main` theo yêu cầu người dùng. Sau QC lại, người dùng yêu cầu cập nhật bản nộp: tag chuẩn lock/submit chốt bản mới; snapshot cũ giữ ở `lock-d25-original` và `submit-d25-original`.

## Nguồn và công việc thực tế

- Đầu vào: `lo1_fixed.json` 190 box của P2 tại `b93671b`, không thay đổi khi nhóm tạo tag nộp.
- P3 yêu cầu sửa trực tiếp vì thấy nhiều box nhận nhầm bụi cây, hoàn thành job79/task66 `D25-T018-lo1-P3-review` trên CVAT local.
- Người làm xác nhận toàn bộ 126 box xóa là box ma/cây cỏ/vật không thuộc class cần gán; 11 box thêm là vật thật bị bỏ sót.
- So sánh annotation đã lưu bằng server ID ổn định. Ánh xạ ID nguồn được kiểm bằng 52 box giữ nguyên tâm và thuộc tính pp_id của toàn bộ box cũ còn lại, không suy diễn từ số UI.
- Bản trước sửa và snapshot API đầy đủ được giữ local. Chỉ công bố nhãn, số liệu và báo cáo; không công bố ảnh, LiDAR hay mật khẩu.

## Kết quả tự tính từ bản lưu

| Frame | Trước | Sau | Xóa | Thêm | Box cũ có chỉnh |
| --- | ---: | ---: | ---: | ---: | ---: |
| s01f29 | 7 | 7 | 0 | 0 | 0 |
| s01f59 | 41 | 17 | 25 | 1 | 6 |
| s03f21 | 30 | 23 | 16 | 9 | 3 |
| s03f49 | 44 | 10 | 34 | 0 | 1 |
| s04f15 | 25 | 12 | 14 | 1 | 2 |
| s05f39 | 43 | 6 | 37 | 0 | 2 |
| Tổng | 190 | 75 | 126 | 11 | 14 |

Trong 14 box cũ chỉnh, có 2 đổi class và 13 thay đổi yaw (11 thay đổi lớn hơn 90 độ), có thể cùng trên một box. Các điều chỉnh hình học được ghi đúng giá trị trong `fix_log.csv`; không suy ra nguyên nhân ảnh từ tọa độ. 151 dòng thao tác bổ sung không đồng nghĩa 151 lượt mở kiểm tra, vì không thu được nhật ký mở từng lần trong đợt sửa toàn job này. Không tự sửa kế hoạch ngân sách hoặc tạo lượt mở giả.

75 box cuối gồm Car59, Truck1, Bus2, Cyclist8, Pedestrian5; đủ 6 frame. 11 box mới được tạo bằng sao chép nên thừa kế pp_id cũ. Đã cấp `pp_id=CVAT-<server ID>` riêng cho từng box mới và để trống điểm model; giữ nguyên class và toàn bộ hình học. Đã đọc lại API xác nhận các trường hình học không đổi do bước chuẩn hóa ID.

Đã xuất bằng `quality_3d.py fetch-job`, kiểm số hữu hạn/kích thước dương và pp_id không trùng trong frame. Tái chạy `batch_checks.py` trên các bản sửa hiện có của nhóm: không lô nào có cờ cấp lô. Đây chỉ là sàng lọc số liệu; không chứng minh mọi vật thể và mọi nhãn đều đúng. Cỡ mẫu Cyclist/Pedestrian lo1 sau sửa lần lượt 8/5 cũng dưới ngưỡng 12 của một số quy tắc.

## QC và bản nộp

Đã thay11 mẫu lo1 bản190 box bằng11 mẫu mới của bản75 box; giữ nguyên49 dòng5 lô khác. Mẫu rút từ population lo1 trong50m bằng `random.Random("T018").sample(pool_lo1,11)` và sắp theo frame/vị trí JSON. P3 trực tiếp kiểm từng mẫu trên job79 và trả lời OK cho cả11; không suy kết quả từ phản hồi gộp hoặc chỉ số tự động. QC hiện60/60 hợp lệ, mỗi lô tối thiểu8.

Hash lo1: `96a81ac3b6ce95b13c62fae6d2be9b1f969e0e71afab36a111300d68c57981bb`. Kết luận Release cho lo1 dựa11/11 OK và hết cờ cả lô, không khẳng định mọi nhãn đều đúng. Đã cập nhật diagnosis, decision, báo cáo nhóm và PDF5 slide cho bản hiện tại. Mốc lock/submit cũ lưu ở tag hậu tố `-original`; tag chuẩn chốt bản mới theo yêu cầu người dùng. Lượt QC mới không tính ngân sách40; chưa tái dựng số lượt mở trong đợt sửa toàn job.
