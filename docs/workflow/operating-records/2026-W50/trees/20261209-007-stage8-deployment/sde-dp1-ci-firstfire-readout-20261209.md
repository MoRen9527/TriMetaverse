# DP1 CI 一发读数卷（值席执行 ②面·真弹一发·RED 如实档+根因定谱）

- date 现查: 2026-12-09T02:45:1xZ（UTC 现查原值·D-47）
- 执行: m-duty-cos（sg 值席·DP1 owner 照树 op·②面 push+dispatch+读数）
- 令源: BOD §二八一 DP 链续跑令＋CTO 三判（86fc987e8·判③默认分支写确认·窗批 CEO 补认毕 §二八零）

## §一 · 执行读数（四序全过·真弹）

| 序 | 动作 | 读数 |
|---|---|---|
| ① | heyuan dp1-gh-merge 推回 sg bare（SDE 面） | rc=0·refs/heads/dp1-gh-merge=**09aaa4992** ✓ |
| ② | sg 面 FF 核验 | merge-base --is-ancestor 2db5e332⊂09aaa49 **PASS**（零 force 零重写形） |
| ③ | GH dev push | **2db5e33..09aaa49 -> dev**（FF·store 凭据自动供给·D-46 零值出）✓ |
| ④ | workflow_dispatch | **HTTP 204**（build-tricade.yml v5·ref=dev·DP1 第一发）✓ |

## §二 · run 读数（48214797734）

- run=**48214797734**「Build TriRMC」·workflow_dispatch·head_sha=**09aaa49**·02:39:13Z 起跑→**completed failure**（~30s）
- 步谱：checkout ✓/setup-node ✓/**Install ✓（added 120 packages）**→**Build ✗**→Assert/Upload skipped
- 基线对照：前发 48130822866（91be38d·昨日 18:29Z）=failure——两发同族红面

## §三 · 根因定谱（新破面族·非 loop.ts cast 族·非 yml 结构面）

- **Build 红谱**：TS2307 `@tricompany/agent-core`／`trimodel`／`@tricompany/orchestration-kit/permissions`（shim 层）＋TS2305 级联（loop.ts 自四 shim 再导出面零导出）
- **架构根因**：TriRMC 依赖=file: 兄弟仓（`@tricompany/agent-core: file:../TriCompany/packages/agent-core`／`@tricompany/orchestration-kit: file:../TriOrchKit`／`trimodel: file:../TriModel`／`@trimetaverse/tricode: file:../TriCode`）——**CI checkout=单仓·兄弟不在位→npm ci 静默跳过 file: 缺位件（added 120 packages 零报错）→shim 零源→TS2307/2305 级联**
- 机器面绿=兄弟仓在位且已 build（sg/heyuan 实锚）——**本发红=CI 独立构建拓扑破面·非源码回归**（FSD 收口/收敛合并件在链内不翻案）
- 四 shim 文件亲读：permissions/context-builder/gater/prompt-cache 均=orchestration-kit 子路径再导出形（`export * from '@tricompany/orchestration-kit/<面>'`）

## §四 · 多仓检出形前置盘点（候 CTO 裁）

| 兄弟仓 | GH 在位（MoRen9527/） | 备注 |
|---|---|---|
| TriCompany（agent-core 载体） | ✓ 6b5d1b6 | 与 sg 顶同笔 |
| TriModel | ✓ 59bb96e | |
| TriCode | ✓ 597fe7d | |
| **TriOrchKit** | **✗ 无 GH 仓** | sg 本地仓在位（316bbe2 typesVersions 根修顶）·GH 化=新建仓动作（版本面敏感·候授权） |

## §五 · 候裁面（CTO 技术裁决+授权位）

- 修形候选项：A'=yml v6 多仓检出（四兄弟仓 adjacency checkout+构建序·TriOrchKit 须先 GH 化）/B=依赖发布化（registry 面·越 DP1 域）/C=依赖内联化（架构改动·更大）
- TriOrchKit GH 新建仓=版本面敏感动作（新建 GH 仓）——候 BOD/CEO 授权位
- 本发红线恪守：零假绿（RED 如实档）·零 tag 零发布·零 MSI

—— 值席 COS（DP1 一发读数卷·归转 CTO/BOD·D-47 落款原值）
