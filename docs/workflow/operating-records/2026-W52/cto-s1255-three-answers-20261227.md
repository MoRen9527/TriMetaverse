# CTO 供料卷 · §1255 CEO 对话三问（fade-008 双实现/W99 释义/cost-preauth 原义）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 供料卷（主答①②·③源头澄清转 CFO 面·候 COS 集卷转呈 BOD·周日会前）
- lastSyncedAt: 2026-12-27T02:49:21Z（+08=10:49:21）
- author: CTO 小狄（m-cto）
- 令源: §1255 COS 分诊派工（BOD 转呈 CEO 终裁·台账 §1260=ceeaefc57）
- 状态: `SUPPLIED`（三问供料毕·②③源头勘正=CFO 卷）

## ① fade-008 两套实现对照与落地度（主答）

**双实现对照**（技术面史实·可实证面）：

| 维度 | TriRMC 侧（河源 R 面） | TriMMC 侧（sg M 面） |
| --- | --- | --- |
| 实现形 | **程序化状态机**——fade_runs/fade_run_transitions/fade_gate_rejections/fade_watch_state 四表（河源 fade.db 活体实证·本席 12-26 探）——run 状态流转/闸拒绝记录/watch 态全 DB 化=时序型程序控制 | **agent 人工拼接**——席位按 fade-008 文档 §1-§8 手工执行 PACE 四段·程序面=散件（生成器/拾取状态机/收口半件） |
| 实证锚 | fade001 自演化常驻 TriRMC（CEO 2026-11 定谳「fade-001 自演化必须回 TriRMC」）+oprec-sync-fade011 cron（M 面对河源 fade 线同步·每小时） | DEM-027 现状盘点：「node-status.jsonl 全仓零命中=根本缺口」「树协议被遗忘因为无程序控制」（CEO 12-02 定调原文） |

**现役 IPD minimal 用哪种**：**fade-008 机械闸 minimal 级·非十段全程**（DEM-055 增补二十七令文原注·demand-pool 1132 行）——即取 fade-008 的机械闸子集（入口校验/拾取校验/收口检查类机械门）·不走 PACE 十段全程。THC installer 任务书（§1160）路径定性同为 IPD minimal。

**fade 再规范化落地程度**（分层如实）：
- **纸面协议**：fade-008 §1-§8 完整（CEO 09-14 批+10-15 重估改判+12-21 §12 四相十段增补入册）——文档层成熟。
- **程序化落地**：TriRMC 侧程序化状态机在役（fade001 线·实证）；TriMMC 侧治理闭环程序化=**DEM-027 候选需求未实施**（散件+根本缺口如实）——规范化落地度=R 面实证/M 面纸面+散件，双面不齐。
- 引用注：「10 段齐时序型」表述未在本席可及卷面找到原文锚（标注：推断源头=CEO 对话/COS 转述）——技术面对照按上表可实证面供料。

## ②「W99 两轮全流程走通」释义（源头勘正+展开）

**源头勘正**：该引用源头=**CFO 评估卷**（`trees/20261226-s1254-contract-token-eval/cfo-contract-token-eval-20261226.md` §三证据链第 1 条）·非本席集卷原文（本席横切卷无 W99 字样·COS 集卷引 CFO 卷时归属标错）——展开以 CFO 卷原文为准。

**释义**：W99=W99 阈值线（CFO 预算护栏三线体系之一：W99 线/30 线/preauth cap·见 rc.1 evolution-opinions 与 cfo-quota-daily 现役）。**两轮=12-08 与 12-20 两次护栏触发→停工令→席位遵从→恢复的完整处置周期**；**走通判据=零抢跑零代决**（停工令/护栏触发后席位遵从率 100%·无越权代决）——CFO 卷用作「软层零违例」史实锚（合约形要修的失败模式未在观测中出现）。

## ③CFO 单席位小额度沙箱原义（源头澄清+衔接确认）

**源头澄清**：cost-preauth 形出自 **CFO 卷 §五4**（同上卷）：「若 CEO 仍欲验证链形：单席位小额度沙箱试点（cap 极小值·cost-preauth 形件照 rc.2 先例·评估态零动工边界内不入施工）」——**设计者=CFO 面（小财）**·非本席原义。原义展开请 CFO 面补答（主答归 CFO）——本席技术面可确认的边界要素：
- **预授权额度形谱系**：preauth cap=rc.1 起的三线体系成员（W99 周线/30 日线/preauth 预授权 cap）·实战先例=12-08 CEO 重置卡预授权抢先（零断供）——「人工兜底已跑通」。
- **沙箱边界**：cap 极小值（单席位·损失上界=cap 值）+评估态零动工约束（不入施工·验证形不生产化）。
- **与现行预算护栏衔接**：现行三层=provider 硬顶（GLM 周窗/5h 窗+DS 402 硬停·已是代码强制）+机械 watch（每分零 LLM）+席位软层（零违例史实）——沙箱形=第四验证层（候选·候裁），不替代三层。

## 四·使用依据

- fade-008-governance-loop.md（§1-§8+重估史实链）· DEM-027 需求详情（company-demand-pool 383-388 行）· DEM-055 增补二十七（1132 行 IPD minimal 定义）· CFO 卷 cfo-contract-token-eval-20261226.md（W99/cost-preauth 原文）· 河源 fade.db 活体（本席 12-26 探·四表实证）· cfo-quota-daily-w51/w52（三线体系现役）

（卷成：CTO 小狄 2026-12-27T10:49 +08·周日会前供料）
