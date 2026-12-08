#!/usr/bin/env python3
"""Chu trình 1: xếp sáu tình huống vào bậc của EU AI Act.

Đọc ngay-08/bac-eu.csv (ma, bac_eu, can_cu). Bậc: CAM, CAO, MINH_BACH, TOI_THIEU.
Căn cứ phải nhắc điều luật: CAM → Điều 5; CAO → Phụ lục III (hoặc I) hay Điều 6; MINH_BACH → Điều 50.
Cách dùng: python3 scripts/kiem_bac_eu.py [--file ĐƯỜNG_DẪN]"""
import argparse
import re
import sys
from collections import Counter

from _chung import BAC_EU, CAN_CU_EU, Bao, doc, trong, utf8


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="ngay-08/bac-eu.csv")
    a = ap.parse_args()
    b = Bao()
    try:
        ds = {r.get("ma", ""): r for r in doc(a.file)}
    except FileNotFoundError:
        print(f"✗ không thấy {a.file}"); return 1
    goc = doc("du-lieu/tinh-huong-eu.csv")
    dem = Counter()
    print("Tình huống · bậc EU · căn cứ\n")
    for t in goc:
        m = t["ma"]
        r = ds.get(m)
        if not r:
            b.x(f"thiếu dòng {m}"); continue
        bac = r.get("bac_eu", "")
        if trong(bac):
            b.x(f"{m}: chưa chọn bac_eu")
        elif bac not in BAC_EU or bac == "NGOAI_PHAM_VI":
            b.x(f"{m}: bac_eu phải là CAM, CAO, MINH_BACH hoặc TOI_THIEU")
        elif trong(r.get("can_cu")) and bac != "TOI_THIEU":
            b.x(f"{m}: chưa ghi can_cu")
        elif bac in CAN_CU_EU and not re.search(CAN_CU_EU[bac], r.get("can_cu", ""), re.I):
            b.w(f"{m}: bậc {bac} nhưng căn cứ chưa nhắc điều luật tương ứng")
        dem[bac] += 1
        print(f"  {m} {t['tinh_huong'][:62]:<62} {bac or '·':<10} {r.get('can_cu', '')[:40]}")
    print("\n" + " · ".join(f"{k}: {dem[k]}" for k in ("CAM", "CAO", "MINH_BACH", "TOI_THIEU")))
    return b.ket("bac-eu.csv")


if __name__ == "__main__":
    sys.exit(main())
