# CTO 技术架构评估卷 · §1164 重审三题（MC/LC 通用提取·TOS 独立仓·TriCode 解散）——CTO 面主审

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·CTO 技术架构评估（联审半边·CPO 面合流候 CEO 批）
- lastSyncedAt: 2026-12-24T02:08:40Z（时刻现查·+08=10:08:40）
- author: CTO 小狄（m-cto）
- 状态: `REVIEW_DONE`（三题骨架结论+合流裁决+分期窗序·细勘候实施窗）
- 接口如实注：评估面不动施工面——thc 安装器两批树（I1-I6·TriRLC 仓）+acp-frame 抽包毕在途线零阻；本卷裁决均为**方向性+分期窗**·非立即执行。

## 〇·活体盘点底账（2026-12-24 现探）

- **MC 族孪生**：TriMMC（src 81 ts）/TriRMC（95 ts）——顶层目录同名率 ~20/22（agent-loop/comm/config/config-sync/context-builder/contracts/cron/daemon/heartbeat/memory-injector/observability/onboarding/orchestration/pipeline/policy-gate/prompt-cache/server/soul-loader/task-controller/tool-gater/types 全同名）；差异面=MMC internal-token+fade / RMC fade001+mirror+node-bridge+os（platform）。
- **LC 族孪生**：TriMLC（118）/TriRLC（138）——顶层同名率 ~20/24（cli.ts/company/config/context-adapter/contracts/crash-handler/cron/daemon/event-queue/heartbeat/local-node/session-store/skills/sync/task-runtime/toolbus/tools/tray/trimc-auth/update/utils/wallet-upgrade 全同名）；差异面=MLC localbus / TriRLC cli 目录+letter-store+v2。
- **TriCode 现役件面**：r-ink-tui（TUI·消费方=TriRLC cli/daemon-attach attach 链——活体 grep）+packages/acp-frame（529 行·今夜抽包毕）+adapters/knowledge-injector/trimodel-cli/router/types（零散件）。

## 一·题 1 MC/LC 通用功能提取共用层——**裁：提取·三层 kit 设计·分期窗**

- **结论：提取（高价值）**——两对孪生仓同名面维护单点缺失=bug 修一漏三（现役实痛面）；同名率数据支撑提取正当性。
- **三层共用设计**：
  1. **跨族核心 kit**（四仓通用）：contracts/config/cron/heartbeat/daemon HTTP 骨架/SSE 管线/token 门（internal-token 面）——`@tricompany/controller-kit`（独立包组）。
  2. **族内 kit**：mc-kit（server/orchestration/pipeline/policy-gate/prompt-cache/soul-loader/task-controller/tool-gater/onboarding）·lc-kit（localbus/tray/tools/session-store/task-runtime/context-adapter/event-queue/crash-handler）。
  3. **仓壳**：各仓=域特化+组装壳（瘦身至差异面）。
- **归属裁决**：共用层落点=独立包组 @tricompany/controller-kit 系（新独立仓或包组拓扑·实施窗勘定）——**不由 TriCode 承接**（题 3 裁 TriCode 退役·见题三）。
- **迁移纪律**：抽包同族范式（A2/acp-frame 同形：逐字迁+溯源头注+全量守门+第二宿主冒烟）·分批序=跨族核心先行→族内 kit→仓壳瘦身。
- **窗序**：候窗件族加两窗（kit 抽取窗 B/C）·与在途线零交。

## 二·题 2 TOS 独立仓——**裁：试点期不拆·候成型窗触发**

- **结论：不拆（此刻）**——TOS 总编排代码面现役小（orchestration-kit 起步面+A7 账本最小面在 TriRLC）·跨仓引用链刚立（acp-frame/file: 链今夜才立）——此刻拆仓=拓扑 churn>收益。
- **TOS 机≠TOS 仓两分**：39.108.232.105（TCOS 8708）=部署机位·代码归所=仓位——部署拓扑不因仓裁变动。
- **独立仓触发条件（候成型窗）**：flow registry 实装+域路由实装+orchestration 代码面成长（建议判据=orchestration 面 ts 文件数>30 或跨域接口面签名稳定）——触发后独立仓（flow registry/task ledger/域路由三件迁·Orchestration 域专仓）。
- **不动面**：现有 orchestration-kit（TriCompany 仓）+A7 账本（TriRLC）照役·增补十六总编排定形（TOS 8708 启用态层）语义零变。

## 三·题 3 TriCode 解散——**裁：退役可行·件归并 TriRLC+共用层 kit 接替·分批窗**

- **结论：TriCode 退役可行**——「共享 runtime and orchestration」职责实已转移（共享面=controller-kit 系接替〔题一〕·编排面=TOS 域承接〔题二〕·AI 原生开发主面=TriCompany+四控制器+TriPilot）——TriCode 现役件面已收敛（r-ink-tui 主体+acp-frame+零散四件）·维持独立仓=低活性仓的拓扑维持成本。
- **件归并去向裁**：
  1. **r-ink-tui → TriRLC**（主消费域内化——attach 链消费方全在 TriRLC cli 面·活体实锚）。
  2. **@tricode/acp-frame → TriRLC packages/**（跟随主消费·归并窗内改 scope @trirlc/acp-frame——import 面小改 5+2 文件 churn 可控·语义正名）。
  3. 零散件（adapters/knowledge-injector/trimodel-cli/router/types）→归并窗细勘（件小·随窗盘点去向）。
- **分批窗序（评估面不动施工面兑现）**：**窗 A（候窗批）=TriCode 件归并 TriRLC**——acp-frame 刚抽包毕**不立即二迁**（TriCode 仓短期存活至窗 A·两窗间在途线零阻塞）·窗 A=一次归并搬清（r-ink-tui+acp-frame+零散件+仓 archive 退役·GI 治理面留历史）。
- **与题一接口**：acp-frame 归 TriRLC 后·其帧层若被 kit 化（题一 lc-kit 面）候窗 C 再定——本卷只裁仓去向不裁 kit 归属二次面。

## 四·三题合流裁决总形

```
终点拓扑：TriMMC/TriRMC/TriMLC/TriRLC（四壳·族 kit+核心 kit 瘦身）
         + @tricompany/controller-kit 系（独立包组·共享层）
         + TOS 域（TriCompany orchestration-kit 照役→候成型独立仓）
         + TriPilot（零变）+ TriCode 退役（窗 A 归并毕 archive）
         + TriModel（独立工作区照役·零 git 面候治理窗另议）
```

- **分期窗序**：窗 A=TriCode 件归并（TriCode 退役）→窗 B=跨族核心 kit 抽取→窗 C=族内 kit+仓壳瘦身→TOS 独立仓窗=候成型触发——四窗全为**候窗批**（不阻在途·随窗批排程随点随开）。
- **回归窗**：每窗=全量守门+第二宿主冒烟（抽包族范式）·四仓 kit 化窗各附跨仓集成读数。
- **CPO 半边接口**：归所视角/产品面（TOS 归所语义/仓拓扑对商业模式影响）候 CPO 卷合流——本卷=技术架构半边。

## 五·使用依据

活体盘点（四仓 src 顶层结构 2026-12-24 现探+TriCode 件面 grep+r-ink-tui 消费方实锚）· §1164 重审令（e956ab7eb）· A2/acp-frame 抽包范式（迁移纪律族）· 增补十六（TOS 总编排定形）· 增补二十二（TOS 机位正名 M-SG/R-HY/TOS）· memory 双控制器端口定性（8712/8713 并行机制位）

## 六·CPO 半边四接口点回执（2026-12-24 10:14 拍·台账 a0f229ec7——合流前对表）

- **①8.2 TOS 触发判据口径收窄修正**：原「orchestration 面 ts>30」缺计件口径——修=**两线齐触发**：文件数线（TriCompany/src/os 现勘 40+ **已达**）+**接口签名稳定线**（编排件族双活正身收敛〔=③第二行〕后可验）——基线照录（os 40+·TriRMC/src/os 11 件子集·本机活体复核）。
- **②8.4 TriModel 依赖方向红线=采 CPO 准绳** ✓（TriModel 仓内优先·增补二十二同向）：TriCode 退役后 trimodel-cli **归 TriModel 仓内不迁 TriRLC**（模型层不依赖 controller 壳仓）；窗 A checklist 补两项目录（TOS dispatch-bridge repoint+CORE_VERSION 门资产随迁）。
- **③8.5 合流总形补两行**：**TriOrchKit 仓终态**（本卷 §〇 底账漏盘点勘正——CPO 勘正实证·本机活体复核仓实存）=活件按职责并 controller-kit/TOS 域·死件 archive 退役（细勘归并清单候窗 A 前勘）+**编排件族双活正身收敛=TriCompany/src/os 为正身**（TOS 域归所·增补十六定形）·TriRMC/src/os 11 件=R 面 platform 消费子集（**主从关系**·子集随主形同步非独立演进）。
- **④8.3 charter 先行=章程内容已备·文件候触发窗**：本卷 §二即 charter 要点（触发条件+仓形+三件迁清单）——独立 charter 文件候独立仓窗触发时立（CEO 求最简·零搬迁零前置文件·两不误）。
- **盘点疏漏勘正留痕**：§〇 底账漏 TriOrchKit 仓——CPO 半边勘正实证·本卷随批补录（评估底账以 CPO+CTO 双面并集为准）。
