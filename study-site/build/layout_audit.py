#!/usr/bin/env python3
"""Headless layout audit for the SEEM3440 study site.

Measures every page in real Chrome and reports:
  * horizontal overflow (page scrolls sideways)
  * elements whose text overflows their box (truncation)
  * overlapping sibling blocks (collision)
  * font fallback (did Chinese text actually resolve to a serif/sans stack?)
  * elements wider than the text column
  * missing/zero-height widgets (JS failed to mount)

Usage:  python3 build/layout_audit.py [page.html ...]
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import smoke_test as S

PAGES = [
    "index.html", "exam-day.html", "exam-final-2526.html",
    "ch2-ip.html", "ch3-bnb.html", "ch0-background.html",
    "ch4-nlp-1d.html", "ch5-nlp-nd.html", "ch6-constrained.html",
    "formulas.html", "quiz.html", "past-papers.html", "library.html",
]

AUDIT_JS = r"""
(() => {
  const out = {overflow: [], truncated: [], overlap: [], fonts: {}, wide: [], docW: 0, scrollW: 0};
  out.docW = document.documentElement.clientWidth;
  out.scrollW = document.documentElement.scrollWidth;

  // ---- horizontal overflow ----
  if (out.scrollW > out.docW + 1) {
    document.querySelectorAll('body *').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.width === 0) return;
      if (r.right > out.docW + 1 && getComputedStyle(el).overflowX !== 'auto') {
        out.overflow.push({
          sel: el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ').filter(Boolean).join('.') : ''),
          right: Math.round(r.right),
        });
      }
    });
    out.overflow = out.overflow.slice(0, 12);
  }

  // ---- text truncation / clipping ----
  const sel = 'p, li, h1, h2, h3, h4, td, th, span, a, strong, em, div';
  document.querySelectorAll(sel).forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.overflow === 'hidden' && cs.textOverflow === 'ellipsis') return;
    if (el.scrollHeight > el.clientHeight + 2 && el.clientHeight > 0) {
      if (cs.overflowY === 'hidden' || cs.overflowY === 'clip') {
        out.truncated.push({
          sel: el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : ''),
          sh: el.scrollHeight, ch: el.clientHeight,
        });
      }
    }
  });
  out.truncated = out.truncated.slice(0, 12);

  // ---- overlapping siblings (block level) ----
  const blocks = Array.from(document.querySelectorAll('.page > *, .page > * > *'))
    .filter(el => {
      const cs = getComputedStyle(el);
      if (cs.position === 'absolute' || cs.position === 'fixed') return false;
      if (cs.display === 'inline' || cs.display === 'inline-block') return false;
      if (el.closest('.tbl-wrap') || el.closest('.ls__out')) return false;
      return true;
    });
  for (let i = 0; i < blocks.length; i++) {
    for (let j = i + 1; j < blocks.length; j++) {
      const a = blocks[i], b = blocks[j];
      if (a.contains(b) || b.contains(a)) continue;
      const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
      if (ra.width === 0 || rb.width === 0 || ra.height === 0 || rb.height === 0) continue;
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 6 && oy > 6) {
        out.overlap.push({
          a: a.tagName.toLowerCase() + '.' + String(a.className || '').split(' ')[0],
          b: b.tagName.toLowerCase() + '.' + String(b.className || '').split(' ')[0],
          ox: Math.round(ox), oy: Math.round(oy),
        });
      }
    }
  }
  out.overlap = out.overlap.slice(0, 15);

  // ---- font resolution ----
  const probes = [
    ['body', 'body'],
    ['prose', '.page > p, .note__body, .chap p'],
    ['serif', '.formula__body, .sym, .eq, .ans__body'],
    ['sans', '.rail__nav a, .card p, .index-list__d'],
    ['mono', '.num, .stat__v, .index-list__no'],
  ];
  const fonts = {};
  probes.forEach(([name, s]) => {
    const el = document.querySelector(s);
    if (!el) return;
    fonts[name] = getComputedStyle(el).fontFamily;
  });
  out.fonts = fonts;

  // ---- elements wider than the reading column ----
  const col = document.querySelector('.page');
  if (col) {
    const cr = col.getBoundingClientRect();
    document.querySelectorAll('.page > *').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.width > cr.width + 2) {
        out.wide.push({sel: el.className || el.tagName, w: Math.round(r.width), col: Math.round(cr.width)});
      }
    });
  }

  return out;
})()
"""

WIDGET_JS = r"""
(() => {
  const c = {};
  c.ls = document.querySelectorAll('[data-ls] .ls').length;
  c.dt = document.querySelectorAll('[data-definite] .dt').length;
  c.bm = document.querySelectorAll('[data-bigm] .bm').length;
  c.kk = document.querySelectorAll('[data-kkt] .kk').length;
  c.quizItems = document.querySelectorAll('.qz__item').length;
  c.formulas = document.querySelectorAll('[data-ff]').length;
  c.pg = document.querySelectorAll('.pg__bar').length;
  c.docs = document.querySelectorAll('.doc').length;
  return c;
})()
"""


def main():
    argv = sys.argv[1:]
    pages = argv or PAGES
    proc = S.start_chrome()
    if not S.wait_port():
        print("chrome failed to start")
        proc.kill()
        return 1
    try:
        ws, _ = S.open_tab("about:blank")
        ws.call("Emulation.setDeviceMetricsOverride", {
            "width": 1440, "height": 1000, "deviceScaleFactor": 1, "mobile": False})
        base = f"file://{S.SITE}"
        total_issues = 0
        for page in pages:
            S.goto(ws, f"{base}/{page}")
            time.sleep(0.4)
            a = S.evaluate(ws, AUDIT_JS)
            w = S.evaluate(ws, WIDGET_JS)
            if not isinstance(a, dict):
                print(f"\n### {page}: AUDIT FAILED ({a})")
                total_issues += 1
                continue
            issues = (len(a["overflow"]) + len(a["truncated"]) +
                      len(a["overlap"]) + len(a["wide"]))
            total_issues += issues
            flag = "OK  " if issues == 0 else "WARN"
            print(f"\n### {page}  [{flag}]  {issues} issue(s)")
            print(f"    doc width {a['docW']} / scroll width {a['scrollW']}")
            print(f"    widgets: {w}")
            if a["overflow"]:
                print("    HORIZONTAL OVERFLOW:")
                for o in a["overflow"]:
                    print(f"      - {o['sel']} (right={o['right']})")
            if a["truncated"]:
                print("    CLIPPED TEXT:")
                for o in a["truncated"]:
                    print(f"      - {o['sel']} scrollH={o['sh']} clientH={o['ch']}")
            if a["overlap"]:
                print("    OVERLAPPING BLOCKS:")
                for o in a["overlap"]:
                    print(f"      - {o['a']} x {o['b']} ({o['ox']}x{o['oy']}px)")
            if a["wide"]:
                print("    WIDER THAN COLUMN:")
                for o in a["wide"]:
                    print(f"      - {o['sel']} {o['w']} > {o['col']}")
            if a["fonts"]:
                print("    fonts:")
                for k, v in a["fonts"].items():
                    print(f"      {k}: {v}")
        print("\n" + "=" * 60)
        print(f"TOTAL LAYOUT ISSUES: {total_issues}")
        print("LAYOUT AUDIT PASSED" if total_issues == 0 else "LAYOUT AUDIT: review above")
        print("=" * 60)
    finally:
        proc.terminate()
    return 0


if __name__ == "__main__":
    sys.exit(main())
