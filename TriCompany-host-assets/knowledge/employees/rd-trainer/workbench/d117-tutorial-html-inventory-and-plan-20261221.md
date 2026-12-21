# D-117 存量全扫清单 + 整改排期（RDT 面）

- sourceOfTruth: TriCompany/docs/workflow/engineering-disciplines.md D-117（2026-12-21 CEO 令 15:20·COS 转办 44703f6b0）
- 扫描时点: 2026-12-21 15:40 +0800（date 现查口径）
- 性质: 立规三件套之②存量全扫 + ③整改排期（RDT 承制面供数；纪律归口=CAO）
- 扫描口径: `docs/training/` 下 `*.md`（不含 worktree / 临时副本）；html=既有存量

## 一、存量全扫（按 training 根）

| training 根 | md | 字节 | 既有 html | 备注 |
|---|---:|---:|---:|---|
| TriCompany/docs/training | 99 | 1,265,144 | 1 | 培训域主面·含 README 索引 1（9824 B） |
| TriMetaverse/docs/training | 22 | 111,489 | 0 | 中央聚合面（tricompany/ 7 + 根散篇 15） |
| TriMMC/docs/training | 2 | 24,702 | 0 | 1 教程（phase-1-core-loop-tutorial.md）+ 1 README |
| TriTraining/docs/training | 14 | 92,369 | 0 | 课程包面（宿主发布链/employee-source-kit 族） |
| 其他 16 模块 docs/training | 16 | ~2.5k | 0 | 仅 README 索引桩（待初始化·非教程体·不计入） |
| **合计（教程体）** | **137** | **1,493,704** | **1** | +16 桩 = 153 md 全量 |

既有 html 一件（存量·非 md 伴生）：`TriCompany/docs/training/employee-source-kit-cli/CLI从入门到项目应用拆解.html`（2026-06 课程资产·保留不追改）。

### TriCompany/docs/training 分主题（md 数 / 字节）

| 主题 | md | 字节 |
|---|---:|---:|
| ipd | 4 | 127,637 |
| tricompany-os | 4 | 43,345 |
| agent-core | 1 | 7,550 |
| fade（总论） | 4 | 64,455 |
| fade-001 | 5 | 181,577 |
| fade-002 | 6 | 101,483 |
| fade-003 | 6 | 86,956 |
| fade-004 | 4 | 41,136 |
| fade-005 | 4 | 39,892 |
| fade-006 | 6 | 94,797 |
| fade-007 | 4 | 46,024 |
| fade-008 | 4 | 17,690 |
| fade-011 | 5 | 33,176 |
| fade-012 | 5 | 159,295 |
| ceo-demand-to-discovery | 4 | 96,450 |
| chief-hrms-officer-enablement | 4 | 24,425 |
| employee-source-kit-cli | 4 | 27,336 |
| engineering-course-teaching-pattern | 4 | 8,006 |
| project-onboarding | 4 | 4,530 |
| run-discovery-stage-automation | 4 | 10,349 |
| source-doc-sync-fade | 4 | 22,794 |
| training-source-and-directory-allocation | 4 | 11,651 |
| ceo-cos-rdt-collaboration | 4 | 4,766 |
| （根）README.md | 1 | 9,824 |

## 二、整改排期（RDT 承制·照 D-117 时点 18:00 后直做）

| 批 | 范围 | md 数 | 窗口 | 形态 |
|---|---|---:|---|---|
| 批 1 | TriCompany/docs/training 全量 | 99 | 2026-12-21 18:00 起·当晚 | 同目录同名 .html 伴生（md 保留=编辑面） |
| 批 2 | TriMetaverse/docs/training | 22 | 候窗（批 1 毕后次批） | 同上 |
| 批 3 | TriMMC 2（1 教程 + 1 README）+ TriTraining 14 | 16 | 候窗 | 同上 |
| 桩 | 16 模块 README 索引桩 | 16 | 随模块教程立项 | 不另做 |

## 三、形族（教程 HTML 层）

- 照 D-114 html 形族：单文件自包含·双主题 CSS 内联·外链仅字体+mermaid·目录锚点·表格/代码块滚动·claude:search 机读注。
- 教程=讲解面非真源；md 保留为编辑面真源文本（同目录伴生·回链指针照旧）；生成器 `TriCompany/docs/training/_tools/tutorial_html.py`。
- 落位=仓库内（D-115 照走）。

## 四、执行回执（批 1 / 批 2 毕）

- 批 1（18:03 起）：TriCompany 仓 commit `77d3fa88f9f5d5589bf25a8a5100b277655c3735`（101 files·30,979 insertions：99 html + README 维护注 + `_tools/tutorial_html.py`）·origin + sg-server 双推·ls-remote 顶 hash 同值。
- 批 2（18:05 起）：TriMetaverse 仓 commit `1ceb126754176c3a263b7987742d685e166acbfa`（23 files·4,634 insertions：22 html + README 维护注）·origin + sg-server 双推·ls-remote 顶 hash 同值。
- 批 3（TriMMC 2 + TriTraining 14 = 16 篇）候窗（未做；TriTraining 本地与 origin 有旧分歧·批 3 开工前先核仓向）。

—— RDT 小吴（m-rdt）
