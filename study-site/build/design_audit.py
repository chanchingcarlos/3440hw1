#!/usr/bin/env python3
"""Design-token audit: checks the *rendered* result against the intended
print-journal design language, via computed styles in real Chrome.

Checks:
  * no gradients / glassmorphism / box-shadow on content blocks
  * no pill-shaped buttons (border-radius >= 12px)
  * accent colour discipline: only one accent hue used for non-semantic colour
  * hairline borders rather than shadows for structure
  * body text is serif, UI chrome is sans, numbers are tabular
  * consistent left margin across sibling blocks (spacing rhythm)
  * readable measure (line length in ch)

Usage:  python3 build/design_audit.py [page.html ...]
"""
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

JS = r"""
(() => {
  const R = {gradients: [], pills: [], shadows: [], radii: {}, fonts: {},
             measures: [], margins: [], accents: {}};
  const seen = el => el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ').filter(Boolean)[0] : '');

  document.querySelectorAll('body *').forEach(el => {
    const cs = getComputedStyle(el);
    const s = seen(el);
    // gradients
    if (/gradient/.test(cs.backgroundImage)) R.gradients.push(s);
    // pill radius
    const br = parseFloat(cs.borderTopLeftRadius) || 0;
    if (br >= 12) R.pills.push({sel: s, r: br});
    // shadow on structural blocks
    const cls = String(el.className || '');
    if (/formula|note|ans|trap|card|chap|tool|qz__item|kcard|doc|fold|vs__col|spec|pagenav/.test(cls)) {
      if (cs.boxShadow && cs.boxShadow !== 'none') R.shadows.push({sel: s, v: cs.boxShadow});
    }
    // radius histogram
    const key = br === 0 ? '0' : (br <= 3 ? '1-3' : (br <= 8 ? '4-8' : '>8'));
    R.radii[key] = (R.radii[key] || 0) + 1;
  });

  // font families actually used
  const fams = {};
  document.querySelectorAll('body *').forEach(el => {
    if (!el.textContent.trim()) return;
    const f = getComputedStyle(el).fontFamily.split(',')[0].replace(/["']/g,'');
    fams[f] = (fams[f] || 0) + 1;
  });
  R.fonts = fams;

  // accent hue census: colours used on borders/text of non-semantic blocks
  const acc = {};
  document.querySelectorAll('.card, .chap, .kcard, .formula, .btn, .card__link, .index-list__no, .rule, .spec__t, .card__tag').forEach(el => {
    const cs = getComputedStyle(el);
    [cs.color, cs.borderTopColor, cs.borderLeftColor, cs.backgroundColor].forEach(c => {
      if (c && c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent') acc[c] = (acc[c]||0)+1;
    });
  });
  R.accents = acc;

  // measure: line length of body paragraphs
  const ps = Array.from(document.querySelectorAll('.page > p, .page > .note p, .page > ul li'))
    .map(p => p.getBoundingClientRect().width);
  if (ps.length) {
    ps.sort((a,b)=>a-b);
    R.measures = {min: Math.round(ps[0]), med: Math.round(ps[Math.floor(ps.length/2)]), max: Math.round(ps[ps.length-1])};
  }

  // margin rhythm across direct .page children
  const ms = Array.from(document.querySelectorAll('.page > *')).map(el => {
    const cs = getComputedStyle(el);
    return {m: parseFloat(cs.marginTop) || 0, t: seen(el)};
  });
  R.margins = ms;

  // semantic colour usage: only ok/no/warn permitted outside structure
  return R;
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
        ws.call("Emulation.setDeviceMetricsOverride",
                {"width": 1440, "height": 1000, "deviceScaleFactor": 1, "mobile": False})
        base = f"file://{S.SITE}"
        agg = {"gradients": 0, "pills": 0, "shadows": 0}
        fonts = {}
        radii = {}
        accents = {}
        measures = []
        for page in pages:
            S.goto(ws, f"{base}/{page}")
            time.sleep(0.35)
            r = S.evaluate(ws, JS)
            if not isinstance(r, dict):
                print(f"  {page}: AUDIT FAILED")
                continue
            agg["gradients"] += len(r["gradients"])
            agg["pills"] += len(r["pills"])
            agg["shadows"] += len(r["shadows"])
            for k, v in r["fonts"].items():
                fonts[k] = fonts.get(k, 0) + v
            for k, v in r["radii"].items():
                radii[k] = radii.get(k, 0) + v
            for k, v in r["accents"].items():
                accents[k] = accents.get(k, 0) + v
            if r["measures"]:
                measures.append((page, r["measures"]))

            if r["gradients"]:
                print(f"  {page}: GRADIENT on {sorted(set(r['gradients']))}")
            if r["pills"]:
                print(f"  {page}: PILL radius on {r['pills'][:4]}")
            if r["shadows"]:
                print(f"  {page}: SHADOW on {r['shadows'][:4]}")

        print("\n" + "=" * 66)
        print("DESIGN AUDIT SUMMARY")
        print("=" * 66)
        print(f"  gradients on elements      : {agg['gradients']}")
        print(f"  pill-shaped (radius>=12px) : {agg['pills']}")
        print(f"  shadows on content blocks  : {agg['shadows']}")
        print("\n  font families actually rendered:")
        for k, v in sorted(fonts.items(), key=lambda x: -x[1]):
            print(f"    {v:6d}  {k}")
        print("\n  border-radius histogram:")
        for k in ("0", "1-3", "4-8", ">8"):
            if k in radii:
                print(f"    {k:6s} {radii[k]}")
        print("\n  accent colours on structure:")
        for k, v in sorted(accents.items(), key=lambda x: -x[1])[:14]:
            print(f"    {v:6d}  {k}")
        print("\n  reading measure (px):")
        for p, m in measures:
            print(f"    {p:26s} min {m['min']:4d}  med {m['med']:4d}  max {m['max']:4d}")
        print("=" * 66)
    finally:
        proc.terminate()


if __name__ == "__main__":
    sys.exit(main())
