# CR-2 门禁读数卷（TriMLC chat TUI 清除·STE 主刀·三断言独立验·2026-12-13）

## 元信息头

> 版本: `v1.0.0`（CR-2 门禁三断言+豁免裁定）
> version_approved_by: `STE 小柯（本件签发·CR-2 门禁主责）`
> cao_reviewed_by: 待核（COS 收口核·CR-3 解锁面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-trimlc-chat-clear-rename/briefs/ste-cr2.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-13T10:05:37+0800`（现查原值·D-47）

- 派工=COS（CR-2 门禁·树 20261213-trimlc-chat-clear-rename·COS-AUTH-20261213-CR01+COO 联署 5591e7dc2·deps CR-1 done）。
- 对象断言：**TriMLC 锚 006ffa7=origin/dev+sg-server/dev 顶**（本地主检出 dev=254d200 分叉未推·主检出在途 untracked 三面）——**worktree@006ffa7 复测位形**（junction 链 node_modules·断链先于 remove 照 BN1/BN3 先例）——主检出零触碰 ✓。

## §一 · 断言①构建绿独立验（非作者复跑）

- `npm run build`（tsc -p tsconfig.json）@worktree@006ffa7——**零错·BUILD_RC=0** ✓。

## §二 · 断言②快照回归（fsd 自报同值复现+8 fail 独立归因）

- **全量**：`npm test` @worktree@006ffa7=**840 tests·832 pass·8 fail**（79.1s）——**fsd 自报 840/832/8 同值复现** ✓。
- **8 fail 逐族独立归因（禁转抄）**：

| 案 | 族 | 独立验形 | 判 |
|---|---|---|---|
| replay-flow（integration） | 既有族 | fsd 谱同 | 既有 ✓ |
| P0 通道一/二端到端 | 既有族 | fsd 谱同 | 既有 ✓ |
| FADE-ASSESS-005×2 | 并发隔离族 | fsd 自报单跑两环境 38/38 零 fail 形 | 既有（隔离族） ✓ |
| QA-B/QA-D（dedup 族） | 既有族 | **BN3 真因面实锚续用**（DS key 401 环境链 stub+fallback 混形·基底对照法） | 既有 ✓ |
| **LG-069 startPowerMonitor** | **隔离族扩员（新现）** | **单件跑双绿实锚**：worktree@006ffa7 绿+主检出@254d200 power-gate 32/32 绿——全量并发跑跨案污染面（同 FADE 族形）·非 CR-1 逻辑面（CR-1 删 TUI 不触 power-gate） | **既有（隔离族扩员） ✓** |
| **修复批③ notify 失败计数** | **隔离族扩员（新现）** | 同上双绿实锚（power-gate 同件） | **既有（隔离族扩员） ✓** |

- **数差如实注**：fsd 谱=dedup×4（QA-A/B/C/D）vs 我面 QA-B/D 两案（A/C 现窗已绿——BN3 同形数差续·环境链时变）+fsd 谱无 LG-069/notify 两案（全量并发跑隔离族扩员·单跑双绿实锚）——**族组成差=跑窗环境面·零本笔引入**。

## §三 · 断言③chat 零残留 grep+豁免面裁定

### 3.1 注册面

- `case 'chat'`/`cmdChat` 源码面——**零活代码命中**（唯一命中=init-cli-flow.ts L10 **stale 注释**「cmdChat 仅在非 agent 模式调用本流程」——cmdChat 函数已删·注释残留非注册面零违例）——**注册面清 ✓**。

### 3.2 trilc-chat 字面谱（七文件命中·豁免清单闭合裁定）

| 文件 | 命中体 | 定性 |
|---|---|---|
| init-cli-flow.ts（豁免清单列） | entry='trilc-chat'×5（L287/360/455/456/584） | **entry 数据面** ✓ BOD 裁① |
| init-assemble.ts（豁免清单列） | AssembleEntry 类型+校验 | **类型定义数据面** ✓ |
| init-chain.ts（**清单未列**） | SourceEntry 类型 | 类型定义数据面 ✓ |
| init-sync.ts（**清单未列**） | SyncEntry 类型+**capabilities:['chat']（L229）** | 类型定义 ✓+**chat 能力标签单列如实录**（非命令注册·数据面） |
| sync-bundle.ts（**清单未列**） | entry 类型 | 类型定义数据面 ✓ |
| project-link.ts（**清单未列**） | LinkEntry 类型+校验+错误消息字面 | 类型/校验数据面 ✓ |
| server app.ts（**清单未列**） | entry 校验/归一×3 | 端点数据面 ✓ |

- **裁定**：**漏豁免=无（语义面全闭合——七文件命中全在 entry 字面/类型定义/校验数据面·BOD 裁①语义覆盖）·过宽豁免=无（零命令注册面/零活代码命中）**——**清单面过窄**（FSD 卷载两文件 vs 实七文件）——**建议 CR-3 接力面增列五文件**（init-chain/init-sync/sync-bundle/project-link/server app.ts）+**stale 注释候选清理**（init-cli-flow L10）+capabilities:['chat'] 能力标签单列知会。

## §四 · hardRules 四条独立复验

1. **company-state.json 零触**：diff 面 254d200..006ffa7=213 files·6+/32754-——**零命中** ✓（违=FAIL 闸零触发）
2. **r-ink-tui 共享包零触**：同 diff 面**零命中** ✓
3. TriMLC 8713 重启正形=部署段面（本段码面门禁零涉）
4. 临时进程形=验收不通过形——本段零运维面（码面门禁）

## §五 · CR-1 遗漏面候选（新发现·如实录候 CR-3）

- **test/tui 2 件残留文件级 fail**（components-smoke/components.test.ts——src/tui 全删·test/tui 未删→import 零源文件级 crash）——fsd brief「案数差 29=tui test 族随删（预期面）」表述与实际不符（**预期随删但实际未删**）——非门禁三断言违例（文件级 crash 零案数计入 840）——**候 CR-3 接力面清理**（test/tui 全目录删形照步骤①）。

## §六 · 门禁判定（CR-2）

**门禁判定=PASS**（三断言全过：①构建绿零错②快照 840/832/8 同值复现+8 fail 逐族独立归因全既有（隔离族扩员双绿实锚）③chat 注册面零命中+豁免语义闭合·hardRules 双闸零触）——**CR-3 解锁**（FSD TriRLC 改名接力——随卷三候选面：豁免清单增列五文件+stale 注释清理+test/tui 漏删清理）。

—— 小柯（STE·m-ste）·CR-2 门禁读数卷·D-47 落款原值=commit 时戳锚
