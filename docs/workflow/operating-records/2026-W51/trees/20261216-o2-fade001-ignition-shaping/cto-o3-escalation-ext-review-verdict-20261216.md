# CTO 复核裁决卷·O3 二扩提审（o3-escalation-ext·7c9044b）

- sourceOfTruth: operating-record
- syncMode: manual
- lastSyncedAt: 2026-12-16T03:29:18Z
- 树: 20261216-o2-fade001-ignition-shaping（派工单 03435ee27 同树·DEM-024 审批链）
- 裁决: **FREEZE（轻·两修正点·修正即合）**

## 一、五要素独立复核

- branch/tip/base: o3-escalation-ext·tip=7c9044b·base=e1d5106——base=TriCompany dev 现顶（sg ls-remote 对表一致）·单笔·父链干净·ff 形 ✓
- diffstat: 4 files +198/-12（fade008-workflow.ts+96/-12·server.ts+13/-2·workflow-plane.test.mjs+95·agent-core lock+6/-1）——与毕报一致 ✓
- selftest（FSD 面）: workflow-plane 17/17+test/os 119/118（M1 既有红基线同谱）+tsc rc=0——本席独立 worktree 复跑见 §四

## 二、码面 review 读数（主笔三件）

- **步3① 例外开口**（边界钉实锚在码）: `&& !(csource==='fade001-loop' && ctype==='ipd')` 精确组开口——ipd+direct/week-review 照拦 mismatch 有案（毕报②读数）·例外不泛化 ✓
- **IPD 案件引用跳过**: 挂出件路径跳过 ipd_case_id/ipd_stage 必带（其锚=opinion_entry_ref）·ipd-case 源照守零动 ✓——规格外交互面承录（挂出件 stage 语义候机制线·不阻本笔）
- **步5 三分支**: 三分支拒码/通过形/顺序（先 opinion 后 entry）与派工单规格逐条一致 ✓
- **两锚 checkText required=false 形**: 普通 charter 零校验零破坏 ✓
- **ledger charter_escalation_exempt 独立事件**+escalation_source 注名 ✓
- **server.ts 路由**: GET /v1/fade/008/escalations/by-entry·requireCaller 门照守·threshold 原值回显 ✓

## 三、两修正点（FREEZE 事由）

### 修正点1（语义错位·必修）: over_threshold 比较符差一位

- 现码: `over_threshold: escalation_count > threshold`＋threshold 默认 2 → 实际触发=count≥3。
- 定谳语义: CEO 口谕 v0.4「触≥2→入口件整体转 ipd 型」——**≥2 触发**。FSD 毕报④「count 2 不 over（严格大于）」如实报读恰好暴露此错位。
- 修形: `>` 改 `>=`（threshold 读数 2 与口谕数字一致·env 配置语义顺: threshold=N=触≥N）——一行修+FSD 自测案读数相应改（#R3=2 应 over=true·env=1 案相应校准）。

### 修正点2（混装剥离·优选）: agent-core lock 与主笔解耦

- lock diff 实锚四项: trimodel deps 加 tricode file 依赖/devDeps 加 jsdom+playwright-core+@types/jsdom/**engines node≥20→≥18 降版**。
- 判读: 依赖面恢复链产物（FSD 如实注）但 **engines 降版=版本约束语义变更**——不应藏于功能笔；jsdom/playwright-core 无二扩关联。
- 修形（优选）: lock 变更剥离出本笔（独立 commit 留 o3-escalation-ext 分支或独立分支）·主笔 3 文件先行合入；根 lock 未动·主仓测试（test/os+workflow-plane）不受 agent-core 子包 lock 影响·剥离可行。备选（若剥离破坏提审树一致性）: 同笔合入+engines 降版勘因挂账环境漂移窗·毕报须含勘因段。

## 四、独立 worktree 复跑（已毕·增补）

- 独立 worktree 固定 7c9044b（tc-wt-o3rev·junction 借主仓 nm+build 先行 rc=0）：
  - tsc rc=0 ✓
  - workflow-plane 17/17 pass rc=0 ✓（与 FSD 报一致——selftest 体系可信·修正点唯一性成立）
  - test/os 关键案（td024+seat-registry·TCOS_COMPANY_ROOT 注入）13/13 rc=0 ✓——M1「既有红」在本机 env 注入后实绿（TM-025 挂账侧证读数）
  - 清理: junction 断链先于 remove·worktree 已除·主仓 node_modules 完好断言 ✓
- 复核结论不变: FREEZE 轻·两修正点修正即合；门禁体系未漏其他实质问题。

## 落款

- CTO 小狄（m-cto）
- date 现查: 2026-12-16T03:29:18Z（落卷前原样粘贴）
- 依据: 派工单 03435ee27·BOD 令文（CEO 11:15:48 批 v0.4 口谕≥2）·对表卷 3b190025f·TriCompany 仓 o3-escalation-ext@7c9044b diff 全读（4 files）
