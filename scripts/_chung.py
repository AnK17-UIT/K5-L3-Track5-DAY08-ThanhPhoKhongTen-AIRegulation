"""Hàm dùng chung cho các script Ngày 8 (chỉ thư viện chuẩn Python)."""
import csv
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent

BAC_EU = {
    "CAM": "Bị cấm (Điều 5)",
    "CAO": "Rủi ro cao (Điều 6, Phụ lục I hoặc III)",
    "MINH_BACH": "Chỉ có nghĩa vụ minh bạch (Điều 50)",
    "TOI_THIEU": "Rủi ro tối thiểu, không có nghĩa vụ riêng",
    "NGOAI_PHAM_VI": "EU AI Act không áp dụng (không đưa ra thị trường EU, đầu ra không dùng ở EU)",
}
MUC_VN = {
    "CAO": "Rủi ro cao (thuộc danh mục QĐ 33/2026)",
    "TRUNG_BINH": "Rủi ro trung bình (dễ gây nhầm lẫn vì người dùng không biết là AI hay nội dung do AI tạo)",
    "THAP": "Rủi ro thấp",
    "CAM": "Thuộc hành vi bị nghiêm cấm (Điều 7)",
}
VAI = {"NHA_CUNG_CAP", "BEN_TRIEN_KHAI", "CA_HAI"}
NIST = {"GOVERN", "MAP", "MEASURE", "MANAGE"}
QUYET_DINH = {"TIEP_TUC", "TIEP_TUC_CO_DIEU_KIEN", "DUNG"}
# Căn cứ tối thiểu phải nhắc tới cho từng bậc
CAN_CU_EU = {"CAM": r"Điều\s*5", "CAO": r"Phụ lục\s*(III|I)\b|Điều\s*6", "MINH_BACH": r"Điều\s*50"}
CAN_CU_VN = {"CAO": r"33/2026|QĐ\s*33|Quyết định\s*33", "TRUNG_BINH": r"142|Điều\s*9", "CAM": r"Điều\s*7"}
CUSTODIAN = re.compile(r"\b(data engineering|it|phòng it|kỹ thuật|ky thuat|hạ tầng|team data|data team)\b", re.I)
# Nghĩa vụ tối thiểu: (luật, bậc, vai) -> mã phải có
TOI_THIEU = {
    ("EU", "CAO", "NHA_CUNG_CAP"): {"EU-RM", "EU-DG", "EU-TD", "EU-HO", "EU-CA"},
    ("EU", "CAO", "BEN_TRIEN_KHAI"): {"EU-D-USE", "EU-D-HO"},
    ("EU", "MINH_BACH", None): set(),  # phải có ít nhất một mã EU-T50-*
    ("VN", "CAO", "NHA_CUNG_CAP"): {"VN-PL", "VN-CA", "VN-HS", "VN-HO"},
    ("VN", "CAO", "BEN_TRIEN_KHAI"): {"VN-HO"},
    ("VN", "TRUNG_BINH", None): {"VN-MB"},
}


def utf8():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def doc(rel):
    p = GOC / rel if not Path(rel).is_absolute() else Path(rel)
    with open(p, encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]


def tach(s):
    return [x.strip() for x in (s or "").split(";") if x.strip()]


def trong(s):
    s = (s or "").strip()
    return not s or s in {"…", "...", "<...>"} or "…" in s


def la_custodian(owner):
    return bool(CUSTODIAN.search(owner or ""))


def ma_nghia_vu():
    return {r["ma"]: r for r in doc("du-lieu/nghia-vu.csv")}


def kiem_nghia_vu(b, ma, luat, bac, vai, codes, nv):
    """Kiểm mã nghĩa vụ: tồn tại, đúng luật, đủ tối thiểu theo bậc và vai."""
    sai = [c for c in codes if c not in nv]
    if sai:
        b.x(f"{ma}: mã nghĩa vụ không có trong du-lieu/nghia-vu.csv: {', '.join(sai)}")
    lech = [c for c in codes if c in nv and nv[c]["luat"] != luat]
    if lech:
        b.x(f"{ma}: {', '.join(lech)} không phải nghĩa vụ theo luật {luat}")
    co = set(codes)
    vais = ["NHA_CUNG_CAP", "BEN_TRIEN_KHAI"] if vai == "CA_HAI" else [vai]
    for v in vais:
        can = TOI_THIEU.get((luat, bac, v), set()) | TOI_THIEU.get((luat, bac, None), set())
        thieu = sorted(can - co)
        if thieu:
            b.w(f"{ma}: {luat} {bac}, vai {v}: thiếu nghĩa vụ tối thiểu {', '.join(thieu)}")
    if luat == "EU" and bac == "MINH_BACH" and not any(c.startswith("EU-T50") for c in co):
        b.w(f"{ma}: bậc MINH_BACH mà chưa chọn nghĩa vụ Điều 50 nào")
    if bac in ("CAM", "NGOAI_PHAM_VI", "TOI_THIEU") and luat == "EU" and co:
        b.w(f"{ma}: EU {bac} thường không có nghĩa vụ theo AI Act; xem lại {', '.join(sorted(co))}")


class Bao:
    def __init__(self):
        self.loi, self.canh_bao = [], []

    def x(self, s):
        self.loi.append(s)

    def w(self, s):
        self.canh_bao.append(s)

    def ket(self, ten):
        for s in self.canh_bao:
            print("! " + s)
        for s in self.loi:
            print("✗ " + s)
        if self.loi:
            print(f"\n{ten}: {len(self.loi)} lỗi hình thức cần sửa.")
            return 1
        print(f"\n{ten}: không còn lỗi hình thức." + (f" Có {len(self.canh_bao)} điểm nên xem lại (!)." if self.canh_bao else ""))
        return 0
