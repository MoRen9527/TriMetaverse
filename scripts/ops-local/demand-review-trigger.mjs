#!/usr/bin/env node
// demand-review-trigger.mjs — 需求评审定时器（CEO 2026-12-07 17:1x 令）
// 8713 daemon cron:
//   trigger  每周日 14:00 —— 唤醒 PM 席拉起本周需求评审（结果发 COS 转 BOD，评审卷落本周目录）
//   monitor  每日 17:00   —— 检查本周 operating-records 目录有无 demand-review 落卷；
//                           无则再催 PM 一次（每日随访直到本周需求完成）；有则静默 no-op
// 依赖：daemon /internal/v1/seat-wake（seat-wake-wiring 已接线）+ X-Internal-Token env。
// 背景：CEO 令「在8713 daemon设一个定时器每周14:00让pm拉起需求评审发给cos转bod，
//       挂一个监控，直到本周需求完成」；该机制同时纳入 DEM-030 统一规划范围。
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';

const PORT = Number(process.env.TRILC_PORT ?? 8713) || 8713;
const TOKEN = (process.env.TRILC_INTERNAL_TOKEN ?? '').trim();
const RECORDS = 'D:/Code/ai/TriMetaverse/docs/workflow/operating-records';
const mode = process.argv[2] ?? 'trigger';

function isoWeek(d = new Date()) {
  const dt = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
  const day = dt.getUTCDay() || 7;
  dt.setUTCDate(dt.getUTCDate() + 4 - day);
  const y = dt.getUTCFullYear();
  const w = Math.ceil((((dt - Date.UTC(y, 0, 1)) / 86400000) + 1) / 7);
  return `${y}-W${String(w).padStart(2, '0')}`;
}

function weekDirHasReview(week) {
  const dir = path.join(RECORDS, week);
  try {
    return fs.readdirSync(dir).some((f) => /demand-review/i.test(f));
  } catch {
    return false;
  }
}

function wake(target, targetAgent, reason) {
  return new Promise((resolve) => {
    const body = JSON.stringify({ target, targetAgent, source: 'demand-review-timer', reason });
    const req = http.request(
      {
        host: '127.0.0.1',
        port: PORT,
        path: '/internal/v1/seat-wake',
        method: 'POST',
        headers: { 'content-type': 'application/json', 'x-internal-token': TOKEN, host: `127.0.0.1:${PORT}` },
        timeout: 15000,
      },
      (res) => {
        let b = '';
        res.on('data', (c) => (b += c));
        res.on('end', () => {
          try { resolve(JSON.parse(b)); } catch { resolve({ raw: b }); }
        });
      },
    );
    req.on('timeout', () => { req.destroy(); resolve({ error: 'timeout' }); });
    req.on('error', (e) => resolve({ error: String(e?.message || e) }));
    req.write(body);
    req.end();
  });
}

const week = isoWeek();
let result;
if (mode === 'monitor') {
  if (weekDirHasReview(week)) {
    console.log(`[demand-review-trigger:monitor] ${new Date().toISOString()} week=${week} review record present — no-op`);
    process.exit(0);
  }
  result = await wake(
    'm-pm',
    'ProductManager',
    `【需求评审监控·${week}】本周需求评审卷（demand-review）未落卷：请今日完成评审并发 COS 转 BOD；本监控每日随访直到完成。源=8713 cron 定时器。`,
  );
} else {
  result = await wake(
    'm-pm',
    'ProductManager',
    `【需求评审定时器·${week}】本周需求评审到点：请拉起本周需求评审——池内候审需求逐条处置（批→需求说明书进 IPD｜暂缓→留池），评审结果发 COS 转 BOD；完成后在本周 operating-records 目录落 demand-review 评审卷。源=8713 cron 定时器（CEO 2026-12-07 令）。`,
  );
}
console.log(`[demand-review-trigger:${mode}] ${new Date().toISOString()} week=${week} result=${JSON.stringify(result)}`);
process.exit(0);
