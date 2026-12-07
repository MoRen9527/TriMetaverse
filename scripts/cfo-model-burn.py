#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cfo-model-burn.py — 席×模型×时段 usage 归因（BOD 2026-12-07 转呈 CEO 令）.

问题：12-06 glm-5.4 额度急烧（coding plan 新窗 13:52 复位后 ~18h 内近 50%）。
本件在 cfo-per-seat-cost.py 口径上加三个维度：
  1) message.model 维度（谁在用哪个模型烧）
  2) 半小时/小时桶曲线（哪时段烧）
  3) top-turn 单请求明细（哪动作烧·带正文首段摘句）

口径照旧（token 实测协议）：token 四分列不折现金；transcript ts=UTC（Z 后缀），
窗口边界按调用方口径归一（+0800 或 Z 均可）。

用法:
  python scripts/cfo-model-burn.py --discover --from "2026-12-05T16:00:00Z" --to "2026-12-06T16:00:00Z"
  python scripts/cfo-model-burn.py --models glm-5.4 --from ... --to ... --top 15 --bucket half
  python scripts/cfo-model-burn.py --selftest
"""
import json
import os
import sys
import glob
import re
import datetime
import tempfile
from collections import defaultdict

PROJ = r"C:\Users\jedih\.claude\projects\D--Code-ai-TriMetaverse"
LOCAL_TZ = datetime.timezone(datetime.timedelta(hours=8))


def _norm(v):
    """时戳归一到 UTC 的 YYYY-MM-DDTHH:MM:SS（带偏移转 UTC·Z/裸 UTC 直取）。"""
    if not v:
        return ""
    v = v.strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S.%f%z"):
        try:
            return datetime.datetime.strptime(v, fmt).astimezone(
                datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
        except Exception:
            continue
    return v.replace("Z", "")[:19]


def _seat_of(path):
    try:
        with open(path, "rb") as fh:
            head = fh.read(4096).decode("utf-8", errors="replace")
    except OSError:
        return "?"
    for pat in (r'"agentName"\s*:\s*"([^"]+)"', r'"customTitle"\s*:\s*"([^"]+)"'):
        m = re.search(pat, head)
        if m and m.group(1).strip():
            return m.group(1).strip()
    return "?"


def _num(v):
    return v if isinstance(v, (int, float)) else 0


def _utc_dates(tfrom, tto):
    """窗口覆盖的 UTC 日期前缀集合（字节快筛用·无窗=空集=不筛）。"""
    out = set()
    try:
        d = datetime.datetime.strptime(_norm(tfrom)[:10], "%Y-%m-%d") if tfrom else None
    except Exception:
        d = None
    if d is None:
        return out
    try:
        d1 = datetime.datetime.strptime(_norm(tto)[:10], "%Y-%m-%d") if tto \
            else datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    except Exception:
        d1 = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    while d <= d1:
        out.add(d.strftime("%Y-%m-%d").encode())
        d += datetime.timedelta(days=1)
    return out


def scan(proj=PROJ, tfrom=None, tto=None, models=None, top_n=0, bucket="half"):
    """单遍扫描：全模型聚合 + （过滤模型）时段桶 + top-turn。

    返回 (agg, hourly, tops, found)：
      agg[(seat, model)] = {msgs,input,output,cache_read,cache_create}
      hourly[label]      = [msgs,input,output,cacheR,cacheC]  （仅 models 过滤命中者）
      tops               = [(total_in_bill, ts, seat, model, i,o,cr,cc, snip)]
      found[model]       = {msgs, seats:set}
    """
    agg = defaultdict(lambda: {"msgs": 0, "input": 0, "output": 0,
                               "cache_read": 0, "cache_create": 0})
    hourly = defaultdict(lambda: [0, 0, 0, 0, 0])
    tops = []
    found = defaultdict(lambda: {"msgs": 0, "seats": set()})
    day_pref = _utc_dates(tfrom, tto)
    for path in glob.glob(os.path.join(proj, "*.jsonl")):
        seat = _seat_of(path)
        try:
            with open(path, "rb") as fh:
                for raw in fh:
                    if b'"usage"' not in raw:
                        continue
                    if day_pref and not any(p in raw for p in day_pref):
                        continue
                    try:
                        obj = json.loads(raw)
                    except Exception:
                        continue
                    ts = str(obj.get("timestamp") or "")
                    if tfrom or tto:
                        n = _norm(ts)
                        if tfrom and n < _norm(tfrom):
                            continue
                        if tto and n > _norm(tto):
                            continue
                    msg = obj.get("message") if isinstance(obj.get("message"), dict) else {}
                    u = msg.get("usage") if isinstance(msg.get("usage"), dict) else None
                    if not isinstance(u, dict):
                        continue
                    model = str(msg.get("model") or "?")
                    found[model]["msgs"] += 1
                    found[model]["seats"].add(seat)
                    i = _num(u.get("input_tokens"))
                    o = _num(u.get("output_tokens"))
                    cr = _num(u.get("cache_read_input_tokens"))
                    cc = _num(u.get("cache_creation_input_tokens"))
                    r = agg[(seat, model)]
                    r["msgs"] += 1
                    r["input"] += i
                    r["output"] += o
                    r["cache_read"] += cr
                    r["cache_create"] += cc
                    if models and not any(mk in model for mk in models):
                        continue
                    try:
                        hh = datetime.datetime.strptime(
                            _norm(ts), "%Y-%m-%dT%H:%M:%S").replace(
                            tzinfo=datetime.timezone.utc).astimezone(LOCAL_TZ)
                        if bucket == "half":
                            label = hh.strftime("%m-%d %H:") + ("00" if hh.minute < 30 else "30")
                        else:
                            label = hh.strftime("%m-%d %H时")
                    except Exception:
                        label = "?"
                    hb = hourly[label]
                    hb[0] += 1
                    hb[1] += i
                    hb[2] += o
                    hb[3] += cr
                    hb[4] += cc
                    if top_n:
                        snip = ""
                        c = msg.get("content")
                        if isinstance(c, list):
                            for blk in c:
                                if isinstance(blk, dict) and blk.get("type") == "text" and blk.get("text"):
                                    snip = str(blk["text"])[:110].replace("\n", " ")
                                    break
                        elif isinstance(c, str):
                            snip = c[:110].replace("\n", " ")
                        tops.append((i + cr + cc, ts, seat, model, i, o, cr, cc, snip))
        except OSError:
            continue
    tops.sort(key=lambda x: -x[0])
    return agg, hourly, (tops[:top_n] if top_n else []), found


def _fmt(n):
    return "{:,}".format(n)


def report(agg, hourly, tops, found, models=None):
    print("== model discovery (window) ==")
    for m in sorted(found, key=lambda x: -found[x]["msgs"]):
        f = found[m]
        print("  %-28s msgs=%-6d seats=%s" % (m, f["msgs"], ",".join(sorted(f["seats"])[:8])))
    print()
    print("== per-seat x model ==")
    print("%-10s %-26s %7s %13s %11s %15s %13s %12s" %
          ("seat", "model", "msgs", "input", "output", "cache_read", "cache_create", "avg_ctx"))
    rows = sorted(agg.items(), key=lambda kv: -(kv[1]["input"] + kv[1]["cache_read"]))
    for (seat, model), r in rows:
        avg = (r["input"] + r["cache_read"]) // r["msgs"] if r["msgs"] else 0
        print("%-10s %-26s %7d %13s %11s %15s %13s %12s" %
              (seat, model, r["msgs"], _fmt(r["input"]), _fmt(r["output"]),
               _fmt(r["cache_read"]), _fmt(r["cache_create"]), _fmt(avg)))
    print()
    print("== time buckets (local +0800, filtered models: %s) ==" % (models or "ALL"))
    for label in sorted(hourly):
        hb = hourly[label]
        print("  %s  msgs=%-6d in=%-11s out=%-9s cacheR=%-14s cacheC=%s" %
              (label, hb[0], _fmt(hb[1]), _fmt(hb[2]), _fmt(hb[3]), _fmt(hb[4])))
    if tops:
        print()
        print("== top turns by billed-input (in+cacheR) ==")
        for k, (tot, ts, seat, model, i, o, cr, cc, snip) in enumerate(tops, 1):
            print("  #%02d %s %s/%s in=%s cacheR=%s out=%s" %
                  (k, ts, seat, model, _fmt(i), _fmt(cr), _fmt(o)))
            print("      | %s" % snip)


def _selftest():
    d = tempfile.mkdtemp()

    def mk(name, seat, rows):
        p = os.path.join(d, name)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"agentName": seat}) + "\n")
            for ts, model, it, ot in rows:
                fh.write(json.dumps({
                    "timestamp": ts,
                    "message": {"model": model,
                                "content": [{"type": "text", "text": "hello turn"}],
                                "usage": {"input_tokens": it, "output_tokens": ot,
                                          "cache_read_input_tokens": 0,
                                          "cache_creation_input_tokens": 0}}}) + "\n")
        return p

    mk("a.jsonl", "m-cos", [
        ("2026-12-06T06:10:00.000Z", "glm-5.4", 1000, 100),    # 14:10 local
        ("2026-12-06T14:55:00.000Z", "glm-5.4", 2000, 200),    # 22:55 local
        ("2026-12-06T15:30:00.000Z", "glm-5.4", 4000, 400),    # 23:30 local
    ])
    mk("b.jsonl", "m-fsd", [
        ("2026-12-06T07:00:00.000Z", "glm-5.3-flash", 50, 5),  # 15:00 local
        ("2026-12-06T06:20:00.000Z", "glm-5.4", 300, 30),      # 14:20 local
    ])
    ok = True
    agg, hourly, tops, found = scan(proj=d, tfrom="2026-12-06T05:52:00Z",
                                    tto="2026-12-06T16:00:00Z",
                                    models=["glm-5.4"], top_n=2, bucket="half")
    if found.get("glm-5.4", {}).get("msgs") != 4:
        print("st1 FAIL discover", dict(found)); ok = False
    if agg.get(("m-cos", "glm-5.4"), {}).get("input") != 7000:
        print("st2 FAIL agg", agg); ok = False
    # 设计：agg 全模型聚合（过滤只作用于 hourly/tops）——5.3-flash 应在 agg、不在 hourly
    if agg.get(("m-fsd", "glm-5.3-flash"), {}).get("input") != 50:
        print("st3 FAIL agg-all-models", agg); ok = False
    if hourly.get("12-06 15:00"):
        print("st3b FAIL hourly filter leaked", hourly); ok = False
    if hourly.get("12-06 14:00", [0]*5)[1] != 1300:      # 1000+300
        print("st4 FAIL halfhour 14:00", hourly); ok = False
    if not tops or tops[0][0] != 4000:
        print("st5 FAIL top", tops); ok = False
    # 无窗口全量
    agg2, _, _, found2 = scan(proj=d)
    if found2.get("glm-5.3-flash", {}).get("msgs") != 1:
        print("st6 FAIL all-window", dict(found2)); ok = False
    print("selftest %s" % ("6/6 PASS" if ok else "FAILED"))
    return 0 if ok else 1


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    tfrom = tto = None
    models = None
    top_n = 0
    bucket = "half"
    for i, a in enumerate(argv):
        if a == "--from" and i + 1 < len(argv):
            tfrom = argv[i + 1]
        elif a == "--to" and i + 1 < len(argv):
            tto = argv[i + 1]
        elif a == "--models" and i + 1 < len(argv):
            models = [x for x in argv[i + 1].split(",") if x]
        elif a == "--top" and i + 1 < len(argv):
            top_n = int(argv[i + 1])
        elif a == "--bucket" and i + 1 < len(argv):
            bucket = argv[i + 1]
    if "--selftest" in argv:
        return _selftest()
    agg, hourly, tops, found = scan(tfrom=tfrom, tto=tto, models=models,
                                    top_n=top_n, bucket=bucket)
    print("window: %s -> %s | filter=%s | bucket=%s" %
          (tfrom or "-inf", tto or "+inf", models or "ALL", bucket))
    report(agg, hourly, tops, found, models)
    print("\n注：token 四分列不折现金（CEO 11-23 口径）；额度 % 映射为供应商侧，本地不可推。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
