# DP-009 r50 单条影子真跑·读数卷（FSD 小全·CEO 15:02 停止令下就地收口）

- sourceOfTruth: 本件（trees/dp009-r50-single-shadow-20261130/dp009-r50-readout-fsd.md·执行读数）
- syncMode: write-time
- lastSyncedAt: 2026-11-30T07:04:07Z（写前现查·+0800=15:04:07）
- 令源: COO 14:59 令（r50 条 3 起跑·DS 轨）→ CEO 15:02:14 直令「通知所有席停止当前工作」→ COO 15:03 转达（r50 条 3 就地收口·能停即停·不许起第二轮新开活）
- 席: FSD 小全（m-fsd·DS 轨 deepseek-flash 确认）

## 一 · 起跑与收口时刻

| 项 | 读数 |
|---|---|
| 起跑 | 2026-11-30 15:00:17 本地（后台 pwsh 隐藏窗） |
| 结束 | 15:00:47 本地（**自行跑完·非被停**——CEO 令 15:02:14 到达时已结束 30s） |
| 耗时 | **30 秒**（rc=3 退出） |

## 二 · 读数（四条）

1. **条 3 输出**：`{"action":"guard-rejected","reason":"施工未过守卫: 守卫全过（提交号未前进=未真施工）（build-report.json 缺）rc=1"}`
2. **轮数与耗时**：单条 items 3-3（coo-0·plan_enricher.py 窗口锚）·1 轮·30s
3. **有无回落/异常**：无回落（未达采纳态触发面·影子态设计内不触发）；异常=代理 rc=1 快速失败退出（与 GLM 轨影子探针同形——代理未完成施工即退出·非超时形）
4. **工作树清理**：worktree 残留=0（cleanup-on-exit 规则工作 ✓）；分支留 `fade001/evolve/r50-single-shadow-20261130/r51`；evolve.sha 落 trace 目录（`%TEMP%` 侧·**未落生产位** ✓ 修后形）

## 三 · 使用输入

- 探针件 TC-20261129-002.json（_tmp 探针副本·签过 approved=true·fp=9de285a56fd15b00·74 条 build_hint 齐——探针位不进生产暂存 ✓）
- CLI 形：`charter_build_cli --run-dir <trace> --run-id r50-single-shadow-20261130 --mode shadow --charter <探针件> --week 2026-W48 --items 3-3 --round 50 --trace-dir <trace>`

## 四 · 状态

**CEO 停止令下就地收口 · 未起第二轮 · 零新开活 · 静默候令**（下一步等 COS/CEO 令）。


## 五 · 重跑段（dcabc82 两修后·CTO 复刻验通过 15:38）

- lastSyncedAt 续更新: 2026-11-30T07:50:35Z（本地 2026-11-30T15:50:35+0800）
- 起跑 15:40:13 本地 → 结束 15:50:02 本地（**9 分 49 秒**·vs 修复前 30s=代理真跑起来了）
- 结果: `guard-rejected`·rc=**null**（非超时——90min 上限未到·9:49 处崩/被信号杀）
- **stderr_tail 生效**（可观测面修复 ✓）: `[claude-code:unrecognized_model] {"model":"deepseek-flash[1m]","query_source":"sdk"}`
- **reportOk=true 推断**（reason 字符串无「（build-report.json 缺）」段）——代理写出了 build-report 但**未提交**（分支 HEAD=1222f67 未前进·实锚）
- worktree 已随 cleanup-on-exit 清 → build-report 证据已丢失（**观察项：清洁规则与失败取证冲突**——reportOk=true 的产物随工作树删除不可取回·候 CTO 判是否留失败现场）

### 重跑新红两件（如实报）

1. **`deepseek-flash[1m]` 后缀流入子进程** → `unrecognized_model` 警告（DS 轨 env 面新发现——[1M] 客户端开关后缀未被剥除即传 spawn 子进程·候 CTO 判归因）
2. **rc=null**（非超时形·9:49 崩）——代理跑了一段但最终异常退出·具体信号不明（stderr 仅 unrecognized_model 一行·无更多线索）


## 六 · 轮耗时表（COO 节律令 16:27·第五轮起每轮追加）

| 轮 | 起止 | 时长 | 轮数(items) | rc | signal/error_code | 新红/判读 |
|---|---|---|---|---|---|---|
| 一（mcp 坏） | 15:00:17→15:00:47 | 30s | 3-3 | 3/guard-rejected | —（无三面） | `--mcp-config` JSON 字面量被 cmd 剥引号 |
| 二（DS） | 15:40:13→15:50:02 | 9:49 | 3-3 | null | 无三面（修前） | reportOk=true 未提交·report 被清洁规则清 |
| 三（DS·bee9236） | 15:56:59→15:57:11 | 12s | 3-3 | 1 | —（GLM 轨 400） | GLM 轨物理不可达（端点不认模型名·DS 单点） |
| 四（DS·a176266） | 16:17:33→16:25:06 | 7:33 | 3-3 | null | **SIGTERM/ENOBUFS** | 1MiB maxBuffer 杀子进程·evidence-50 实录代理真做完（192 行·21 passed） |
| 五（DS·25a893c） | 16:27:52→（在跑） | — | 3-3 | — | — | max-turns 80+骨架先行+stdout_tail·今天最后两轮之一 |

（表体更新时刻：2026-11-30T08:38:11Z）


## 七 · r5/r6 读数与结论（r6=**built**·r50 单条影子验收通过）

| 轮 | 起止 | 时长 | 轮数(items) | rc | signal/error_code | 新红/判读 |
|---|---|---|---|---|---|---|
| 五（DS·25a893c） | 16:27:52→16:46:55 | 19:03 | 3-3 | **0** | null/"" | **rc=0+双提交**（886f8a7 骨架先行+1a48700 施工）·report done=true 223 行·**唯一被拒=守卫把 build-report.json 当越白名单** |
| 六（DS·21d04d7） | 16:57:31→17:04:24 | 6:53 | 3-3 | **0** | null/"" | **built**——守卫全过·提交 f991e17·report done=true 2 文件 190 行 |

### r6 = r50 单条影子验收四样判据全中（COS 判据）

1. **隔离工作树真实提交** ✓ `f991e17 fix(coo-0): plan 窗口锚改点火前冻结值——禁 _gen_at 回填 planned_at`（分支 fade001/evolve/r50-ds6-20261130/r54·基 1222f67e→f991e17·3 文件 207 行）
2. **build-report 报告条目做完** ✓ coo-0 done=true·totals 2 文件 190 行
3. **守卫给出判定** ✓ action=built（施工完成·影子态不采纳·基 1222f67e→f991e17·3 文件 207 行）
4. **未碰白名单外路径** ✓ 守卫全过（build-report 豁免+白名单内文件）·worktree 已清·分支留

### 全红真因链（五轮全闭·参数/判定面四层·模型能力从未是瓶颈）

cmd 剥引号（mcp-config JSON 字面量）→ spawnSync 1MiB maxBuffer（ENOBUFS/SIGTERM）→ max-turns 40 打满 → 守卫误拒任务书强制产物。逐层修后 r6 一次通过。

**观察项**：evidence 快照的 `git diff --stat`（工作区 vs HEAD）在「提交后」为空——应改 `git diff --stat base..HEAD` 方显示提交内容（下修候令）。

（本节落卷时刻：2026-11-30T09:07:46Z）
