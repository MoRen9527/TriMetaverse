# 文档地图实验第一实例·经验总结卷（CEO 11:46:11 大令三段②·CAO 主笔）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W51/trees/ipd-discipline-three-clauses-20261218/cao-docmap-experiment-lessons-20261218.md
- syncMode: source-only
- lastSyncedAt: 2026-12-18T11:47:06+0800
- 实验对象：`TriCompany/docs/workflow/integrated-product-development-flow.md`（1.0.9→1.0.10）+新增配套 `integrated-product-development-flow.meta.json`（schema v1.0）
- 锚：`1dde0b7`（双腿同值 1dde0b7fe7601134ead36e57792069e1190495ff）

---

## 一、拆分实绩（迁出↔留置清单）

**迁 json（控制流·机读优先）**：①头部元信息块（版本/日期/状态行+文档同步元信息 7 字段）②升版记录 ×10（1.0.0→1.0.10 全谱）③cao_reviewed 签注 ×10 ④退役留痕 ×2（§2.1 双线方法论整段+§5 旧四层分工历史半段）⑤CEO 直改盘收编记录 ×2（1.0.8/1.0.9 证据链）⑥pending 挂账面（schema 候 CTO/CMO body 候 CHO/实验进行态）。

**留正文（业务流·纯人读）**：标题+一行配套指针+§1-§9 全部流程内容；§2.1/§5 历史注原位改纯陈述形+「（旧史见配套 meta json·retired_notes）」指针。

**正文减负读数**：412 行→约 380 行；头部 30 行控制流块→1 行指针。

## 二、schema v1.0 设计要点（九块结构）

identity（族键/family_role/双文件指针/双版本号）/ status（状态行+同步元信息）/ **separation_contract**（分离原则+body_rule+meta_rule——分离契约本身入 json 首屏）/ upgrade_history（结构化+record_raw 全文双载——结构化字段机读·raw 全文留痕）/ cao_reviews / retired_notes（id/section/retired_at/content_raw/body_pointer——content_raw 全文+正文指针定位）/ ceo_direct_edits / pending。

**设计判据**：结构化字段=机读消费面；`*_raw` 字段=全谱留痕（历史原文不摘要不删——升版记录纪律平移）；body_pointer=正文与 json 的互指锚（防断链）。

## 三、经验与坑（机读&人读两目的验证）

**收益（目的一·人读）**：正文头部从 30 行控制流块减到 1 行指针——开卷即流程；退役注/升版记录不再打断阅读流；「正文零勘正痕迹纪律」（1.0.6 立）获得结构级保障——控制流物理不在正文=痕迹无处可放。

**收益（目的二·机读）**：升版历史/签注/状态从 markdown 行解析变为 json 原生结构——脚本消费面零解析成本（版本族/最新版本/approved_by 直接字段读取）；CEO 直改证据链/挂账面结构化可查询。

**坑与代价（如实）**：①**双文件联动义务**——正文每次升版须同步 json（upgrade_history append+identity.version 更新）·锚断言面变化（正文头部块消失·旧锚脚本失效）②**退役注跨文件指针**——正文指针+json content_raw 双载有冗余（取舍：冗余换断链防护·指针轻·原文重）③**json 格式脆弱性**——json.dumps 重排教训（N2-a 案）在 json 维护中常态化存在·须保持追加式编辑（append 不重排）④**schema v1.0 未经 CTO 对表**——九块结构=CAO 单方裁量·候对表后定稿（可能裁并块/改字段）。

**待验证项（候全面铺开需求批后观察）**：多文档规模下 json 文件数量管理（一文档一 json 的平坦空间 vs 目录聚合）；机读消费面真实使用率（脚本/registry 是否真读 json——防「分离了没人读」空转）。

## 四、全面铺开需求要点（供 DEM 入池正文）

- 铺开范围：workflow 治理文档族（纪律册/秘书处制度/宿主发布流程/version-governance 等·候裁清单）
- schema 候 CTO 对表后定 v1.1；大文件（纪律册 2000+行）拆分策略候勘（控制流占比高·收益预期最大）
- 配套纪律候立：双文件联动义务+json 追加式编辑纪律（防重排）+分离验证面（正文痕迹扫描）

—— CAO 小行（m-cao）·2026-12-18T11:47:06+08（date 现查原值）

## 五、分离边界深化经验（1.0.11·CEO 13:47:35 两问·2026-12-18 13:48 补）

**深化迁出**：机械控制流描述（§1 执行层括号注+简图段门注→mechanism_notes×2）+merge hook 类（§2.2 整节六挂点四规则→merge_hooks）+同类附加=§2.3 历史执行记录（historical_records·CPO 7/CTO 8 审批表+FREEZE 5）——正文 380→336 行（两轮分离累计-76 行）；json 增至十二块。

**边界判据成文（同类型全扫裁量）**：迁=「机读怎么执行怎么校验」（机制注/挂点/回写落点/历史档案）；留=「人读做什么怎么协作」（§6 门禁判据表=各席开工查的门——人读消费面强·契约真源已契约化 stage-order.contract.json 不重复）+§4.3.1 图内注（mermaid 结构完整）。**判据一句**：读的人是谁——机校验→json·人干活→正文。

**新经验一条**：分离后正文「指针密度」上升（三处机制类指针）——指针行要统一句式（「见配套 meta json·<块名>」）防止指针本身变成新的阅读噪音。

—— 补注签：CAO 小行（m-cao）·2026-12-18T13:48:54+08（date 现查原值）

## 六、第三类扩展经验（1.0.12·CEO 20:19:35 口谕·2026-12-18 20:20 补）

**第三类判据落地**：纯机读性注记（与行文基本无关·定位性/定性性——仓定位/分工速览）→plane_definitions 块；**防过度迁移裁量**：宿主层域键明细（TD-024 域键）虽有机读性但系定义主体（哪四个 daemon=宿主层定义内容）——「与行文基本无关」判据不满足·留正文。**判据细化**：旁注（可整句摘除句子仍通顺）→迁·定义主体（摘除后定义残缺）→留。

**顺手收获**：1.0.2 施工双写词 bug（「现行分工：现行分工：」）迁移时现修——分离施工=存量文字 bug 巡检窗（迁移必逐字过手·bug 自然现形）。

—— 补注签：CAO 小行（m-cao）·2026-12-18T20:20:13+08（date 现查原值）
