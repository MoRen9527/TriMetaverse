# IPD stage 1-2 实通试跑记录（FSD·树 20261205-ipd-stage-machine-v0 / ipd-sm-3）

- sourceOfTruth: 本件（trees/20261205-ipd-stage-machine-v0/stage1-2-run-log.md）
- syncMode: write-time
- lastSyncedAt: 2026-12-05T03:55:13Z（写前现查）
- 令源: 树 ipd-sm-3（COS 11:54「STE ipd-sm-2 收口→起跑 ipd-sm-3」）

## 试跑读（四样判据照树 verify）

1. **CLI status 显示 stage=2** ✓（current_stage=2·INTELLIGENCE·history_n=1）
2. **advance 两次均通过门户** ✓（init 进段1〔system 签〕+advance 1→2〔COS(m-cos) 签·4 断言全 ok〕）
3. **journal 三事件** ✓（ipd_stage_enter×2〔段1 首进+段2 进段〕/ipd_gate×1〔1→2 门判 ok〕/ipd_receipt×1——六字段超集齐）
4. **读数在卷** ✓（本卷）

## 命令串（可复现·无引号形·<D>=试跑目录）

init：python -m runtime.cognition.ipd_stage_machine init --state <D>/ipd-state.json --project DEM-028-demo --prd-branch prd-dem028 --batch-dir <D>

advance：python -m runtime.cognition.ipd_stage_machine advance --state <D>/ipd-state.json --to 2 --assertions-json（四断言全 ok 数组）--signer "COS(m-cos)" --artifacts-json（三产物数组）--batch-dir <D>

status：python -m runtime.cognition.ipd_stage_machine status --state <D>/ipd-state.json

## 断言明细（段2 进段门·四断言）

wp_version_present ✓／module_baseline_present ✓／prd_version_signed ✓／test_set_ref_nonempty ✓——**双件齐**（断言 4 件+COS 核签）。

## 注

- 试跑目录=<D>（本机 /tmp·状态机可重置·无副作用）
- journal 全文已载卷（上方读数）
- 候 CTO 终签（CTO 面）+STE 门禁+COS 验收
