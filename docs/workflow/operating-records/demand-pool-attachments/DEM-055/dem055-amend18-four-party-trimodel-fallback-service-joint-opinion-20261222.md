# DEM-055 增补十八「①TriModel 坏掉兜底 ②TriModel 库→服务」· 四方评估汇合卷

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/dem055-amend18-four-party-trimodel-fallback-service-joint-opinion-20261222.md
- syncMode: 待审期评估汇合卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T12:55:33Z（+08=20:55·date 现查原值）
- 组织: COS · 四方=CPO/COS/COO/CTO · 依据: CEO 2026-12-22 晚口谕（BOD 转办·DEM-055 增补十八 dd68c9c8e·BOD §1080）
- 四评估卷（同附件位）: COS 3b4132643／COO 6ef1252ed／CPO f74f99f3d／CTO 373749fd0

## 〇 · 结论先行

- **① TriModel 坏掉兜底：四方一致赞成**——CTO 技术面可行·建议**试点期即落**（≈0.5–1 人日）；「内置 OpenAI 型+模型 key 直调」=鲁棒性兜底·可见降级不静默·恢复自动回主路。
- **② TriModel 库→服务：CTO 实测省资源有限（净省 ≈35–80MB/机·0.5–1%）→ 建议试点期不做·Phase 2 门槛三触发再评**（≈2–4 人日）；CPO 倾向「案 A：配置面服务化（model-config 读面）+ 模型调用仍席内直连」；COO 赞成评估·先实测后裁；COS 提治理要项（单点须配兜底等）。
- **呈 CEO 裁**：① 兜底试点期落；② 试点期不做·Phase 2 再评。

## 一 · ① 兜底（合流要点）

### 技术形（CTO）
- agent-core 新模块「直连 OpenAI 兼容端点」兜底（**不 import trimodel 库**·真坏也能跑）·与 modelClient.stream 同形 yield StreamEvent。
- **触发 fail-closed 三条**：零输出守卫（未出 delta 才切）·错误分类（网络/超时/5xx/401/403 可兜；400/上下文超长/工具 schema 错不兜）·单次不循环。
- 配置：增补十六 model-config 快照可选块 `fallback{enabled,baseUrl,apiKey,model,timeoutMs}` + env tier3·未配不兜·D-46 key 零日志·fallback model=provider 原生名。
- 透明：兜底生效一次性注记（照 relayNote 形）+ loop_end journal `directFallback:true`·不静默；可探 `directFallbackStatus()`。
- 与 TriModel 内部 relay 换棒（LG-006）区别：relay 兜 provider 级失败·本兜底兜 **TriModel 自身坏**。

### 治理面（COS）
- 兜底=应急非换主轨·恢复即回主轨；触发判据与切换可探留痕；key 治理（D-46 零印·预授权应急通道）；与 COS 危机响应机制衔接（分级→通知升级→复盘）；审计/成本入 CFO 读面；演练验收（模拟 TriModel 不可用→兜底实跑→恢复）；兼容边界（模型/上下文/协议差异）CTO 定。

### 产品面（CPO）
- 定位「鲁棒性兜底」；**非第二配置真源**（最小凭据+端点·恢复自动回主路）；**可见降级**（席状态/域 metrics 有 fallback 读数·不静默）+ 可探；验收锚=断 TriModel 席仍答 ≥1 实锚 + fallback 可见 + 恢复回主路。

### 经营面（COO）
- 业务连续性底线（「讲本地化也有人听得懂」=可读降级非静默失败）；触发可观测留痕告警（COO/CFO 知悉·回切须告警）；成本归属 CFO·兜底 key 限权；兜底三律照守（env/card 显式配置·不得硬编码·须探针）；验收锚加「不可用模拟→兜底实跑→恢复」；应急型变更照位面二翻先例；兜底=最后一级。

### 工作量
- ≈0.5–1 人日（CTO·试点窗口可做·不阻现批）。

## 二 · ② 库→服务（合流要点）

### 实测（CTO·dev 机 node v22.21.1）
- RSS：node 35.2/35.3MB → +import trimodel 40.3/43.3MB（+5.1–8.0MB）→ +createModelClient 40.4/43.9MB（+0.1–0.6MB）。
- 15 进程 ≈75–120MB ↔ 单服务进程 ≈40–44MB → **净省 ≈35–80MB/机**（7.5GB 机 ≈0.5–1%·对席位主体 100–190MB ≈3–5%）。**「更省资源」收益有限。**

### 服务化（若做·CTO §2.3 提案）
- 形态：本机 `trimodel-gateway`（127.0.0.1:3335 候选·双端口隔离铁律不改 3333）·OpenAI-wire/StreamEvent SSE 透传。
- 收益：key 不进 14 席·relay 台账全局一份·集中观测/限流·内存净省.
- 代价：**单点故障→必配①兜底**·SSE 透传复杂度·新进程/端口监控·≈2–4 人日。

### 四方立场
- **CTO**：试点期不做——收益有限·试点首验是统一 THC 形态·切忌加新 SPOF；**先做①**；**Phase 2 门槛三**：a) 15 进程内存实测压力 b) 集中管控需求显著 c) ①已落。
- **CPO**：不预设结论（技术裁归 CTO）；产品判据三问=省什么资源/谁受益/断了怎么办；**倾向案 A=配置面服务化（domain/model-config 读面）+ 模型调用仍席内直连**；若整体服务化→承载在域 daemon 内（不新增进程）+必配①兜底；先兜底再议服务化。
- **COO**：赞成评估；先实测 RSS 后裁；单点守护（域 daemon 式常驻+watchdog）·承载候 CTO·服务健康入值守读数·迁移窗双形并行回滚锚=库形·不预排。
- **COS**：治理要求（若服务化）——单点须与①兜底配套·服务调用 journal 可审计·变更留痕（照增补十六）·名址登记 daemon 机位矩阵·读数入卷；不越域裁。

## 三 · 候确认 / 候裁（呈 CEO）

1. **① 兜底**：试点期即落（≈0.5–1 人日）——请 CEO 确认；CTO 候确认 1=触发判据与配置键名照 §1.2（FSD 落码前四方对表）。
2. **② 库→服务**：CTO 意见=**试点期不做·Phase 2 门槛三再评**；若 CEO 要求即做→按 §2.3 估 2–4 人日。CPO 案 A（配置面服务化，已部分即增补十六 model-config 读面）可先行。
3. COO 候裁点：服务化是否做候 CEO 批·承载/接口 CTO·资源账 CFO。

## 四 · 卷链

- 增补十八 dd68c9c8e（BOD §1080）· 台账 b440ffbec → 3b4132643 → 7c65fc436 → fe6fcd258
- COS `cos-dem055-amend18-trimodel-fallback-service-opinion-20261222.md`（3b4132643）
- COO `coo-dem055-amend18-trimodel-fallback-service-opinion-20261222.md`（6ef1252ed·台账 1731）
- CPO `cpo-dem055-amend18-trimodel-fallback-service-assessment-20261222.md`（f74f99f3d）
- CTO `cto-dem055-amend18-trimodel-fallback-service-tech-eval-20261222.md`（373749fd0·96 行）

## 五 · 状态

待审期评估汇合卷（D-116 批前零动工）· 呈 BOD 承录转呈 CEO 裁。
