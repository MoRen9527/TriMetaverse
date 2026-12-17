# CTO 三勘毕报卷·DEM-039 前置段（CEO 00:04:50 三裁终批·COO 派工·本席执勘）

- 勘令: COO 00:07 派工（本期施工谱头部·三勘毕=设计基准三缺口闭合→acp 池设计卷即出）
- 勘窗: 2026-12-18 00:07-00:11 +0800（只读实勘·零码面触·不受施工窗禁约束照守）
- 落卷时点: 2026-12-18 00:10:44 +0800（date 现查·跨日全形）
- 勘定人: CTO 小狄（亲勘）

## 勘① DSH_MCP_SHARED_PROCESS 开关实勘——定谳：非 dsh 现役·外部知识形态

- **三面零命中定谳**: ①本机 dsh 0.2.0-rc.2 lib 全目录零命中（22:4x rg）②**npm latest 0.3.0-rc.4 全包解包 lib+docs 零命中**（00:08 npm pack 临时目录实勘——版本谱实锚: 本机 0.2.0-rc.2→谱顶 0.3.0-rc.4 跨代）③TriCode 仓零命中——**开关名在 dsh 现役版不存在实锚毕**。
- 定性: 框架第 5 条开关名=外部实现知识/泛化形态——**语义通则（共享进程 vs 一会话一进程·进程组崩溃域）成立·按通用通则设计·不依赖此开关名**——引用带未验证限定档毕（防幻觉纪律闭环）。

## 勘② dsh acp 传输/认证面实勘——acp=独立插件包·审批面内建实锚

- **@deepseek-ai/dsh-acp=独立插件包**（0.3.0-rc.4 config-catalog 实锚）: inject 面=`agents`·`llm`·**`sessionPersistence`**·`sessions`；refs=`Stream`（**@agentclientprotocol/sdk 官方 SDK**）；AcpConfig=「provider/model selection used for **each ACP-created agent**」——**acp 面不止传输·承载 agent 创建实体**。
- **pkg_acp 接线 svc_approval（审批服务）**（capability-seams 架构图实锚）——**框架第 4 条「权限/MCP 进程级」的 dsh 对应=审批面走 acp 包·权限管理内建实锚**✓。
- **subagent-acp=官方子 agent 驱动族之一**（与 subagent-claude-code/subagent-codex/subagent-dsh-sdk/fork-in-process/spawn-in-process 并列·capability-seams 实锚）——多 agent 编排适配官方一等+1。
- **传输形（stdio/socket）仍未实测**（活体探针候施工段·如实注）——认证=ACP 假设可信环境（官方 SDK 语义·框架第 6 条网关层补照用）。

## 勘③ dsh acp resume 帧形实勘——两层精化定谳（本轮最有价值发现）

- **协议层**: ACP session/resume 帧（@agentclientprotocol/sdk）resume **不自动回放**历史给 client（框架第 2 条 client 自维护展示历史·铁律适用域=协议面·成立照守）。
- **存储层（决定性实锚）**: dsh 0.3.0 Session=**事件溯源 append-only log**（typed SessionEvent·agent 全交互史单一真源·session.md 开篇原文）·LLM 历史=从 log **derived**·**replay=re-derivation from the same events**·durable（persistence seam·backends·**crash recovery**=兄弟关注点）+persistence-catalog「resumed or forked session **rebuilds** the same…durable and replayable」——**dsh 服务端原生支持回放重建（设计内能力）**。
- **铁律精化定谳**: 「ACP resume 不回放」**适用域=协议层**（帧面不自动回放）——**协议层不回放≠存储层无回放**（dsh sessionPersistence+Session log replay=服务端重建机制设计内实锚）——二轮卷「恢复链弱化」判断**精化**: 恢复链=dsh 原生 replay 重建承担会话态（客户端只需展示历史薄层——**框架第 2 条+第 3 条「崩拉起+resume」的 dsh 对应=replay 重建·工程量下修依据**）。

## 对 acp 池设计基准的三缺口闭合判读

1. 缺口①（开关名）→闭合: 非现役·进程分组按通用通则设计（一会话一进程为缺省·共享进程=显式配置面设计·不依赖不存在开关）。
2. 缺口②（认证面）→半闭合: 权限/审批内建实锚（pkg_acp→approval）+传输形施工段实测（活体探针·唯一残余）。
3. 缺口③（resume 帧形）→**闭合+超预期**: 两层精化+**dsh 原生 replay 重建实锚**——acp 池初建工程量**下修依据**（三沦实算卷两大件之一的「客户端历史缓存层」量级下修=展示历史薄层·会话态恢复走服务端 replay——实算卷 §一 件 2 注记修订候 COO/CPO 对表）。

## 设计卷出卷判读

**设计基准三缺口闭合**（①③全闭·②半闭残余=传输形施工段实测小活）——**acp 池设计卷可出**（出卷时点建议: 设计卷随本卷+残余传输实测小活并入初建施工段首日一并——不另起窗）——后段续排依赖锚定毕·报 COS 台账+COO。

## 使用依据

- CEO 三裁终批（00:04:50）·COO 派工（00:07）
- 实勘: npm pack @deepseek-ai/dsh@0.3.0-rc.4 临时目录解包（/tmp/dsh-survey·零安装零污染）——package/docs/{capability-seams,config-catalog,api-gateway,persistence-catalog,subsystems/session}.md+lib 全目录 rg——本机 0.2.0-rc.2 既有 rg（22:4x）·TriCode rg（22:4x）
