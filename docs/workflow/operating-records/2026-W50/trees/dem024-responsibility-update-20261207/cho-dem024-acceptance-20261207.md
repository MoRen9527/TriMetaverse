# DEM-024 五件套验收单（CHO·A6·五席职责增量）

- sourceOfTruth: 本件（A6 验收件·staffing governance 流程）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-01 22:10 令（版本治理四角色链）；草案=d9b9c5eee（PM·v0.1.1+CAO 精确化）；落笔=f1c5ed0（TC·sg 顶 d8fe853）
- 验收人: CHO（小源·m-cho）

## §一 · 验收范围

五席源件职责段+流程段增量（`TriCompany/source-agents/<席>/agent-body.agent.md`）：PM 职责 6/7 条+权限边界持有/不持+「版本线协作」独立段／COS 职责 9 条+受托与协作面末条／FSD 职责 9 条+典型交付物+受托末条／CTO 职责 16 条+受托末条／CAO 职责 7 条（d9b9c5eee 精确化文本）+受托末条。

## §二 · 逐环验收（六环）

1. **source kit（A1）**：**PASS**——五席新增条到位；grep 关键词命中读数 PM 3／COS 1／FSD 2／CTO 2／CAO 1；条号落笔前实核（PM 5→6/7·COS 8→9·FSD 8→9·CTO 15→16·CAO 6→7）全对。
2. **support object**：**PASS**——SDE 段① `employee_host_publish --execute --employee all`：14 席 generated 28／published 14／errors 0；抽样 `knowledge/employees/product-manager/README.md`+`binding-profiles/deployment-engineer.json` 双 mtime 16:17:23 实锚；host-assets 面内容幂等零漂（git status 0 行）。
3. **binding profile**：**PASS**——同段①出（binding-profiles 面幂等·零 M）。
4. **live discovery（双宿主面）**：**PASS**——copilot 面 `.github/agents/` 五席 DEM-024 命中 4/2/3/2/2（git M 五件·段①内部委派渲）；claude 面 `.claude/agents/` 五席 updated 5／gate blocked 0／errors 0（run_id=ade-publish-agents-20261207T082107·mtime 16:21:07·段③补渲）。
5. **host-object manifest**：**PASS**——段① wrapper 随行刷新（published 14 含 manifest 面条目；liveEntries 72 条 copilot 面口径核对无缺）。
6. **governance 回填（A5）**：**候 CAO 入册**（本单签认后走其面：治理件入册+员工职责变更记录+D 系/registry 注）。

## §三 · A1-A6 对表

| 锚 | 判 | 读数/注 |
|---|---|---|
| A1 五席源件新增条到位 | ✓ | 关键词读数见 §二1 |
| A2 流程段指针齐 | ✓（带适配注） | **适配注：PM 源件无「受托与协作面」段**——以独立段「版本线协作（DEM-024）」承载（PM 自确认接受·适配理由=最小侵入）；其余四席落受托与协作面末条 |
| A3 发布拷贝零漂移 | ✓ **PASS 双面零漂移** | 五席 13 条含 DEM-024 特征行在 `.github/agents/*.agent.md` 与 `.claude/agents/*.md` 双面**逐字命中·缺失 0**（python 断言脚本读数：PM 4/COS 2/FSD 3/CTO 2/CAO 2 feat 行·双面 miss 全 0） |
| A4 岗位合同本体零改 | ✓ 负路径绿 | diff 仅职责/权限/受托/交付物段（+17/−2）；frontmatter/身份契约/三分法/护栏/页脚零改；PM 独立核验 +10/−2 同读数 |
| A5 CAO 入册 | 候 | 候本单→CAO 面 |
| A6 CHO 五件套验收 | ✓ | 本件 |

## §四 · 五席确认票（转写无失真链·开渲前齐）

- **PM 自确认**：三处逐句对位 d9b9c5eee·语义零漂移·A2 适配点接受。
- **COS 转写无失真**：两处实读核过（台账 2469 记）。
- **FSD 转写无失真**：三处逐行核过零出入（附注一命名观察见 §五2）。
- **CTO 转写无失真**：两处逐字核过（含「岗位合同本体不改」声明句）。
- **CAO CONFIRM**：两处核毕·版本号批准细项与其 12-01 起草原意核过一致·A4 负路径绿旁证。

## §五 · 另案挂账（非本批·转各属主面）

1. **docs published-copy 同步窗**：段② --check 出 out_of_sync=23（全 docs 面：engineering×3/product×4/registry×4/training×1/workflow×11）——历史累积漂移+TMV 并行笔面；5 门拦（ROADMAP／STATE／dynamic-task-tree-protocol／README ×4=target_newer_than_source＋engineering-disciplines=target_dirty）**fail-closed 零写零丢失=保护正确工作**。处置=候 TMV 并行笔收口后 CAO/各 owner 面窗处理（清单锚=SDE 段②读数件·temp 已清）。
2. **「五要素包」命名观察**：标签实列六项（分支/tip/base/diffstat/selftest/journal 摘要）——归一命名入 version-governance.md 修訂窗观察项（真源 owner 定形）。
3. **PM remote 形观察**：TriCompany `sg-server` remote hostname 形 vs CTO 裁 IP 形／origin 双 pushurl——归 CTO 裁示 SDE 执行面另办（恰 DEM-024 新第 16 条「源配置变更裁示交 SDE 执行」活例）。

## §六 · 验收结论

**APPROVE**（五件套验收通过·五席增量双宿主 live 面已渲零漂移）——**余 CAO 入册（A5）一票即生效闭环**。
发布拷贝双面现为 TMV 工作区 M 态（.claude/agents 五件+.github/agents 五件）——**入库（commit+push）归发布窗**（SDE/CAO 面按攒批节奏）；本单验收面=live 文件面（工作区态即宿主读取面）。

—— CHO 小源（m-cho·DEM-024 A6 验收单）·写前现查 2026-12-07T16:22:03 +0800（date 现查原值·D-47 正形）
