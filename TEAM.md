# TEAM · Day 25

- Mã nhóm: T018
- Lớp: BuildPhaseA

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603290 | Lê Văn Khởi | P1 | Lead & tài liệu: toàn bộ file `.md` (`audit_plan`, `prelabel_report`, `model_defect_report`, `TK-*`, `decision`, `group_report`), `diagnosis.json`, slide, `labkit` & Git |
| 2A202603219 | Hoàng Quốc Mạnh | P2 | Code & máy chung: `batch_checks.py`, `fix_lot.py`, `qc_sample.py`, soi/check chéo T4 (giữ `lo1` + đủ 6 lô) |
| 2A202603197 | Nguyễn Mạnh Dũng | P3 | T1 (10 box Day 24), giữ sổ `audit_log.csv` & `fix_log.csv`, soi/check chéo T4 (giữ `lo2`) |
| 2A202603268 | Vũ Hoàng Nam | P4 | Label/soi/check chéo T4 (giữ `lo3`, `lo4`) + 1/2 QC (30 box: `lo1–lo3`) |
| 2A202603269 | Vũ Tiến Vinh | P5 | Label/soi/check chéo T4 (giữ `lo5`, `lo6`) + 1/2 QC (30 box: `lo4–lo6`) |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, báo cáo `.md`, mã lỗi, luật quyết định, nguyên nhân gốc, Git/`labkit` | P1 · Lê Văn Khởi |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` (máy chung đủ 6 lô) | P2 · Hoàng Quốc Mạnh |
| Phụ trách nhật ký & T1: `audit_log.csv`, `fix_log.csv`, ngân sách, T1 Day 24 | P3 · Nguyễn Mạnh Dũng |
| Phụ trách QC & Label: 60 box `qc.csv` (chia đôi 30/30) + giữ 4 lô `lo3–lo6` | P4 · Vũ Hoàng Nam & P5 · Vũ Tiến Vinh |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
