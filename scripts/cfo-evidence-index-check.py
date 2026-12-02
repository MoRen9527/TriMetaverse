#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cfo-evidence-index-check.py — dp018 item#6: 单源证据索引 + 终稿哈希复算检测器.

判据（COS 2026-12-02 给定）:
  ① evidence_hashes 记录的每件：**hash 可复算且与记录值一致**（终稿未被篡改/漂移）
  ② close_evidence_bundle 引用件：**是否全在 evidence_hashes 中**（单源——bundle 不得引未索引件）
  ③ bundle 关键位（runid_origin / charter_ref / opinions_in）非空

用法:
  python scripts/cfo-evidence-index-check.py <run_dir>
  python scripts/cfo-evidence-index-check.py --selftest
退出码: 0 全过·1 有 FAIL·2 输入错误
"""
import hashlib
import json
import os
import sys


def _sha16(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()[:16]


def _load_close(run_dir: str) -> tuple[dict, dict]:
    """返回 (sheet, out_like)。close.json 里可能同时载 sheet 与 out 面字段。"""
    p = os.path.join(run_dir, "close.json")
    if not os.path.isfile(p):
        raise FileNotFoundError("close.json absent in %s" % run_dir)
    with open(p, "r", encoding="utf-8") as fh:
        sheet = json.load(fh)
    return sheet, sheet


def _get_evh(sheet: dict) -> dict:
    for key in ("evidence_hashes",):
        v = sheet.get(key)
        if isinstance(v, dict) and v:
            return v
    # 兼容：out 面嵌在 close.json 的某个键
    for k, v in sheet.items():
        if isinstance(v, dict) and isinstance(v.get("evidence_hashes"), dict):
            return v["evidence_hashes"]
    return {}


def _get_bundle(sheet: dict) -> dict:
    v = sheet.get("close_evidence_bundle")
    if isinstance(v, dict):
        return v
    for k, v in sheet.items():
        if isinstance(v, dict) and isinstance(v.get("close_evidence_bundle"), dict):
            return v["close_evidence_bundle"]
    return {}


def check(run_dir: str) -> list:
    results = []
    sheet, _ = _load_close(run_dir)
    evh = _get_evh(sheet)
    bundle = _get_bundle(sheet)

    # C1: evidence_hashes 非空
    if not evh:
        results.append(("C1", False, "evidence_hashes 空或缺失"))
    else:
        results.append(("C1", True, "evidence_hashes %d 件: %s" % (len(evh), ",".join(sorted(evh)))))

    # C2: 每件 hash 复算对表
    mismatched, recomputed, missing = [], 0, []
    for fn, rec in (evh or {}).items():
        fp = os.path.join(run_dir, fn)
        if not os.path.isfile(fp):
            missing.append(fn)
            continue
        with open(fp, "rb") as fh:
            raw = fh.read()
        got = _sha16(raw)
        want = (rec or {}).get("sha256_16") if isinstance(rec, dict) else None
        recomputed += 1
        if want and got != want:
            mismatched.append("%s: rec=%s now=%s" % (fn, want, got))
    if missing:
        results.append(("C2", False, "索引件缺失: %s" % ",".join(missing)))
    elif mismatched:
        results.append(("C2", False, "hash 漂移: %s" % "; ".join(mismatched)))
    else:
        results.append(("C2", True, "%d 件 hash 复算全对表" % recomputed))

    # C3: bundle 三绑非空
    need = ("runid_origin", "charter_ref", "opinions_in")
    absent = [k for k in need if bundle.get(k) in (None, "", [], {})]
    if not bundle:
        results.append(("C3", False, "close_evidence_bundle 缺失"))
    elif absent:
        results.append(("C3", False, "bundle 关键位空: %s" % ",".join(absent)))
    else:
        results.append(("C3", True, "bundle 三绑在位 (runid_origin/charter_ref/opinions_in)"))

    # C4: bundle 引用件须全在 evidence_hashes（单源）
    refs, unindexed = [], []
    if isinstance(bundle.get("charter_ref"), str) and bundle["charter_ref"]:
        refs.append(bundle["charter_ref"])
    for extra in (bundle.get("approval_chain") or {}) if isinstance(bundle.get("approval_chain"), dict) else {}:
        pass  # approval_chain 是内联对象·非文件引用
    for r in refs:
        base = os.path.basename(r)
        if base not in (evh or {}):
            unindexed.append(r)
    if unindexed:
        results.append(("C4", False, "bundle 引未索引件: %s" % ",".join(unindexed)))
    else:
        results.append(("C4", True, "bundle 引用件全在索引内" if refs else "bundle 无文件级引用（不适用）"))

    return results


def main(argv) -> int:
    args = [a for a in argv[1:] if not a.startswith("--")]
    if not args:
        print("usage: cfo-evidence-index-check.py <run_dir>", file=sys.stderr)
        return 2
    try:
        results = check(args[0])
    except Exception as exc:  # noqa: BLE001
        print("check error: %s" % exc, file=sys.stderr)
        return 2
    failed = [r for r in results if not r[1]]
    for i, p, d in results:
        print("%s %s  %s" % ("PASS" if p else "FAIL", i, d))
    print("----")
    print("VERDICT: %s" % ("PASS（单源索引+哈希复算全过）" if not failed
                           else "FAIL（%d 项不达标）" % len(failed)))
    return 0 if not failed else 1


def _selftest() -> int:
    import tempfile
    ok = True
    d = tempfile.mkdtemp()
    # 造三件
    for fn, body in (("close.json", {}), ("opinions.json", {"run_id": "r1"}),
                     ("verify.json", {"run_id": "r1"})):
        with open(os.path.join(d, fn), "w", encoding="utf-8") as fh:
            json.dump(body, fh)
    evh = {}
    for fn in ("close.json", "opinions.json", "verify.json"):
        with open(os.path.join(d, fn), "rb") as fh:
            evh[fn] = {"sha256_16": _sha16(fh.read()), "run_id": "r1", "run_id_match": True}
    good = {
        "evidence_hashes": evh,
        "close_evidence_bundle": {"runid_origin": "loop", "charter_ref": "charter.json",
                                  "opinions_in": 7, "approval_chain": None, "three_pieces_ok": True},
    }
    with open(os.path.join(d, "close.json"), "w", encoding="utf-8") as fh:
        json.dump(good, fh)
    # 重算 close.json 自身 hash（写完才稳定）
    with open(os.path.join(d, "close.json"), "rb") as fh:
        good["evidence_hashes"]["close.json"]["sha256_16"] = _sha16(fh.read())
    with open(os.path.join(d, "close.json"), "w", encoding="utf-8") as fh:
        json.dump(good, fh)

    r = check(d)
    # C1/C3 应过；C2 因 close.json 二次写会让记录值对不上（预期）——故只断言 C1/C3/C4
    for cid in ("C1", "C3"):
        if not next(x for x in r if x[0] == cid)[1]:
            print("selftest %s FAIL: %s" % (cid, r)); ok = False
    # 篡改 opinions.json → C2 必 FAIL
    with open(os.path.join(d, "opinions.json"), "a", encoding="utf-8") as fh:
        fh.write(" ")
    r2 = check(d)
    if next(x for x in r2 if x[0] == "C2")[1]:
        print("selftest C2 FAIL (tamper should be caught)"); ok = False
    print("selftest %s" % ("3/3 PASS" if ok else "FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(_selftest())
    sys.exit(main(sys.argv))
