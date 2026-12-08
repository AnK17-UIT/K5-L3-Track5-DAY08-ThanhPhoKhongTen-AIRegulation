#!/usr/bin/env python3
"""Lab 8: ma trận nghĩa vụ cho mười hệ thống AI của CaseCo theo EU AI Act và Luật Trí tuệ nhân tạo Việt Nam.

Đọc ngay-08/ma-tran.csv:
  ma, vai_caseco, bac_eu, can_cu_eu, muc_vn, can_cu_vn, nghia_vu_eu, nghia_vu_vn, quyet_dinh, dieu_kien
  vai_caseco: NHA_CUNG_CAP | BEN_TRIEN_KHAI | CA_HAI
  bac_eu: CAM | CAO | MINH_BACH | TOI_THIEU | NGOAI_PHAM_VI     muc_vn: CAO | TRUNG_BINH | THAP | CAM
  nghia_vu_*: mã trong du-lieu/nghia-vu.csv, cách nhau bằng ";"   quyet_dinh: TIEP_TUC | TIEP_TUC_CO_DIEU_KIEN | DUNG
Ghi ket-qua/ma-tran-nghia-vu.md.
Cách dùng: python3 scripts/kiem_ma_tran.py [--file ĐƯỜNG_DẪN]"""
import argparse
import re
import sys
from collections import Counter

from _chung import (BAC_EU, CAN_CU_EU, CAN_CU_VN, GOC, MUC_VN, QUYET_DINH, VAI, Bao, doc, kiem_nghia_vu,
                    ma_nghia_vu, tach, trong, utf8)

THU_TU_EU = {"CAM": 4, "CAO": 3, "MINH_BACH": 2, "TOI_THIEU": 1, "NGOAI_PHAM_VI": 0}
THU_TU_VN = {"CAM": 4, "CAO": 3, "TRUNG_BINH": 2, "THAP": 1}


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="ngay-08/ma-tran.csv")
    a = ap.parse_args()
    b = Bao()
    try:
        ds = {r.get("ma", ""): r for r in doc(a.file)}
    except FileNotFoundError:
        print(f"✗ không thấy {a.file}"); return 1
    nv = ma_nghia_vu()
    the = doc("du-lieu/the-tinh-huong.csv")
    out = ["# Ma trận nghĩa vụ của CaseCo\n",
           "| Mã | Hệ thống | Vai CaseCo | EU | Việt Nam | Nghĩa vụ EU | Nghĩa vụ VN | Quyết định |",
           "|---|---|---|---|---|---|---|---|"]
    dem_eu, dem_vn, lech, n_eu, n_vn, da = Counter(), Counter(), [], 0, 0, 0
    for t in the:
        m = t["ma"]
        r = ds.get(m)
        if not r:
            b.x(f"thiếu dòng {m} ({t['he_thong']})"); continue
        o = [c for c in ("vai_caseco", "bac_eu", "muc_vn", "quyet_dinh") if trong(r.get(c))]
        if len(o) == 4:
            continue  # dòng chưa đụng tới
        if o:
            b.x(f"{m}: còn trống {', '.join(o)}"); continue
        da += 1
        vai, eu, vn, qd = r["vai_caseco"], r["bac_eu"], r["muc_vn"], r["quyet_dinh"]
        if vai not in VAI:
            b.x(f"{m}: vai_caseco phải là {', '.join(sorted(VAI))}")
        if eu not in BAC_EU:
            b.x(f"{m}: bac_eu phải là {', '.join(BAC_EU)}"); continue
        if vn not in MUC_VN:
            b.x(f"{m}: muc_vn phải là {', '.join(MUC_VN)}"); continue
        if qd not in QUYET_DINH:
            b.x(f"{m}: quyet_dinh phải là {', '.join(sorted(QUYET_DINH))}")
        if eu != "NGOAI_PHAM_VI" and eu != "TOI_THIEU" and trong(r.get("can_cu_eu")):
            b.x(f"{m}: chưa ghi can_cu_eu")
        if trong(r.get("can_cu_vn")):
            b.x(f"{m}: chưa ghi can_cu_vn")
        if eu in CAN_CU_EU and not re.search(CAN_CU_EU[eu], r.get("can_cu_eu", ""), re.I):
            b.w(f"{m}: EU {eu} nhưng can_cu_eu chưa nhắc điều luật tương ứng")
        if vn in CAN_CU_VN and not re.search(CAN_CU_VN[vn], r.get("can_cu_vn", ""), re.I):
            b.w(f"{m}: VN {vn} nhưng can_cu_vn chưa nhắc căn cứ tương ứng")
        co_eu = "EU" in t["thi_truong"]
        if not co_eu and eu != "NGOAI_PHAM_VI":
            b.w(f"{m}: thẻ chỉ dùng ở Việt Nam; EU AI Act có thật sự áp dụng không?")
        if co_eu and eu == "NGOAI_PHAM_VI":
            b.w(f"{m}: hệ thống được dùng ở EU mà xếp NGOAI_PHAM_VI")
        ma_eu, ma_vn = tach(r.get("nghia_vu_eu")), tach(r.get("nghia_vu_vn"))
        if vai in VAI:
            kiem_nghia_vu(b, m, "EU", eu, vai, ma_eu, nv)
            kiem_nghia_vu(b, m, "VN", vn, vai, ma_vn, nv)
        if eu == "CAO" and vai in ("NHA_CUNG_CAP", "CA_HAI") and "EU-AR" not in ma_eu:
            b.w(f"{m}: CaseCo là nhà cung cấp ngoài EU của hệ thống rủi ro cao: còn thiếu EU-AR?")
        if (eu == "CAM" or vn == "CAM") and qd != "DUNG":
            b.x(f"{m}: hệ thống bị cấm thì quyet_dinh phải là DUNG")
        if qd == "TIEP_TUC_CO_DIEU_KIEN" and trong(r.get("dieu_kien")):
            b.x(f"{m}: tiếp tục có điều kiện thì phải ghi dieu_kien")
        dem_eu[eu] += 1
        dem_vn[vn] += 1
        n_eu += len(ma_eu)
        n_vn += len(ma_vn)
        if abs(THU_TU_EU.get(eu, 0) - THU_TU_VN.get(vn, 0)) >= 2 and eu != "NGOAI_PHAM_VI":
            lech.append(f"{m} {t['he_thong']} (EU {eu}, VN {vn})")
        out.append(f"| {m} | {t['he_thong']} | {vai} | {eu} | {vn} | {', '.join(ma_eu) or '—'} | {', '.join(ma_vn) or '—'} | {qd} |")
        print(f"  {m} {t['he_thong'][:26]:<26} {vai:<14} EU {eu:<13} VN {vn:<10} {qd}")
    out += ["", f"EU: " + " · ".join(f"{k} {dem_eu[k]}" for k in BAC_EU if dem_eu[k]),
            f"Việt Nam: " + " · ".join(f"{k} {dem_vn[k]}" for k in MUC_VN if dem_vn[k]),
            f"Tổng số nghĩa vụ: EU {n_eu}, Việt Nam {n_vn}", ""]
    if lech:
        out += ["## Hai luật xếp rất khác nhau", ""] + [f"- {x}" for x in lech] + [""]
    print("\n" + "\n".join(out[-6 - (len(lech) + 3 if lech else 0):]).strip())
    if da < 10:
        b.x(f"mới xếp {da}/10 thẻ")
    (GOC / "ket-qua").mkdir(exist_ok=True)
    (GOC / "ket-qua/ma-tran-nghia-vu.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\nĐã ghi ket-qua/ma-tran-nghia-vu.md")
    return b.ket("ma-tran.csv")


if __name__ == "__main__":
    sys.exit(main())
