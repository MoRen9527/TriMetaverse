# SDE 读数卷·OS 二期 A 档迁移（am-1/am-2/am-3 毕·am-4 候拍后）

- sourceOfTruth: 本卷（trees/20261205-os-a-migration/sde-am-readings-20261205.md）
- syncMode: write-time
- lastSyncedAt: 卷面时点锚=git commit 时戳（零手打·D-47 增补款正形）
- 执行席: SDE 小布（m-sde）·令源=COO 树 e053bf46a（CEO 六件序 ②·即时起跑）+CTO checklist 4ffffb436+五裁（16:29:40）

## am-1 源码平移（复制非移动·毕）

- 迁面：`TriRMC/src/os/` 11 TS+README → **`TriCompany/src/os/`**（复制形·TriRMC 原面零动·二期删源候 CEO）
- **扩面**（CTO 裁①·清单勘误）：`src/contracts/` 2 件（`resolver.ts`/`agent-contract.ts`——os 件引 `../contracts/` 相对不变）
- 新建 TS 工具链面：`package.json`（build/start:os=`node dist/src/os/server.js`）+`tsconfig.json`（**照抄 TriRMC 原版含 noImplicitAny:false**）+`package-lock.json`
- commit：`7dc32b6`（16 件）+README 归属注更新 `17ec52c`·均已推 sg（TC dev）

## 清单勘误三笔（实测·编译为真断言）

| # | 勘误 | 实测锚 |
|---|---|---|
| ① | os→`../contracts/` 依赖（**OS 非自含**） | `employee-registry.ts L5-6`+`types.ts L5`→TS2307×3 |
| ② | TriRMC `sink-consumer.ts L15` 反向引 `os/config-snapshot` | 断点——**复制形消解**（TriRMC 原面不删） |
| ③ | tsconfig 差异（TriRMC noImplicitAny:false） | TS7006 一笔·照抄修正 |

- CTO 自领：checklist §二「零跨仓 import」=grep 单行模式漏多行 import from 行——**「grep 零≠编译绿」同族**（编译才是真断言）。

## am-3 双仓构建（照裁③④）

- **TC 侧**：`npm install @tricompany/agent-core` = **404 包缺**→TS2307 债记（候包就绪）——**build rc=2·唯一 1 error（该债）·dist/src/os 11 js 全 emit=运行面可用**。
- **TriRMC 侧**：零动作（原面不动·既有 7 错族=其原态非本迁移造成）。

## am-2 部署文档面（毕）

- `start:os` 已在 TC package.json ✓｜systemd 接口注=OS 未常驻（试验窗手工起法·③常驻形态设计时 unit ExecStart 指新仓路径）｜README 归属注更新（已迁移/复制非移动/agent-core 债注）。

## am-4（候拍后）

- verify 五条（口径照 checklist §四）排 12-06 23:50 拍后（拍前只读纪律·8710 零扰验收面）。

## 回滚形（照 checklist §三）

- 迁前双仓 sha 锚：TriRMC=dev 顶（未动）/TriCompany=8ed9895（迁前顶）——回滚=TC 侧 revert 迁入笔（`7dc32b6`/`17ec52c`）·TriRMC 零动无需回滚。

—— SDE 小布（m-sde）·落款=见收信方 hook 现戳（正形 B）
