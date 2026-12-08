#!/usr/bin/env python3
"""Kiểm máy trước buổi Ngày 8: Python, các file của lab, chạy thử năm script. In "Sẵn sàng" là xong."""
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass
G = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9 trở lên, máy đang có {sys.version.split()[0]}"); ok = False
else:
    print(f"✓ Python {sys.version.split()[0]}")
for f in ["du-lieu/tinh-huong-eu.csv", "du-lieu/he-thong-so-sanh.csv", "du-lieu/hoat-dong-nist.csv",
          "du-lieu/the-tinh-huong.csv", "du-lieu/nghia-vu.csv", "du-lieu/eu-ai-act-tom-tat.md",
          "du-lieu/luat-ai-vn-tom-tat.md", "ngay-08/bac-eu.csv", "ngay-08/so-sanh.csv", "ngay-08/nist.csv",
          "ngay-08/ma-tran.csv", "ngay-08/tranh-luan.md", "capstone/khung-ai/xep-loai-rui-ro.csv"]:
    if not (G / f).exists():
        print(f"✗ Thiếu {f}"); ok = False
for s in ["kiem_bac_eu.py", "kiem_so_sanh.py", "kiem_nist.py", "kiem_ma_tran.py", "kiem_xep_loai.py"]:
    r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / s)], cwd=G, capture_output=True, encoding="utf-8")
    if "Traceback" in (r.stdout + r.stderr):
        print(f"✗ scripts/{s} lỗi:\n{r.stderr[-400:]}"); ok = False
    else:
        print(f"✓ scripts/{s} chạy được")
print("\nSẵn sàng" if ok else "\nChưa sẵn sàng: xem các dòng ✗ ở trên.")
sys.exit(0 if ok else 1)
