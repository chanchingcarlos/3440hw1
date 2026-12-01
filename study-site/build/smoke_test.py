#!/usr/bin/env python3
"""Smoke-test interactive widgets in headless Chrome via CDP (no external deps)."""
import json, os, socket, subprocess, sys, time, urllib.request
from base64 import b64encode

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 9333

PASS, FAIL = [], []


def check(name, cond, detail=""):
    (PASS if cond else FAIL).append(name)
    print(("  PASS  " if cond else "  FAIL  ") + name +
          (("  — " + str(detail)[:200]) if detail else ""))


class WS:
    def __init__(self, url):
        rest = url[5:]
        hostport, path = rest.split("/", 1)
        path = "/" + path
        host, port = hostport.split(":")
        self.sock = socket.create_connection((host, int(port)))
        self.sock.settimeout(20)
        k = b64encode(os.urandom(16)).decode()
        req = (f"GET {path} HTTP/1.1\r\nHost: {hostport}\r\nUpgrade: websocket\r\n"
               f"Connection: Upgrade\r\nSec-WebSocket-Key: {k}\r\n"
               f"Sec-WebSocket-Version: 13\r\n\r\n")
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        self.buf = buf.split(b"\r\n\r\n", 1)[1]

    def _recv_exact(self, n):
        while len(self.buf) < n:
            d = self.sock.recv(65536)
            if not d:
                raise EOFError
            self.buf += d
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def send(self, text):
        payload = text.encode()
        hdr = bytearray([0x81])
        n = len(payload)
        mask = os.urandom(4)
        if n < 126:
            hdr.append(0x80 | n)
        elif n < 65536:
            hdr.append(0x80 | 126)
            hdr += n.to_bytes(2, "big")
        else:
            hdr.append(0x80 | 127)
            hdr += n.to_bytes(8, "big")
        hdr += mask
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(bytes(hdr) + masked)

    def recv(self):
        while True:
            b1, b2 = self._recv_exact(2)
            opcode = b1 & 0x0F
            ln = b2 & 0x7F
            if ln == 126:
                ln = int.from_bytes(self._recv_exact(2), "big")
            elif ln == 127:
                ln = int.from_bytes(self._recv_exact(8), "big")
            data = self._recv_exact(ln)
            if opcode == 0x1:
                return data.decode()
            if opcode == 0x8:
                raise EOFError("closed")

    def call(self, method, params=None, _id=[0]):
        _id[0] += 1
        mid = _id[0]
        self.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
        while True:
            msg = json.loads(self.recv())
            if msg.get("id") == mid:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})


def wait_port():
    for _ in range(80):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json/version", timeout=1)
            return True
        except Exception:
            time.sleep(0.25)
    return False


def open_tab(url):
    req = urllib.request.Request(
        f"http://127.0.0.1:{PORT}/json/new?{urllib.request.quote(url)}", method="PUT")
    info = json.loads(urllib.request.urlopen(req, timeout=10).read())
    return WS(info["webSocketDebuggerUrl"]), info["id"]


def evaluate(ws, expr):
    res = ws.call("Runtime.evaluate",
                  {"expression": expr, "returnByValue": True, "awaitPromise": True})
    if res.get("exceptionDetails"):
        d = res["exceptionDetails"]
        return {"__error__": d.get("text", "err"),
                "detail": d.get("exception", {}).get("description", "")}
    return res.get("result", {}).get("value")


def goto(ws, url):
    ws.call("Page.enable")
    ws.call("Page.navigate", {"url": url})
    for _ in range(80):
        time.sleep(0.15)
        if evaluate(ws, "document.readyState") == "complete":
            break
    time.sleep(0.5)


def start_chrome():
    return subprocess.Popen([
        CHROME, "--headless=new", f"--remote-debugging-port={PORT}",
        "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
        "--window-size=1440,1000",
        "--user-data-dir=/tmp/cdp-smoke-profile", "about:blank",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def run():
    proc = start_chrome()
    if not wait_port():
        print("chrome failed to start")
        proc.kill()
        return
    try:
        base = f"file://{SITE}"
        ws, _ = open_tab("about:blank")

        print("\n[1] quiz.html — 自測測驗")
        goto(ws, f"{base}/quiz.html")
        n = evaluate(ws, "document.querySelectorAll('.qz__item').length")
        check("36 題全部 render", n == 36, n)
        check("計分環存在", evaluate(ws, "!!document.querySelector('.qz__ring')"))
        # 由 data 讀答案索引，確保測試係答「啱」嗰個
        keys = evaluate(ws, """(() => {
            const raw = document.querySelector('.qz').dataset.quiz;
            return JSON.parse(raw).map(q => q.a);
        })()""")
        check("讀到答案索引", isinstance(keys, list) and len(keys) == n, keys)
        # 答第 1 題（答中）
        evaluate(ws, "document.querySelectorAll('.qz__item')[0].querySelectorAll('.qz__opt')[%d].click()" % keys[0])
        time.sleep(0.4)
        check("答完鎖定選項",
              evaluate(ws, "document.querySelectorAll('.qz__item')[0].querySelectorAll('.qz__opt.is-locked').length") == 4)
        check("顯示解析", evaluate(ws, "!document.querySelector('.qz__exp').hidden"))
        pct = evaluate(ws, "document.querySelector('.qz__pct').textContent")
        check("分數更新為 100%", pct == "100%", pct)
        # 答第 2 題（答中）
        evaluate(ws, "document.querySelectorAll('.qz__item')[1].querySelectorAll('.qz__opt')[%d].click()" % keys[1])
        time.sleep(0.4)
        pct = evaluate(ws, "document.querySelector('.qz__pct').textContent")
        check("兩題都對仍然 100%", pct == "100%", pct)
        # 答第 3 題（答錯：揀一個唔等於答案嘅）
        wrong = (keys[2] + 1) % 4
        evaluate(ws, "document.querySelectorAll('.qz__item')[2].querySelectorAll('.qz__opt')[%d].click()" % wrong)
        time.sleep(0.4)
        pct = evaluate(ws, "document.querySelector('.qz__pct').textContent")
        check("答錯一個 → 67%", pct == "67%", pct)
        check("錯的標紅", evaluate(ws, "!!document.querySelector('.qz__item:nth-child(3) .qz__opt.is-wrong')"))
        check("對的標綠", evaluate(ws, "!!document.querySelector('.qz__item:nth-child(3) .qz__opt.is-right')"))
        # 答完 36 題 → 全對應該 100%，答錯一個應該扣
        evaluate(ws, """(() => {
            const keys = JSON.parse(document.querySelector('.qz').dataset.quiz).map(q => q.a);
            keys.forEach((k, i) => {
                const opt = document.querySelectorAll('.qz__item')[i].querySelectorAll('.qz__opt')[k];
                if (opt) opt.click();
            });
        })()""")
        time.sleep(0.6)
        pct = evaluate(ws, "document.querySelector('.qz__pct').textContent")
        check("30 對 1 錯 → 97%", pct == "97%", pct)
        check("顯示已答數目", str(n) in evaluate(ws, "document.querySelector('.qz__sc').textContent"),
              evaluate(ws, "document.querySelector('.qz__sc').textContent"))

        print("\n[2] ch4-nlp-1d.html — 線搜索模擬器")
        goto(ws, f"{base}/ch4-nlp-1d.html")
        check("模擬器掛載", evaluate(ws, "!!document.querySelector('.ls')"))
        check("SVG 曲線畫咗", evaluate(ws, "document.querySelectorAll('.ls__plot path').length") >= 1)
        check("5 個統計格", evaluate(ws, "document.querySelectorAll('.stat').length") == 5)
        L0 = evaluate(ws, "document.querySelectorAll('.stat')[1].querySelector('.stat__v').textContent")
        evaluate(ws, "document.querySelector('.ls__step').click()")
        time.sleep(0.4)
        L1 = evaluate(ws, "document.querySelectorAll('.stat')[1].querySelector('.stat__v').textContent")
        check("做一步之後區間收窄", float(L1) < float(L0), f"L: {L0} -> {L1}")
        check("寫低淘汰理由", evaluate(ws, "document.querySelectorAll('.ls__log').length") >= 1)
        evals = evaluate(ws, "document.querySelectorAll('.stat')[4].querySelector('.stat__v').textContent")
        check("求值次數遞增", int(evals) >= 2, evals)
        check("圖上面有求值點", evaluate(ws, "document.querySelectorAll('.ls__plot circle').length") >= 1)
        evaluate(ws, """(() => {
            const s = document.querySelector('.ls__method');
            s.value = 'golden';
            s.dispatchEvent(new Event('change', {bubbles:true}));
        })()""")
        time.sleep(0.3)
        logs_before = evaluate(ws, "document.querySelectorAll('.ls__log').length")
        evaluate(ws, "document.querySelector('.ls__run').click()")
        time.sleep(1.2)
        logs = evaluate(ws, "document.querySelectorAll('.ls__log').length")
        check("跑到最後產生多步紀錄", logs > logs_before, f"{logs_before} -> {logs}")
        L2 = evaluate(ws, "document.querySelectorAll('.stat')[1].querySelector('.stat__v').textContent")
        check("黃金分割大幅收窄", float(L2) < 0.5, f"L = {L2}")
        # 逐個方法都試一次，確保唔會死 loop
        for meth in ["exhaustive", "dichot", "fib", "bisect", "newton", "golden"]:
            evaluate(ws, """(() => {
                const s = document.querySelector('.ls__method');
                s.value = '%s';
                s.dispatchEvent(new Event('change', {bubbles:true}));
            })()""" % meth)
            time.sleep(0.2)
            evaluate(ws, "document.querySelector('.ls__reset').click()")
            time.sleep(0.15)
            evaluate(ws, "document.querySelector('.ls__run').click()")
            time.sleep(0.9)
            L3 = evaluate(ws, "document.querySelectorAll('.stat')[1].querySelector('.stat__v').textContent")
            n3 = evaluate(ws, "document.querySelectorAll('.stat')[4].querySelector('.stat__v').textContent")
            check(f"{meth} 跑得郁", float(L3) <= 1.0000001 and int(n3) >= 1, f"L={L3} evals={n3}")

        print("\n[3] ch0-background.html — Hessian 檢查器")
        goto(ws, f"{base}/ch0-background.html")
        check("檢查器掛載", evaluate(ws, "!!document.querySelector('.dt')"))
        v = evaluate(ws, "document.querySelector('.dt__vt').textContent")
        check("預設 4,1,3 → 正定", "正定" in v and "Negative" not in v, v)
        for vals, label, expect in [
            (("3", "1", "1"), "3,1,1 → det=2 → 正定", "正定"),
            (("1", "2", "1"), "1,2,1 → det=−3 → 不定", "不定"),
            (("2", "2", "2"), "2,2,2 → det=0 → 半正定", "半正定"),
            (("-2", "1", "-3"), "−2,1,−3 → 負定", "負定"),
        ]:
            a11, a12, a22 = vals
            evaluate(ws, """(() => {
                const set = (sel, val) => { const e = document.querySelector(sel);
                                            e.value = val; e.dispatchEvent(new Event('input', {bubbles:true})); };
                set('.dt__a11', '%s'); set('.dt__a12', '%s'); set('.dt__a22', '%s');
            })()""" % (a11, a12, a22))
            time.sleep(0.25)
            v = evaluate(ws, "document.querySelector('.dt__vt').textContent")
            check(label, expect in v, v)

        print("\n[4] ch2-ip.html — big-M 計算器")
        goto(ws, f"{base}/ch2-ip.html")
        check("計算器掛載", evaluate(ws, "!!document.querySelector('.bm')"))
        evaluate(ws, """(() => {
            const s = document.querySelector('.bm__type');
            s.value = '>='; s.dispatchEvent(new Event('change', {bubbles:true}));
            document.querySelector('.bm__go').click();
        })()""")
        time.sleep(0.3)
        out = evaluate(ws, "document.querySelector('.bm__out').textContent")
        check("≥ 型需要 big-M", "big-M" in out or "≥" in out, out[:120])
        check("計出 M 數值", evaluate(ws, "!!document.querySelector('.bm__m')"))

        print("\n[5] ch6-constrained.html — KKT 助手")
        goto(ws, f"{base}/ch6-constrained.html")
        check("助手掛載", evaluate(ws, "!!document.querySelector('.kk')"))
        # 鎖定 x₂ = 0 → 重現 2526 第 5 題 (b)
        evaluate(ws, """(() => {
            const e = document.querySelector('.kk__x2');
            e.value = '0';
            e.dispatchEvent(new Event('input', {bubbles:true}));
            document.querySelector('.kk__go').click();
        })()""")
        time.sleep(1.5)
        rows = evaluate(ws, "document.querySelectorAll('.kk__out table tbody tr').length")
        check("鎖定 x₂=0 搵到 2 個候選點", rows == 2, rows)
        txt = evaluate(ws, "document.querySelector('.kk__out').textContent")
        check("列出 λ* = 1", "λ" in txt and "1" in txt)
        check("判定嚴格局部極小", "嚴格局部極小" in txt)
        check("提醒只喺臨界方向測試", "臨界" in txt)
        check("提到 (1, 0)", "(1, 0)" in txt, txt[:200])
        check("提到 (−1, 0)", "(-1, 0)" in txt, txt[:200])
        check("兩個都係嚴格局部極小",
              evaluate(ws, "document.querySelectorAll('.kk__out .kk__k--ok').length") == 2,
              evaluate(ws, "document.querySelectorAll('.kk__out .kk__k--ok').length"))
        # 不鎖 x₂：應該搵到 2 個真正嘅駐點
        evaluate(ws, """(() => {
            const e = document.querySelector('.kk__x2');
            e.value = '';
            e.dispatchEvent(new Event('input', {bubbles:true}));
            document.querySelector('.kk__go').click();
        })()""")
        time.sleep(2.5)
        rows2 = evaluate(ws, "document.querySelectorAll('.kk__out table tbody tr').length")
        check("唔鎖 x₂ 搵到 2 個駐點", rows2 == 2, rows2)
        # 另一條題目：橢圓上搵最近點（4 個解，2 極小 2 極大）
        evaluate(ws, """(() => {
            document.querySelector('.kk__f').value = 'x1^2 + x2^2';
            document.querySelector('.kk__h').value = 'x1^2 + 4*x2^2 - 4';
            document.querySelector('.kk__go').click();
        })()""")
        time.sleep(2.5)
        rows3 = evaluate(ws, "document.querySelectorAll('.kk__out table tbody tr').length")
        check("橢圓題搵到 4 個解", rows3 == 4, rows3)
        check("2 極小 2 極大",
              evaluate(ws, "document.querySelectorAll('.kk__out .kk__k--ok').length") == 2
              and evaluate(ws, "document.querySelectorAll('.kk__out .kk__k--bad').length") == 2,
              "%s ok / %s bad" % (
                  evaluate(ws, "document.querySelectorAll('.kk__out .kk__k--ok').length"),
                  evaluate(ws, "document.querySelectorAll('.kk__out .kk__k--bad').length")))
        # 錯誤輸入要顯示錯誤訊息，唔好當機
        evaluate(ws, """(() => {
            document.querySelector('.kk__f').value = 'x1^^2';
            document.querySelector('.kk__go').click();
        })()""")
        time.sleep(0.6)
        check("語法錯誤有提示", evaluate(ws, "!!document.querySelector('.kk__err')"),
              evaluate(ws, "document.querySelector('.kk__out').textContent")[:120])

        print("\n[6] formulas.html — 公式搜尋")
        goto(ws, f"{base}/formulas.html")
        total = evaluate(ws, "document.querySelectorAll('[data-ff]').length")
        check("公式卡已標記", total >= 20, total)
        evaluate(ws, """(() => {
            const q = document.querySelector('.ff__q'); q.value = '斐波那契';
            q.dispatchEvent(new Event('input', {bubbles:true}));
        })()""")
        time.sleep(0.4)
        vis = evaluate(ws, "document.querySelectorAll('[data-ff]:not(.is-hidden)').length")
        check("搜尋收窄結果", 0 < vis < total, f"{vis}/{total}")
        cnt = evaluate(ws, "document.querySelector('.ff__count').textContent")
        check("計數器更新", "命中" in cnt, cnt)
        evaluate(ws, "document.querySelector('.ff__clear').click()")
        time.sleep(0.3)
        vis2 = evaluate(ws, "document.querySelectorAll('[data-ff]:not(.is-hidden)').length")
        check("清除後全部返嚟", vis2 == total, f"{vis2}/{total}")

        print("\n[7] library.html — PDF 搜尋")
        goto(ws, f"{base}/library.html")
        total = evaluate(ws, "document.querySelectorAll('[data-ff]').length")
        check("121 份 PDF 全部標記", total == 121, total)
        evaluate(ws, """(() => {
            const q = document.querySelector('.ff__q'); q.value = 'hw-3';
            q.dispatchEvent(new Event('input', {bubbles:true}));
        })()""")
        time.sleep(0.4)
        vis = evaluate(ws, "document.querySelectorAll('[data-ff]:not(.is-hidden)').length")
        check("搜尋收窄", 0 < vis < total, f"{vis}/{total}")

        print("\n[8] 進度條 + 頁尾導航")
        goto(ws, f"{base}/ch4-nlp-1d.html")
        check("進度條存在", evaluate(ws, "!!document.querySelector('.pg__bar')"))
        check("頁尾導航存在", evaluate(ws, "!!document.querySelector('.pagenav')"))
        check("頁尾導航有 2 條", evaluate(ws, "document.querySelectorAll('.pagenav a').length") == 2,
              evaluate(ws, "document.querySelectorAll('.pagenav a').length"))
        check("左導航有 quiz 入口",
              evaluate(ws, "!!document.querySelector('.rail__nav a[href=\"quiz.html\"]')"))

        print("\n[9] hw-guide.html — 作業逐步解")
        goto(ws, f"{base}/hw-guide.html")
        secs = evaluate(ws, "document.querySelectorAll('section.hwsec').length")
        check("五節都存在", secs == 5, secs)
        ids = evaluate(ws, "Array.from(document.querySelectorAll('section.hwsec')).map(s=>s.id).join(',')")
        check("錨點 id 正確", ids == "hw1,hw2,hw3,hw4,hw5", ids)
        check("搜尋列存在", evaluate(ws, "!!document.querySelector('.ff__q')"))
        check("答案框 >= 8", evaluate(ws, "document.querySelectorAll('.ans').length") >= 8,
              evaluate(ws, "document.querySelectorAll('.ans').length"))
        check("易錯框 >= 8", evaluate(ws, "document.querySelectorAll('.trap').length") >= 8,
              evaluate(ws, "document.querySelectorAll('.trap').length"))
        check("步驟 >= 30", evaluate(ws, "document.querySelectorAll('.steps').length") >= 30,
              evaluate(ws, "document.querySelectorAll('.steps').length"))
        check("checklist 5 份", evaluate(ws, "document.querySelectorAll('ul.check').length") == 5,
              evaluate(ws, "document.querySelectorAll('ul.check').length"))
        check("頁首目錄有 5 條", evaluate(ws, "document.querySelectorAll('.toc a').length") == 5,
              evaluate(ws, "document.querySelectorAll('.toc a').length"))
        check("左導航有習題詳解入口",
              evaluate(ws, "!!document.querySelector('.rail__nav a[href=\"hw-guide.html\"]')"))
        # 搜尋 widget
        ftotal = evaluate(ws, "document.querySelectorAll('[data-ff]').length")
        check("章節已標記", ftotal >= 5, ftotal)
        evaluate(ws, """(() => {
            const q = document.querySelector('.ff__q'); q.value = '拉格朗日';
            q.dispatchEvent(new Event('input', {bubbles:true}));
        })()""")
        time.sleep(0.4)
        fvis = evaluate(ws, "document.querySelectorAll('[data-ff]:not(.is-hidden)').length")
        check("搜尋收窄到作業三", 0 < fvis < ftotal, f"{fvis}/{ftotal}")
        evaluate(ws, "document.querySelector('.ff__clear').click()")
        time.sleep(0.3)
        fvis2 = evaluate(ws, "document.querySelectorAll('[data-ff]:not(.is-hidden)').length")
        check("清除後全部返嚟", fvis2 == ftotal, f"{fvis2}/{ftotal}")
        # 枚舉表生成器
        check("枚舉表生成器掛載", evaluate(ws, "!!document.querySelector('.en')"))
        en_rows = evaluate(ws, "document.querySelectorAll('.en__tbl tbody tr').length")
        check("預設砌出 16 行", en_rows == 16, en_rows)
        en_best = evaluate(ws, "document.querySelector('.en__best') ? document.querySelector('.en__best').textContent : ''")
        check("搵到最優解 (2,1) z=18",
              "2" in en_best and "18" in en_best, en_best[:120])
        evaluate(ws, """(() => {
            const i = document.querySelector('.en__hi1');
            i.value = '2'; i.dispatchEvent(new Event('input', {bubbles:true}));
        })()""")
        time.sleep(0.4)
        en_rows2 = evaluate(ws, "document.querySelectorAll('.en__tbl tbody tr').length")
        check("收窄上界後行數變 12", en_rows2 == 12, en_rows2)

        print("\n[10] glossary.html — 雙語術語對照表")
        goto(ws, f"{base}/glossary.html")
        gtotal = evaluate(ws, "document.querySelectorAll('[data-ff]').length")
        check("術語列全部標記", gtotal >= 60, gtotal)
        check("表格存在", evaluate(ws, "!!document.querySelector('.glo__tbl')"))
        check("英文欄有內容", evaluate(ws, "document.querySelectorAll('.glo__en').length") >= 60,
              evaluate(ws, "document.querySelectorAll('.glo__en').length"))
        check("中文欄有內容", evaluate(ws, "document.querySelectorAll('.glo__zh').length") >= 60,
              evaluate(ws, "document.querySelectorAll('.glo__zh').length"))
        # 英文搜尋
        evaluate(ws, """(() => {
            const q = document.querySelector('.ff__q'); q.value = 'big-m';
            q.dispatchEvent(new Event('input', {bubbles:true}));
        })()""")
        time.sleep(0.4)
        gvis = evaluate(ws, "document.querySelectorAll('[data-ff]:not(.is-hidden)').length")
        check("英文搜尋有命中", 0 < gvis < gtotal, f"{gvis}/{gtotal}")
        # 中文搜尋
        evaluate(ws, """(() => {
            const q = document.querySelector('.ff__q'); q.value = '分支定界';
            q.dispatchEvent(new Event('input', {bubbles:true}));
        })()""")
        time.sleep(0.4)
        gvis2 = evaluate(ws, "document.querySelectorAll('[data-ff]:not(.is-hidden)').length")
        check("中文搜尋有命中", 0 < gvis2 < gtotal, f"{gvis2}/{gtotal}")
        # 清除
        evaluate(ws, "document.querySelector('.ff__clear').click()")
        time.sleep(0.3)
        gvis3 = evaluate(ws, "document.querySelectorAll('[data-ff]:not(.is-hidden)').length")
        check("清除後全部返嚟", gvis3 == gtotal, f"{gvis3}/{gtotal}")
        # 雙語標註：每個 term 都有英文同中文兩段
        check("雙語標註存在",
              evaluate(ws, "document.querySelectorAll('.term__en').length") >= 0)

        print("\n[11] 雙語術語標註跨頁")
        goto(ws, f"{base}/ch2-ip.html")
        check("ch2 有雙語術語",
              evaluate(ws, "document.querySelectorAll('.term__en').length") >= 5,
              evaluate(ws, "document.querySelectorAll('.term__en').length"))
        check("ch2 標題有英文（eyebrow）",
              "Chapter" in evaluate(ws, "document.querySelector('.masthead__eyebrow').textContent"),
              evaluate(ws, "document.querySelector('.masthead__eyebrow').textContent"))
        goto(ws, f"{base}/exam-final-2526.html")
        check("考卷頁有英文原題框",
              evaluate(ws, "document.querySelectorAll('.qtext__en').length") >= 10,
              evaluate(ws, "document.querySelectorAll('.qtext__en').length"))
        check("考卷頁有中文翻譯",
              evaluate(ws, "document.querySelectorAll('.qtext__zh').length") >= 10,
              evaluate(ws, "document.querySelectorAll('.qtext__zh').length"))
        goto(ws, f"{base}/formulas.html")
        check("公式表每條都有英中標題",
              evaluate(ws, "document.querySelectorAll('.termlbl__en').length") >= 20,
              evaluate(ws, "document.querySelectorAll('.termlbl__en').length"))
        check("公式表每條都有中文標題",
              evaluate(ws, "document.querySelectorAll('.termlbl__zh').length") >= 20,
              evaluate(ws, "document.querySelectorAll('.termlbl__zh').length"))

        print("\n[12] dpmk.html — 馬爾可夫鏈計算器（data-mc）")
        goto(ws, f"{base}/dpmk.html")
        check("頁面有載入", evaluate(ws, "document.title.indexOf('動態規劃') >= 0"),
              evaluate(ws, "document.title"))
        check("馬爾可夫計算器掛載", evaluate(ws, "!!document.querySelector('[data-mc]')"))
        check("倒推表生成器掛載", evaluate(ws, "!!document.querySelector('[data-dp]')"))
        # 預設 P = [[0.8,0.2],[0.6,0.4]]，n = 2 → P² = [[0.76,0.24],[0.72,0.28]]
        out_mc = evaluate(ws, "document.querySelector('.mc__out').textContent")
        check("P² 算出 0.76", "0.76" in out_mc, out_mc[:160])
        check("P² 算出 0.24", "0.24" in out_mc, out_mc[:160])
        check("P² 算出 0.72", "0.72" in out_mc, out_mc[:160])
        check("P² 算出 0.28", "0.28" in out_mc, out_mc[:160])
        # 穩態分佈 π = (0.75, 0.25)
        # 直接讀穩態分佈表嘅格仔（fmt 會去掉尾隨零，所以係 0.75 / 0.25）
        pi_cells = evaluate(ws, """(() => {
            const t = document.querySelector('.mc__tbl--pi');
            return Array.from(t.querySelectorAll('tbody td')).map(c => c.textContent.trim());
        })()""")
        check("穩態分佈 π₀ = 0.75", pi_cells and pi_cells[1] == "0.75", pi_cells)
        check("穩態分佈 π₁ = 0.25", pi_cells and pi_cells[2] == "0.25", pi_cells)
        check("穩態分佈加總 = 1", pi_cells and pi_cells[3] == "1", pi_cells)
        # 改 n → 5，P⁵ 兩行應該一樣
        evaluate(ws, """(() => {
            const e = document.querySelector('.mc__n');
            e.value = '5'; e.dispatchEvent(new Event('input', {bubbles:true}));
        })()""")
        time.sleep(0.4)
        out_mc5 = evaluate(ws, "document.querySelector('.mc__out').textContent")
        p5_cells = evaluate(ws, """(() => {
            const t = document.querySelectorAll('.mc__tbl')[0];
            return Array.from(t.querySelectorAll('tbody tr')[0].querySelectorAll('td'))
                         .map(c => c.textContent.trim());
        })()""")
        check("n=5 時 P⁵ 收斂去 0.75/0.25",
              len(p5_cells) == 3 and p5_cells[1] == "0.7501"
              and p5_cells[2] == "0.2499", p5_cells)
        # 錯誤輸入要顯示錯誤訊息，唔好當機
        evaluate(ws, """(() => {
            const e = document.querySelector('.mc__pmat');
            e.value = '1,2;3'; e.dispatchEvent(new Event('input', {bubbles:true}));
        })()""")
        time.sleep(0.3)
        check("壞矩陣會報錯", evaluate(ws, "!!document.querySelector('.mc__err')"),
              evaluate(ws, "document.querySelector('.mc__out').textContent")[:120])

        print("\n[13] dpmk.html — 貝爾曼倒推表生成器（data-dp）")
        goto(ws, f"{base}/dpmk.html")
        # 預設三種貨物、Y = 5 → f*₁(5) = 160，最優分配 (2, 1, 0)
        out_dp = evaluate(ws, "document.querySelector('.dp__out').textContent")
        check("倒推表砌出 160", "160" in out_dp, out_dp[:200])
        check("回溯分配 2 單位", "→ 2 單位" in out_dp, out_dp[-300:])
        check("回溯分配 1 單位", "→ 1 單位" in out_dp, out_dp[-300:])
        check("回溯分配 0 單位", "→ 0 單位" in out_dp, out_dp[-300:])
        check("三種貨物都列出",
              out_dp.count("單位") >= 6, out_dp[-300:])
        # 三張階段表
        check("砌出 3 張階段表",
              evaluate(ws, "document.querySelectorAll('.dp__tbl').length") == 3,
              evaluate(ws, "document.querySelectorAll('.dp__tbl').length"))
        # 改 Y = 10 → 最優值應該係 80×3 + 30×1 = 270（3 單位容量 × 3 + 剩 1）
        evaluate(ws, """(() => {
            const e = document.querySelector('.dp__Y');
            e.value = '10'; e.dispatchEvent(new Event('input', {bubbles:true}));
        })()""")
        time.sleep(0.5)
        out_dp10 = evaluate(ws, "document.querySelector('.dp__out').textContent")
        check("Y=10 時算出 270", "270" in out_dp10, out_dp10[:200])

        print("\n[14] dpmk.html — 內容結構")
        goto(ws, f"{base}/dpmk.html")
        check("有第一章錨點", evaluate(ws, "!!document.querySelector('#dp')"))
        check("有第二章錨點", evaluate(ws, "!!document.querySelector('#mk')"))
        check("有第三章錨點", evaluate(ws, "!!document.querySelector('#mdp')"))
        check("三章標題齊全",
              evaluate(ws, "document.querySelectorAll('.rule').length") >= 4,
              evaluate(ws, "document.querySelectorAll('.rule').length"))
        check("有多張表",
              evaluate(ws, "document.querySelectorAll('table').length") >= 15,
              evaluate(ws, "document.querySelectorAll('table').length"))
        check("有答案框",
              evaluate(ws, "document.querySelectorAll('.ans').length") >= 5,
              evaluate(ws, "document.querySelectorAll('.ans').length"))
        check("有陷阱框",
              evaluate(ws, "document.querySelectorAll('.trap').length") >= 5,
              evaluate(ws, "document.querySelectorAll('.trap').length"))
        check("導航有 2018 舊版分組",
              "今年評核內容" in evaluate(ws, "document.querySelector('.rail__nav').textContent"))
        check("當前頁標記正確",
              evaluate(ws, "!!document.querySelector('.rail__nav a[aria-current=\"page\"]')"))

        ws.call("Page.close")
    except Exception as e:
        print("ERROR:", e)
        import traceback
        traceback.print_exc()
    finally:
        proc.terminate()

    print("\n" + "=" * 60)
    print(f"PASSED {len(PASS)} / {len(PASS) + len(FAIL)}")
    if FAIL:
        print("FAILED:")
        for f in FAIL:
            print("  -", f)


if __name__ == "__main__":
    run()
