# QC tự động lô 1

Nhóm T018 · lo1 · Job CVAT #48 · 11 box trong mẫu QC hiện hành.

Đã đọc lại 190 box trong 6 frame từ CVAT. Các box lưu trên job khớp với lo1_fixed.json. Trong 11 box đem đo, **10 box có cờ cần xem lại**.

| Frame | Box | pp_id | ServerID | Class | Điểm trong box | Đáy trừ mặt đất (m) | Lệch tâm ngang (m) | Cờ |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | --- |
| s01f59 | p17 | 430 | 9192 | Pedestrian | 41 | +0.464 | +0.086 | E2, E3 |
| s01f59 | p20 | 802 | 9195 | Cyclist | 66 | -0.336 | +0.132 | E2 |
| s03f21 | p6 | 902 | 9222 | Car | 51 | +0.105 | +1.672 | E7 |
| s03f21 | p30 | 414 | 9246 | Pedestrian | 34 | +0.247 | +0.204 | — |
| s03f49 | p24 | 123 | 9270 | Pedestrian | 17 | -0.725 | +0.109 | E2 |
| s03f49 | p29 | 545 | 9275 | Car | 32 | — | +0.863 | E7 |
| s03f49 | p34 | 910 | 9280 | Car | 76 | -0.033 | +0.677 | E7 |
| s03f49 | p44 | 817 | 9290 | Car | 78 | +0.187 | +0.689 | E7 |
| s05f39 | p14 | 734 | 9329 | Car | 15 | -0.590 | +1.677 | E2, E7 |
| s05f39 | p19 | 285 | 9334 | Car | 44 | -0.303 | +1.741 | E2, E7 |
| s05f39 | p24 | 658 | 9339 | Cyclist | 386 | +0.418 | +0.186 | E2 |

Cờ E2 dùng độ lệch đáy so với mặt đất cục bộ vượt 0,30 m. Cờ E3 dùng quy tắc kích thước của nhóm. Cờ E6 dùng ngưỡng dưới 5 điểm. Cờ E7 dùng độ lệch ngang trên 0,30 m so với trung vị điểm trong box, chỉ tính khi có ít nhất 15 điểm. Với Car, LiDAR chỉ thấy một mặt xe có thể làm lệch trung vị điểm. Dấu — ở cột phép đo nghĩa là thiếu dữ kiện cho phép đo đó.

Báo cáo sau sửa đã hết cờ L-XY của lô. Cờ L-Z ở Cyclist còn lại với trung vị lệch đáy 0,452 m. Đề xuất Hold để kiểm độ cao trong góc Side. Hướng, lớp đúng trong cảnh và che khuất cần người xem đối chiếu.

Các cờ trong bảng là kết quả sàng lọc tự động. Lượt xem hình chiếu CVAT cho P2 đã được ghi vào [qc.csv](qc.csv). Có 3 box OK, 5 box E2 và 3 box thiếu góc nhìn đủ rõ để chấm. Lô đã có 8 kết luận QC hợp lệ. Công cụ tổng hợp gợi ý Rework vì 5/8 box có E2. Các box đã chấm có độ lệch theo cả hai hướng, nên cần đối chiếu thêm trước khi nhóm khóa quyết định.
