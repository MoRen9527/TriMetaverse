#!/usr/bin/env node
// D-02 闸 TMV 消费面 wrapper（B2 接线·D-110 批 2）
// 真源=TriCompany/scripts/ops/gate/d02-nextrun-gate.mjs（单一真源·跨仓 sibling 引用·禁复制防双源漂移）
// fail-open：wrapper/gate 任何异常=exit 0 放行+stderr 留痕（纪律闸非权限闸·故障不停摆全席工具面）
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const gate = join(here, '../../../TriCompany/scripts/ops/gate/d02-nextrun-gate.mjs');
try {
  const r = spawnSync(process.execPath, [gate, ...process.argv.slice(2)], {
    stdio: ['inherit', 'inherit', 'inherit'],
    timeout: 12000,
  });
  process.exit(typeof r.status === 'number' ? r.status : 0);
} catch (e) {
  console.error(`[d02-wrapper fail-open] ${String(e).slice(0, 100)}`);
  process.exit(0);
}
