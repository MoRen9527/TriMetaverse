---
name: tri-fade011-plan
description: FADE-011（跨模块 docs 自动关联维护）实例 Plan 段规程 skill——Plan 冻结段（④）方向判定＋任务书协铸＋拆树协定＋五件一套冻结＋规程 skill 可达性确认＋开跑放行规程。主负责 agent 协同作业不单打（COS 协铸/COO 协定·spec v2.0.6）＋三不变量（Plan 时点冻结/DCE 期间不可变/收口对卷）＋彩排缺位实录勘定（⑧⑨段 Unknown skill 双实录→可达性确认检查项新立）。规程载体非自动化引擎；方向与专业判断由主负责 agent 作出。B 件立法（2026-11-04 BOD 全域授权裁·Phase 2 技术债 plan skill 候件即由本立法解）；首验=本立法后首例 FADE-011 run Plan 段。
disable-model-invocation: true
---

# Tri-Fade-Plan（FADE Plan 段规程·v1.0）

> 版本头：v1.0（2026-11-04 铸·BOD 2026-11-04 03:51 B 件立法令·CAO 归域主笔·score/close 同形第三包）；真源锚=`TriCompany/docs/engineering/fade-protocol-spec.md` v2.0.6 §2.6（试卷 Plan 时点冻结）/§2.8（Plan 段合同不变量+协同作业规则）＋`TriMetaverse/docs/execution/docs-maintenance-fade-assessment-paper.md` §1.2 T4 行（五件一套冻结·接 T4 门）/T15 行（树清单底册）。
> 边界：本 skill=Plan 段**规程**（一致性载体），不是自动化引擎——方向判定与专业判断由主负责 agent 作出，任务书/树等结构化产物由专责席位按正形产出；本 skill 管段序一处维护不漂移、不变量不放松、规程可审计。Phase 2 自动化管线（daemon 段序）Plan 段以代码实现同款不变量——本 skill 与其互为规程/实现两面，口径冲突以 spec 正身为准。

## Plan 段四步正形（段序·缺一不开跑）

1. **方向判定（主负责 agent）**：试卷定稿卷审题＋原材料定性——产出=施工方向与实例级边界声明（隔离面/触界面/两线分工模式判定）。
2. **任务书协铸（与 COS·不单打）**：主负责 agent 出方向与专业判断，COS 汇总/筛/铸/登记收口主负责（§2.8 v2.0.6 协同作业不变量）——任务书含两线分工与铁律全单。
3. **拆树协定（与 COO·不单打）**：COO 总调度拆树复核正形——节点链＋owner 协定（**评分席回避**：双席评分/终裁席不入施工线 owner——彩排 FSD 回避先例）；树清单产出=全树清单卷（T15 底册）。
4. **五件一套冻结（T4 门）**：试卷定稿卷/任务书/全树清单/语义作业方案卷/原材料卷（快照·卷级）——逐件 sha256 raw+LF 双读数冻结（`_fadehash` 正身）；原材料卷级聚合口径=run-root.py Merkle canonical（`path\0raw\0lf` 串接 sha256·勘窗件⑤ BOD 裁准口径）；冻结人＋逐件读数入 run 登记卷。五件枚举=实例层载体（§2.8 细则 1：协议管不变量实例管载体）。

## 三不变量（§2.8 Plan 行·违一即段失败）

- **Plan 时点冻结**：五件 Plan 段末一次性冻结；此后勘正=重冻窗正形（勘勘带令源锚·重冻后 hash 更新留痕——彩排 ②二次勘正 a75822c72 先例·DCE 未开跑重冻窗正当）。
- **DCE 期间不可变**：DCE 段零改动（验卷=hash 复断；行尾漂移按 SOFT-DRIFT 留痕不按污染裁决）。
- **收口对卷**：⑦段收口=实际用卷 hash=冻结 hash（不一致即 ⑨ Close 不得裁 APPROVED）。

## 规程 skill 可达性确认（缺位实录勘定并入·2026-11-04）

- **案源**=彩排 node-A-N2 异常实录一：⑧⑨段 Skill 调用双双 `Unknown skill`（`disable-model-invocation:true` 包不进宿主会话可用清单·skill 包未随彩排环境布装）；执行席不擅自以自写逻辑替代 skill 语义面（越权＋污染对照基准）·如实记档候勘（SDE 先例·铁律③同形）——本节即该勘定的立法化落点。
- **Plan 段检查项（本 skill 新立）**：开跑放行前核对两通道在位——①run 登记卷载三包指针（tri-fade011-plan/score/close 路径＋版本锚）；②TriSkill AGENTS.md 映射行在位。两通道齐=可达性确认 PASS。
- **调用失败正形**：`Unknown skill` 实录=FAIL-EXPECTED 记档（不阻断段收口·段边界允许时）；禁补写替身逻辑；消费席走直读通道（AGENTS.md 映射行→Read SKILL.md 全文→照办=有效 invocation·⑰轮定谳「skill=规程载体非自动化引擎」）；布装修复候 TriSkill 面（接口分层缺口=规程类发现机制×自动化类调用机制未分层·首验反馈卷在案）。

## 开跑放行（Plan→DCE 闸）

- 放行条件全绿方开跑：①四步正形齐；②三不变量就位；③可达性确认 PASS；④DCE 输入声明=语义作业方案卷 hash（DCE 唯一输入；形态勘定注=sha256 内容 hash 非 git 对象·`sha256sum` 直算对表）。
- 放行记录入 run 登记卷（谁放行/何时/四条件逐项锚）。

## 输出 schema（v1.0）

```json
{
  "schema": "tri-fade011-plan/v1.0",
  "run_id": "<run 标识>",
  "freeze": { "items": [ { "path": "", "sha256_raw": "", "sha256_lf": "" } ], "volume_hash": "<原材料卷级·Merkle canonical>", "frozen_by": "", "frozen_at": "<UTC ISO8601 Z·D-47 增补款正形二选一：commit 时戳代 %cI 或写前现查>" },
  "collab": { "charter_with": "COS", "tree_with": "COO", "owner_avoid": "<评分席回避声明>" },
  "skill_reachability": { "run_registry_pointer": true, "agents_md_mapping": true, "unknown_skill_log": [] },
  "release": { "released_by": "", "released_at": "<UTC ISO8601 Z·同上正形>", "dce_input": "<方案卷 sha256>" }
}
```

- 本 skill 输出=run 登记卷 Plan 段冻结记录；⑤DCE 开跑以本记录为放行凭据（DCE 验卷对表本 schema hash 面）；⑦Score CLI 收口对卷回读本记录。
- 卷面时戳字段一律 D-47 增补款正形（TriCompany e56206f）：commit 时戳代或写前现查，禁手写预填。

## 立法案源（随案锚）

- B 件立法令=BOD 2026-11-04 03:51 全域授权裁（D-39·候裁两件处置令流转·不升 CEO·裁毕落卷实点 03:50:27=1cddb6907）；派工=COS 03:51:41 转达；主笔=CAO 归域（score/close 同形第三包）；BOD 复核随侍。**BOD 复核 2026-11-04 03:59=PASS 准予转正**（如否项零·四面对表+同形三查+时戳面全成立——裁语在 BOD 复核信·本行为留痕注记零条款变更）。
- 技术债五条之① plan skill 正身候件——即由本立法解（㊸意见 1cddb6907 知情留档）。
- 首验=本立法后首例 FADE-011 run Plan 段；首验发现照 score/close 先例随勘入版。
