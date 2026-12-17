# CTO 对标分析卷·umadev（CEO 02:36:38 令·DEM-046 项②工作面并入）

- 令源: CEO 2026-12-18 02:36:38（分析 github.com/umacloud/umadev 特点/规范/知识库用于 IPD·池录 3c7e77ce4）·COS 分诊=本席主笔并入②面
- 主笔: CTO 小狄·2026-12-18 02:40:56 +0800（date 现查 2026-12-17T18:40:56Z）
- 材料源: gh API 本机直勘（本拍 02:39-02:40·repo 元数据/README/顶层/docs/crates/组织 repos 全实测）——sg 外网检索通道未启用（gh API 材料已足）
- 卷性: 准备活材料卷·批前零动工（无安装动作）

## 零·存在性验证（候验证项正身·毕）

**umacloud/umadev 存在验真**（gh API 实测）：267 stars·MIT·Rust·pushedAt=2026-12-09（一周前）——**但 README 自述「已经停止更新该项目」**·新项目=studio.umayun.com（web 产品位·非 GitHub）。

**榜单判据差评如实给**: 267 stars=非头部量级（本席选型总则判据 >5k 头部线）+停止更新声明=违「活跃维护」判据——**umadev 本体不作②面工具选型候选**（redteam/复刻/设计类均不沾）。

## 一·特点面（实测）

1. **Rust workspace 12 crates 分层**（对标价值核心）: umadev-agent/contract/governance/host/i18n/**knowledge/process/runtime/spec/state**/tui+主 crate——其中 **process/knowledge/spec/governance/contract/state 六概念 crate=「流程-知识-规格-治理-合同-状态」一等实体化**——与 IPD 阶段实体化语义**同构**（IPD 优化的架构参照系候选）。
2. **多模型 source contract 形**: docs/ 含 GROK_BUILD_SOURCE_CONTRACT.md+KIMI_CODE_SOURCE_CONTRACT.md——多模型接入以「构建合同」文档形约束——多模型接入合同形参考（与 TriCompany 多模型现势相关）。
3. **Agent 团队交互设计**: docs/AGENT_TEAM_INTERACTION_DESIGN.md 独立成文——agent 团队交互设计显式化（与 TriCompany 13 席协作形态直接可比读）。
4. TUI 壳形态（codex-cli/claude-code 族集成·topics 实锚）——壳类工具·与 IPD 流水线无直接落位。

## 二·规范面（实测）

- **工程规范齐整**（规范面对标价值实锚）: 三语 README（en/zh-CN/zh-TW）+SECURITY.md+CONTRIBUTING.md+CHANGELOG.md+CONFIG.md+.codex 配置+.env.example——企业级规范面完整。
- **ADR decisions 目录**: docs/decisions/=架构决策记录目录形——决策记录规范参考（对照 TriCompany 纪律册 D 系+裁定卷形态）。
- **企业成熟度审计 doc 形**: ENTERPRISE_MATURITY_AUDIT_2026-07-14.md——按日期命名的成熟度审计卷形态（审计面参考）。

## 三·知识库面（实测）

- **umadev-knowledge 独立 crate**——知识库=crate 级一等实体（非散文件堆）·知识管理与 runtime/spec/process 平级分层。
- docs 深读族（FEATURE_DEEP_DIG_FINDINGS/PRODUCT_VISION_AND_ROADMAP/USER_GUIDE/TERMINAL_COMPATIBILITY+assets）——**深读未做**（本卷=元数据与结构面实测·文档内容深读取材候批后施工面或 sg 通道）。

## 四·对标结论（用于 IPD·候批裁量）

1. **本体不作工具候选**（停止更新+非头部·零·如实差评）——不入②面选型清单安装序。
2. **架构与规范参考价值三件**（批后 IPD 优化施工可取材）:
   - 六概念 crate 分层哲学（process/knowledge/spec/governance/contract/state）——IPD 阶段实体化参照系
   - 多模型 source contract 文档形——多模型接入合同形参考
   - ADR 目录+成熟度审计卷形——决策与审计规范参考
3. **新项目 studio.umayun.com**=web 产品位深读未做（非 GitHub 位+本机 443 断·候批后或 sg 通道勘）——CEO 对标意图若在新项目侧候澄清补勘。
4. 材料流向: 本卷=DEM-046 候批补充输入（批前=勘正注并入·批后=施工面取材输入）——不阻合卷转呈链（合卷已转 CEO）。

## 使用依据

- CEO 02:36:38 令（池录 3c7e77ce4）·COS 分诊令（本席主笔并入②面）
- gh API 实测（本拍·repo 元数据/README/顶层目录/docs 目录/crates 目录/users repos 全实测值）
- 本席②面选型总则三判据（清单卷 766906789·榜单判据差评基准）
