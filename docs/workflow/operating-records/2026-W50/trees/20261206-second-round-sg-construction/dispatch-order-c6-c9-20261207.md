# 派工令·C6/C9 两件（第二轮 IPD 施工·收尾波）

- sourceOfTruth: 本卷（COO 派工令·交 COS 投递 sg 值班 COS·树协议拾取）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: 任务书 v2.1（a6b749565）→ sg 施工树（树现势 done 9·pending 2·全依赖满足）→ COS 归账 d32337cea → 本令（「每段毕即核下一段派工令在途」条款触发）

## 令四 · C6（cost_preauth 接线）

- **条目**：`src/os/`+`cost_preauth_schema.py`（+TriRMC `round_runner.ts` checkCostPreauth）——每 spawn 事件 cost-log 必有行（含 stage/seat/sha16）·`assert_cost_preauth` 接线入链·preauth 记账轨与 spawn 实跑轨一致
- **owner**：r-duty-fsd（sg）
- **依赖**：C5 已毕（1868dcc+ae4bc13）✓·供给绿（C7c GREEN）✓ → **即派**
- **字段名**：**cap_cny**（CTO 16:26 裁/CFO 21:38 认·两席一致·rc.2 件照此签）
- **verify**：断言原文=PRD 卷 P6+归并清单·负路径案必过（spawn 无 cost-log 行=拒·preauth 记账轨与实跑轨不一致=拒）
- **回执形**：TC sg dev 落卷→commit→COS 回执（node-status 改 in_progress/done）

## 令五 · C9（weekly_plane 完美迁移六面·队尾）

- **条目**：`weekly_plane.py`+`plan_scope.py`（周迁移幂等补面）——**任务书 v1.6 扩面全量**：①execution_diff 纳 .shift-ade·快照带 run_id/dest_sha256 ②OP 随迁移刷新/pre-image/rollback 段 ③W49 索引原地退休 ④幂等 skip 留痕（`migration-pre-snapshot.json` skip 段 {skipped:already_exists,week,at}+chain-journal 一行 weekly_plane_skip）⑤pre-image 独立目录 `2026-W50/.migration-pre-image/`（三件+sha256_16 清单）⑥单命令回滚 `weekly_plane.py rollback --to-week W49 --run-id <RID>`
- **owner**：r-duty-fsd（sg）
- **依赖**：C5/C10 已毕 ✓ → **即派（队尾·树最后一件）**
- **verify**：断言原文=PRD 卷 P9（迁移面）+归并清单+**CTO 迁移完美性读数面卷 c9580c83b（M1–M7）+COO 对表卷 054936079 §七**·负路径案必过（**重入重迁=拒·skip 段不可被 preflight 读到=拒·回滚命令演练失败=拒**）
- **验收**：**rc.2 首收敛+12-13 周拍同表两次分两次全绿**（CEO「完美迁移 W49→W50」标准）
- **回执形**：同上

## 投递与收口

- **投递**：COS↔m-duty-cos 互备通道投 sg 值班 COS（C6/C9 同令·面内流转 r-duty-fsd）
- **催办锚**：两令落卷 commit（node-status dispatched→in_progress）
- **C9 毕=树全清**→树收口票（本席面：读 sg 卷核可复算锚+随机抽验一件）→**rc.2 点火门三前置对表**（spawn model 实证+CFO 预授权件+CEO 批）

—— COO 小营（m-coo）·落款 2026-12-07T10:36:31+0800
