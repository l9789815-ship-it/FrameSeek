"""帧寻：从逐帧检测框数生成优先复核区间，帧号从 0 开始。"""
import csv
from pathlib import Path

SAMPLES = {
    "sparse": [int(ch) for ch in "0000000000000000111000000011000000000000011111111111100000101000000010000001111000111111101000000101000010000001000011001000000000000110100000000000110110000000100"],
    "dense": [30,30,29,29,28,27,27,27,28,31,29,27,27,27,28,27,29,29,30,30,29,27,27,29,26,27,27,27,29,29,27,27,26,27,26,23,23,23,23,23,25,26,26,26,25,25,23,25,25,25,26,25,23,23,23,24,24,25,26,24,25,25],
}


def intervals(counts):
    """生成 (起点, 终点, 帧数, 框数)，包括区间两端，空帧隔开不同区间。"""
    start = None
    boxes = 0
    for index, n in enumerate(counts):
        if type(n) is not int or n < 0:
            raise ValueError(f"第 {index} 帧的检测框计数无效")
        if n:
            if start is None:
                start = index
            boxes += n
        elif start is not None:
            yield start, index - 1, index - start, boxes
            start, boxes = None, 0
    if start is not None:
        yield start, index, index - start + 1, boxes


def export(name, counts, folder):
    rows = list(intervals(counts))
    with (folder / f"{name}.csv").open("w", encoding="utf-8-sig", newline="") as fp:
        writer = csv.writer(fp)
        writer.writerow(["起始帧", "结束帧", "命中帧数", "检测框数"])
        writer.writerows(rows)
    print(f"{name}: {len(counts)} 帧，{sum(r[2] for r in rows)} 帧命中，"
          f"{sum(counts):,} 个框，{len(rows)} 个区间")


if __name__ == "__main__":
    for name, counts in SAMPLES.items():
        export(name, counts, Path.cwd())
