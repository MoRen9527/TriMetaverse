#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cfo-per-seat-cost.py — 按席归因的 token 消耗汇总（COS 2026-12-03 派工）.

原理：每个 transcript (.jsonl) 对应一个会话；会话头部含 `agentName`/`customTitle`
= 席位名。逐行读 usage 累加（字节预筛防大文件慢）。

用法:
  python scripts/cfo-per-seat-cost.py [--from "2026-12-02T22:00:00+0800"] [--to "..."]
  python scripts/cfo-per-seat-cost.py --selftest
输出: 按席汇总的 input/output/cache_read/cache_create tokens + 会话数 + 消息数
"""
import json
import os
import sys
import glob
import datetime

PROJ = r"C:\Users\jedih\.claude\projects\D--Code-ai-TriMetaverse"


def _seat_of(path: str) -> str:
    """从 transcript 头部 4KB 提取席名（agentName 优先·customTitle 次之）。"""
    try:
        with open(path, "rb") as fh:
            head = fh.read(4096).decode("utf-8", errors="replace")
    except OSError:
        return "?"
    # agentName 优先（正则容忍空格：真 transcript 无空格·测试/变体可能有）
    import re as _re
    for pat in (r'"agentName"\s*:\s*"([^"]+)"', r'"customTitle"\s*:\s*"([^"]+)"'):
        m = _re.search(pat, head)
        if m and m.group(1).strip():
            return m.group(1).strip()
    return "?"


def _num(v):
    return v if isinstance(v, (int, float)) else 0


def _in_window(ts: str, tfrom, tto) -> bool:
    """★时区归一（2026-12-06 修）：transcript 时戳是 UTC（Z 后缀），而调用方给的是
    本地 +0800 时点——直接字符串比较会全部落空（本席 15:02 实测 no usage 教训）。
    统一把 ts 与边界都归一到「UTC 的 YYYY-MM-DDTHH:MM:SS」再比。
    """
    if not ts:
        return tfrom is None and tto is None
    import datetime as _dt

    def _norm(v: str) -> str:
        if not v:
            return ""
        v = v.strip()
        # 带 +08:00 / +0800 偏移 → 转 UTC
        for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S.%f%z"):
            try:
                return _dt.datetime.strptime(v, fmt).astimezone(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
            except Exception:
                continue
        # 已是 Z 或裸 UTC
        return v.replace("Z", "")[:19]

    n = _norm(ts)
    if tfrom and n < _norm(tfrom):
        return False
    if tto and n > _norm(tto):
        return False
    return True


def scan(proj=PROJ, tfrom=None, tto=None):
    """返回 {seat: {sessions, messages, input, output, cache_read, cache_create}}."""
    agg = {}
    files = glob.glob(os.path.join(proj, "*.jsonl"))
    day_pref = None
    if tfrom and len(tfrom) >= 10:
        day_pref = tfrom[:10].encode()
    for path in files:
        seat = _seat_of(path)
        rec = agg.setdefault(seat, {"sessions": 0, "messages": 0,
                                    "input": 0, "output": 0,
                                    "cache_read": 0, "cache_create": 0})
        hit = False
        try:
            with open(path, "rb") as fh:
                for raw in fh:
                    if b'"usage"' not in raw:
                        # 仍需判 timestamp 窗口外的行——但无 usage 不计·跳过即可
                        continue
                    try:
                        obj = json.loads(raw)
                    except Exception:
                        continue
                    ts = str(obj.get("timestamp") or "")
                    if not _in_window(ts, tfrom, tto):
                        continue
                    u = (obj.get("message") or {}).get("usage") if isinstance(obj.get("message"), dict) else None
                    if not isinstance(u, dict):
                        u = obj.get("usage") if isinstance(obj.get("usage"), dict) else None
                    if not isinstance(u, dict):
                        continue
                    hit = True
                    rec["messages"] += 1
                    rec["input"] += _num(u.get("input_tokens"))
                    rec["output"] += _num(u.get("output_tokens"))
                    rec["cache_read"] += _num(u.get("cache_read_input_tokens"))
                    rec["cache_create"] += _num(u.get("cache_creation_input_tokens"))
        except OSError:
            continue
        if hit:
            rec["sessions"] += 1
        elif rec["messages"] == 0 and rec["sessions"] == 0:
            # 该席全无命中=不留空席
            if all(v == 0 for v in rec.values()):
                agg.pop(seat, None)
    return agg


def main(argv):
    tfrom = tto = None
    for i, a in enumerate(argv):
        if a == "--from" and i + 1 < len(argv):
            tfrom = argv[i + 1]
        if a == "--to" and i + 1 < len(argv):
            tto = argv[i + 1]
    if "--selftest" in argv:
        return _selftest()
    agg = scan(tfrom=tfrom, tto=tto)
    if not agg:
        print("no usage in window (from=%s to=%s)" % (tfrom, tto))
        return 1
    print("window: %s -> %s" % (tfrom or "-inf", tto or "+inf"))
    print("%-14s %8s %8s %14s %12s %14s %14s" %
          ("seat", "sessions", "msgs", "input", "output", "cache_read", "cache_create"))
    tot = {"sessions": 0, "messages": 0, "input": 0, "output": 0,
           "cache_read": 0, "cache_create": 0}
    for seat in sorted(agg, key=lambda s: -(agg[s]["input"] + agg[s]["output"])):
        r = agg[seat]
        print("%-14s %8d %8d %14d %12d %14d %14d" %
              (seat, r["sessions"], r["messages"], r["input"], r["output"],
               r["cache_read"], r["cache_create"]))
        for k in tot:
            tot[k] += r[k]
    print("-" * 84)
    print("%-14s %8d %8d %14d %12d %14d %14d" %
          ("TOTAL", tot["sessions"], tot["messages"], tot["input"], tot["output"],
           tot["cache_read"], tot["cache_create"]))
    print("\n注：token 四分列不折算现金（CEO 11-23 口径）。")
    print("平衡账=余额差分（本席 DS 读数链）；token 面用于「谁在用」的相对分布。")
    return 0


def _selftest():
    import tempfile
    d = tempfile.mkdtemp()
    # 造两席两文件
    def mk(name, seat, rows):
        p = os.path.join(d, name)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"agentName": seat}) + "\n")
            for ts, it, ot in rows:
                fh.write(json.dumps({"timestamp": ts,
                                     "message": {"usage": {"input_tokens": it, "output_tokens": ot,
                                                           "cache_read_input_tokens": 0,
                                                           "cache_creation_input_tokens": 0}}}) + "\n")
        return p
    mk("a.jsonl", "m-cfo", [("2026-12-03T00:10:00+0800", 100, 20),
                            ("2026-12-03T00:20:00+0800", 200, 30)])
    mk("b.jsonl", "m-coo", [("2026-12-03T00:15:00+0800", 50, 5)])
    agg = scan(proj=d, tfrom="2026-12-03T00:00:00+0800", tto="2026-12-03T01:00:00+0800")
    ok = True
    if agg.get("m-cfo", {}).get("input") != 300:
        print("selftest1 FAIL", agg.get("m-cfo")); ok = False
    if agg.get("m-coo", {}).get("input") != 50:
        print("selftest2 FAIL", agg.get("m-coo")); ok = False
    # 窗口外应被排除
    agg2 = scan(proj=d, tfrom="2026-12-03T00:16:00+0800", tto="2026-12-03T01:00:00+0800")
    if agg2.get("m-cfo", {}).get("input") != 200:
        print("selftest3 FAIL (window)", agg2.get("m-cfo")); ok = False
    print("selftest %s" % ("3/3 PASS" if ok else "FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
