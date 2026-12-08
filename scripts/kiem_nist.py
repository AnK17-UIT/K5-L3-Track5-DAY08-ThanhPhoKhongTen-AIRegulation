#!/usr/bin/env python3
"""Chu trình 3: xếp tám hoạt động vào bốn chức năng của NIST AI RMF.

Đọc ngay-08/nist.csv (ma, chuc_nang, ly_do). chuc_nang: GOVERN, MAP, MEASURE, MANAGE.
Cách dùng: python3 scripts/kiem_nist.py [--file ĐƯỜNG_DẪN]"""
import argparse
import sys
from collections import Counter

from _chung import NIST, Bao, doc, trong, utf8


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="ngay-08/nist.csv")
    a = ap.parse_args()
    b = Bao()
    try:
        ds = {r.get("ma", ""): r for r in doc(a.file)}
    except FileNotFoundError:
        print(f"✗ không thấy {a.file}"); return 1
    dem = Counter()
    for t in doc("du-lieu/hoat-dong-nist.csv"):
        m = t["ma"]
        r = ds.get(m)
        if not r:
            b.x(f"thiếu dòng {m}"); continue
        c = r.get("chuc_nang", "")
        if c not in NIST:
            b.x(f"{m}: chuc_nang phải là GOVERN, MAP, MEASURE hoặc MANAGE"); continue
        if trong(r.get("ly_do")):
            b.x(f"{m}: chưa ghi ly_do")
        dem[c] += 1
        print(f"  {m} {c:<8} {t['hoat_dong']}")
    print("\n" + " · ".join(f"{k}: {dem[k]}" for k in ("GOVERN", "MAP", "MEASURE", "MANAGE")))
    trong_cn = [k for k in ("GOVERN", "MAP", "MEASURE", "MANAGE") if not dem[k]]
    if trong_cn and sum(dem.values()) == 8:
        b.w(f"không hoạt động nào thuộc {', '.join(trong_cn)}: cả bốn chức năng đều cần có việc")
    return b.ket("nist.csv")


if __name__ == "__main__":
    sys.exit(main())
