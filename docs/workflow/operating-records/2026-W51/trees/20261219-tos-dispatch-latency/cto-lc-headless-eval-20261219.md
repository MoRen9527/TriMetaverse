# CTO 评估卷 · LC 域 headless 架构提案（CEO 20:31:13 令·技术面四点）·候四卷合流

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·经 COS 四卷合流呈 CEO 裁
- lastSyncedAt: 2026-12-19T12:32:52Z（date 现查原值整串粘贴）

## 核心题对表

牺牲 LC 域（TriMLC+TriRLC·PC 机）SendMessage 类常驻互发·改 headless resume 重入——值不值得？**技术面结论先行：可行·收益真实·成本可控——建议分阶段验证形（试点→补偿件前置→推广→k8s 终态候选）·活体实测读数随勘补**。

## ① headless 碎片进程面（-p vs -n 资源账）

- **碎片疑虑定性**：claude -p（headless）=任务级进程·跑完退出=**OS 级内存全回收·零碎片残留面**（进程内 GC 疑虑不适用于进程退出模型）——真成本=**高频 spawn 开销**（每投递 fork+exec+node 启动 ~1-3s）+**会话档全量重载税**（resume 装载随会话长度线性·§七百五十六排序卷同源）。
- vs 常驻 claude -n：常驻=单进程长驻（~数百 MB-GB 级/席驻留·14 席=GB 级驻留）——headless 形 PC 内存面大幅降（零常驻驻留·投递时瞬时占用）。
- **活体先例实锚**：TriRMC=河源 PC 现役 headless/resume 形**已工作**（本日实勘三锚·14 席互通现役）——headless 形=半域先例非新设计。
- **实测对比读数候补**（-p 碎片 vs -n 驻留活体对比·会话档大小实测）——本卷以机理论证+活体先例为据·精确读数候勘窗补强（如实注不阻架构方向判断）。

## ② resume 重入形资源账（headless 前提下自洽）

- §七百五十六排序（SendMessage>notify>fork>resume）语境=**席在场常驻时互发效率**——headless 前提下无「席在场」·resume 重入=headless 形的唯一触发形（Self-consistent·排序语境不适用于本提案对比）。
- LC 域任务形态匹配：LC=工程执行域（施工任务单发为主·互发协同集中 dispatch/毕报）——提案补偿面（项目同步问 TOS COS 中转）覆盖协同需求·resume 税在单发任务语境=可接受（TriRMC 现役先例同形）。

## ③ k8s 部署形态可行性

- **形态契合优**：headless=k8s Job/CronJob 天然适配（任务级 pod 跑完即销·弹性扩缩容·PC 节点池化·任务排队调度）——常驻形=Deployment 长驻 pod（资源驻留·弹性差）。headless 化=LC 域 k8s 化的前置解锁件。
- **关键前置件（如实注）**：**会话档持久化外置**——resume 跨 pod 需档共享存储（PV/NAS/对象存储·现役本机 ~/.claude/projects/ 形不兼容 pod 销毁）——k8s 终态前须档存储层施工（独立工时面）。
- LLM API 面：k8s pod 出网=模型 API 网关可达（现役 proxy 面扩展）。

## ④ 看板载入四域会话历史技术面

- **档分布四机四形态**：dev（CC transcript jsonl·TriMLC/TriRLC 席组）+sg（MC 域·CC 形）+TOS（dsh session.v4/cordis 档）+河源（dsh 形）——聚合形=档同步总线→TOS 看板聚合位·看板须**两形态解析器**（CC transcript/dsh 档·薄渲染面）。
- **同步机制分层**：摘要级已有（卷面/毕报 git 回流先例现役）·全量档=按需拉（看板查历史时 SSH 单拉·非全量常驻同步——全量常驻=带宽/存储三输·同令 B 方案卷 L3 缓行定性）。
- **补偿件前置建议**：看板聚合面先行于 headless 推广（无看板则「PC 会话看不到」缺点裸奔·补偿件=提案成立的条件面非事后补）。

## 技术面评估结论（四点合）

1. **技术可行**：TriRMC 活体先例（河源 PC 现役同形）+机理自洽（headless 前提下 resume 唯一形）。
2. **收益真实**：PC 资源账优（零常驻驻留）+k8s 形态解锁（Job 形契合）。
3. **成本可控**：LC 域互发需求低（执行域单发为主+TOS COS 中转补偿）·缺点补偿=看板（前置件化）。
4. **分阶段验证形（建议）**：①看板聚合面先行（补偿件前置）→②TriMLC 域试点（dev 机·通道现役成熟面）→③TriRLC 随后→④k8s 化终态（档存储前置件齐后）——每阶段验收门照役（试点期常驻形保留回滚锚·降级即回）。
5. **候实测补强**：-p vs -n 资源活体对比+会话档大小实测（候勘窗·不阻方向判断）。

## 使用依据

- CEO 20:31:13 提案令（COS 路由 20:32:05）·§七百五十六排序卷·TriRMC 本日实勘三锚（e339a2761+5f17fafc7 勘正版）·令 B 方案卷 L3 缓行定性（4fcc7cd6f）
