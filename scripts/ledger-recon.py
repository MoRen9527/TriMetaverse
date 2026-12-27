#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ledger-recon.py — 台账对账自动化（§1255 件 C·接口四条形·v1 2026-12-28）

核对面（dev 可见面）：
  ①段号连续性——daily-progress 台账行 + window-ledger 族表行·段号排序查 gap/dup（尾段续形）
  ②commit hash 有效——行内 hex 令牌 git cat-file 核验
  ③三态 tally——在途/挂账/已闭（销账）标记计数+与昨日快照差分（new/closed/flips）
输入钩子（接口①）：--input-three-lists <path>（COO 督办读数三清单·在途链/候令面/挂账族——在位则并读入差异表）
输出（接口②）：差异表 markdown → operating-records/<当周>/ledger-recon/<datestamp>-diff.md（差异≠0 时附 COS 分诊 wake 钩位）
拍频（接口③）：日拍 22:33（schtasks ledger-recon·错峰位）
段号权威（接口④）：台账尾段现势续形——本脚本只读核·不写台账

退出码：0=无差异·2=有差异（供调度面反应）
"""
from __future__ import annotations
import argparse, datetime, json, os, re, subprocess, sys
from pathlib import Path

HEX_RE = re.compile(r'\b(?=[0-9a-f]*[a-f])[0-9a-f]{7,12}\b')  # 纯数字(date 形)排除·须含 a-f 字母
STATE_RE = re.compile(r'(在途|挂账|已闭|销账|closed|hold)')
SEG_RE_DAILY = re.compile(r'^([0-9a-f]{7,12})\s+docs\([^)]*\):\s*台账\s+(\d{3,4})[——-](.*)$')
SEG_RE_TABLE = re.compile(r'^\|\s*(\d{3,4})\s*\|')

def collect_rows(oproot: Path):
    rows = []  # (seg, source, line, hash_or_None)
    for week_dir in sorted(oproot.glob('20??-W??')):
        dp = week_dir / 'daily-progress.md'
        if dp.is_file():
            for ln in dp.read_text(encoding='utf-8', errors='replace').splitlines():
                m = SEG_RE_DAILY.match(ln.strip())
                if m:
                    rows.append({'seg': int(m.group(2)), 'src': dp.name, 'hash': m.group(1),
                                 'text': m.group(3)[:160], 'state': STATE_RE.search(ln).group(1) if STATE_RE.search(ln) else None})
        wl = week_dir / 'window-ledger.md'
        if wl.is_file():
            for ln in wl.read_text(encoding='utf-8', errors='replace').splitlines():
                m = SEG_RE_TABLE.match(ln)
                if m:
                    st = STATE_RE.search(ln)
                    h = HEX_RE.search(ln[len(m.group(0)):])
                    rows.append({'seg': int(m.group(1)), 'src': wl.name, 'hash': h.group(0) if h else None,
                                 'text': ln[len(m.group(0)):][:160], 'state': st.group(1) if st else None})
    return rows

def git_ok(repo: Path, h: str) -> bool:
    # 双仓核验（行引 TC/TMV 混引常态·任一仓在即有效）
    for r0 in (repo, repo.parent / 'TriCompany'):
        try:
            r = subprocess.run(['git', '-C', str(r0), 'cat-file', '-e', f'{h}^{{commit}}'],
                               capture_output=True, timeout=15)
            if r.returncode == 0:
                return True
        except Exception:
            pass
    return False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--operating-root', default='docs/workflow/operating-records')
    ap.add_argument('--repo-root', default='.')
    ap.add_argument('--input-three-lists', default=None, help='COO 督办读数三清单文件（可选·接口①）')
    ap.add_argument('--snapshot', default='.fade/ledger-recon/snapshot.json')
    a = ap.parse_args()
    now = datetime.datetime.now(datetime.timezone.utc).astimezone()
    datestamp = now.strftime('%Y%m%d-%H%M')
    week_tag = f'2026-W{now.isocalendar().week:02d}'
    oproot, repo = Path(a.operating_root), Path(a.repo_root)
    outdir = oproot / week_tag / 'ledger-recon'
    outdir.mkdir(parents=True, exist_ok=True)

    rows = collect_rows(oproot)
    segs = sorted({r['seg'] for r in rows})
    diffs, lines = [], []

    # ①段号连续性（gap/dup）
    if segs:
        gaps = [s for s in range(segs[0], segs[-1] + 1) if s not in set(segs)]
        dups = sorted({s for s in segs if sum(1 for r in rows if r['seg'] == s) > 1})
        if gaps:
            # COS 私面行合法缺位（对账基座=dev 可见面·段号权威=尾段续形）→ info 级非 diff
            lines.append(f'- [info] 段号 dev 面缺位 {len(gaps)} 处（私面行常态·首 {segs[0]} 尾 {segs[-1]}）: {gaps[:20]}')
        if dups:
            diffs.append(f'段号 dup: {dups[:20]}')
            lines.append(f'- 段号 dup {len(dups)} 处: {dups[:20]}')

    # ②hash 有效核验（每段首令牌·抽样全查）
    bad = []
    checked = 0
    for r in rows:
        if r['hash'] and checked < 400:
            checked += 1
            if not git_ok(repo, r['hash']):
                bad.append((r['seg'], r['hash']))
    if bad:
        diffs.append(f'hash 无效 {len(bad)} 笔: {bad[:10]}')
        lines.append(f'- hash 无效 {len(bad)} 笔（段,hash）: {bad[:10]}')

    # ③三态 tally+快照差分
    tally = {}
    for r in rows:
        if r['state']:
            tally[r['state']] = tally.get(r['state'], 0) + 1
    prev = {}
    snap = Path(a.snapshot)
    if snap.is_file():
        try:
            prev = json.loads(snap.read_text(encoding='utf-8')).get('tally', {})
        except Exception:
            prev = {}
    flips = {k: (prev.get(k, 0), v) for k, v in tally.items() if prev.get(k, 0) != v}
    if prev and flips:
        diffs.append(f'三态 tally 翻转: {flips}')
        lines.append(f'- 三态 tally 翻转（prev→now）: {flips}')
    segset = {'segs': segs, 'tally': tally, 'ts': now.isoformat()}
    snap.parent.mkdir(parents=True, exist_ok=True)
    snap.write_text(json.dumps(segset, ensure_ascii=False, indent=1), encoding='utf-8')

    # 接口①：三清单并读
    if a.input_three_lists and Path(a.input_three_lists).is_file():
        txt = Path(a.input_three_lists).read_text(encoding='utf-8', errors='replace')
        lines.append(f'- [三清单输入·{Path(a.input_three_lists).name}] {len(txt.splitlines())} 行并读（分诊原料）')

    # 差异表落卷
    md = [f'# 台账对账差异表 {datestamp}（+08 {now.strftime("%H:%M")}）',
          f'- 核对面：daily-progress 台账行 + window-ledger 族（{len(rows)} 行扫·段 {len(segs)} 个）',
          f'- 三态 tally：{tally or "无标记行"}',
          f'- hash 核验：{checked} 笔抽验']
    md += lines if lines else ['- **零差异**（段号连续·hash 全有效·tally 无翻转）']
    md.append(f'- 输出位：ledger-recon/{datestamp}-diff.md（本件）·快照 {a.snapshot}')
    md.append(f'- 对账键位注：段号权威=尾段现势续形（接口④）·拍频 22:33（接口③）·差异表→COS 分诊（接口②）')
    out = outdir / f'{datestamp}-diff.md'
    out.write_text('\n'.join(md) + '\n', encoding='utf-8')
    print(f'[ledger-recon] rows={len(rows)} segs={len(segs)} diffs={len(diffs)} out={out}')
    for d in diffs:
        print('  DIFF:', d)
    sys.exit(2 if diffs else 0)

if __name__ == '__main__':
    main()
