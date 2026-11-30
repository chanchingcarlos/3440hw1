"""Collect metadata for every PDF in assets/pdf/.

Used by p_library.py to build the PDF directory page.  The result is cached
on disk so repeated builds are fast; if PyMuPDF is unavailable we fall back to
a minimal record so the build never breaks.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
PDF_DIR = HERE.parent / "assets" / "pdf"
CACHE = HERE / ".pdfinfo.json"


def _read_head(pdf_path, n=260):
    try:
        import pymupdf
    except ImportError:
        try:
            import fitz as pymupdf
        except ImportError:
            return ""
    try:
        doc = pymupdf.open(pdf_path)
        head = ""
        for page in doc:
            head += page.get_text()
            if len(head) > n * 3:
                break
        doc.close()
        head = " ".join(head.split())
        return head[:n]
    except Exception:
        return ""


def collect():
    info = {}
    if not PDF_DIR.is_dir():
        return info
    for pdf in sorted(PDF_DIR.glob("*.pdf")):
        kb = max(1, pdf.stat().st_size // 1024)
        pages = 0
        head = ""
        try:
            import pymupdf
        except ImportError:
            pymupdf = None
        if pymupdf is not None:
            try:
                doc = pymupdf.open(pdf)
                pages = doc.page_count
                doc.close()
            except Exception:
                pages = 0
        head = _read_head(pdf)
        info[pdf.name] = {"pages": pages, "kb": kb, "head": head}
    return info


def load():
    if CACHE.exists():
        try:
            return json.loads(CACHE.read_text(encoding="utf-8"))
        except Exception:
            pass
    info = collect()
    try:
        CACHE.write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass
    return info
