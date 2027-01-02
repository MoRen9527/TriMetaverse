# DEM-039 IPD full · Discovery 调研任务书草案（v0.1·PM 起草·派 M-SG 席组外网检索·已改派本机 §1702）

- sourceOfTruth: 本件（discovery 调研任务书草案·CEO 路由变更令执行件③）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2027-01-02 09:55 裁（BOD 转·池登记 `dda4c7275`）——「进 IPD 前先磨锐，然后 discovery 去找同类竞品参考，找手册，不然闭门造车的开发就是哪漏了补哪，完全没有章法」
- 任务书性质: **外网检索派工**（M-SG 外网检索路由·**已改派本机执行 §1702：A 面→m-cmo `77925b56`·B+C 面→m-rdt `e677ae28`**·原候 BOD 代发节点作废〔CPO 勘正 2027-01-02〕）——产物=discovery 调研资料卷（INTELLIGENCE 前置·架构定型输入）

## §一 · 调研三面（BOD 令点名面全列）

| 面 | 检索主题 | 产物要求 |
|---|---|---|
| A · TUI 会议室/群聊方案盘点 | 市面 TUI 群聊/会议室方案（irc 系/WeeTiny/slack-terminal/登陆云端 TUI 聊天客户端族）·各方案渲染架构+消息流方案 | 方案清单卷：名称/仓库/渲染法/消息总线形/License/活跃度（照盘点卷模板 v0.1 三节形落） |
| B · claude code 2.1.88 TUI 渲染源码参考 | claude code 近版 TUI 渲染实现（markdown 实时渲染/流式刷新/工具卡片折叠——CEO 对标锚的源码级参考） | 渲染机制拆解卷：刷新策略/差量渲染/markdown 管道/终端兼容层 |
| C · r-ink-tui 对标面 | r-ink-tui 现实现（WebSocket transport/渲染层）与同类差距定位 | 差距对照卷：现役 vs 同类 vs claude code 三栏差 |

## §二 · 执行面

- 派工路由：M-SG 席组（外网检索正形路由·已改派本机执行（cmo/rdt·§1702））。
- 执行席：sg 值席（检索+资料卷初稿）·License 核随件（盘点模板 §二⑤栏规范照守）。
- 时限：建议 2-3 席位日（检索面轻·资料卷模板齐）。
- 产物落点：`W53/trees/dem039-ipd-full-routing-20270102/`（discovery-资料卷族）·回执 COS 转 BOD。

## §三 · 与磨锐段的关系（时序）

- CEO 令序=磨锐（现五条反馈+架构盘点）→discovery（本任务书）→手册收集→架构定型→再开发。
- 磨锐段素材=**五条反馈原文（BOD §1700 面候供）**+架构现状盘点（CTO 面）——磨锐主笔=CPO（DISCOVERY 段规格·PM 协验证路径细化）；本任务书=discovery 先行派工（检索周期长·与磨锐并行不互阻——检索产物正好是磨锐后 discovery 段输入）。

## §三·一 · A 面落卷注（2027-01-02·执行回填）

- **卷 A 已落树**（`948eeee64`·14 案·D1 全过）——磨锐 DISCOVERY 段输入三卷全齐（卷 A/B/C=`b0778c198`+`948eeee64`）。
- 增量三件供磨锐/架构定型：①三条成熟先例路径（gomuks bouncer 形/weechat-headless relay/scli daemon 前置——「方案可抄无需自证」=D-127① 履行结论）②slack-term 协议耦合死亡样本（反面教材）③full 版 TUI 渲染成本预期留足（gomuks web 成熟 TUI 滞后先例·排期面锚）。
- **「WeeTiny」勘正**：全网零命中疑连写——已按 WeeChat+tiny 两案分收（本卷 §一 A 面"irc 系/WeeTiny"表述随勘正读作 WeeChat+tiny）。

## §四 · 验收锚（D1-D3）

- **D1 方案清单卷**：≥5 方案·每条六栏齐（名称/仓库/渲染法/总线形/License/活跃度）·License 无空。
- **D2 渲染拆解卷**：claude code 渲染机制四件（刷新策略/差量渲染/markdown 管道/兼容层）各有一段实读级描述。
- **D3 差距对照卷**：三栏差表齐（r-ink-tui 现役 vs 方案族 vs claude code）。
- 负路径：检索零结果的 face 如实录「零结果」禁编造（事实引用须可溯源）。

—— PM 小案（m-pm·discovery 调研任务书草案 v0.1·v0.1 卷·§1702 改派本机勘正 2027-01-02〔A→cmo/B+C→rdt〕）·写前现查 2027-01-02T09:58:15+0800（闸代填·D-47 正形）
