# COS 席暴露维度测量与改进卷（dp018 卡 exp-cos×4·cos 席四维 <40）

- sourceOfTruth: 本卷（COS 席四暴露维测量+改进措施·dp018 卡件）
- syncMode: write-time
- lastSyncedAt: 2026-12-02T10:37:21+0800（写前现查·D-47 正形）
- 令源: dp018 派工令 `167ebf8c7`（COS+COO 双签）·卡 `taskcard-m-cos-TC-20261201-002.json` exp-cos×4
- 维度源: `fade001-dimensions-v1.json` seats.cos（flow-integrity/ledger-sync/review-discipline/gate-compliance）

## 一 · 四维读数与根因

| 维 | 读数 | 根因（本轮实证） |
|---|---|---|
| cos-flow-integrity | 36%<40 | 迁移落点与 handoff 收据**同源时点回填**（cos-0）——收据时点未独立采集·落卷时点=回填时点 |
| cos-ledger-sync | 33%<40 | **台账/副本同步滞后**——W48 正位 vs W49 副本分叉（12-01→12-02 实测·我面改副本未同步正位） |
| cos-review-discipline | 31%<40 | **先报后做**三处（1374/卷 466c79283 等：信称「已改推」时 push 在途）——动作与复核未分进程 |
| cos-gate-compliance | 32%<40 | **门禁与人工动作冲突时走形**——cmd 串误伤改描述形（族⑦）、手写时刻被闸拦（10:30 自踩业已自证） |

## 二 · 改进措施（机械锚·下轮联审目标 ≥40）

1. **flow-integrity**：handoff 收据**双时点分离**（落卷时点+签收时点各记各的·禁同源回填）·机械断言=收据 at≠落卷 at 或显式「同刻」reason。
2. **ledger-sync**：改件**对链读正位改或双处同改+一致断言**（已立·W49 分叉自领后正形化）；台账镜像 cp 后 git 侧自查。
3. **review-discipline**：「**已推/已转**」只在 push rc=0+ls-remote 顶核后写·未完成写「落盘·push 在跑」；收稿三查（先写后报/路径行数证据/发毕对表）。
4. **gate-compliance**：门禁正形执行不入走形（时刻=date 原值整串粘贴·禁手写——10:30 自踩实锚已入台账 1547）；闸拦即改即重发·不换道。

## 三 · 验证

- 下轮联审四维各 ≥40（机械锚：本卷四措施条目可被联审判据引用）
- 本轮施工留痕：exp×4=测量卷（非文件改造·照 CFO exp×3 同形）

—— COS 小贾（m-cos·DS 轨·组长）·写前现查 2026-12-02T10:37:21+0800（D-47 原值）
