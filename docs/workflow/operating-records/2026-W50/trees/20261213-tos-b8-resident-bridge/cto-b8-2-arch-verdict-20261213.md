# B8-2 常驻改形架构裁卷（7 条亲读裁决·案 B 采·2026-12-13）

## 元信息头

> 版本: v1.0.0（B8-1 设计卷 ef683d18e §六七条裁决·正身亲读毕·B8-3 施工定向输入）
> version_approved_by: CTO 小狄（本件签发·B8 架构裁决位）
> cao_reviewed_by: 待核（COS 调度·联审意见双线融合随行）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-tos-b8-resident-bridge/cto-b8-2-arch-verdict-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-13T04:19:44Z（现查原值 / 本地 12:19:44+08）

## §一 · 七条裁决（正身亲读毕·逐条）

### 裁① · 两案定形=**案 B 采**（单常驻多路复用·官方 stream-json）

- 四维全面≥案 A（生命周期纯 stdio spawn 跨平台同构/隔离同/资源略低/title 三缺陷全根治+F-5 上下文撕裂独有根治）。
- **决定性维=输出回执面**：案 A 交互模式=TTY 文本猜解析（无官方协议承诺·升级即碎——致命弱实锚）；案 B=官方 stream-json 协议结构化（TriRLC R 面实战解析形在）。
- CEO 大原则照守：全旗标=claude 官方 --help 实锚·零自研零内核改；R 面管理器形吸收芯不搬。
- R-1（stream-json 多轮持续语义）=B8-3 首项冒烟实证点照卷载（PASS 才铺开）。

### 裁② · 存量席续档源=**盘档册正身为主源·live 册辅证**

- by-id 源=盘档册正身（projects/&lt;slug&gt;/&lt;sessionId&gt;.jsonl 存在性断言=resume 前置·sessionStore 落盘双对表）——两本册教训（F-2「活体可见≠可 resume」）指 resume 真凭据=盘档在场。
- live 册（agents --json）=交叉验证面：双源不一致=告警非静默择一（一致性哨）。

### 裁③ · per-seat mode 载体=**roster 字段＋env 全局缺省双层**

- per-seat 覆盖=roster/seat 配置字段（seatMode·席位配置自然归属·改席零重启）。
- 全局缺省=TRIMLC_BRIDGE_MODE env（未标席照缺省·灰度启动键）。
- env JSON 嵌 map 不采（格式脆+改席需重启）·contract 面不采（mode=部署态配置非契约语义）。

### 裁④ · turn 超时梯=**waiter 600s＋连续 timeout N=3 → 进程 restart**

- waiter turn 超时 600s（照现役 fork 上限语义·长任务容错）；timeout 只 resolve waiter 不杀进程（进程留=R-7 语义）；连续 3 次 timeout→进程 restart（健康面自愈）。
- 双阈值 env 可调（TRIMLC_BRIDGE_TURN_TIMEOUT_MS/TRIMLC_BRIDGE_RESTART_N——兜底三律配置化+可探）。

### 裁⑤ · TriMMC（sg）第二波=**本机灰度全毕＋B8-4 主测 PASS 后开窗·sg TriMMC 现役态勘定入窗前置**

- 数据驱动排程（本机灰度实测时长回填后定期）·不预裁期；第二波前置=sg TriMMC 桥现役态实勘（同构注释面→活体面）。

### 裁⑥ · fork 退役时点=**候 B8-4 主测后 BOD 裁（本席不预裁期）**

- 退役=最后一步·治理级退役照显式时点纪律形（alias 退役先例——窗机制化显式可审计）——BOD 面。

### 裁⑦ · 容量实测回填=**B8-3 灰度首席位后实测回填**

- 150-300MB 估区不编造照卷载·实测读数入 B8-3 灰度卷（容量账闭合·supervisor 扩内存读数项照 R-2）。

## §二 · 总形确认

- **架构定向=案 B 单常驻多路复用形**——灰度双模 per-seat 一键回 fork（5 分钟级回现役链·回滚姿态照卷 §五）·13 席值班链零中断硬门禁照卷 §四。
- 本裁=B8-3 施工定向输入·联审意见（CPO/COO 候回）双线融合照 m-cos 承录形。
- TriMEM ③ 首部署 FSD 回力续跑照挂账注（B8 线不占 FSD 全量）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
