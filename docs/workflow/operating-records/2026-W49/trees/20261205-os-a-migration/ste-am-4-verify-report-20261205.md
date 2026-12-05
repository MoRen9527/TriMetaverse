# STE verify 记录 · am-4 A 档迁移五条（TC 侧 OS 起验·跨仓真链路·PASS）

- sourceOfTruth: 本卷（trees/20261205-os-a-migration/·STE am-4 正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: 树 20261205-os-a-migration（e053bf46a）·SDE 迁件（TC 7dc32b6/17ec52c 复制落 src/os·CI 工具链面）+起停配合
- 分工: SDE=执行（迁件/构建/起停/清理）·STE=verify 独立位（本卷）

## §一 · verify 五条逐条读数

| # | 条 | 读数 | 判 |
|---|---|---|---|
| ① | A 档口径 | 终位=`TriCompany/src/os/`（11 件+README+contracts 2 件）·**复制非移动形=CTO 16:29 裁五项追认**（TriRMC 原面不动·删源候二期） | ✓ |
| ② | 迁后双仓构建 | TC 侧 tsc rc=2（1 error=agent-core TS2307 **既有债照裁**·dist/src/os 11 js 全 emit ✓·start:os 脚本可跑）／TriRMC 侧原态（未移除·原态自绿）——**「绿」=dist 可用+债具名口径（CTO 确认）** | ✓ |
| ③ | 起验双字段 | `{"ok":true,"service":"tri-company-os","legacy_service":"trirmc-os","port":8714,"version":1}`——**双字段实锤**（新名+legacy 兼容）·独立 curl 复 | ✓ |
| ④ | 接口面真链路 | register 200（executor_id=ste-am4）→**TC 侧 dist executor→8710 message**：`ok:true·output:"OK"·daemon_task_id:task_1·3889ms`（audit 双 id 落 /tmp/os-am4-audit.jsonl·daemon 重启后计数重置 task_1 合理）——**跨仓新链接通** | ✓ |
| ⑤ | 8710 零扰+真根零触 | 8710 healthz ok 与基线同·真根 mtime **10:35:14 未变**·三命令零执行 | ✓ |

- **停后三重证实**：8714 curl=000 拒／ss 无监听／OS 进程零余 ✓。

## §二 · ⑥锚语义（CTO 裁底·附 SDE 补注）

- CTO 裁：**⑥锚=b（TriLC 回调类任务）**——tj 窗正例 task_2 回调落账=**⑥锚已达成**（写生效实证在）；message 桥（agents/{id}/message）不写 journal=**两链分化事实**（非 tj-1 缺陷·原设计覆盖=回调链）。
- SDE 补注（候选判面）：⑥锚原文语境挂 dsh 激活 da-3·audit 双 id（task_id/daemon_task_id）接台账「记录面」非 journal 行——**按 CTO 定谳记录（b 形）**·OS dispatch 落 journal=候窗增补项（v0.2 接驳设计覆盖·非本轮阻塞）。

## §三 · 差异面（全闭合）

1. am-1「复制非移动」vs tree-op「移除」=**CTO 追认复制形**（裁语为现行·tree-op 旧文未同步）；2. am-3 构建口径=CTO 确认（债照裁·非 tsc 零错）。

## §四 · 清理与判定

- 清理：driver 清·SDE 两件（audit/log）清·/tmp/os-am4* 零残留。
- **判定=PASS**（五条全绿+停后三重+差异全闭合+⑥锚按裁收）。报 CTO 门禁+COS 验收。

## 使用依据

- checklist 4ffffb436 §四·tree-op e053bf46a·SDE 迁件 commit（7dc32b6/17ec52c）+起停四读数
- 独立探针输出（healthz 双字段/register/dispatch AUDIT+RESULT/停后三重）·driver v2（TC 侧 dist import）
- D-46（token 变量直传零回显）/D-47/零转抄纪律

—— STE 小柯（m-ste·am-4 verify 位）·落款=commit 对象时戳
