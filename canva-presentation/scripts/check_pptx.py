#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra file .pptx sau khi xuất bằng slidep.

Dùng: python check_pptx.py <file.pptx>
Báo: số slide, cỡ chữ nhỏ nhất/lớn nhất (pt), font dùng, số run chữ < 24 pt.
Mã thoát 0 nếu đạt, 1 nếu có chữ < 24 pt hoặc dùng font CJK cho chữ Việt.
"""
import re
import sys
import zipfile
from collections import Counter

MIN_PT = 24.0
CJK_FONTS = ("yahei", "腾讯", "方正", "黑体", "书宋", "楷体", "仿宋", "隶书", "雅意", "等线", "小标宋")


def main(path: str) -> int:
    z = zipfile.ZipFile(path)
    slides = sorted(
        n for n in z.namelist()
        if re.match(r"ppt/slides/slide\d+\.xml$", n)
    )
    if not slides:
        print("KHÔNG có slide nào trong file.")
        return 1

    all_sz, fonts = [], Counter()
    below = 0
    per_slide = []
    for n in slides:
        x = z.read(n).decode("utf-8", errors="ignore")
        sz = [int(v) for v in re.findall(r'sz="(\d+)"', x)]
        fonts.update(re.findall(r'<a:latin typeface="([^"]+)"', x))
        all_sz += sz
        b = sum(1 for v in sz if v < MIN_PT * 100)
        below += b
        per_slide.append((n, len(sz), min(sz) / 100 if sz else None, b))

    print(f"file      : {path}")
    print(f"so slide  : {len(slides)}")
    print(f"co chu    : min {min(all_sz)/100 if all_sz else 0:.1f} pt | max {max(all_sz)/100 if all_sz else 0:.1f} pt")
    print(f"run < 24pt: {below}")
    print(f"font      : {', '.join(f'{k} ({v})' for k, v in fonts.most_common())}")

    cjk = [f for f in fonts if any(k in f.lower() for k in CJK_FONTS)]
    if cjk:
        print(f"CANH BAO  : co font CJK ({', '.join(cjk)}) - kiem tra lai neu la chu tieng Viet.")

    bad = [(n, m, b) for n, m, mn, b in per_slide if b]
    for n, cnt, b in bad:
        print(f"  - {n}: {b}/{cnt} run duoi 24 pt")

    if below or cjk:
        print("KET QUA   : KHONG DAT")
        return 1
    print("KET QUA   : DAT")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if len(sys.argv) < 2:
        print("Dung: python check_pptx.py <file.pptx>")
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
