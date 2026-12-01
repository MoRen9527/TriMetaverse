# R1 施工单：mount-manifest（第一梯队·跨链关键路径）

> 令源：COS 总表二（COO 三审·21:14 转·R1 提至第一梯队今晚-明晨）
> R1 上游：**P1（拾取）/Z2（同源对表）/R6（迁移器）三处**
> 代码锚：`TriRMC dp009@2e3e0ce0b`
> 落款：%cI 代引

## §一 问题（为何 R1 是跨链关键）

今晚 v2.1 §零锚：**挂载写 `trees/` 但无 manifest**——挂了什么/挂了哪版件/从哪来，**全无记录**→
- **P1（拾取）**：读 `trees/` 靠 `glob` 猜+文件名猜（无 manifest 清单）
- **Z2（同源对表）**：无法对表（挂的件=哪版 staging 件，无记录）
- **R6（迁移器）**：迁移 `W48/`→`2026-W48/` 时无法确认"哪些是挂载产物"

## §二 manifest 字段形（候选三元同源字段·与 Z2 对表）

**落点**：`trees/<toWeek>/trees/fade001-evolve-<ts>/mount-manifest.json`（**挂载同目录**）

```json
{
  "manifest_version": "1.0.0",
  "run_id": "<本轮 run_id>",
  "task_id": "<TC-...>",
  "candidate_branch": "<fade001/evolve/...>",
  "base_sha": "<施工前基线 sha>",
  "charter_ref": "TriMetaverse/docs/workflow/operating-records/<week>/charter-staging/<run_id>/<件>.json",
  "charter_sha16": "<挂载件的 content_sha256_16>",
  "mounted_at": "<ISO8601>",
  "items_count": 119,
  "source": {
    "staging_path": "<源 staging 件绝对路径>",
    "snapshot_sha256": "<源件 sha256>"
  }
}
```

**三元一致性（Z2 对表钉死）**：`candidate_branch`/`base_sha`/`run_id` **=候选三元**——**与 closeout.json 的对应字段同值**（PM 缺环四·`charter_adopt --candidate` 直对接）；**`charter_sha16`=挂载件的指纹**（**与 staging 源件同**——`snapshot_sha256` 全 sha 作二验）。

## §三 实现（FSD 施工）

**落点**：`src/fade001/round_runner.ts` `tryCharterMount`（L991·复制动作 L1010 后）

```ts
// R1（CTO 21:14 裁·COS 总表二提第一梯队）：挂载写 manifest——挂了什么/哪版件/从哪来全记
const manifest = {
  manifest_version: '1.0.0',
  run_id: String(params.run_id ?? ''),
  task_id: String(params.task_id ?? ''),        // 若 params 无 task_id 字段→取 charter 内 task_id
  candidate_branch: String(st.candidate_branch ?? ''),   // 候选三元
  base_sha: String(st.base_sha ?? ''),
  charter_ref: path.relative(tmvRoot, st.pending_charter_ref).replace(/\\/g, '/'),
  charter_sha16: g.code === 'PASS' ? /* 已算的指纹 */ : '',
  mounted_at: io.nowIso(),
  items_count: Number(/* charter.items 长度 */),
  source: { staging_path: st.pending_charter_ref, snapshot_sha256: /* 全 sha */ },
};
writeFileSync(path.join(dir, 'mount-manifest.json'), JSON.stringify(manifest, null, 2) + '\n', 'utf8');
```

**注意**：`candidate_branch`/`base_sha` **若 state 尚无**（候选尚未产）→ **写空串+journal `manifest_candidate_pending`**（**R1 不等候选·先落 manifest 骨架**·候选产后再补写）。

## §四 验据

1. **挂载后** `mount-manifest.json` 存在·`manifest_version`/`run_id`/`charter_ref`/`charter_sha16`/`items_count`/`mounted_at` 非空
2. **Z2 对表**：`charter_sha16` == 挂载件 `cao_approval.content_sha256_16` == `source.snapshot_sha256` 前 16 位（三处同）
3. **与 closeout 对表**：`candidate_branch`/`base_sha`/`run_id` 与 `closeout.json` 同值（候选产并收口后）
4. **R5 联动**：消费者 absent → **不挂+无 manifest**（R5 断言先于 R1 写）

## §五 排期与依赖

- **FSD 施工**：~40 行（manifest 构造+写+两处判空）
- **我复核**：拦截面（R5 先于 R1）+三元一致性
- **下游**：P1（拾取读 manifest 而非 glob）/Z2（对表锚）/R6（迁移清单锚）

## §六 与 R2/R3/R5 的关系

| 件 | 关系 |
|---|---|
| **R5** | R5 断言（消费者在位）**先于** R1 写 manifest（不挂=无 manifest） |
| **R2** | R2 裁=双路合一→拾取读 `trees/`→**R1 的 manifest 就是拾取的索引**（R2 与 R1 互补） |
| **R3** | R3 的 `toWeek` 长格式=**manifest 的路径前提**（`trees/<toWeek>/...`）；**R3 与 R1 可并行**（R1 不依赖 R3 完成·路径字符串化态即可） |

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）

## §七 勘正（2026-12-01·FSD 如实注实证触发·CTO 自领）

**原文 §二「与 staging 源件同」与 §四.2「== source.snapshot_sha256 前 16 位」前提错误**：签批回填 content_sha256_16 自身改变文件字节（charter_sign.py L306-308：指纹算于「content_sha256_16 键空+checks 插入后」形态）→ **签后文件 bytes sha 与内容指纹必然不等**。实证：11 份签过 charter 全部 `raw[:16] != content_sha256_16`（样本 145b412b…/716fd7c9…/a51c2d0a… vs 82a3aebf…/38392c8d…/8566533c…）。

**勘正后口径**：
- `charter_sha16` = 签批指纹前 16（=cao_approval.content_sha256_16）——**同源对表锚**（两处同：manifest 值 == approval 值）
- `source.snapshot_sha256` = 源件**原始字节** sha256 **全值 64 hex**——**二进制对表锚**（验证器对源件重算比对，防 staging 后字节漂移）
- Z2 对表 = 「两处同（指纹面）+ 一处重算（bytes 面）」，**不是三处同**

