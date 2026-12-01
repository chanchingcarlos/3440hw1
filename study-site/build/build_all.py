#!/usr/bin/env python3
"""Build the whole SEEM3440 study site.

Usage:  python3 build/build_all.py
"""
import subprocess
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
PAGES = [
    "p_index.py", "p_examday.py", "p_exam2526.py",
    "p_ch2.py", "p_ch3.py", "p_ch0.py", "p_ch4.py", "p_ch5.py", "p_ch6.py",
    "p_formulas.py", "p_glossary.py", "p_quiz.py", "p_past.py", "p_library.py", "p_hw.py",
    "p_dpmk.py",
]

fail = 0
built = 0
skipped = 0
for p in PAGES:
    f = HERE / p
    if not f.exists():
        # 呢個頁面 builder 可能由另一位 worker 改名／合併中，暫時跳過。
        print(f"skip {p}  （builder 檔案唔存在）")
        skipped += 1
        continue
    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"FAIL {p}\n{r.stderr}")
        fail += 1
    else:
        built += 1
        print(f"ok   {p}  {r.stdout.strip()}")

print()
print("FAILED" if fail else "ALL BUILT OK",
      f"({built} built, {skipped} skipped, {fail} failed)")
sys.exit(1 if fail else 0)