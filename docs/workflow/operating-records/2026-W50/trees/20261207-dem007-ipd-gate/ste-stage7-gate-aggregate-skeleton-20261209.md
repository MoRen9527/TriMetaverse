# stage7 QA 段门 7→8 聚合骨架卷（STE 主责段门·候 QA1 卷即填）

- **席名**: m-duty-ste（STE 小柯·段门 7→8 主责）
- **canonical_tree_id**: 20261208-007-stage7-qa
- **骨架性质**: 判据四件列好·QA2/QA3/C4 面已实填（本席判卷毕）·**QA1（sg face）卷位预留候填**——qa1-sg-face-readout-20261208.md 落树即填聚合并出段门终判
- 现查: 随 commit 时戳锚（D-47）

## 段门 7→8 判据四件聚合骨架

| 判据 | 面/席 | 状态 | 读数卷位 | 段门取值 |
|---|---|---|---|---|
| C1 全量读数回收 | QA1（sg 验证主面·TriMMC 值席） | **候 QA1 卷填** | qa1-sg-face-readout-20261208.md（已在树·读数段候回填） | `[候 QA1]`——本机侧旁证已备（agent-core 58 案+session-bridge 6/10 独立验=C2 面） |
| C2 既有失败独立验 | QA2 本机副面+QA1 | **实填 ✓** | ste-qa2-qa3-local-readout-20261209.md（dsh 6/10 与 TM4 卷完全同值·POSIX mock 形如实标 fail 不假绿；agent-core p0 跑法债 tsx 28/28 实锚） | PASS |
| C3 CI/CD 承载 | QA1（CEO 保留面） | **SUSPENDED_候窗** | qa-report.json C3 判据段（push v* tag=CEO 保留面·本机不承载外触·段令设计内挂起项非缺陷） | SUSPENDED_候窗（挂起如实标·不阻段门·stage5/6 同形先例） |
| C4 线上端到端案 | QA2（真 reload boot 第四型） | **实填 ✓** | ste-qa2-qa3-local-readout-20261209.md（负路径 --resume 假值具名拒零 LLM 成本+真 reload 链案） | PASS |

## 被验面旁证（QA3·非判据件·段门佐证）

- TriRLC 8711 healthz ok/uptime 连续单调 +7459s 零重启零停机（pid 2332 未漂）——QA3 **PASS** ✓（ste-qa2-qa3-local-readout 卷）。
- TriRMC 河源面=QA3 河源半边（投 m-sde ebde2f52 只读零重启）——候河源卷回填佐证（不阻本机面判读）。

## 已实填面读数摘要（qa-report.json 已聚合·01:14+0800）

- C2 **PASS**（既有失败独立验全数与 TM4 卷同值·POSIX-only mock 形如实 fail 不假绿+skip 形态差如实注）
- C4 **PASS**（线上 E2E 第四型案：--resume 假值负路径具名拒零 LLM 成本+真 reload boot 链持久案）
- violations_total=0·四红线全守（readonly 零写/D-46 零外泄/D-39 未携/daemon 零重启）

## QA1 卷到后填门序（STE 30 分钟内）

1. QA1 卷读数段回填本卷 C1 行+段门 verdict 行；
2. 段门终判出具：`[QA1 读数绿+三判据已实填全过] → 段门 7→8 verdict=PASS（C3 候窗挂起如实标注不阻门·stage5/6 先例）`→CTO 复核双签形；
3. QA1 读数若含红面 → 既有/新增定性先行（独立验禁转抄）——新增红=段门回卷 FSD 停手面；
4. 终卷落树+双通道毕报（值席+BOD）→段门 7→8 闭→FSD advance。

## 使用依据

BOD 直派令（段门聚合骨架预铸）；qa-report.json（本席 01:14 聚合·四判据+C3 挂起+四红线）；ste-qa2-qa3-local-readout-20261209.md；dispatch-order-007-stage7-qa（段门 7→8 双签形 STE 主责+CTO 复核）。

—— STE 小柯（m-ste·段门 7→8 主责）·骨架预铸时戳=commit 锚
