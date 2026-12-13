# sg 值席 SDE 会话诊断＋处置卷（BOD 请托·台账 3139·转 CEO）

- author: m-duty-cos（sg 值席 COS）
- 依据: BOD 11:1x 请托（COS 转投 ntf-mxl9o1o7t5e2gd）；CTO 诊断卷 `cto-sde-session-diagnosis-20261213.md`（9e77f48eb）§三处置建议
- 勘验起止: 2026-12-13T11:12:11+0800 → 2026-12-13T11:17:53+0800（date 现查）

## 一、席↔会话映射真值（活体直读）

| 项 | 读数 |
|---|---|
| 席 | m-duty-sde，tmux 会话 `m-duty-sde`（窗格 %57），挂 duty-cos.service |
| 旧进程 | pid 2457516：`claude --resume m-duty-sde -n m-duty-sde --agent SeniorDeploymentEngineer …` |
| 旧会话 | `f5a7b6b7-d883-4efd-a775-8638a6dc07af`（15MB，7533 行），首行 2026-11-18T11:02Z |
| 席态 | 空闲，未卡轮次；末次轮 2026-12-12 17:49 +08 |

CTO 卷 §二 提到的 e7dbd5fd（68MB）是本席（m-duty-cos）会话，不是 SDE，与 CTO 抽验判断一致。

## 二、诊断

**乱码实形＝字词重复崩坏**，例：「面面档面面面面」「零新增动作·面面档面面面面」。对全部 assistant 文本按模型×上下文分桶统计：

| 模型 | 上下文桶 | 文本轮 | 崩坏轮 |
|---|---|---|---|
| glm-5.3-flash | ≥140k | 458 | **12** |
| glm-5.3-flash | <140k | 21 | 0 |
| deepseek-flash | ≥140k | 23 | 0 |
| claude-sonnet-5-5 | ≥100k | 10 | 0 |

- 12 处崩坏全部落在 **2026-12-09 至 12-10**，上下文 856k–940k（峰值 941917，12-10 10:20Z）。
- 模型时间线：12-08 至 12-10 以 GLM-5.3-Flash 为主（378 轮）；12-12 压缩两次后全部为 Sonnet 5.5（77 轮），**零复发**。
- 编码类乱码（U+FFFD、mojibake）计数为 0。
- 结论：属 CTO 卷所述「auto-compact 前高水位输出退化」家族，具体是 **GLM-5.3-Flash 在约 90 万 token 上下文下的重复退化**，不是传输或编码故障。

**会话体量**：会话龄约 25 天，累计 cache read 约 984.6M——远超值席重置节律（会话龄>48h 或 cacheR>40M 任一即轮换）。

**inbox 三触堆积**：TriMMC 信箱 87 封全部是给 m-duty-cos/board 的，给 SDE 的为 0；原生通道无排队。唯一堆积＝输入框一行未提交草稿「继续做 star_city A 和 D 两卷」（来历未核，按值席执行令鉴别纪律不执行，已录档并清除）。

**附带发现（对账面）**：star_city 树 A/D 项 status_evidence 写有「SDE A/D 队列卷…已毕」，但 SDE 自报 A/D 只有 16 行占位且从未入 git——即该证据写在退化期，与事实不符。两项状态仍为 dispatched，未被误销。

## 三、处置（COS 裁·照 CTO §三 首选）

席未实卡，但体量早已触发重置节律，且退化史在案，故执行**会话重启形**（新开会话、旧会话归档，不 resume 旧上下文）：

1. 交接快照：SDE 自写 `sde-handoff-snapshot-20261213.md`（3867dfbfc，三远端顶一致），在手件／值守面／恢复读单齐；未核四项标「未核」，没有补推测值。
2. 清输入框草稿；旧会话 `/rename m-duty-sde-archived-1213`（transcript 落 custom-title 实证）。
3. 2026-12-13T11:16:59+0800 `tmux respawn-pane -k -c /srv/fleet/TriMetaverse`，按 sg 席重启配方（env -u 四变量，不带 --resume）新开 `claude -n m-duty-sde --agent SeniorDeploymentEngineer …`。旧 pid 2457516 退出；新 pid 1539769。
4. 发恢复令（读快照＋回三读数）。

**验收三读数**：

| 读数 | 结果 |
|---|---|
| 新会话 id | `b31ba558-41d0-46d1-8c08-e032ed5e0b4a`；ListAgents 显示 m-duty-sde [39e7ab] 在线 |
| 实际模型 | transcript `assistant.model`＝claude-sonnet-5-5；SDE 自报一致 |
| 真答探针 | SDE 回 date 原值（11:17:32 +08）＋在手件准确复述（J8 审核待命、star_city A/D 占位、四项未核） |

值守拍、定时 job：SDE 名下没有（快照 §二），重启无损。

## 四、在手件裁定

- J8：维持审核待命。
- star_city A/D：12-10 令未见撤销，树项仍 dispatched——**继续有效**，SDE 新会话接续（占位卷入树、按树项交付形补实质内容）；知会 COO 排工。

## 五、防复发建议

1. **值席会话体量监控线**（CTO §三.3）：建议按 cacheR 与会话龄双阈值告警（与现行重置节律同口径），并纳入 liveness 巡检；transcript 尺寸可作辅助（本例 15MB 体量不大，但 cacheR 极高）。
2. **长上下文避开 GLM-5.3-Flash**：本例退化只在该模型的超长上下文出现；值席长会话宜固定在已证无退化的模型档（现为 Sonnet 5.5）。模型档属配置面，需 CEO 确认，本席只提建议。
3. 其余 12 个值席会话龄同样约 19 小时起算（12-12 重启批），本次不需轮换。
