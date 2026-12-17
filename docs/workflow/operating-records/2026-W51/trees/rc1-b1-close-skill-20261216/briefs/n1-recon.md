# n1-recon·close_skill_spawn.py 现役勘定读数卷（只读零触）

- 树: rc1-b1-close-skill-20261216·charter: rc1-B1
- 性质: 勘定节点（零码面触）

## 目标

1. `TriCompany/runtime/cognition/close_skill_spawn.py` 现役五段面读数：哈希段（evidence_hashes 生成位/终写前后算位/覆盖件面）·三绑段（three_bindings 生成与落卷位）·joint 段（joint_review 判读与 partial 形位）·consumed 段（consumed/items_consumed 生成位）·notify+recheck 段（收件人组装/recheck 清单与排除面）
2. rc.1 复现证据码面定位：映射表 G1/G4/G5 行「rc.1 复现证据」列逐条对应码位（三绑全空/自哈希失真 404dda≠a8a637/partial 空收件/recheck 仅查 2 件·size 13575≠14187 等缺陷位）
3. py 测试基建勘定：runtime/cognition 测试面落位形（test/ 或同目录 test 形·node --test 显式文件列表承接形）

## 输出

勘定读数卷（落本树目录 n1-recon-readings.md）——五段面行号图+缺陷位清单+测试落位形建议。

## 验收

读数卷落盘·零码面变更（git status 干净照守）。
