#!/usr/bin/env python3
"""Copy every remaining distinct source PDF into the site's asset library
with meaningful, stable filenames. Non-destructive: sources are only read."""
import pathlib, shutil, pymupdf, json, re

ROOT = pathlib.Path("/Users/carlos/Desktop/3440hw")
SITE = ROOT / "study-site" / "assets" / "pdf"

# src (relative to ROOT) -> dest filename inside the site library
MAP = {
    # --- Chapter 1 & combined lecture notes (earlier years) -------------
    "ch01-3.pdf": "lec-ch01-overview-2018.pdf",
    "ch02-3.pdf": "lec-ch02-2018.pdf",
    "ch03-3.pdf": "lec-ch03-nlp-combined-2018.pdf",
    "ch04-3.pdf": "lec-ch04-dynamic-programming-2018.pdf",
    "ch05-4.pdf": "lec-ch05-markov-chains-2018.pdf",
    "ch05b-2.pdf": "lec-ch05b-markov-decision-2018.pdf",
    # --- earlier-year (2020/21) course notes ---------------------------
    "SEEM3440 2/Source/notes/ch00.pdf": "lec-ch00-2021.pdf",
    # --- earlier-year (2022) lecture notes ------------------------------
    "SEEM3440 2/Source/source/LEC/ch01.pdf": "lec-ch01-2022.pdf",
    "SEEM3440 2/Source/source/LEC/ch02.pdf": "lec-ch02-2022.pdf",
    "SEEM3440 2/Source/source/LEC/ch03.pdf": "lec-ch03-2022.pdf",
    "SEEM3440 2/Source/source/LEC/ch04.pdf": "lec-ch04-2022.pdf",
    "SEEM3440 2/Source/source/LEC/ch05.pdf": "lec-ch05-2022.pdf",
    "SEEM3440 2/Source/source/LEC/ch06.pdf": "lec-ch06-2022.pdf",
    # --- assignments: 2022 versions (no declaration page) ----------------
    "SEEM3440 2/Source/source/HW/hw1.pdf": "hw-1-2022.pdf",
    "SEEM3440 2/Source/source/HW/hw2.pdf": "hw-2-2022.pdf",
    "SEEM3440 2/Source/source/HW/hw3.pdf": "hw-3-2022.pdf",
    "SEEM3440 2/Source/source/HW/hw4.pdf": "hw-4-2022.pdf",
    "SEEM3440 2/Source/source/HW/hw5.pdf": "hw-5-2022.pdf",
    "SEEM3440 2/Source/source/HW/sol1.pdf": "hw-1-solutions-2022.pdf",
    "SEEM3440 2/Source/source/HW/sol2.pdf": "hw-2-solutions-2022.pdf",
    "SEEM3440 2/Source/source/HW/sol3.pdf": "hw-3-solutions-2022.pdf",
    "SEEM3440 2/Source/source/HW/sol4.pdf": "hw-4-solutions-2022.pdf",
    "SEEM3440 2/Source/source/HW/sol5.pdf": "hw-5-solutions-2022.pdf",
    # --- assignments: 2021 versions (with declaration) ------------------
    "SEEM3440 2/Source/hw/hw1.pdf": "hw-1-2021.pdf",
    "SEEM3440 2/Source/hw/hw2.pdf": "hw-2-2021.pdf",
    "SEEM3440 2/Source/hw/hw3.pdf": "hw-3-2021.pdf",
    "SEEM3440 2/Source/hw/hw4.pdf": "hw-4-2021.pdf",
    "SEEM3440 2/Source/hw/hw5.pdf": "hw-5-2021.pdf",
    "SEEM3440 2/Source/hw/sol1.pdf": "hw-1-solutions-2021.pdf",
    "SEEM3440 2/Source/hw/sol2.pdf": "hw-2-solutions-2021.pdf",
    "SEEM3440 2/Source/hw/sol3.pdf": "hw-3-solutions-2021.pdf",
    "SEEM3440 2/Source/hw/sol4.pdf": "hw-4-solutions-2021.pdf",
    "SEEM3440 2/Source/hw/sol5.pdf": "hw-5-solutions-2021.pdf",
    "SEEM3440 2/sol1.pdf": "hw-1-solutions-2020.pdf",
    "SEEM3440 2/sol3.pdf": "hw-3-solutions-2020.pdf",
    "SEEM3440 2/sol4.pdf": "hw-4-solutions-2020.pdf",
    "SEEM3440 2/sol5.pdf": "hw-5-solutions-2020b.pdf",
    "SEEM3440 2/;';;;';';;;;;;;;;;;;;;.pdf": "hw-2-sectionA-solutions-2021.pdf",
    # --- assignments: re-issued / alternate paper (Chinese front) --------
    "hw1-2.pdf": "hw-1-alt.pdf",
    "hw2-3.pdf": "hw-2-alt.pdf",
    "hw3-3.pdf": "hw-3-alt.pdf",
    "hw4-3.pdf": "hw-4-alt.pdf",
    "hw5-2.pdf": "hw-5-alt.pdf",
    # --- student-submitted scans (ID 1155110159) ------------------------
    "SEEM3440 2/Source/hw/1155110159_seem3440_hw1.pdf": "submitted-hw1-1155110159.pdf",
    "SEEM3440 2/Source/hw/1155110159_seem3440_hw2.pdf": "submitted-hw2-1155110159.pdf",
    "SEEM3440 2/Source/hw/1155110159_seem3440_hw3.pdf": "submitted-hw3-1155110159.pdf",
    "SEEM3440 2/Source/hw/1155110159_seem3440_hw4.pdf": "submitted-hw4-1155110159.pdf",
    "SEEM3440 2/Source/hw/1155110159_seem3440_hw5.pdf": "submitted-hw5-1155110159.pdf",
    # --- tutorials: 2020 set -------------------------------------------
    "SEEM3440 2/Source/tutor/tut01.pdf": "tut-01-2020.pdf",
    "SEEM3440 2/Source/tutor/tut02.pdf": "tut-02-2020.pdf",
    "SEEM3440 2/Source/tutor/tut03.pdf": "tut-03-2020.pdf",
    "SEEM3440 2/Source/tutor/tut04.pdf": "tut-04-2020.pdf",
    "SEEM3440 2/Source/tutor/tut05.pdf": "tut-05-2020.pdf",
    "SEEM3440 2/Source/tutor/tut06.pdf": "tut-06-2020.pdf",
    "SEEM3440 2/Source/tutor/tut07.pdf": "tut-07-2020.pdf",
    "SEEM3440 2/Source/tutor/tut08.pdf": "tut-08-2020.pdf",
    "SEEM3440 2/Source/tutor/tut09.pdf": "tut-09-2020.pdf",
    "SEEM3440 2/Source/tutor/tut10.pdf": "tut-10-2020.pdf",
    "SEEM3440 2/Source/tutor/tut11.pdf": "tut-11-2020.pdf",
    # --- tutorials: 2022 set -------------------------------------------
    "SEEM3440 2/Source/source/TUT/tut01.pdf": "tut-01-2022.pdf",
    "SEEM3440 2/Source/source/TUT/tut02.pdf": "tut-02-2022.pdf",
    "SEEM3440 2/Source/source/TUT/tut03.pdf": "tut-03-2022.pdf",
    "SEEM3440 2/Source/source/TUT/tut04.pdf": "tut-04-2022.pdf",
    "SEEM3440 2/Source/source/TUT/tut04-sol.pdf": "tut-04-solutions-2022.pdf",
    "SEEM3440 2/Source/source/TUT/tut05.pdf": "tut-05-2022.pdf",
    # --- handwritten tutorial solutions --------------------------------
    "SEEM3440 2/Source/source/TUT/hand02a.pdf": "tut-02-handwritten-a.pdf",
    "SEEM3440 2/Source/source/TUT/hand02b.pdf": "tut-02-handwritten-b.pdf",
    "SEEM3440 2/Source/source/TUT/hand03a.pdf": "tut-03-handwritten-a.pdf",
    "SEEM3440 2/Source/source/TUT/hand03b.pdf": "tut-03-handwritten-b.pdf",
    "SEEM3440 2/Source/source/TUT/hand04a.pdf": "tut-04-handwritten-a.pdf",
    "SEEM3440 2/Source/source/TUT/hand04b.pdf": "tut-04-handwritten-b.pdf",
    "SEEM3440 2/Source/source/TUT/hand05a.pdf": "tut-05-handwritten-a.pdf",
}


def main():
    copied, skipped = [], []
    for src, dest in MAP.items():
        s = ROOT / src
        d = SITE / dest
        if not s.exists():
            skipped.append((src, "missing source"))
            continue
        if d.exists():
            skipped.append((src, "already present"))
            continue
        shutil.copy2(s, d)
        try:
            doc = pymupdf.open(d)
            pages = doc.page_count
            head = " ".join(doc[0].get_text().split())[:220]
            doc.close()
        except Exception:
            pages, head = 0, ""
        copied.append({"dest": dest, "src": src, "pages": pages,
                       "kb": d.stat().st_size // 1024, "head": head})
    for c in copied:
        print(f"+ {c['dest']:40s} {c['pages']:4d}p {c['kb']:6d}KB")
    print(f"\ncopied {len(copied)}, skipped {len(skipped)}")
    for s, why in skipped:
        print("  skip:", s, "—", why)
    json.dump(copied, open("/tmp/copied.json", "w"), indent=1)


if __name__ == "__main__":
    main()
