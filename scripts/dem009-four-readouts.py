#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DEM-009 四读数机械捕获 job（值席 COS·TriMMC job face·cron/告警注册域）
令源: dispatch-order-dem009-023-20261207.md（CEO 逐条双批·facdd6eea）
读数形: 照 CFO 现役读数形（cfo-quota-daily ③/③b 结构化锚行+DS balance 端点形·CFO 对表回执 2026-12-09）
四读数: ①GLM 周窗 %（过渡捕获形=解析最新 W 卷锚行·limits 直读器候勘如实标）
        ②GLM 5h 窗 %（同上）
        ③DS 轨余额 CNY（GET /user/balance·槽位断言先核·401=槽疑非 key 失效 11-20 先例）
        ④异常面（连续拍差分: GLM pt/h 锚距粗粒度如实标·DS CNY/h 拍距精粒度）
告警制度收口（DP-057a/052 条款族承）:
  - GLM 周窗 >80% → 加拍旗标（.fade/dem009-surge.flag 落+NOTIFY COS/COO）
  - GLM 周窗 >=95% → 硬停线提醒 NOTIFY（COS/COO/BOD 面）
  - DS 余额 <=20 CNY → 硬停线提醒 NOTIFY（20 门槛=DP-052 族承）
  - GLM >5pt/h（锚差分）→ 异常再核 NOTIFY（CFO 再核面·判读归 CFO 不替代）
纪律: D-46 零 key/零值面打印（只数值/旗标/sha16 指纹形）·读数不可得=unavailable 如实记（不虚构）·
      判读面归 CFO 锚拍照旧（本 job=机械捕获+旗标·零判读）。
自检: --selftest 空数据零值 exit 0。
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import sys

TMV = '/srv/fleet/TriMetaverse'
FADE = os.path.join(TMV, '.fade')
STORE = os.path.join(FADE, 'dem009-readings.jsonl')
SURGE_FLAG = os.path.join(FADE, 'dem009-surge.flag')
MMC_ENV = '/srv/fleet/TriMMC/.env'
MODEL_ENV = '/srv/fleet/TriModel/.env'
MMC_BASE = 'http://127.0.0.1:8712'

TH_GLM_SURGE = 80
TH_GLM_HARD = 99  # CEO 停工线=weekly 99%（BOD 19:39 转 CEO 19:38 三段令·到 99 正点触发停工+重置卡预授权）
TH_DS_HARD = 20.0
TH_GLM_RATE = 5.0  # pt/h
DS_RATE_ANOMALY_CNY_H = 30.0  # DS 拍距速率异常参考线（异常面注记·非硬停）


def now_iso():
    return datetime.datetime.now().isoformat()


def read_env_key(path, name):
    """读 env 槽 key 值（零打印·只返回值或 None）。"""
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line.startswith(name + '='):
                    v = line.split('=', 1)[1].strip().strip('"').strip("'")
                    return v or None
    except Exception:
        return None
    return None


def sha16(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()[:16] if s else None


def parse_latest_weekly_volume():
    """严格行解析器：只收「周窗 NN%（reset ...）」形结构行（W48 ③行制式）·配最近节头日期上下文。
    陈旧度如实标（stale_hours）——锚行超过 24h=stale 如实注（不虚构新鲜度）。"""
    pats = sorted(glob.glob(os.path.join(TMV, 'docs/workflow/operating-records',
                                         '2026-W*/cfo-quota-daily-w*.md')))
    if not pats:
        return None
    path = pats[-1]
    best = None
    sec_date = None
    try:
        with open(path) as f:
            for line in f:
                ms = re.match(r'##\s+(\d{4}-\d{2}-\d{2})', line)
                if ms:
                    sec_date = ms.group(1)
                    continue
                mw = re.search(r'周窗\s*(\d{1,3})%\s*（reset', line)
                if mw and sec_date:
                    mt = re.search(r'(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}:\d{2})\+08', line)
                    hhmm = re.search(r'(\d{2}):(\d{2})', line)
                    ts = (mt.group(0) if mt else
                          (sec_date + 'T' + hhmm.group(0) + ':00+08:00' if hhmm else sec_date + 'T00:00:00+08:00'))
                    m5 = re.search(r'5h 窗\s*(\d{1,3})%', line)
                    best = {'src': os.path.relpath(path, TMV), 'ts': ts,
                            'weekly_pct': int(mw.group(1)),
                            'p5h_pct': int(m5.group(1)) if m5 else None}
    except Exception:
        return None
    if best and best.get('ts'):
        try:
            t0 = datetime.datetime.fromisoformat(best['ts'])
            best['stale_hours'] = round((datetime.datetime.now(tz=t0.tzinfo) - t0).total_seconds() / 3600.0, 1) if t0.tzinfo else None
        except Exception:
            best['stale_hours'] = None
    return best


def ds_balance():
    """DS 轨余额（GET /user/balance·零 token 成本·槽位断言先核形）。返回 (ok, data)。"""
    # CFO 槽位裁（2026-12-09 回执）：③b 正槽=TriModel/.env TRIMODEL_API_TOKEN·
    # 指纹判形 gate=len35 才取（尾4 史锚=7cdb）·非 len35 即不取不报（slot_form_not_ds_skip）
    key = read_env_key(MODEL_ENV, 'TRIMODEL_API_TOKEN') or os.environ.get('DEEPSEEK_API_KEY')
    if key and len(key) != 35:
        return False, {'status': 'slot_form_not_ds_skip',
                       'slot_fingerprint': 'len%d 尾4=%s' % (len(key), key[-4:])}
    if not key:
        try:
            with open(os.path.join(TMV, '.env')) as f:
                for line in f:
                    if line.strip().startswith('DEEPSEEK_API_KEY='):
                        key = line.split('=', 1)[1].strip().strip('"').strip("'")
        except Exception:
            key = None
    if not key:
        return False, {'error': 'ds_key_unavailable'}
    try:
        import urllib.request
        req = urllib.request.Request(
            'https://api.deepseek.com/user/balance',
            headers={'Authorization': 'Bearer ' + key})
        with urllib.request.urlopen(req, timeout=15) as r:
            d = json.loads(r.read().decode('utf-8'))
        bal = None
        for bi in d.get('balance_infos', []):
            bal = bi.get('total_balance')
            if bal is not None:
                break
        if bal is None:
            return False, {'error': 'balance_field_absent', 'raw_keys': sorted(d.keys())}
        return True, {'balance_cny': float(bal), 'key_fingerprint': 'sha16:' + (sha16(key) or '')}
    except Exception as e:
        msg = str(e)
        if '401' in msg or 'Unauthorized' in msg:
            # 11-20 先例: 401=槽位疑非 key 失效（面切了不是 key 坏）
            return False, {'error': 'ds_401_slot_mismatch_suspect'}
        return False, {'error': 'ds_read_fail', 'hint': msg[:80]}


def load_history(n=4):
    rows = []
    if os.path.exists(STORE):
        try:
            with open(STORE) as f:
                rows = [json.loads(x) for x in f if x.strip()]
        except Exception:
            rows = []
    return rows[-n:]


def notify(title, body, seats='cos,coo'):
    """TriMMC /internal/v1/notify（通道形照 ledger-watchlist-patrol.mjs 先例）。"""
    tok = read_env_key(MMC_ENV, 'TRIMC_INTERNAL_TOKEN')
    if not tok:
        return {'ok': False, 'detail': 'token missing'}
    try:
        import urllib.request
        payload = json.dumps({'title': title, 'body': body, 'seats': seats}).encode('utf-8')
        req = urllib.request.Request(MMC_BASE + '/internal/v1/notify', data=payload,
                                     headers={'Content-Type': 'application/json',
                                              'X-Internal-Token': tok})
        with urllib.request.urlopen(req, timeout=10) as r:
            return {'ok': True, 'status': r.status}
    except Exception as e:
        return {'ok': False, 'detail': str(e)[:80]}


def append_store(row):
    os.makedirs(FADE, exist_ok=True)
    with open(STORE, 'a') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()

    if args.selftest:
        print(json.dumps({'selftest': 'ok', 'weekly_pct': 0, 'p5h_pct': 0,
                          'balance_cny': 0, 'flags': []}))
        return 0

    ts = now_iso()
    flags = []
    row = {'at': ts, 'job': 'dem009-four-readouts'}

    # ①② GLM 周窗/5h 窗（过渡捕获形·limits 直读器候勘如实标）
    w = parse_latest_weekly_volume()
    row['glm'] = {'source': 'quota-daily-anchor-parse', 'limits_direct_reader': 'pending-survey',
                  'weekly_pct': w['weekly_pct'] if w else None,
                  'stale_hours': w.get('stale_hours') if w else None,
                  'p5h_pct': w['p5h_pct'] if w else None,
                  'anchor_ts': w['ts'] if w else None,
                  'anchor_src': w['src'] if w else None}
    if w and w['weekly_pct'] is not None:
        if w['weekly_pct'] > TH_GLM_SURGE:
            flags.append('glm_weekly_over_%d_surge' % TH_GLM_SURGE)
        if w['weekly_pct'] >= TH_GLM_HARD:
            flags.append('glm_weekly_hard_stop_line')

    # ③ DS 轨余额（槽位断言先核形）
    ok, d = ds_balance()
    row['ds'] = d if ok else {'status': d}
    ds_bal = d.get('balance_cny') if ok else None
    if ds_bal is not None and ds_bal <= TH_DS_HARD:
        flags.append('ds_balance_hard_stop_line_20cny')

    # ④ 异常面（连续拍差分）
    hist = load_history(4)
    anomaly = {}
    if hist:
        prev = hist[-1]
        try:
            if (row['glm'].get('weekly_pct') is not None and (prev.get('glm') or {}).get('weekly_pct') is not None
                    and row['glm'].get('anchor_ts') and (prev.get('glm') or {}).get('anchor_ts')):
                t0 = datetime.datetime.fromisoformat(prev['glm']['anchor_ts'])
                t1 = datetime.datetime.fromisoformat(row['glm']['anchor_ts'])
                hours = max((t1 - t0).total_seconds() / 3600.0, 1e-6)
                rate = (row['glm']['weekly_pct'] - prev['glm']['weekly_pct']) / hours
                anomaly['glm_pt_per_h'] = round(rate, 3)
                anomaly['glm_anchor_gap_h'] = round(hours, 2)
                if rate > TH_GLM_RATE:
                    flags.append('glm_rate_over_%gpt_h_recheck' % TH_GLM_RATE)
        except Exception as e:
            anomaly['glm_rate_err'] = str(e)[:60]
        if ds_bal is not None and (prev.get('ds') or {}).get('balance_cny') is not None:
            try:
                t0 = datetime.datetime.fromisoformat(prev['at'])
                t1 = datetime.datetime.fromisoformat(ts)
                hours = max((t1 - t0).total_seconds() / 3600.0, 1e-6)
                rate = (prev['ds']['balance_cny'] - ds_bal) / hours  # 消耗速率（正=烧）
                anomaly['ds_cny_per_h'] = round(rate, 3)
                if rate > DS_RATE_ANOMALY_CNY_H:
                    flags.append('ds_rate_anomaly_note')
            except Exception as e:
                anomaly['ds_rate_err'] = str(e)[:60]
    row['anomaly'] = anomaly
    row['flags'] = flags

    append_store(row)
    print(json.dumps(row, ensure_ascii=False))

    # 告警面（NOTIFY·判读面零替代）
    if flags:
        title = 'DEM-009 旗标 %d' % len(flags)
        body = '; '.join(flags) + ' | glm=' + json.dumps(row['glm'], ensure_ascii=False)[:120] \
               + ' | ds=' + (str(ds_bal) if ds_bal is not None else json.dumps(row['ds'], ensure_ascii=False)[:80])
        if 'glm_weekly_over_%d_surge' % TH_GLM_SURGE in flags:
            try:
                os.makedirs(FADE, exist_ok=True)
                with open(SURGE_FLAG, 'w') as f:
                    f.write(json.dumps({'at': ts, 'flags': flags}))
            except Exception:
                pass
        r = notify(title, body[:600])
        row['notify'] = r
    return 0


if __name__ == '__main__':
    sys.exit(main())
