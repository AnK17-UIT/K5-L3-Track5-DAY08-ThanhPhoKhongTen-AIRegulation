#!/usr/bin/env python3
"""Chu trình 2: ba hệ thống, xếp theo cả EU AI Act và Luật Trí tuệ nhân tạo Việt Nam, kèm nghĩa vụ.

Đọc ngay-08/so-sanh.csv (ma, vai, bac_eu, can_cu_eu, nghia_vu_eu, muc_vn, can_cu_vn, nghia_vu_vn).
Giả sử cả ba hệ thống đều được triển khai ở Việt Nam và EU. Nghĩa vụ ghi bằng mã trong du-lieu/nghia-vu.csv, cách nhau bằng ";".
Cách dùng: python3 scripts/kiem_so_sanh.py [--file ĐƯỜNG_DẪN]"""
import argparse
import re
import sys

from _chung import BAC_EU, CAN_CU_EU, CAN_CU_VN, MUC_VN, VAI, Bao, doc, kiem_nghia_vu, ma_nghia_vu, tach, trong, utf8


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="ngay-08/so-sanh.csv")
    a = ap.parse_args()
    b = Bao()
    try:
        ds = {r.get("ma", ""): r for r in doc(a.file)}
    except FileNotFoundError:
        print(f"✗ không thấy {a.file}"); return 1
    nv = ma_nghia_vu()
    print("Hệ thống · EU · Việt Nam\n")
    for t in doc("du-lieu/he-thong-so-sanh.csv"):
        m = t["ma"]
        r = ds.get(m)
        if not r:
            b.x(f"thiếu dòng {m}"); continue
        o = [c for c in ("vai", "bac_eu", "muc_vn") if trong(r.get(c))]
        if o:
            b.x(f"{m}: còn trống {', '.join(o)}"); continue
        if r["vai"] not in VAI:
            b.x(f"{m}: vai phải là {', '.join(sorted(VAI))}")
        if r["bac_eu"] not in BAC_EU:
            b.x(f"{m}: bac_eu không hợp lệ")
        if r["muc_vn"] not in MUC_VN:
            b.x(f"{m}: muc_vn phải là {', '.join(MUC_VN)}")
        for c, d in (("bac_eu", CAN_CU_EU), ("muc_vn", CAN_CU_VN)):
            cc = "can_cu_eu" if c == "bac_eu" else "can_cu_vn"
            if r[c] in d and not re.search(d[r[c]], r.get(cc, ""), re.I):
                b.w(f"{m}: {c} = {r[c]} nhưng {cc} chưa nhắc căn cứ tương ứng")
        eu, vn = tach(r.get("nghia_vu_eu")), tach(r.get("nghia_vu_vn"))
        if r["bac_eu"] in BAC_EU:
            kiem_nghia_vu(b, m, "EU", r["bac_eu"], r["vai"], eu, nv)
        if r["muc_vn"] in MUC_VN:
            kiem_nghia_vu(b, m, "VN", r["muc_vn"], r["vai"], vn, nv)
        if r["bac_eu"] in ("CAO", "MINH_BACH") and len(eu) < 3 and r["bac_eu"] == "CAO":
            b.w(f"{m}: hệ thống rủi ro cao ở EU mà mới có {len(eu)} nghĩa vụ")
        print(f"  {m} {t['he_thong'][:40]:<40} EU {r['bac_eu']:<10} VN {r['muc_vn']:<10} {len(eu)}+{len(vn)} nghĩa vụ")
    return b.ket("so-sanh.csv")


if __name__ == "__main__":
    sys.exit(main())
