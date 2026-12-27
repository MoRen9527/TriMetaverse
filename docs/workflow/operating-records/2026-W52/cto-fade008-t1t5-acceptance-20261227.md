# CTO 验收门卷 · §1271② fade-008 T1-T5（FSD 施工·独立验毕·裁决 ACCEPTED）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 验收门卷（独立验三轴=抽码/复跑/既有失败独立验·毕后链=CEO 批 DEM-060）
- lastSyncedAt: 2026-12-27T09:51:47Z（+08=17:51:47）
- author: CTO 小狄（m-cto·验收门）
- 对象: FSD 毕报卷 5cb88379c（fsd-fade008-t1-t5-closeout-20261227.md）· 施工链 TriCompany dev 5022087→0854c28→d4c6d9e→2c3bcf2（base 4ae2d79）
- 状态: `ACCEPTED`（定形卷验收锚全过·三轴独立验毕·两注记随附非阻塞）

## 一·验收裁决：ACCEPTED

定形卷（ee653ff92）验收锚逐条对表全过·三轴独立验毕（非转抄 FSD 自报）。

## 二·三轴独立验记录

**轴一·抽码三处（技术审）**：
1. **preflight 闸位**（fade008-workflow.ts commissionCharter 内 19 行改动）：位序=ownerSeat 校验后·`mkdirSync(treeDir)` **写前**——非零=ledger 记 blocked（from attached to attached 状态零变）+409 返回·**tree-op 零副作用**（return 在目录创建前）——「校验后·tree-op 写前」定形要求逐字落地✓。
2. **redlineCaps 兜底三律**（fade008-score-rubric.ts）：env FADE008_RUBRIC_REDLINE_C/G 可覆（配置化✓）·显式配置恒覆盖码内默认·非法 env（负值/>100/NaN）回退默认（单调✓）·头注跨栈对表注+两处联动注（可探✓）——CEO 12-07「码内硬编码兜底=烂设计」训话正形照守。
3. **同值同源**：SEAT_RE 自 fade008-workflow 导出（零复制正则）✓。

**轴二·全量独立复跑**：`node --test test/os/fade008-*.test.mjs` → **29/29 全绿**（pass 29 fail 0·1.05s）——FSD 自报 29 案独立复现✓。

**轴三·两既有失败独立验（非转抄）**：
1. w2-ws-protocol ENOENT `TriCode/src/r-ink-tui/acp/acp-client.ts`——文件确实不存在（packages/acp-frame 包在=抽包迁走后待改线案属实）·本笔 diff 文件清单 grep 交集=**0** ✓
2. seat-registry ENOENT `D:\srv\fleet\employee-roster.json`——路径确实不存在（机位数据面未落位属实）·交集=**0** ✓

## 三·验收锚对表（定形卷 §二）

| 锚 | 判 |
| --- | --- |
| preflight 拦截实测（rc3+双址+409 零副作用） | ✓（PF-1/PF-7 白盒·PF-7 断言在案） |
| Score CLI 试点一例 score JSON | ✓（T2-1：全链→exit 0·total=100·score.json+cost-log） |
| Score Skill rubric+复核链 | ✓（T3-1/T3-6：结构门+加权 91+复核三面·红灯不洗白 T3-3 证） |
| minimal 十段对接读数 | ✓（T4-1：stage-walk 11 行 full-chain·段 3/7/8 机械产物对表） |
| M 面 8/10→10/10 | ✓（§五复测·段 1/7/8 落形+七段现役零动） |
| 约束（不重构评分轨/§8.9 留席/DEM-027 并线/零在役动作） | ✓（自证四条+本席抽验同向） |

## 四·随附注记（非阻塞·在档）

1. **diffstat 微差**：实际 2188 insertions vs 毕报 2186（±2 行·计数时点差·记录在案）。
2. **render_only 告警降级形**：webhook 未配置时「双址告警达」=落痕面非真推腿——部署面 env 注入（FADE008_PREFLIGHT_NOTIFY_TO+WEBHOOK）即升级·零码变更——**候排工时部署面带上**。
3. **STE 测试窗扩展候**：更深异常谱（FSD §四债 4）候 STE 窗——交接件（四白盒文件+跑法）在毕报卷。
4. 技术债四条（S2 存量注记形/跨栈双源/render_only/深谱）**采认如实标记**·候窗处置不阻塞验收。

## 五·毕后链

本验收 ACCEPTED→**CEO 批 DEM-060 候门开**（§1271③挂起候此）→STE 测试窗随排→BOD/COO 知会随录。

## 六·使用依据

- FSD 毕报卷 5cb88379c+施工四 commit（TriCompany dev·本席独立 checkout 验）· 定形卷 ee653ff92（验收锚源）· 参照正身 runtime/cognition/ 三件（对照面）· 全量复跑输出（本席实测 29/29）

（卷成：CTO 小狄 2026-12-27T17:51 +08·验收门·ACCEPTED）
