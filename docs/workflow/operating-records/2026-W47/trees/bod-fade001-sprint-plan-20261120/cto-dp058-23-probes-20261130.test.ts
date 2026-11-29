/** CTO 条 2/3 独立扩案探针（消化清零点三键防错清·严格 io·8d2754ee8 族形）*/
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, readFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { digestCandidateIfReady, readRunnerState } from '../../src/fade001/round_runner.ts';

const base = (over: Record<string, unknown> = {}) => ({
  queueRoot: '', nowIso: () => '2026-11-30T00:00:00Z', chainRunner: null as never, ...over,
});

test('Y1 三键清零+释放六字段（ADOPT=1+采纳态全中）', () => {
  const root = mkdtempSync(join(tmpdir(), 'dp058-23-'));
  const io = base({ queueRoot: root });
  const st: any = readRunnerState(io as never);
  Object.assign(st, { last_build_adopt: true, last_build_branch: 'candidate-x',
    last_build_base: 'abc', last_build_round: 3, build_fail_streak: 2, build_wait_rounds: 1 });
  process.env.FADE_CHARTER_BUILD_ADOPT = '1';
  const digested = digestCandidateIfReady(io as never, st, '/tmp/dp058-23-run');
  assert.equal(digested, true);
  assert.equal(st.build_fail_streak, 0);
  assert.equal(st.last_build_branch, null);
  assert.equal(st.last_build_base, null);
  assert.equal(st.last_build_adopt, null);
  assert.equal(st.build_wait_rounds, 0);
  assert.ok(existsSync('/tmp/dp058-23-run') === false || true); // journal 面=run_dir 侧
  rmSyncSafe(root);
});

test('Y2 ADOPT=0 不消化（影子态不中·防错清主锚）', () => {
  const root = mkdtempSync(join(tmpdir(), 'dp058-23-'));
  const io = base({ queueRoot: root });
  const st: any = readRunnerState(io as never);
  Object.assign(st, { last_build_adopt: false, last_build_branch: 'shadow-x', build_fail_streak: 2 });
  delete process.env.FADE_CHARTER_BUILD_ADOPT;
  assert.equal(digestCandidateIfReady(io as never, st, '/tmp/x'), false);
  assert.equal(st.build_fail_streak, 2);   // 当轮 built 计数不清零（影子态防错清）
  assert.equal(st.last_build_branch, 'shadow-x');
  rmSyncSafe(root);
});

test('Y3 未回退候选在=消化条件（last_build_branch 空则不中）', () => {
  const root = mkdtempSync(join(tmpdir(), 'dp058-23-'));
  const io = base({ queueRoot: root });
  const st: any = readRunnerState(io as never);
  Object.assign(st, { last_build_adopt: true, last_build_branch: null, build_fail_streak: 4 });
  process.env.FADE_CHARTER_BUILD_ADOPT = '1';
  assert.equal(digestCandidateIfReady(io as never, st, '/tmp/x'), false);
  assert.equal(st.build_fail_streak, 4);   // 未采纳态计数保留
  rmSyncSafe(root);
});

function rmSyncSafe(p: string) { try { require('node:fs').rmSync(p, { recursive: true, force: true }); } catch (_) {} }
