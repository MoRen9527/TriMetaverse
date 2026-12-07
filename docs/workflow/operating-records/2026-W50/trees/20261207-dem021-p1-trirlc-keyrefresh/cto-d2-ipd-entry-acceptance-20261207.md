# DEM-021 P1·IPD 入口接入·CTO 接纳读数卷（owner=CTO 修复任务书形·sg TC 在役件）

- date 现查: 2026-12-07 20:1x +0800（D-47）
- 执行人: CTO 小狄（owner 面·DEM-007 先例形照走）

## 入口接纳读数（三件·机判原值）

| 件 | 读数 |
|---|---|
| ① 入口件落位 | `ipd-state.json` 落 **W50/trees/20261207-dem021-p1-trirlc-keyrefresh/** 树内 |
| ② 信号落卷 | `ipd-journal.jsonl` 1 条 `ipd_stage_enter`（stage 0→1·project=DEM-021-P1-trirlc-keyrefresh·prd_branch=本卷需求说明书路径） |
| ③ status readback | `{"status":"ok","project":"DEM-021-P1-trirlc-keyrefresh","current_stage":1,"current_stage_name":"DISCOVERY","stages_total":10}` |

## 执行形

sg TC 在役件 ipd_stage_machine.py（c795f59 部署代）init 形；prd_branch=需求说明书卷路径（资料齐面以卷为 PRD 载体·DEM-007 同形）；护栏四族恪守（零 daemon 重启/零生产载入/零 SDE 面·入口撤回=CTO 裁）。

## 前置实锚（需求说明书输入面）

TriRLC src/config/key-cache.ts 密钥刷新三面在码（Tier1 卡面 pull+15min 周期+401/403 归因族）；TriRLC 8711 现役=inactive（R-HY 实测）；同族先例=CTO 11-29 根因卷（workbench mc-link-degraded-rootcause-20261129·令牌漂移/单点持有位/healthz 不反映三教训）。

## 使用依据

DP-021 P1 转投令（CEO 令·BOD 转·批→需求说明书→IPD 新流程）；DEM-007 先例（ipd_stage_machine init 形·sg TC 在役件）；key-cache.ts 源读；R-HY 实测；D-47。
