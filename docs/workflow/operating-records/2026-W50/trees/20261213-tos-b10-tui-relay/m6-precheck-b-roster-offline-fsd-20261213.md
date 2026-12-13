# M-6 预检 B·roster 新解析离线校验执读读数卷（FSD·COS 20:05 件·对表验收=COS）

- sourceOfTruth: 本卷（M-6 五步序②预检 B 执读读数·码面自测=fsd·离线校验执读=fsd〔COS 20:05 件派形〕·对表验收=COS）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 执行形: **零接活体**（纯读 roster 档+loadRoster 新解析离线跑·零 spawn 零进程触·D-46 sid 掩码尾 8 形）

## 读数·loadRoster 新解析离线跑（TriMLC 27ee48e 面·dist/orchestration/seat-resident-keeper.js）

- 档位: `%LOCALAPPDATA%/trimlc/seats-mresidents.json`（现行活档·TOTAL_SEATS=4）
- **loadRoster_OK seats=4·零拒**（validateEntry 三判据〔mode 非法/缺 sessionId/缺 agent〕全绿）

## 逐席对表（14 席期望形 vs 现役波形）

| seat | mode | sid8（掩码尾8） | agent | permissionMode | 解析判 | resident/skip 判定 |
|---|---|---|---|---|---|---|
| m-cso | resident | 63a6cc48 | customer-success-officer | -（缺省不传·D-6 形） | PASS | keeper 路由（202 独占·零走 fork/seed 链） |
| m-cmo | resident | 2b894616 | chief-marketing-officer | - | PASS | 同上 |
| m-cho | resident | 3921ba02 | chief-human-resources-officer | - | PASS | 同上 |
| m-cfo | resident | 2d94852d | chief-financial-officer | - | PASS | 同上 |

- **期望形对表判读**：现役 roster=**4 席一波形**（B8-3 四席一波切实锚·cso/cmo/cho/cfo）——14 席=终态期望（B8-2 v1.1 M-2 第二段·B8 门禁 v2 勘补「第二段前只排无人值守类」排程面）——**现役波形 4/4 与 B8-3 实锚一致**（零多席零缺席零 mode 漂）·14 席终态面=候第二段排程非预检 B 判据面。
- resident/skip 判定：**4/4 keeper 路由独占**（跳过逻辑=app.ts L2739 路由分流形·B8 线①回归确认承录一致）。

## 验收面

- 码面自测=fsd ✓（本卷）·离线校验执读=fsd ✓（本卷·COS 20:05 件派形）·**对表验收=COS**（候 COS 认窗链）
- 候件衔接: 预检 A env 实值（SDE 读数·CTO 判读）→预检 B 本卷✓→③一次构建（fsd 构建+SDE 复核）→④重启窗八项（SDE/COS）→⑤观察位

## 使用依据

- COS 20:05 件（roster 离线校验 fsd 面·COO 1460 候办提醒转达）+m6-precheck-five-step-20261213.md §二②+B8-3 四席一波实锚+D-46 掩码形

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳（date 现查 2026-12-13T13:07:06Z·零手打）
