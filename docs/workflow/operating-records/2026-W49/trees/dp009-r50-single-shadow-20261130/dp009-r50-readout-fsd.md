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
