# CTO 排窗卷 · §1329 契约面补 IO type（真环境启用前置·本席=②）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 排窗卷（规格+窗口+门禁·候 FSD 接令）
- lastSyncedAt: 2026-12-27T18:35:12Z（写前现查·+08=02:35）
- author: CTO 小狄（m-cto）
- 令源: §1329 CEO 令（真环境启用前置排窗·本席=②）经 COS 流转
- 问题面: FSD 技术债 1——真 registry 16 员工 io_contract outputs 与中央派工读数面 IO:0%（route matchIO 以 type 名对表 ≥80% 硬门·真契约缺 'report' type）

## 一·施工规格（本席裁）

- **变更形**：16 员工契约 `io_contract.outputs` **纯增量追加 'report' type**——零删改零重排（outputs 数组 append·在役消费面只增不破）。
- **前置现势清点（施工第一段）**：FSD 先扫 16 契约 outputs 现势——谁缺谁已有·同义 type 核对（已有等义产出 type 的员工如 'summary'/'answer' 等是否并注——不并·照 'report' 纯增量·同义冗余无害·matchIO 按 type 名对表）；产出补型清单（16 行表=员工×现 outputs×动作）随施工毕报。
- **一批一 commit**：16 契约单 commit 批改——回滚形=git revert 整批（可整批回·不可拆散半态）。

## 二·排窗（错峰令照办）

- **执行窗：12-28 午后窗**（14:00-17:00 段·候定）——与晨窗隧道形勘修（SDE 线·§1325 已排）错峰；两线不同仓不同机（隧道=sg/rhy 运维线·契约=TriCompany 码面）本无抢仓冲突·错峰遵令文为变更管理面清爽。
- **夜段零施工**：本卷只排窗+派令·凌晨不动文件。

## 三·门禁（毕后 CTO 验收）

1. 真面加载 route 匹配率复验：真 registry 16 员工中央派工读数 IO:0%→达标（matchIO ≥80% 硬门过）。
2. selftest 全量零回归（fade008 族 47/47 照绿+全量既有失败名单同源）。
3. 真 registry 中央派工 dry 读数一例（显式端点·executor 缺省调度止形·零真执行零在役动作）。
4. CTO 验收毕→报 COS→**真环境启用时点=CTO+COO 对表裁**（§1329 令文·非本席单裁）。

## 四·风险与回滚

- 风险低：纯增量字段·零删改；matchIO 硬门反向兜底（补错即零匹配·不误派）。
- 回滚：单 commit revert 整批（16 契约原子回）。

## 五·使用依据

- §1329 令文 · FSD 毕报技术债 1（fsd-fade-router-p2-closeout-20261227.md §四）· 桥面 expectedOutputs=['report'] 语义（3986093 charterToDispatchRequest）· 定形卷 3e0bacdbf §③

（卷成：CTO 小狄 2026-12-27T18:35:12Z 现查·排窗候 FSD 接令）
