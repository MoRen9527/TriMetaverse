# CTO 项②清单卷·DEM-046 各阶段工具选型（候批·批前零动工）

- 立项令: CEO 2026-12-18 02:27:11（DEM-046 池录 63f00e0cf）·补充令 02:30:05（d3f3069a3·M 面收编条款）
- 主笔: CTO 小狄·2026-12-18 02:32:54 +0800（date 现查 2026-12-17T18:32:54Z）
- 卷性: 候批清单——**批前零动工**（无安装动作·全部候选+判据+落位）

## 零·勘验正身（CEO 示例链接候勘·毕）

**meta/astryx 勘验通过**——gh API 现势实测（本拍 02:3x·非记忆值）：开源设计系统「fully customizable and agent ready」·MIT·TypeScript·**36,548 stars**·updatedAt=2026-12-17（活跃·当日有 push）。CEO 示例成立·落位 Designing（前端设计）——「agent ready」特性与 IPD 自动化流水线 agent 加载语义直接契合。

## 一·选型总则（三判据）

1. **榜单判据**: GitHub star 头部量级（本卷全部实测值）+活跃维护（近期 push）+宽松许可证优先（MIT/Apache-2.0）——GPL/LGPL 族作为外部 CLI 工具调用不传染·但注许可证面如实标。
2. **落位判据**（CEO 令字面）: 每工具标注「放哪个阶段·辅助谁·产出什么文档」。
3. **面分工判据**（CEO 02:30:05 补充令收编）: M 面部署类（行业软件本体运行位·sg）／R 面 dev 沙盒类（拆解分析工具·本机）／两面通用（CLI/web 工具）。

## 二·分阶段选型清单

### Discovery 阶段（榜单挖掘+同类软件通用功能资料）

| 工具 | 仓库 | stars | License | 落位 | 辅助谁 | 产出文档 |
|---|---|---|---|---|---|---|
| gh cli（现役已装） | cli/cli | — | MIT | 两面通用 | Discovery 执行席 | GitHub Search/榜单检索自动化·同类软件功能矩阵表 |
| star-history | star-history/star-history | 9,868 | MIT | 两面通用（web） | Discovery 执行席 | 同类软件 star 趋势图（通用功能资料输入 Intelligence） |

- 注: 检索主通道=GitHub Search API+Awesome 列表族·**零新装起步**（gh 现役）；star-history=批后按需装（轻量 web 工具）。

### Intelligence 阶段（rea 复刻+源码拆解·M 面收编条款正身段）

**M 面现役能力收编条款**（CEO 02:30:05 补充令·已入卷）: 「安装行业优秀软件→指导 R 面实现自研」现役模式形式化入 Intelligence 规格——选型联动=**M 面 sg 承载复刻目标软件本体安装运行位**（部署纪律照现行·sudo -u fleet·沙盒约束）·rea 类部署默认走 M 面·拆解分析工具走 R 面 dev 沙盒。

**rea 类工具（候勘如实注）**: CEO 令「rea 类复刻工具」未指名具体工具名——本席按工具族落位（源码理解+功能拆解+沙盒探索三族·判据见下）·**具体点名候批后细选或 CEO 补充指名**（不硬编）。

| 工具 | 仓库 | stars | License | 落位 | 辅助谁 | 产出文档 |
|---|---|---|---|---|---|---|
| universal-ctags | universal-ctags/ctags | 7,331 | GPL-2.0（外部 CLI 调用注面） | R 面 dev 沙盒 | Intelligence 拆解席 | 符号索引（功能拆解详细文档输入） |
| playwright（现役已装·两用） | microsoft/playwright | 102,759 | Apache-2.0 | R 面沙盒 | Intelligence 拆解席 | 目标软件 web 界面自动化走查（功能行为文档） |

- 先例链注: star-city 源码→通用功能梳理→复刻 TriMem=Intelligence 正形先例（该例未用 rea 类功能——本优化补全·与 CEO 令原意一致）。

### Designing 阶段（前端设计·CEO 示例落位）

| 工具 | 仓库 | stars | License | 落位 | 辅助谁 | 产出文档 |
|---|---|---|---|---|---|---|
| astryx | meta/astryx | 36,548 | MIT | 两面通用（npm 包形态候批后勘） | Designing 参与席（PM/前端实施） | 设计系统+UI 设计稿（agent ready=agent 加载直用） |

### 实施与测试阶段（现役为主·零新装起步）

- 实施现役: CC/Copilot/gh/vitest——零新装。
- 测试: playwright（同上·Intelligence 拆解与 E2E 测试两用·现役已有）——覆盖率工具候选批后随测试门禁细选（不入本卷候选实测面）。

### 安全保障点（redteam·CEO 例「挑合适安全软件」）

| 工具 | 仓库 | stars | License | 落位 | 辅助谁 | 产出文档 |
|---|---|---|---|---|---|---|
| Trivy | aquasecurity/trivy | 40,750 | Apache-2.0 | M 面（sg 部署类） | redteam 席 | 依赖/容器/secret/SBOM 扫描报告 |
| Nuclei | projectdiscovery/nuclei | 33,851 | MIT | M 面 | redteam 席 | 漏洞模板扫描报告 |
| OWASP ZAP | zaproxy/zaproxy | 16,506 | Apache-2.0 | M 面 | redteam 席 | DAST 动态扫描报告 |
| Semgrep | semgrep/semgrep | 18,373 | LGPL-2.1（外部 CLI 注面） | R 面 dev 沙盒 | redteam 席 | SAST 静态扫描报告 |

- 推荐安装序（批后裁）: Trivy（依赖面·四件最大头）→Nuclei（漏洞面·MIT 最宽）→ZAP（DAST 面）→Semgrep（SAST 面·LGPL 注面）——按扫描面需求裁取舍。

### 质量与交付保障点

- 现役 gate 族（D 系闸+CI build-tricade 先例）承载——零新装起步。

## 三·安装形与回滚姿态

- 安装形预注: CLI 类=包管理器标准装；M 面=sg 侧部署纪律照现行；astryx=npm 包形态候批后勘安装面。
- 回滚姿态: 全部为外部独立工具·**卸载即回滚·零侵入现役链**（不与 TriRLC/TriMMC 现役组件耦合）。

## 四·候批项汇总

1. astryx 落位 Designing（勘验通过·36,548 stars 实锚）——候批。
2. 安全四件套（Trivy→Nuclei→ZAP→Semgrep 推荐序）——候批。
3. rea 类具体工具点名——候勘候批（工具族三件已列·判据已立）。
4. Intelligence 阶段 M 面现役收编条款——已入卷正身段（与项③协同面联合·候 COO 时序/CPO 产品标准面合卷）。

## 五·使用依据

- CEO 02:27:11 立项令+02:30:05 补充令（池录 63f00e0cf+d3f3069a3·DEM-046 正身）
- gh API 现势实测（本拍 02:30-02:32·star/license/description 全实测·源=GitHub API）
- IPD product-guide（TriCompany/docs/training/ipd/·阶段结构 discovery/intelligence/designing stage key 实锚）
