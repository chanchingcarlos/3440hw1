#!/usr/bin/env python3
"""Visual design audit — inspects computed styles of the editorial components
in real Chrome, to verify the print-journal look actually renders as designed
(not just that the CSS file contains the right declarations)."""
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
    "glossary.html", "hw-guide.html",
]

JS = r"""
(() => {
  const out = {};
  const q = s => document.querySelector(s);
  const cs = el => el ? getComputedStyle(el) : null;
  const grab = (name, sel, props) => {
    const el = q(sel);
    if (!el) { out[name] = null; return; }
    const c = cs(el);
    const r = el.getBoundingClientRect();
    const o = {};
    props.forEach(p => o[p] = c.getPropertyValue(p));
    o._w = Math.round(r.width);
    o._h = Math.round(r.height);
    o._font = c.fontFamily.split(',')[0].replace(/"/g,'');
    out[name] = o;
  };

  grab('body', 'body', ['background-color','color','font-size','line-height','font-family']);
  grab('masthead', '.masthead', ['border-bottom-width','border-bottom-color','padding-bottom','background-image','padding-top']);
  grab('mastheadH1', '.masthead h1', ['font-family','font-size','font-weight','letter-spacing','color']);
  grab('eyebrow', '.masthead__eyebrow', ['font-family','font-size','letter-spacing','text-transform','color']);
  grab('lede', '.masthead__lede', ['font-family','font-size','font-style','color','line-height']);
  grab('rule', '.rule', ['font-size','letter-spacing','text-transform','color']);
  grab('indexList', '.index-list', ['background-image','border-top-width','border-top-color']);
  grab('indexItem', '.index-list__i', ['border-bottom-width','border-bottom-color','padding-left']);
  grab('indexNo', '.index-list__no', ['font-family','font-size','color']);
  grab('indexTitle', '.index-list__t', ['font-family','font-size','font-weight']);
  grab('note', '.note', ['background-color','border-left-width','border-left-color','box-shadow']);
  grab('formula', '.formula', ['background-color','border-top-width','box-shadow','border-radius']);
  grab('ans', '.ans', ['background-color','border-left-color','box-shadow']);
  grab('trap', '.trap', ['background-color','border-left-color','box-shadow']);
  grab('tbl', '.tbl', ['background-color','box-shadow','border-collapse']);
  grab('tblNum', '.tbl td.num', ['font-family','font-variant-numeric']);
  grab('sym', '.sym', ['font-family','font-style']);
  grab('btn', '.btn', ['border-radius','background-color','border-width','font-size','padding']);
  grab('kcard', '.kcard', ['border-radius','box-shadow','border-top-width','border-top-color','background-color']);
  grab('tline', '.tline__i', ['border-left-width','border-left-color','background-color']);
  grab('rail', '.rail', ['background-color','border-right-width','box-shadow','width']);
  grab('railA', '.rail__nav a', ['background-color','border-radius','border-left-width','color','font-family']);
  grab('foot', '.foot', ['background-color','border-top-width','border-top-color']);
  grab('badge', '.badge', ['border-radius','font-size','background-color']);

  // ---- accent discipline: every non-neutral colour used in the content column ----
  const neutral = new Set(['rgb(26, 26, 23)','rgb(51, 51, 46)','rgb(92, 91, 84)','rgb(138, 136, 126)','rgb(179, 176, 164)',
                           'rgb(247, 244, 237)','rgb(253, 252, 248)','rgb(239, 234, 222)','rgb(230, 224, 208)','rgb(216, 209, 192)',
                           'rgb(230, 224, 210)','rgba(0, 0, 0, 0)','transparent']);
  const accents = {};
  const semantic = new Set([
    'rgb(63, 97, 50)','rgb(154, 43, 36)','rgb(143, 106, 18)',           // ok / no / warn
    'rgb(238, 242, 233)','rgb(249, 236, 234)','rgb(248, 241, 221)',      // 對應 wash
    'rgb(213, 221, 204)','rgb(232, 204, 199)','rgb(226, 212, 174)',      // 對應邊框
    'rgb(250, 247, 240)',                                                // 表格斑馬紋
  ]);
  const copper = new Set(['rgb(168, 85, 43)','rgb(125, 61, 29)','rgb(216, 189, 169)','rgb(246, 236, 228)']);
  let stray = [];
  document.querySelectorAll('.page *').forEach(el => {
    const c = cs(el);
    ['color','backgroundColor','borderTopColor','borderLeftColor'].forEach(prop => {
      const v = c[prop];
      if (!v || neutral.has(v) || semantic.has(v) || copper.has(v)) return;
      if (v.startsWith('rgba') && v === 'rgba(0, 0, 0, 0)') return;
      if (!stray.some(s => s.v === v)) stray.push({v: v, sel: el.className || el.tagName});
    });
  });
  out.strayAccents = stray.slice(0, 10);

  // ---- gradient / shadow sweep on content ----
  let grads = 0, shadows = 0;
  document.querySelectorAll('.page *, .rail *, .topbar *').forEach(el => {
    const c = cs(el);
    if (c.backgroundImage && c.backgroundImage.includes('gradient')) grads++;
    if (c.boxShadow && c.boxShadow !== 'none') shadows++;
  });
  out.gradients = grads; out.shadows = shadows;

  // ---- text-wrap & measure ----
  const paras = Array.from(document.querySelectorAll('.page p, .page li'))
    .filter(e => e.textContent.trim().length > 80);
  out.textWrap = paras.length ? cs(paras[0]).textWrapStyle || cs(paras[0]).textWrap : null;
  out.paraWidths = paras.slice(0,40).map(e => Math.round(e.getBoundingClientRect().width));
  out.maxPara = out.paraWidths.length ? Math.max(...out.paraWidths) : 0;

  // ---- roundness census ----
  const radii = {};
  document.querySelectorAll('.page *').forEach(el => {
    const r = cs(el).borderRadius;
    const k = r.split(' ')[0];
    radii[k] = (radii[k]||0)+1;
  });
  out.radii = radii;

  return out;
})()
"""


def main():
    proc = S.start_chrome()
    if not S.wait_port():
        print("chrome failed to start")
        proc.kill()
        return
    try:
        ws, tab = S.open_tab("about:blank")
        total_bad = 0
        for page in PAGES:
            url = "file://" + os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), page)
            S.goto(ws, url)
            time.sleep(0.5)
            res = S.evaluate(ws, JS)
            if not res:
                print(f"  {page}: EVAL FAILED")
                total_bad += 1
                continue
            bad = []
            if res.get("gradients"):
                bad.append(f"gradients={res['gradients']}")
            if res.get("shadows"):
                bad.append(f"shadows={res['shadows']}")
            if res.get("strayAccents"):
                bad.append(f"stray-accent={res['strayAccents'][:3]}")
            b = res.get("body") or {}
            if b.get("_font") != "Songti TC":
                bad.append(f"body-font={b.get('_font')}")
            mg = res.get("masthead") or {}
            if mg.get("background-image") not in (None, "none"):
                bad.append("masthead has background image")
            print(f"  {page}: {'OK' if not bad else 'ISSUES -> ' + '; '.join(map(str,bad))}")
            total_bad += len(bad)
        print()
        print(f"TOTAL VISUAL ISSUES: {total_bad}")
        print("VISUAL AUDIT PASSED" if total_bad == 0 else "VISUAL AUDIT NEEDS WORK")
    finally:
        proc.terminate()


if __name__ == "__main__":
    main()
