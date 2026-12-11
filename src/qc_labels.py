"""Kiểm tra các file label 3D do thành viên xuất.

    python src/qc_labels.py local/P4.csv local/P5.json --out local/label_qc.csv

Đầu vào là snapshot CSV từ quality_3d.py fetch-job hoặc JSON lô Day 25.
Báo cáo ghi lỗi định dạng và các box cần kiểm tra lại. Mã thoát 1 khi có
lỗi định dạng, 0 khi chỉ có cảnh báo hoặc không có phát hiện.
"""

import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.prelabel import FIELDS as SNAPSHOT_FIELDS  # noqa: E402
from src.batch_checks import SIZES, rule_size  # noqa: E402


NUMBERS = ("x", "y", "z", "l", "w", "h", "yaw")
REPORT_FIELDS = ("file", "line", "frame", "box_id", "class", "severity", "code", "detail")


def snapshot_rows(path, report):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        columns = reader.fieldnames or []
        missing = set(SNAPSHOT_FIELDS) - set(columns)
        if missing:
            raise ValueError(f"Thiếu cột snapshot: {', '.join(sorted(missing))}")
        if len(columns) != len(set(columns)):
            raise ValueError("Tên cột snapshot bị trùng")
        for row in reader:
            line = reader.line_num
            if None in row or any(row[name] is None for name in SNAPSHOT_FIELDS):
                report("error", "ROW_FIELDS", "Số cột không khớp với header", line=line)
                continue
            yield line, row, row["id"].strip()


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Khóa JSON bị trùng: {key!r}")
        obj[key] = value
    return obj


def lot_rows(path, report):
    doc = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
    if not isinstance(doc, dict) or not isinstance(doc.get("frames"), dict):
        raise ValueError("JSON lô phải chứa đối tượng frames")
    for frame, boxes in doc["frames"].items():
        if re.fullmatch(r"s[0-9]{2}f[0-9]{2}", frame) is None or not isinstance(boxes, list):
            report("error", "FRAME", "Cần tên frame dạng sSSfII và danh sách box", frame=frame)
            continue
        for index, box in enumerate(boxes, 1):
            box_id = f"p{index}"
            if not isinstance(box, dict):
                report("error", "BOX", "Box phải là đối tượng JSON", frame=frame, box_id=box_id)
                continue
            row = {key: box.get(key) for key in ("x", "y", "z", "yaw", "occluded")}
            row.update(frame=frame, id=box_id, l=box.get("length"), w=box.get("width"), h=box.get("height"))
            row["class"] = box.get("label")
            source_id = box.get("pp_id")
            yield "", row, str(source_id).strip() if source_id is not None else ""


def inspect_file(path, issues):
    def report(severity, code, detail, *, line="", frame="", box_id="", label=""):
        issues.append({"file": str(path), "line": line, "frame": frame, "box_id": box_id,
                       "class": label, "severity": severity, "code": code, "detail": detail})

    count = 0
    seen_ids, seen_geometry = set(), {}
    readers = {".csv": snapshot_rows, ".json": lot_rows}
    try:
        reader = readers.get(path.suffix.lower())
        if reader is None:
            raise ValueError("Cần file snapshot .csv hoặc file lô .json")
        for line, row, source_id in reader(path, report):
            count += 1
            frame, box_id = row["frame"].strip(), row["id"].strip()
            label = row["class"]
            location = dict(line=line, frame=frame, box_id=box_id, label=label)
            if not frame or not box_id:
                report("error", "IDENTITY", "Thiếu frame hoặc ID box", **location)
                continue
            if source_id:
                identity = (frame, source_id)
                if identity in seen_ids:
                    report("error", "DUPLICATE_ID", f"ID {source_id!r} lặp trong cùng frame", **location)
                seen_ids.add(identity)
            known_class = isinstance(label, str) and label in SIZES
            if not known_class:
                report("error", "CLASS", f"Class không hợp lệ: {label!r}", **location)
            occluded = row["occluded"]
            if occluded is not None and str(occluded).strip().lower() not in {"", "0", "1", "true", "false"}:
                report("error", "OCCLUDED", "occluded phải là 0, 1, true hoặc false", **location)

            geometry = {}
            for key in NUMBERS:
                value = row[key]
                try:
                    number = float(value) if not isinstance(value, bool) else math.nan
                except (OverflowError, TypeError, ValueError):
                    number = math.nan
                if not math.isfinite(number) or (key in "lwh" and number <= 0):
                    requirement = "số hữu hạn > 0" if key in "lwh" else "số hữu hạn"
                    report("error", "GEOMETRY", f"{key} cần là {requirement}, hiện là {value!r}", **location)
                else:
                    geometry[key] = number
            if len(geometry) != len(NUMBERS):
                continue
            if known_class and rule_size(dict(geometry, label=label), None):
                size = " × ".join(f"{geometry[key]:g}" for key in "lwh")
                report("warning", "E3", f"Kích thước {size} m ngoài ngưỡng kiểm của {label}", **location)

            geometry_key = (frame, *(geometry[key] for key in NUMBERS[:-1]), geometry["yaw"] % math.tau)
            if geometry_key in seen_geometry:
                first_id = seen_geometry[geometry_key]
                report("warning", "DUPLICATE_BOX", f"Cùng hình học với box {first_id!r} trong frame", **location)
            else:
                seen_geometry[geometry_key] = box_id
    except (OSError, ValueError, csv.Error) as exc:
        report("error", "FILE", str(exc))
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("labels", type=Path, nargs="+", help="các file label cần kiểm")
    parser.add_argument("--out", type=Path, required=True, help="đường dẫn CSV báo cáo mới")
    args = parser.parse_args()

    issues = []
    for path in args.labels:
        first = len(issues)
        boxes = inspect_file(path, issues)
        totals = Counter(issue["severity"] for issue in issues[first:])
        print(f"{path}: {boxes} box, {totals['error']} lỗi, {totals['warning']} cảnh báo")
    try:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=REPORT_FIELDS)
            writer.writeheader()
            writer.writerows(issues)
    except OSError as exc:
        parser.exit(2, f"Không ghi được báo cáo: {exc}\n")
    print(f"Báo cáo QC: {args.out}")
    return int(any(issue["severity"] == "error" for issue in issues))


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
