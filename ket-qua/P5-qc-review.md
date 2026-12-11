# QC P5 · 30 box lo4–lo6

- Người phụ trách: Tiến Vinh , import lên CVAT để QC.
- Mẫu tái lập: `scripts.qc_sample.draw(lot_files(data, ket-qua), "T018", 60, 10)`, lấy 10 box/lô lo4–lo6. Không chọn lại theo mức lỗi. Giữ nguyên các dòng lo1 đã có; mẫu P5 là phần bổ sung, không tuyên bố toàn bộ qc.csv đến từ cùng một lượt draw.
- Phiên bản: lo4 dùng `ket-qua/lo4_fixed.json`; lo5 và lo6 dùng pre-label gốc vì repo chưa có file sửa. `lot_sha256` tính bằng hàm population chính thức, từ JSON frames chuẩn hóa. Đây chưa phải xác nhận lo5/lo6 đã hoàn tất sửa.
- CVAT localhost:8080 từ chối kết nối khi kiểm tra. Không đọc được thay đổi live và không ghi/sửa/xóa annotation.
- Đã xem 30 mẫu bằng Top, Side, End và camera khi có phép chiếu phù hợp. 27 mẫu có mã; 3 mẫu chưa đủ bằng chứng, để trống code/level. Không dùng ít điểm làm bằng chứng duy nhất cho E6; không dùng riêng ground_ring làm ground truth.
- Phép chiếu: `cam_to_velo` đảo để đưa điểm LiDAR sang camera, có K và distortion từ calib.json. Gói khai báo LiDAR KITTI-like; đã so sánh overlay nguyên frame với/không đổi VF→KITTI. Cloud thực tế dùng trực tiếp theo calib.json; phép quay thêm làm lệch đường/rào. Đây là kiểm tra hiệu chuẩn hình học, không có nhãn GT độc lập.
- Mặt đất: so 5th-percentile ring có sẵn với mặt phẳng thấp cục bộ được fit robust. Mặt phẳng vẫn có thể là vỉa hè; kết luận kết hợp hình thái điểm và camera. Không suy ra occluded chỉ từ ít điểm.
- Mức độ: E2/E6 được ghi `chinh` khi làm sai nội dung/hình học nhãn; E8 ghi `nhe`.
- Ảnh/crop/LiDAR chỉ lưu local/p5_qc; không đưa lên Git. Báo cáo này chỉ chứa số liệu và văn bản.

| Lô | OK | E2 | E6 | E8 | Chưa chốt |
|---|---:|---:|---:|---:|---:|
| lo4 | 1 | 1 | 8 | 0 | 0 |
| lo5 | 2 | 0 | 5 | 1 | 2 |
| lo6 | 0 | 4 | 5 | 0 | 1 |

## Từng mẫu

| STT | Lô | Frame | Box / pp_id | Class | Mã | Mức | Bằng chứng |
|---:|---|---|---|---|---|---|---|
| 1 | lo4 | s02f06 | p18 / 427 | Car | E6 | chinh | Cam08: box Car trùm hàng rào và cây; không thấy thân xe tương ứng. Các cụm điểm trong box là nền cây/rào, không chỉ dựa vào số điểm. |
| 2 | lo4 | s02f06 | p27 / 777 | Car | E2 | chinh | Side/End: đáy box cao hơn dải điểm mặt đường phẳng khoảng 0,41–0,43 m. Box sát tâm LiDAR; camera không cho góc nhìn độc lập, chưa kết luận thêm về class/yaw. |
| 3 | lo4 | s02f06 | p33 / 772 | Car | E6 | chinh | Cam09: vị trí box nằm trên bụi cây sát lề, giữa các xe ở xa; không thấy xe tại vị trí cuboid. LiDAR có cụm điểm nền cây ở mép box. |
| 4 | lo4 | s02f27 | p13 / 836 | Car | E6 | chinh | Cam06: vị trí Car nằm trong cây xanh ven đường; thấy xe đạp ở thấp hơn cạnh cây nhưng không có ô tô tương ứng với cuboid. Không suy ra E2 chỉ từ ground_ring. |
| 5 | lo4 | s02f27 | p27 / 803 | Car | E6 | chinh | Cam06: cuboid Car nằm dưới bảng thông tin và trong bụi cây/vỉa hè, không thấy ô tô tương ứng. Điểm LiDAR phân bố rời rạc trong vùng nền. |
| 6 | lo4 | s03f52 | p20 / 917 | Car | E6 | chinh | Cam09: cuboid Car trùm hàng cây thấp; Side/End cho thấy bề mặt điểm kéo dài cùng nền, không có thân xe tách biệt. |
| 7 | lo4 | s03f52 | p28 / 989 | Car | E6 | chinh | Cam06: cuboid nằm trên dải cây/bồn cây; các mặt điểm nối liền hàng cây xung quanh, không thấy ô tô tại vị trí box. |
| 8 | lo4 | s03f52 | p34 / 690 | Cyclist | E6 | chinh | Cam08: box Cyclist trùm cụm thân cây sau rào. LiDAR là cột điểm đứng; camera không thấy người đi xe tương ứng. |
| 9 | lo4 | s04f07 | p11 / 858 | Cyclist | E6 | chinh | Cam07: box Cyclist trùm thân cây trên dải xanh sau rào; không thấy người/xe đạp tương ứng. |
| 10 | lo4 | s05f09 | p17 / 915 | Car | OK |  | Cam09 có xe màu đỏ/đậm tương ứng. Top/Side/End: phần thân quan sát được nằm trong box; đáy gần mặt đường cục bộ, không thấy lỗi rõ vượt ngưỡng trên các góc đã xem. |
| 11 | lo5 | s01f18 | p6 / 49 | Car | OK |  | Cam09 có ô tô đúng vị trí. Các điểm mặt xe quan sát được nằm trong box; đáy cách mặt đất cục bộ khoảng 0,08–0,14 m. Không thấy lỗi rõ ở Top/Side/End. |
| 12 | lo5 | s01f18 | p10 / 686 | Car | E6 | chinh | Cam06: vị trí cuboid nằm trong bồn cây/cây thấp cạnh rào; không có ô tô tương ứng. Chỉ có 1 điểm trong box, kết luận có thêm bằng chứng camera. |
| 13 | lo5 | s01f40 | p8 / 342 | Car | E8 | nhe | Cam01: xe phía trước che vùng của xe xa được chọn. Có 62 điểm trả về gần hơn trong nón tia tới tâm mẫu (trung vị khoảng 22,1 m so với mẫu 36,5 m), có Car nguồn p35 ở 23,6 m cùng hướng. Thuộc tính occluded đang false; không kết luận E6 do ít điểm. |
| 14 | lo5 | s01f40 | p9 / 676 | Car | E6 | chinh | Cam07: cuboid Car nằm trên bồn cây sát lề, trước người đi bộ; không thấy ô tô ở vị trí box. Điểm bên trong tạo bề mặt cây/nền, không phải thân xe. |
| 15 | lo5 | s01f40 | p19 / 529 | Car | CHƯA CHỐT |  | CHƯA CHỐT: Cam06 bị ô tô trắng rất gần che vị trí chiếu của box ở xa hơn; không đủ tách vật được gán. Side có điểm vượt mép trên nhưng chưa phân biệt thân vật với nền. Cần kiểm thêm góc/độ sâu trước khi ghi E3/E6/E8. |
| 16 | lo5 | s02f33 | p12 / 468 | Car | OK |  | Cam09 có xe trắng tương ứng; Top/Side/End có mặt thân xe trong box. ground_ring báo +0,332 m nhưng mặt đường cục bộ cho khoảng +0,120 m; không dùng riêng cảnh báo ring để kết luận E2. |
| 17 | lo5 | s04f13 | p6 / 625 | Car | E6 | chinh | Cam07: cuboid Car trùm tấm chắn công trường và rào đường. LiDAR tạo các mặt phẳng rào, không có ô tô tương ứng. |
| 18 | lo5 | s04f13 | p13 / 351 | Car | CHƯA CHỐT |  | CHƯA CHỐT: box sát tâm LiDAR, chỉ có các dải điểm gần xe thu dữ liệu; không có phép chiếu camera ổn định. Chưa đủ bằng chứng kiểm tra class/yaw/bao trọn vật; không tự gán OK. |
| 19 | lo5 | s04f13 | p23 / 317 | Cyclist | E6 | chinh | Cam05: box Cyclist trùm thanh/cột rào phân làn; không có người đi xe tương ứng. LiDAR là bề mặt rào thẳng và kéo dài. |
| 20 | lo5 | s04f58 | p17 / 896 | Car | E6 | chinh | Cam06: box Car trùm rào và bảng chắn công trường; điểm trong box nối tiếp mặt phẳng rào xung quanh, không có ô tô tại vị trí. |
| 21 | lo6 | s01f43 | p19 / 996 | Car | E2 | chinh | Cam05 có sedan màu xanh tương ứng. Side/End: đáy box cắt phần dưới thân/bánh, cao hơn mặt đường cục bộ khoảng 0,52–0,56 m; phần đỉnh còn thừa phía trên xe. |
| 22 | lo6 | s01f43 | p26 / 424 | Car | E2 | chinh | Cam09 có xe phía sau tương ứng. Side/End: còn điểm thân xe dưới đáy cuboid; đáy cao hơn mặt đất cục bộ khoảng 0,51–0,62 m. Kiểm camera có giới hạn do khoảng cách/xe phía trước. |
| 23 | lo6 | s01f56 | p19 / 87 | Car | E2 | chinh | Side/End: đáy cao hơn dải mặt đường cục bộ khoảng 0,42–0,43 m và cắt phần thấp của vật. Cam09 bị xe trắng gần che phần lớn mục tiêu; chưa kết luận thêm class/yaw/E8 từ hình chiếu này. |
| 24 | lo6 | s01f56 | p21 / 462 | Car | CHƯA CHỐT |  | CHƯA CHỐT: chỉ 12 điểm trong cuboid; vị trí chiếu Cam01 ở cụm xe/người tại giao lộ. Chưa đủ phân biệt ô tô bị che với box ma/sai class. Ring và plane gợi ý nâng cao +0,46 m nhưng chưa đủ xác nhận E2 cho vật này. |
| 25 | lo6 | s03f57 | p10 / 507 | Cyclist | E6 | chinh | Cam08: box Cyclist nằm trên thân/cụm cây phía sau rào, không thấy người đi xe. Cột điểm LiDAR phù hợp cây; không kết luận L-Z từ độ cao của box ma. |
| 26 | lo6 | s03f57 | p11 / 94 | Car | E6 | chinh | Cam06: box Car nằm trên dải cây thấp, không thấy ô tô tương ứng. Điểm LiDAR rời rạc nối với nền cây, không thành thân xe. |
| 27 | lo6 | s03f57 | p15 / 971 | Car | E6 | chinh | Cam06: cuboid Car nằm trong cây xanh và vùng trống phía trên bồn cây; không thấy ô tô tương ứng, chỉ có 1 điểm trong box. |
| 28 | lo6 | s03f57 | p25 / 91 | Car | E6 | chinh | Cam07: cuboid Car nằm trong cây/dải xanh phía sau rào trắng, không có ô tô tương ứng. Điểm ít và rời rạc ở các mặt nền. |
| 29 | lo6 | s03f57 | p28 / 758 | Car | E6 | chinh | Cam06: cuboid Car trùm bụi cây và mặt bồn cây kéo dài; không thấy ô tô tại vị trí box. |
| 30 | lo6 | s05f41 | p7 / 500 | Car | E2 | chinh | Cam07 có SUV trắng tương ứng. Side/End: đáy box cắt phần dưới xe/bánh và còn thừa đỉnh; cao hơn mặt đường cục bộ khoảng 0,50–0,57 m. |

## Bước xử lý

- Chưa chốt: lo5 s01f40 p19 / pp_id 529; lo5 s04f13 p13 / pp_id 351; lo6 s01f56 p21 / pp_id 462. Cần thêm góc/quan sát trên CVAT, không tự gán OK.
- lo6: 4 mẫu xe có E2 là bằng chứng bổ sung cho cảnh báo L-Z hiện có; cần sửa/kiểm chứng rồi rút lại QC nếu hình học nguồn thay đổi.
- E6 xuất hiện ở cả lo4/lo5/lo6: ghi thành vấn đề false-positive nền cây/rào của model. Không suy ra riêng một lô bị lỗi hệ thống hoặc tự chọn Rework chỉ từ tỉ lệ E6 mẫu nhỏ.
- Không kết luận thiếu Bus từ mẫu 30 box có sẵn. Tìm E5 cần rà ảnh toàn frame với định vị vật và đối chiếu tất cả nhãn.
- Giữ nguyên lot_sha256; nếu sửa hình học nguồn sau lượt này thì các dòng tương ứng phải được lấy mẫu/kiểm lại trên phiên bản mới. QC T6 tách khỏi 40 lượt audit T4.
