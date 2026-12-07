# DEM-007 D2·IPD 入口接入·CTO 接纳读数卷（D1→D2·owner m-duty-cto/fsd sg）

- date 现查: 2026-12-07 20:0x +0800（D-47）
- 执行人: CTO 小狄（D2 接入·CTO/FSD 双 owner·FSD 并行知会）
- 输入: D1 需求说明书（naming-rules-requirement-spec-20261207.md·6265B·COS 验收 PASS·PM 形·≢施工指令）

## 入口接纳读数（三件·机判原值）

| 件 | 读数 |
|---|---|
| ① 入口件落位 | `ipd-state.json` 落 **W50/trees/20261207-dem007-ipd-gate/ipd-state.json**（265B·IPD 状态卷位=树内·与 D1 同树） |
| ② 信号落卷 | `ipd-journal.jsonl` **1 条 `ipd_stage_enter`**（stage 0→1·project=DEM-007-naming-rules·prd_branch=D1 卷 TMV 路径·signer=system） |
| ③ status readback | `{"status":"ok","project":"DEM-007-naming-rules","current_stage":1,"current_stage_name":"DISCOVERY","stages_total":10,"history_n":0}` |

## 执行形（零 root·零 daemon 触·零 SDE 面）

- 工具=**TriMMC 侧 IPD 资产·sg TC 检出在役件**（runtime/cognition/ipd_stage_machine.py·c795f59 部署代·BOD 已验齐全面承录）；
- 命令=init `--project DEM-007-naming-rules --prd-branch <D1 卷 TMV 路径> --state <树>/ipd-state.json --batch-dir <树>`——**prd_branch=D1 需求说明书卷路径**（IPD 内资料齐面以卷为 PRD 载体）；
- 状态面 stage=1（DISCOVERY 起·时序锁 v0 形）；护栏四族恪守（零 daemon 重启/零生产载入/零 SDE 面/入口撤回=CTO 裁·文档面）。

## stage1（INTELLIGENCE·CPO 主导）衔接注

入口接纳=stage1 已开（DISCOVERY 起·时序锁内）；IPD 内资料齐后 COS 汇总成任务书（叙事正形 fe-1 承录）——D2 毕=D1 卷已入 IPD 轨，CPO 面（INTELLIGENCE·PRD 面）接续。

## 回执

本卷=D2 接纳读数正身→回执链（COS 安排③·BOD 转报）。FSD 并行 owner 知会。

## 使用依据

D1 卷（6265B·COS PASS）；tree-op.json D2 条目（owner/verify/rollback 原样）；ipd_stage_machine.py CLI 面（init/status/advance/receipt·sg TC c795f59 部署代在役件）；ipd-journal.jsonl 原值；D-47。
