# FSD 工单拆列卷 · DEM-055 批 2 第一半四件（A2/A3/A6/A7）——勘察形+码面落点

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·回 COO 台账+知会 CTO
- lastSyncedAt: 2026-12-23T17:58:00Z（时刻现查·+08=2026-12-24 01:58）
- author: FSD 小全（m-fsd）
- 令源: COO 批 2 第一半派工单（已定谳四件·无依赖即连发）·授权=任务书 §七（批 2=A1-A7 在授权域·三查合规）
- 原文锚: 增补三（L920）/增补九（L966）/增补十七（L1045）/增补十三裁点 2 · CTO amend16 编排域 tech-plan（M1 入口层/M4 选域/三条意见）

## 一 · 四件定形底与码面落点

### A2 · 适配层拆独立包（增补三提议形直落）

- **形**：app.ts 内嵌纯转换函数（convertAnthropicMessages / convertTools / parseHarnessOptions / agentEventsToAnthropicSSE 等）抽独立包——增补三候选名 `@tricompany/protocol-adapter`（**命名/归属候 CTO 一句话裁**·本工单按此名先落形·可随裁改名）。
- **落点**：TriCompany `packages/protocol-adapter`（agent-core 同族仓位·跨宿主可引用=TriModel/TriRMC）+ TriRLC app.ts 改 import 接线（**零行为回归硬门**：全量测试同名单）。
- **IPD minimal 剪裁**：首批抽四件实锚函数+包骨架（package.json/tsconfig/index 导出）·app.ts 其余内嵌转换函数后续窗续抽（拆包分批·不一次大爆炸）。
- **验收锚**：新包单测（喂 JSON 进/出·不起 daemon）+TriRLC 全量零回归+包可被第二宿主 import 冒烟。

### A3 · 吃新配置拆两段（增补十七定谳形齐）

- **①段 keys/端点每轮现读**：现役实勘=key-cache tier1 拉取+refresh 面（keys 无状态每轮吃）——落码=确认/显式化「每轮现读」路径（keys 现读形在 agentLoop 调用面固定）。
- **②段 模型默认值轮界快照**（温档放宽·thc daemon 形）：模型默认值只对新会话生效·既有会话显式切或换=开新会话——落码=**轮界快照条件**（thc daemon 席=装配模型路由取轮界快照非每轮变）·与 P3.2 model-config 读面对表（B4 轮界快照接线同窗）。
- **验收锚**：keys 每轮现读测试（换 key 下轮生效）+轮界快照测试（会话中模型默认值变不影响在途会话·新会话吃新值）。

### A6 · agent 代转绕法纠正（增补九）——**裁文张力如实注**

- **COO 令文**=「纠正绕法」；**CTO amend16 tech-plan**=「试点不动原路径·选域职责归总编排（v2 §2.4 方向）」——两读法合成形=**纠正的实现路径是归口总编排（长期）·试点期原路径不动**（CTO 技术裁决面为准·工单按此落）。
- **本件落码（试点期形）**：/internal/v1/agent 端点**语义登记注记**（总编排流程步骤入口别名·照 amend16 M1 登记形）+代转 fallback 链的观测读数补（代转/本地 fallback 计数透出）——**不改写原路径**（改写=总编排落地窗另件）。
- **验收锚**：登记注记在码+观测读数可拉+原路径行为零变。

### A7 · tasks/submit 总编排承载形（增补十三裁点 2·amend16 M1 定形）

- **CTO amend16 M1 定形照落**：新 `POST /internal/v1/orchestration/submit`（body {from,intent,payload,refs?,idempotency_key?,deadline?} → 202 {task_id,state:"accepted",flow_id}·fail-closed：缺 from/payload 400·无匹配 flow 422 no-flow 不猜·同 idempotency_key 重投返原 task_id 幂等不重执行）——**试点只做 direct-dispatch 单步 flow+ledger（YAGNI·CTO 意见①）**。
- **TriRLC 侧落码**：tasks/submit **语义登记**（direct-dispatch 别名映射常量+端点注记·物理位置不动 D-116）+任务账本最小面（task ledger 文件形·task_id↔step_id↔message_id 锚）+orchestration-journal.jsonl append-only（amend16 §二表形）。
- **码面归属厘清**：orchestration/submit 新端点=TOS 域面（TriCompany orchestration-kit/TOS·**非 TriRLC 码面**——TriRLC 只做登记+ledger+journal 域侧件）·工单如实分归属。
- **验收锚**：ledger/journal 读写测试+登记别名映射测试+幂等重投测试。

## 二 · 排工（deadline 形·依赖序）

A2（拆包·独立大）→ A3（两段·与 P3.2 对表）→ A6（登记形·小）→ A7（ledger/journal·中）——A6/A7 码面小可先行（登记形快）·A2/A3 大件随后。逐件分件毕报·双腿照役。

## 三 · 裁文张力与候裁面（如实呈）

- A2 包名/归属候 CTO 一句话裁（本工单先落 @tricompany/protocol-adapter 形）。
- A6 裁文张力已按 CTO amend16 合成形（试点不动+登记）——如 COO 令文本意=试点期即改写原路径，请 COO 转呈 CTO 复裁（本席不代裁）。
- A7 orchestration/submit 新端点码面归属=TOS 域（非 TriRLC）——TriRLC 侧只做登记+ledger+journal 域侧件；TOS 侧端点候派工归口确认。

## 四 · 使用依据

增补三/九/十七原文（company-demand-pool L920-1061）· CTO amend16 orchestration-domain-tech-plan（M1 入口层/M4 选域/三条意见/YAGNI）· 增补十三裁点 2 · 批 2 派工单
