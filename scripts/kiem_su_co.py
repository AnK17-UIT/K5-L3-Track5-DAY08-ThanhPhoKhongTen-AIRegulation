#!/usr/bin/env python3
"""Mở rộng (tùy chọn): xếp bốn thẻ sự cố theo Điều 73 EU AI Act.

Đọc ngay-08/su-co.csv (ma, su_co_nghiem_trong, ai_bao_cao, han_ngay, can_cu, ghi_chu).
su_co_nghiem_trong: CO, KHONG hoặc NGOAI_PHAM_VI (Điều 73 không áp dụng).
han_ngay: số ngày tối đa để báo cáo; theo Điều 73 chỉ có 15, 10 hoặc 2.
Script chỉ kiểm hình thức; không cho biết đáp án.
Cách dùng: python3 scripts/kiem_su_co.py [--file ĐƯỜNG_DẪN]"""
import argparse
import re
import sys

from _chung import Bao, doc, trong, utf8

LOAI = {"CO", "KHONG", "NGOAI_PHAM_VI"}
HAN_HOP_LE = {"15", "10", "2"}


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="ngay-08/su-co.csv")
    a = ap.parse_args()
    b = Bao()
    try:
        ds = {r.get("ma", ""): r for r in doc(a.file)}
    except FileNotFoundError:
        print(f"✗ không thấy {a.file}")
        return 1
    print("Thẻ sự cố · nghiêm trọng? · ai báo · hạn (ngày)\n")
    for t in doc("du-lieu/su-co.csv"):
        m = t["ma"]
        r = ds.get(m)
        if not r:
            b.x(f"thiếu dòng {m}")
            continue
        loai, han, ai = r.get("su_co_nghiem_trong", ""), r.get("han_ngay", ""), r.get("ai_bao_cao", "")
        if trong(loai):
            b.x(f"{m}: chưa chọn su_co_nghiem_trong")
        elif loai not in LOAI:
            b.x(f"{m}: su_co_nghiem_trong phải là CO, KHONG hoặc NGOAI_PHAM_VI")
        if trong(r.get("can_cu")):
            b.x(f"{m}: chưa ghi can_cu")
        if loai == "CO":
            if han not in HAN_HOP_LE:
                b.x(f"{m}: sự cố nghiêm trọng thì han_ngay phải là 15, 10 hoặc 2 (Điều 73)")
            if trong(ai):
                b.x(f"{m}: chưa ghi ai_bao_cao")
            if not re.search(r"Điều\s*73", r.get("can_cu", ""), re.I):
                b.w(f"{m}: sự cố nghiêm trọng nhưng căn cứ chưa nhắc Điều 73")
        elif loai in ("KHONG", "NGOAI_PHAM_VI") and han and not trong(han):
            b.w(f"{m}: {loai} mà vẫn ghi han_ngay theo Điều 73; xem lại")
        print(f"  {m} {t['mo_ta'][:58]:<58} {loai or '·':<14} {ai[:22]:<22} {han}")
    return b.ket("su-co.csv")


if __name__ == "__main__":
    sys.exit(main())
