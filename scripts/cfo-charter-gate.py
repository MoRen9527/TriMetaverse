#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cfo-charter-gate.py — 「无正确任务书 → CFO 直接拦」机械检测器.

CEO 2026-12-02 08:25 铁律实现。六项判据（缺一即拦）:
  R1 签批态   : status == approved  或 卷内 CEO 明示令
  R2 当轮面   : 路径含 charter-staging/<rid>/（rid 由调用方给或从路径推断）
  R3 长格式   : 周目录名匹配 ^\\d{4}-W\\d{2}$
  R4 两账未派 : cost_gate.executed_at 空 且 无 run_id 绑定
  R5 cost_gate齐: 存在且 gate_owner==CFO 且 rail 非空 且 hard_stop_line 不含旧错禁词
  R6 面域对齐 : rail 与 hard_stop_line 语义不矛盾（DS 轨不写 GLM 周窗线；GLM 轨不写平台 402）

用法:
  python scripts/cfo-charter-gate.py <charter.json> [--rid <rid>] [--json]
退出码: 0 = 六项全 PASS；1 = 有 FAIL；2 = 输入错误
"""
import json
import os
import re
import sys

# 旧错禁词：DS<20「硬停」被误当全局线的错误表述（2026-11-30 勘正）
STALE_PHRASES = [
    "DS<20 硬停", "DS<20硬停", "DS 余额<20 硬停", "DS余额<20硬停",
]
LONG_WEEK_RE = re.compile(r"(?<!\d)(\d{4}-W\d{2})(?!\d)")
SHORT_WEEK_RE = re.compile(r"(?<![\d-])W(\d{2})(?!\d)")


def _load(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def check_r1(doc):
    """签批态：authorization.status（嵌套·实盘主位）或顶层 status == approved，或卷内 CEO 明示令。"""
    auth = doc.get("authorization") or {}
    status = (auth.get("status") or doc.get("status") or "").strip().lower()
    if status == "approved":
        return True, "status=approved（authorization 位=%s）" % ("是" if auth.get("status") else "否")
    blob = json.dumps(doc, ensure_ascii=False)
    if re.search(r"CEO\s*(?:明示|直令|令在卷)", blob):
        return True, "CEO 明示令在卷"
    return False, "status=%r 且无 CEO 明示令" % (status or None,)


def check_r2(path, rid=None):
    """当轮面：路径含 charter-staging/<rid>/。"""
    norm = path.replace("\\", "/")
    m = re.search(r"charter-staging/([^/]+)/", norm)
    if not m:
        return False, "路径不含 charter-staging/<rid>/"
    found = m.group(1)
    if rid and found != rid:
        return False, "轮目录=%r 非当轮 rid=%r" % (found, rid)
    return True, "轮目录=%s" % found


def check_r3(path):
    """长格式：周目录须为 2026-W49 形，不得为 W49。"""
    norm = path.replace("\\", "/")
    segs = norm.split("/")
    week_segs = [s for s in segs if re.match(r"^(\d{4}-W\d{2}|W\d{2})$", s)]
    if not week_segs:
        return True, "路径无周目录段（不适用）"
    bad = [s for s in week_segs if SHORT_WEEK_RE.fullmatch(s)]
    if bad:
        return False, "短格式周目录=%s" % ",".join(bad)
    ok = [s for s in week_segs if LONG_WEEK_RE.fullmatch(s)]
    return (True, "长格式=%s" % ",".join(ok)) if ok else (True, "无周目录段")


def check_r4(doc):
    """两账未派：cost_gate.executed_at 空 且 无 run_id。"""
    cg = doc.get("cost_gate") or {}
    if not isinstance(cg, dict):
        cg = {}
    executed = cg.get("executed_at")
    run_id = doc.get("run_id") or cg.get("run_id")
    if executed:
        return False, "已消费 executed_at=%s" % executed
    if run_id:
        return False, "已在途 run_id=%s" % run_id
    return True, "未消费未在途"


def check_r5(doc):
    """cost_gate 齐：存在 + gate_owner=CFO + rail 非空 + 无旧错禁词."""
    cg = doc.get("cost_gate")
    if not cg or not isinstance(cg, dict):
        return False, "cost_gate 缺失"
    owner = (cg.get("gate_owner") or "").strip()
    if owner.upper() not in ("CFO", "CHIEFFINANCIALOFFICER"):
        return False, "gate_owner=%r 非 CFO" % owner
    rail = (cg.get("rail") or "").strip()
    if not rail:
        return False, "rail 空"
    stop = cg.get("hard_stop_line") or ""
    hits = [p for p in STALE_PHRASES if p in stop]
    if hits:
        return False, "hard_stop_line 含旧错禁词=%s" % ",".join(hits)
    return True, "gate_owner=CFO rail=%s" % rail


def check_r6(doc):
    """面域对齐：rail 与 hard_stop_line 不语义矛盾."""
    cg = doc.get("cost_gate") or {}
    rail = (cg.get("rail") or "").upper()
    stop = cg.get("hard_stop_line") or ""
    is_ds = "DS" in rail or "DEEPSEEK" in rail
    # 2026-12-02 修：rail 常含「不耗 GLM 周窗」等说明语，含「GLM」字样≠GLM 轨。
    # 判据：主述为 DS（含 DS/deepseek）即为 DS 轨；仅当无 DS 主述且含 GLM 才判 GLM 轨。
    is_glm = (not is_ds) and ("GLM" in rail)
    if is_ds and re.search(r"(周窗|周限额|GLM\s*周)", stop):
        return False, "DS 轨写了 GLM 周窗线（轨别混用）"
    if is_glm and re.search(r"(平台\s*402|402/insufficient|402 为准)", stop):
        return False, "GLM 轨写了平台 402 线（轨别混用）"
    return True, "rail/停线语义一致"


def check_r7(path):
    """当周面：周目录须为当周（CEO 2026-12-02「合并任务书不在当轮扫描面」正是白点火主因之一）.

    跨周施工须显式特批：卷内 `week_exception` 非空且含批准人字样方放行。
    """
    import datetime
    norm = path.replace("\\", "/")
    weeks = re.findall(r"(?<!\d)(\d{4}-W\d{2})(?!\d)", norm)
    if not weeks:
        return True, "路径无长格式周目录段（不适用）"
    iso = datetime.date.today().isocalendar()
    cur = "%d-W%02d" % (iso[0], iso[1])
    if cur in weeks:
        return True, "当周=%s" % cur
    # 跨周：须有特批标记（由 check_r7 直接读文件·此处只判路径·特批在 run() 内合并）
    return False, "周目录=%s 非当周=%s（跨周须 week_exception 特批）" % (",".join(sorted(set(weeks))), cur)


def check_r7_exception(doc):
    """跨周特批：卷内 week_exception 非空且含批准人字样。"""
    exc = doc.get("week_exception")
    if exc and isinstance(exc, dict) and (exc.get("approved_by") or "").strip():
        return True, "跨周特批=%s" % exc.get("approved_by")
    return False, "无 week_exception 特批"


def run(path, rid=None):
    doc = _load(path)
    results = []
    results.append(("R1",) + check_r1(doc))
    results.append(("R2",) + check_r2(path, rid))
    results.append(("R3",) + check_r3(path))
    results.append(("R4",) + check_r4(doc))
    results.append(("R5",) + check_r5(doc))
    results.append(("R6",) + check_r6(doc))
    r7p, r7d = check_r7(path)
    if not r7p:  # 跨周：查特批·有则放行并注明
        r7e, r7ed = check_r7_exception(doc)
        if r7e:
            r7p, r7d = True, r7d + " → " + r7ed
    results.append(("R7", r7p, r7d))
    return results


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    as_json = "--json" in argv
    rid = None
    for i, a in enumerate(argv[1:]):
        if a == "--rid" and i + 2 < len(argv):
            rid = argv[i + 2]
    if not args:
        print("usage: cfo-charter-gate.py <charter.json> [--rid <rid>] [--json]",
              file=sys.stderr)
        return 2
    path = args[0]
    if not os.path.exists(path):
        print("input not found: %s" % path, file=sys.stderr)
        return 2
    try:
        results = run(path, rid)
    except Exception as exc:  # noqa: BLE001
        print("gate error: %s" % exc, file=sys.stderr)
        return 2
    failed = [r for r in results if not r[1]]
    if as_json:
        print(json.dumps({
            "path": path, "rid": rid, "pass": not failed,
            "items": [{"id": i, "pass": p, "detail": d} for i, p, d in results],
        }, ensure_ascii=False, indent=2))
    else:
        for i, p, d in results:
            print("%s %s  %s" % ("PASS" if p else "FAIL", i, d))
        print("----")
        print("VERDICT: %s" % ("PASS（六项全过·可签 R 项）" if not failed
                               else "FAIL（%d 项不达标·不签 R 项·点火不发生）" % len(failed)))
    return 0 if not failed else 1


def _selftest():
    import tempfile
    ok = True

    def mk(doc):
        fd, p = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False)
        return p

    good = {
        "status": "approved",
        "cost_gate": {
            "gate_owner": "CFO",
            "rail": "DS（deepseek-flash）",
            "hard_stop_line": "无我方全局 DS 停线·真断供=平台 402/insufficient balance",
        },
    }
    base = "docs/workflow/operating-records/2026-W49/charter-staging/dp999-demo/TC-20261202-999.json"

    # 1 全过（临时文件不在 charter-staging 下·故只断言字段类四项·R2/R3 路径类单测）
    p = mk(good)
    r = run(p, rid="dp999-demo")
    field_results = [x for x in r if x[0] in ("R1", "R4", "R5", "R6")]
    if not all(x[1] for x in field_results):
        print("selftest1 FAIL (fields)", field_results); ok = False
    os.unlink(p)
    r2_ok, _ = check_r2(base, rid="dp999-demo")
    if not r2_ok:
        print("selftest1b FAIL (R2 on real path)"); ok = False
    r2_bad, _ = check_r2(base, rid="dp888-other")
    if r2_bad:
        print("selftest1c FAIL (R2 rid mismatch should fail)"); ok = False

    # 2 短格式周目录 -> R3 FAIL（直接测判据函数·不依赖文件存在）
    r3_bad, _ = check_r3(base.replace("/2026-W49/", "/W49/"))
    if r3_bad:
        print("selftest2 FAIL (short week should fail)"); ok = False
    r3_ok, _ = check_r3(base)
    if not r3_ok:
        print("selftest2b FAIL (long week should pass)"); ok = False

    # 3 旧错措辞 -> R5 FAIL
    bad = json.loads(json.dumps(good))
    bad["cost_gate"]["hard_stop_line"] = "DS<20 硬停"
    p = mk(bad)
    r = run(p, rid="dp999-demo")
    if next(x for x in r if x[0] == "R5")[1]:
        print("selftest3 FAIL"); ok = False
    os.unlink(p)

    # 4 未批 -> R1 FAIL
    bad2 = json.loads(json.dumps(good)); bad2["status"] = "pending_approval"
    p = mk(bad2)
    r = run(p, rid="dp999-demo")
    if next(x for x in r if x[0] == "R1")[1]:
        print("selftest4 FAIL"); ok = False
    os.unlink(p)

    # 5 已执行 -> R4 FAIL
    bad3 = json.loads(json.dumps(good))
    bad3["cost_gate"]["executed_at"] = "2026-12-01T20:00:00+0800"
    p = mk(bad3)
    r = run(p, rid="dp999-demo")
    if next(x for x in r if x[0] == "R4")[1]:
        print("selftest5 FAIL"); ok = False
    os.unlink(p)

    # 6 轨别混用 -> R6 FAIL（DS 轨写 GLM 周窗线）
    bad4 = json.loads(json.dumps(good))
    bad4["cost_gate"]["hard_stop_line"] = "周窗 98% 即停"
    p = mk(bad4)
    r = run(p, rid="dp999-demo")
    if next(x for x in r if x[0] == "R6")[1]:
        print("selftest6 FAIL"); ok = False
    os.unlink(p)

    print("selftest %s" % ("6/6 PASS" if ok else "FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(_selftest())
    sys.exit(main(sys.argv))
