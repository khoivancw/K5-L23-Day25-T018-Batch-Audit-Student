"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """Median box base vs local ground_z (and REF_BASE) per class with n >= 12.

    For upward shifts (med_gdiff > 0.35), also confirm excess headroom (top - p95 > 0.40 m)
    so sidewalk/curb Cyclists whose outer 4 m ring samples lower street points are not
    falsely flagged as floating.
    """
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 12:
            continue
        med_base = round(statistics.median(base(b) for b in group), 3)
        gdiffs = [base(b) - gz for b in group if (gz := ctx.ground_z(b)) is not None]
        tops = [
            (b["z"] + b["h"] / 2) - float(np.percentile(pts[:, 2], 95))
            for b in group
            if len(pts := ctx.points_in(b)) >= 10
        ]
        evidence[f"median_base_{cls.lower()}"] = med_base
        evidence[f"n_{cls.lower()}"] = len(group)
        if len(gdiffs) >= 10:
            med_gdiff = round(statistics.median(gdiffs), 3)
            evidence[f"median_gdiff_{cls.lower()}"] = med_gdiff
            med_top = round(statistics.median(tops), 3) if len(tops) >= 10 else None
            if med_top is not None:
                evidence[f"median_top_p95_{cls.lower()}"] = med_top
            if med_gdiff < -0.35 or (med_gdiff > 0.35 and (med_top is None or med_top > 0.40)):
                flag = True
                evidence[f"ref_{cls.lower()}"] = ref
        elif abs(med_base - ref) > 0.35:
            flag = True
            evidence[f"ref_{cls.lower()}"] = ref
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """Median l/w/h and Table 4.3 pass rate per class with n >= 12."""
    evidence, flag = {}, False
    for cls, bounds in SIZES.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 12:
            continue
        meds = {k: round(statistics.median(b[k] for b in group), 3) for k in "lwh"}
        inside = sum(
            all(low <= b[k] <= high for k, (low, high) in zip("lwh", bounds))
            for b in group
        )
        rate = round(inside / len(group), 3)
        evidence[f"size_{cls.lower()}"] = [meds["l"], meds["w"], meds["h"]]
        evidence[f"in_table_4_3_{cls.lower()}"] = rate
        evidence[f"n_{cls.lower()}"] = len(group)
        out_of_bounds = sum(
            not (low * 0.95 <= meds[k] <= high * 1.05)
            for k, (low, high) in zip("lwh", bounds)
        )
        if rate < 0.25 or out_of_bounds >= 2:
            flag = True
            evidence[f"flagged_class_{cls.lower()}"] = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    """Median horizontal offset (box center - median LiDAR points inside box).

    Prefer compact symmetric classes (Cyclist) to avoid one-sided LiDAR surface bias on Cars;
    also measure expanded-window centroid offset (+-1.2 m) for Cyclist/Pedestrian.
    """
    evidence, flag = {}, False
    for cls in ("Cyclist", "Car"):
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 12:
            continue
        dxs, dys = [], []
        for b in group:
            pts = ctx.points_in(b)
            if len(pts) >= 5:
                dxs.append(b["x"] - float(np.median(pts[:, 0])))
                dys.append(b["y"] - float(np.median(pts[:, 1])))
        if len(dxs) < 10:
            continue
        mdx = round(statistics.median(dxs), 3)
        mdy = round(statistics.median(dys), 3)
        norm = round(math.hypot(mdx, mdy), 3)
        evidence[f"xy_offset_{cls.lower()}"] = [mdx, mdy]
        evidence[f"xy_norm_{cls.lower()}"] = norm
        evidence[f"n_xy_{cls.lower()}"] = len(dxs)
        if cls == "Cyclist" and norm > 0.25:
            flag = True
            # Expanded-window estimate (+-1.2 m above ground) for better shift magnitude
            edxs, edys = [], []
            for b in lot:
                if b["label"] not in ("Cyclist", "Pedestrian"):
                    continue
                pts = ctx.points(b["frame"])
                gz = ctx.ground_z(b)
                z_lo = (gz + 0.3) if gz is not None else (base(b) + 0.3)
                m = (
                    (np.abs(pts[:, 0] - b["x"]) <= 1.2)
                    & (np.abs(pts[:, 1] - b["y"]) <= 1.2)
                    & (pts[:, 2] >= z_lo)
                    & (pts[:, 2] <= b["z"] + b["h"] / 2 + 0.3)
                )
                sel = pts[m]
                if len(sel) >= 15:
                    edxs.append(b["x"] - float(np.median(sel[:, 0])))
                    edys.append(b["y"] - float(np.median(sel[:, 1])))
            if edxs:
                evidence["expanded_xy_offset_cyc_ped"] = [
                    round(statistics.median(edxs), 3),
                    round(statistics.median(edys), 3),
                ]
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """Fraction of Cyclists oriented > 135 deg opposite to the nearest Car within 8 m."""
    total = opp = same = 0
    for b in lot:
        if b["label"] != "Cyclist":
            continue
        cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
        if not cars:
            continue
        nearest = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
        ang = abs((b["yaw"] - nearest["yaw"] + math.pi) % math.tau - math.pi)
        total += 1
        if ang > math.radians(135):
            opp += 1
        elif ang < math.radians(45):
            same += 1
    opp_rate = round(opp / total, 3) if total else 0.0
    aligned = opp + same
    opp_aligned_rate = round(opp / aligned, 3) if aligned else 0.0
    evidence = {
        "cyclist_near_car_8m": total,
        "opp_gt_135": opp,
        "same_lt_45": same,
        "opp_rate": opp_rate,
        "opp_among_aligned": opp_aligned_rate,
    }
    flag = total >= 10 and opp_rate >= 0.40 and opp_aligned_rate >= 0.60
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
