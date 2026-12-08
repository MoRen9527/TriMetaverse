# QA2+QA3 本机面读数卷 · agent-core 回归+既有失败独立验+线上 E2E+TriRLC 被验（STE·2026-12-09）

## 元信息头

> 版本: `v1.0.0`（stage7 QA·STE 本机面 QA2+QA3 全读数）
> version_approved_by: `STE 小柯（本件签发·本机面主责）`
> cao_reviewed_by: 待核（段门 7→8 CTO 复核面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/ste-qa2-qa3-local-readout-20261209.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-09T01:14:49+0800`（现查原值·D-47）

- 派工令=63dfc042f（COO·QA1-QA4 四件）·段令 prep=5becd9945（CTO·四判据+跨域组合推广续段）。
- 本卷面=**QA2（本机回归+线上 E2E）+QA3 本机被验面（TriRLC 8711）+既有失败独立验**。
- 红线照令五：被测面零写（只读读数+E2E 探针会话=tmp 持久面非被测 daemon）·D-46 零值·D-39 不随迁·daemon 零重启零停机。
- 对象断言：agent-core=TriCompany/packages/agent-core（npm test 跑法）·dsh 件=TriRMC/test/session-bridge-dsh.test.ts（TM4 基线卷同件）·TriRLC=PID 2332（stage6 同值未漂）。

## §一 · QA2 本机回归全量读数

### 1.1 agent-core（TriCompany/packages/agent-core）

- **npm test（仓定跑法=build+node --test test/*.mjs）**：31 tests·pass 30·**fail 1**。
- **fail 1 定性（红即停追因）**：test/p0-boundary-content.test.mjs 文件级 `ERR_MODULE_NOT_FOUND: Cannot find module '...\src\loop.js' imported from test\p0-boundary-content.test.mjs`——L265 `import ... from '../src/loop.js'`（fdd1cc6·DEM-028 B 引入面）——src/ 下只有 loop.ts 无 loop.js·**裸 node ESM 严格解析 .js 不达=跑法/loader 债非案断言 fail**。
- **tsx 形补跑**（借 TriRMC node_modules/.bin/tsx——agent-core 本地零 tsx 包）：**p0 件 28/28 全过**——跑法债实锚（tsx loader 解析 loop.ts 全绿）。
- **归一读数：58 案全过·零逻辑失败**（npm test 30+tsx 形 28）——跑法债如实注（npm test script 不含 tsx loader·候 test script 修形非本段任务）。

### 1.2 TriRMC session-bridge 族（TM4 改形面）

- **session-bridge-dsh.test.ts 独立复验**：10 tests·**pass 6·fail 4**——与 TM4 卷读数 **6/10 完全同值**（既有性成立·非本笔引入）。
- **4 fail 逐案真因（实锚）**：案 1 resolveDshBin 三段解析序（1 子案）·案 2 三 API dsh 形 mock 端到端（2 子案——spawnSession fail 体=`spawn ...\mock-dsh ENOENT`）·案 4 rc.2 session-id 前缀全形（1 子案）——**真因=POSIX 形无扩展名 mock 脚本 Windows execFile 不达（ENOENT 实锚）**。
- **非逻辑回归佐证**：案 3 状态机迁移表全谱 ok+案 5 buildArgs 纯函数 ok——**纯逻辑/纯函数案全绿·4 fail 全系 mock spawn 形**。
- **skip/fail 形态注**：claude 件同根因 4 案挂 skip（TM4 §二「如实标不假绿」）；dsh 件未挂 skip 落 fail——形态差异非逻辑差异·**4 fail 如实标 fail 不假绿**（mock 形 POSIX-only Windows 态·sg Linux 真验 8/8 claude 形对照在 TM4 卷）。

## §二 · QA2 线上 E2E 案（TM4 executor 语义真链路·第四型跨刷新持久案含）

| 案 | 形 | 读数 | 判 |
|---|---|---|---|
| 负例 1 | --resume 假值形（零成本） | 参数层拒「not a UUID and does not match any session title」具名 | ✓ fail-closed |
| 负例 2 | --resume 合法 UUID 不存在会话（零成本） | 「No conversation found with session ID」具名 | ✓ fail-closed |
| 正例 spawn | --session-id <uuid> 首发（真发 1·毫级） | 回「OK」（TM4 argv 语义 [--session-id uuid] 真链路·现役 settings 默认模型） | ✓ |
| **第四型持久** | --resume 同 uuid 复发「上一条让你回什么」（真发 2·毫级） | 回「**OK**」——**首发指令跨进程消亡持久实证（保存→reload→断言仍在完整周期）** | ✓ |
| 持久载体 | session 文件面 | `~/.claude/projects/D--Code-ai-TriMetaverse/419bb122-....jsonl` 在位 | ✓ |

- E2E 结论：TM4 改形 executor 语义（--session-id/--resume）真链路四案全过——负例拒收具名·正例真返·**第四型跨刷新持久成立**。
- 成本注：真发 2 次毫级+负例 2 次零成本（GLM 供给轨预警窗内轻量合规·COS 01:12 广播照守）；首发一次 400 模型名错（--model deepseek-flash 与现役端点不符——剥 --model 用 settings 默认即过·如实注零影响）。

## §三 · QA3 本机被验面（TriRLC 8711·回归承接窗）

| 项 | 读数 | 判 |
|---|---|---|
| healthz | ok=true·version=0.9.1·activeTasks=0·cron degraded=false·mc_link=connected | ✓ 稳态 |
| uptime 连续性 | stage6 窗 389750s→stage7 窗 397209s（+7459s 连续单调） | ✓ **零重启零停机** |
| daemon PID | 2332（stage6 同值未漂） | ✓ |

## §四 · CI/CD 承载面（本机面注记）

- CI push tag=**CEO 保留面候窗**（令五红线·SDE 裁窗）——本机面不承载触发·CI 绿读数回收候 sg 验证主面（QA1）执行窗——**SUSPENDED_候窗如实标**（段令设计内候窗项·非本段缺陷）。

## §五 · verdict 汇总

| 判据 | verdict |
|---|---|
| C1 全量读数回收 | **PASS**（58 案归一全过·跑法债如实注） |
| C2 既有失败独立验 | **PASS**（dsh 6/10 同值复现·4 fail ENOENT 实锚·不假绿） |
| C3 CI/CD 承载 | **SUSPENDED_候窗**（CEO 保留面·非本机面承载） |
| C4 线上 E2E | **PASS**（四案全过·第四型持久实锚） |
| QA3 本机被验面 | **PASS**（零重启零停机） |

—— 小柯（STE·m-ste）·QA2+QA3 本机面读数卷·归转段门聚合·D-47 落款原值 2026-12-09T01:14:49+0800
