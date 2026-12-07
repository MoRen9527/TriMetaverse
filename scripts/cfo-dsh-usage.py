#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cfo-dsh-usage.py — dsh 面（河源 .dsh/sessions）spawn 会话 usage 汇总（CFO 2026-12-07）.

背景：rc.2 cost-log 5 entries delta_cny=null（spawn env 无 DS key 的记账侧缺口），
真值须走 dsh 面：/home/fleet/.dsh/sessions/<--cwd-hash-->/session-*/session.v4.jsonl.zstd
（envelope 形 {data,seq,time,type}·usage 位=type:"assistant/message"→data.usage·
camelCase 字段 inputTokens/outputTokens/cacheReadTokens/cacheWriteTokens）。

用法（在河源跑·本机无 .dsh 面）：
  python3 -I cfo-dsh-usage.py <dsh-session-group-dir> [--json]
  # 例：python3 -I cfo-dsh-usage.py \
  #   /home/fleet/.dsh/sessions/--srv-fleet-TriRMC-fade001-runs-fe2b-rc.2-ignite-20261207T040000Z--
  python3 -I cfo-dsh-usage.py --selftest

注意：本脚本只读 zstd 解压流·不复制不落盘；token 四分列不折现金（CEO 11-23 口径）。
"""
import json
import os
import sys
import glob
import subprocess

FIELDS = (('input', 'inputTokens'), ('output', 'outputTokens'),
          ('cacheR', 'cacheReadTokens'), ('cacheW', 'cacheWriteTokens'))


def _zstdcat(path):
    """真实现：zstdcat 解压为 bytes（失败抛异常）。"""
    out = subprocess.run(['zstdcat', path], capture_output=True, timeout=300)
    if out.returncode != 0:
        raise RuntimeError('zstdcat rc=%d' % out.returncode)
    return out.stdout


def scan(base, uncompress=None):
    """返回 (rows, tot)：rows=[(session, msgs, in, out, cacheR, cacheW, err)]
    uncompress: 解压函数注入（默认 zstdcat·selftest 用明文桩·接口=path->bytes）。"""
    if uncompress is None:
        uncompress = _zstdcat
    rows = []
    tot = [0, 0, 0, 0, 0]
    for d in sorted(glob.glob(os.path.join(base, 'session-*'))):
        zs = glob.glob(os.path.join(d, 'session*.zstd'))
        if not zs:
            continue
        r = [0, 0, 0, 0, 0]
        err = ''
        try:
            data = uncompress(zs[0])
        except Exception as e:
            rows.append((os.path.basename(d), 0, 0, 0, 0, 0, str(e)[:40]))
            continue
        for raw in data.split(b'\n'):
            if b'"usage"' not in raw:
                continue
            try:
                o = json.loads(raw)
            except Exception:
                continue
            if str(o.get('type')) != 'assistant/message':
                continue
            dd = o.get('data') if isinstance(o.get('data'), dict) else {}
            u = dd.get('usage') if isinstance(dd.get('usage'), dict) else None
            if not isinstance(u, dict):
                continue
            r[0] += 1
            for i, (_, f) in enumerate(FIELDS, 1):
                v = u.get(f)
                r[i] += v if isinstance(v, (int, float)) else 0
        rows.append((os.path.basename(d), r[0], r[1], r[2], r[3], r[4], err))
        for i in range(5):
            tot[i] += r[i]
    return rows, tot


def main(argv):
    args = [a for a in argv[1:] if not a.startswith('--')]
    if '--selftest' in argv:
        return _selftest()
    if not args:
        print('usage: cfo-dsh-usage.py <dsh-session-group-dir> [--json]', file=sys.stderr)
        return 2
    base = args[0]
    rows, tot = scan(base)
    if '--json' in argv:
        print(json.dumps({'rows': [dict(zip(('session', 'msgs', 'input', 'output',
                                             'cacheR', 'cacheW', 'err'), r)) for r in rows],
                          'total': dict(zip(('msgs', 'input', 'output', 'cacheR', 'cacheW'), tot))},
                         ensure_ascii=False))
        return 0
    print('dsh usage: %s' % base)
    for name, msgs, i, o, cr, cw, err in rows:
        print('  %-42s msgs:%-4d in:%-10d out:%-9d cacheR:%-13d cacheW:%-8d %s' %
              (name, msgs, i, o, cr, cw, err))
    print('TOTAL msgs:%d in:%d out:%d cacheR:%d cacheW:%d' % tuple(tot))
    print('(token 四分列不折现金·CEO 11-23 口径)')
    return 0


def _selftest():
    """造一个迷你 dsh 组：2 session·假 zstd 用明文桩（zstdcat 可由 shim 替）。"""
    import tempfile
    base = tempfile.mkdtemp()
    ok = True

    def mk(name, rows):
        d = os.path.join(base, name)
        os.makedirs(d, exist_ok=True)
        body = []
        for model, i, o, cr, cw in rows:
            body.append(json.dumps({
                'type': 'assistant/message',
                'data': {'message': {'model': model},
                         'usage': {'inputTokens': i, 'outputTokens': o,
                                   'cacheReadTokens': cr, 'cacheWriteTokens': cw}}}))
        # 非 usage 行（干扰）
        body.append(json.dumps({'type': 'step/start', 'data': {}}))
        p = os.path.join(d, 'session.v4.jsonl.zstd')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(body) + '\n')

    mk('session-aaa', [('m-x', 100, 20, 1000, 0), ('m-x', 200, 30, 2000, 0)])
    mk('session-bbb', [('m-y', 50, 5, 500, 0)])

    rows, tot = scan(base, uncompress=lambda p: open(p, 'rb').read())
    if tot != [3, 350, 55, 3500, 0]:
        print('selftest FAIL total', tot)
        ok = False
    if len(rows) != 2:
        print('selftest FAIL rows', len(rows))
        ok = False
    print('selftest %s' % ('3/3 PASS' if ok else 'FAILED'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
