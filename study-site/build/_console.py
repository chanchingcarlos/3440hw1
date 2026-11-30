#!/usr/bin/env python3
"""Capture console errors / exceptions from pages via CDP.

用法：python3 build/_console.py index.html quiz.html ...
"""
import json
import os
import select
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import smoke_test as S


def drain(ws, seconds=1.5):
    """Non-blocking drain of CDP messages for a while."""
    out = []
    deadline = time.time() + seconds
    while time.time() < deadline:
        r, _, _ = select.select([ws.sock], [], [], 0.1)
        if not r:
            continue
        try:
            msg = json.loads(ws.recv())
        except Exception:
            break
        out.append(msg)
    return out


def report(msgs):
    """Print console errors / exceptions; return count of problems."""
    n = 0
    for msg in msgs:
        m = msg.get("method", "")
        if m == "Runtime.consoleAPICalled":
            p = msg["params"]
            if p.get("type") in ("error", "warning"):
                txt = " ".join(str(a.get("value", a.get("description", "")))
                               for a in p.get("args", []))[:400]
                print("  CONSOLE", p.get("type"), txt)
                if p.get("type") == "error":
                    n += 1
        elif m == "Runtime.exceptionThrown":
            d = msg["params"]["exceptionDetails"]
            desc = d.get("exception", {}).get("description", "")[:500]
            print("  EXCEPTION:", d.get("text"), "|", desc)
            n += 1
        elif m == "Log.entryAdded":
            e = msg["params"]["entry"]
            if e.get("level") == "error":
                print("  LOG error", e.get("text", "")[:300])
                n += 1
    return n


def main():
    pages = sys.argv[1:] or ["quiz.html"]
    proc = S.start_chrome()
    if not S.wait_port():
        print("no chrome")
        return 1
    total = 0
    try:
        ws, _ = S.open_tab("about:blank")
        ws.call("Runtime.enable")
        ws.call("Log.enable")
        ws.call("Page.enable")
        base = f"file://{S.SITE}"
        for page in pages:
            ws.call("Page.navigate", {"url": f"{base}/{page}"})
            time.sleep(1.6)
            msgs = drain(ws, 1.2)
            n = report(msgs)
            total += n
            status = "OK" if n == 0 else f"{n} 個問題"
            print(f"===== {page}: {status} =====")
    finally:
        proc.terminate()
    print()
    print(f"總共 {total} 個 console 錯誤/例外")
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
