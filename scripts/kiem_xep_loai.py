#!/usr/bin/env python3
"""Capstone Ngày 8: xếp loại rủi ro cho mọi hệ thống AI trong danh mục của nhóm.

Đọc capstone/khung-ai/danh-muc-ai.csv (từ Ngày 7) và capstone/khung-ai/xep-loai-rui-ro.csv
(ma, bac_eu, muc_vn, can_cu, nghia_vu_chinh, owner_tuan_thu, han).
han là tháng hoàn thành nghĩa vụ, dạng YYYY-MM.
Cách dùng: python3 scripts/kiem_xep_loai.py"""
import re
import sys

from _chung import BAC_EU, MUC_VN, Bao, doc, la_custodian, ma_nghia_vu, tach, trong, utf8


def main():
    utf8()
    b = Bao()
    try:
        dm = {r["ma"]: r for r in doc("capstone/khung-ai/danh-muc-ai.csv") if r.get("la_ai") == "CO"}
        xl = {r.get("ma", ""): r for r in doc("capstone/khung-ai/xep-loai-rui-ro.csv")}
    except FileNotFoundError as e:
        print(f"✗ không thấy {e.filename}"); return 1
    nv = ma_nghia_vu()
    cao = 0
    for m, h in dm.items():
        r = xl.get(m)
        if not r:
            b.x(f"{m} ({h.get('he_thong', '')}) có trong danh mục AI nhưng chưa được xếp loại"); continue
        o = [c for c in ("bac_eu", "muc_vn", "can_cu", "owner_tuan_thu", "han") if trong(r.get(c))]
        if o:
            b.x(f"{m}: còn trống {', '.join(o)}"); continue
        if r["bac_eu"] not in BAC_EU:
            b.x(f"{m}: bac_eu không hợp lệ")
        if r["muc_vn"] not in MUC_VN:
            b.x(f"{m}: muc_vn không hợp lệ")
        sai = [c for c in tach(r.get("nghia_vu_chinh")) if c not in nv]
        if sai:
            b.x(f"{m}: mã nghĩa vụ không có: {', '.join(sai)}")
        if (r["bac_eu"] == "CAO" or r["muc_vn"] == "CAO") and not tach(r.get("nghia_vu_chinh")):
            b.x(f"{m}: hệ thống rủi ro cao phải có nghia_vu_chinh")
        if la_custodian(r["owner_tuan_thu"]):
            b.x(f"{m}: owner_tuan_thu “{r['owner_tuan_thu']}” là bên vận hành kỹ thuật")
        if not re.fullmatch(r"20\d\d-(0[1-9]|1[0-2])", r["han"]):
            b.x(f"{m}: han phải có dạng YYYY-MM")
        cao += r["bac_eu"] == "CAO" or r["muc_vn"] == "CAO"
        print(f"  {m} {h.get('he_thong', '')[:34]:<34} EU {r['bac_eu']:<13} VN {r['muc_vn']:<10} hạn {r['han']}")
    print(f"\n{len(dm)} hệ thống AI, {cao} hệ thống rủi ro cao theo ít nhất một luật.")
    return b.ket("xep-loai-rui-ro.csv")


if __name__ == "__main__":
    sys.exit(main())
