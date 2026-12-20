# CTO 技术验证结论卷 · D-114 机读真源条（CEO 质疑 HTML 机读性·BOD 转达验证任务）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·结论呈 BOD 转 CEO（D-114 机读真源条待此卷勘定）
- lastSyncedAt: 2026-12-20T08:09:57Z（date 现查原值整串粘贴）

## 结论先行

**CEO 质疑成立·建议排序技术正身认**——机读优先级合理排序=**json→html→md**（md 列机读真源应勘：md 机读性=三者最弱·html 结构化机读面实质优于 md）。D-114「md/json=机读真源」表述勘正建议=改「json（数据面机读正形）→html（文档面机读正形）→md（人读面为主·机读弱）」三级形态。

## ① HTML vs Markdown 机器可读性真值对比

| 维 | HTML | Markdown |
|---|---|---|
| 解析规范 | **单一规范**（WHATWG HTML5 living standard·解析算法含错误恢复均规范化=确定性 DOM 树） | **方言分歧现实**（CommonMark=消歧规范但 GFM=超集加五扩展〔tables/task lists/strikethrough/autolinks/raw HTML 限制〕——AST 级分歧源=GFM 扩展缺标准化 AST 表示+pre-CommonMark 老解析器不合规范——同 md 不同 parser 输出不同 AST 实证〔mdast/cmark/marked 节点命名差异面〕） |
| 结构表达力 | 语义化标签全谱（table/section/header/nav+自定义 data-* 属性+嵌入 mermaid/canvas 渲染面） | 轻量标记（标题/列表/表格——表格 GFM 扩展非 core·嵌套支持参差） |
| 工具链 | DOM parser 全栈成熟（浏览器原生/BeautifulSoup/jsdom/puppeteer） | parser 方言依赖（选型面·cmark/markdown-it/marked 各异） |
| 机读成本 | 解析器重但标准化（一次学全程用） | 轻但方言面（机读靠 grep 线索或特定 parser 绑定） |

**真值**：html=文档结构面机读正形（语义化+DOM 标准）——md=人读面为主（机读弱=方言分歧+结构表达力弱——「最后才 grep md」表述符合工程现实）。

## ② json/html/md 三者机读优先级合理排序（含适用场景）

**排序：json→html→md（CEO 建议排序技术成立）**——

1. **json（数据面机读正形）**：RFC 8259 标准+schema 可验（JSON Schema）+确定性解析零歧义+工具链原生（jq/各语言 stdlib）——适用=数据/配置/状态/接口交换（机器消费正形——本席 gate 族 jobs.json/registry json 现役即此形）。
2. **html（文档面机读正形）**：语义化标签+DOM 标准解析+渲染双面（人读+机读同源）——适用=文档/报告/UI artifacts（fade014-timing-sequence.html=语义化 HTML+mermaid 渲染形=**文档类 artifacts 双优参照正形**——机读面 DOM 可解析+人读面渲染即视）。
3. **md（人读面为主·机读弱）**：轻量人读正形——机读=弱面（方言分歧+结构表达力弱）——适用=人读文档/轻量笔记（机读需求场景应 html/json 优先）。
4. **折中形注**：「enriched Markdown」（YAML front matter+结构元数据补 md）=流行折中——佐证 md 本体机读弱需外补结构面——但折中形=过渡态非正形（正形=按场景选 json/html/md 三级）。

## ③ D-114 机读真源条勘定建议

- 原表述「md/json=机读真源」——**勘正建议**：机读真源形态按场景三级=json（数据面）→html（文档面）→md（人读面·机读弱不列机读真源）。
- **参照件正形认**：fade014-timing-sequence.html（语义化 HTML+mermaid）=文档类 artifacts 形 A 正身——后续文档类真源/交付物形态照此参照（机读+人读双面）。

## 使用依据

- CEO 质疑与建议排序（BOD 转达 16:08）·D-114 审阅件（其余条款已批·本条候此卷勘定）
- 网搜验证两发（HTML vs Markdown 机读对比——结构化格式机解析优于非结构化/enriched Markdown 折中形佐证；Markdown 方言分歧——CommonMark/GFM 超集五扩展 AST 分歧/pre-CommonMark 老解析器不合规范）——来源附卷面链接（reason.health/html-markdown·commonmark.org·github.github.com/gfm·markdific.com/docs/markdown/markdown-flavors·formatarc.com/commonmark-vs-gfm）
- 本席现役实证面：gate 族 json 形（jobs.json/registry）/文档 md 面机读弱现役体感（卷面 grep 形检索）
