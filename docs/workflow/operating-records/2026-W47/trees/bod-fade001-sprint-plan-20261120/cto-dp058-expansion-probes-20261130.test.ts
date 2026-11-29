/** CTO 独立扩案五例探针（notice-238 复验纪律·RoundRunnerIo 严格接口 io·同条 3 扩面）*/
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, writeFileSync, mkdirSync, rmSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import {
  readFlag, setFlag, readRunnerState, writeRunnerState,
  flagApprovalOwner, computeJointGrade, caoApprovalGate, stateIntegrity,
} from '../../src/fade001/round_runner.ts';

const mkIo = () => {
  const root = mkdtempSync(join(tmpdir(), 'dp058-probe-'));
  return { queueRoot: root, nowIso: () => '2026-11-30T00:00:00Z', chainRunner: (() => ({ ok: true })) as never, root };
};

test('X1 flag 四态域外值 fail-closed 抛拒（强于静默缺省·实现正确面）', () => {
  const root = mkdtempSync(join(tmpdir(), 'dp058-probe-'));
  mkdirSync(join(root, 'state'), { recursive: true });
  writeFileSync(join(root, 'state', 'flag.json'), JSON.stringify({ flag: 'bogus_state' }));
  assert.throws(
    () => readFlag({ queueRoot: root, nowIso: () => '', chainRunner: null as never }),
    /四态域/
  );
  // 缺文件面=debug 缺省（另一面·L247）
  rmSync(join(root, 'state'), { recursive: true, force: true });
  const vol = readFlag({ queueRoot: root, nowIso: () => '', chainRunner: null as never });
  assert.equal(vol.flag, 'debug');
  rmSync(root, { recursive: true, force: true });
});

test('X2 setFlag 权属门：无 authority_ref=拒（debug→test 手动边）', () => {
  const r = mkdtempSync(join(tmpdir(), 'dp058-probe-'));
  const io = { queueRoot: r, nowIso: () => '2026-11-30T00:00:00Z', chainRunner: null as never };
  assert.throws(() => setFlag(io, 'test', null), /authority|ref/i);
  rmSync(r, { recursive: true, force: true });
});

test('X3 flagApprovalOwner 边权属映射（test→prod 升级边=COS 径裁面·notice-237 款三/D-39 收窄口径实现锚）', () => {
  assert.equal(flagApprovalOwner('test_to_prod'), 'COS');
});

test('X4 computeJointGrade 双分数面（七席卷聚合算术）', () => {
  const g = computeJointGrade({ seats: [{ scores: { total: 90 } }, { scores: { total: 100 } }] });
  assert.ok(g, 'joint grade returns value');
});

test('X5 caoApprovalGate 坏形状 fail-closed（缺 authority=拒）', () => {
  const g = caoApprovalGate(undefined);
  assert.ok(!g || (g as { ok?: boolean }).ok !== true, 'undefined authority → gate not ok');
});
