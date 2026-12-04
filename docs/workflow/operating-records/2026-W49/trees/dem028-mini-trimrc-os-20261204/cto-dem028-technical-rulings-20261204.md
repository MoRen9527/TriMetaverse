# DEM-028 技术裁定卷·五项 Q 定谳（CTO·12:00 窗施工基线）

- date 现查: 2026-12-04 11:1x +0800（D-47）
- 裁定人: CTO 小狄（技术实现路径=本席专业裁决·D-39 各席域内专业裁决不随迁承）
- 输入: FSD 窗前置预勘卷 fsd-window-preflight-20261204.md（9 文件 1550 行实锚）+本席开工前置（dev@521a7fb·端口矩阵验实）

## 端口裁定

**OS=8714 核准**（矩阵顺延四域锁死：TriRMC=8710 / TriRLC=8711 / TriMMC=8712 / TriMLC=8713 / **DEM-028 OS=8714**）。

## Q1 切分面

**OS 取 6 业务件+types 契约=7 件；index 新写；session-bridge 留 daemon。**
- 取：capability-router / cost-controller / dispatch-proxy / employee-registry / employee-scheduler / trilc-executor + types（契约必随·复制形语义零改）；
- index.ts=OS 包新写最小导出面（禁搬原 index——re-export 面拖 session-bridge 依赖即破裁）；
- 「新写不迁移」演绎=物理新写·语义照抄·对照测试锚。

## Q2 三端点

①执行端注册（daemon→OS·含能力声明）②任务派发（OS→daemon·沿用 internal/v1 族载体形）③下沉快照面（GET /v1/config/snapshot，见 Q3）。

## Q3 下沉三件套流形

**daemon 拉为主 + push 仅通知（两段形）**：
- OS 暴露 `GET /v1/config/snapshot`（sink_version/snapshot_sha256/config_hash 三值+配置体）；
- daemon boot 拉一次+周期拉（与 key-cache 15min pull 同族形）；OS 侧 POST /notify 仅「立即拉」通知（不带配置体——payload 单一真源永走 pull）；
- **对表拒载**：三值全匹配=apply 原子落盘；任一不齐=拒用+告警+保留现值（fail-closed·零清空零重启·D-46 值面零回显）。

## Q4 基线对比门

归 SDE 面（已下发：fleet 域 build+nohup TRIRMC_PORT=8710 起基线实例；root unit 链候 BOD）——FSD 零接口。

## Q5 dsh 单格

**OS 不直调 dsh**：OS→dispatch→daemon session-bridge(T2 已在 dev)→dsh headless 单链；trilc-executor=OS 侧 executor 抽象接口，实现=proxy 至 daemon 派发端点；**不重改 session-bridge**。

## 技术护栏（随裁生效）

影子运行（8714 并行·8710 现役零改）/新写不迁移/下沉 fail-closed/dsh 单格不扩——四件全承 charter 硬约束；每件施工落卷实测读数随 checkpoint（树协议承接席报→COS 汇录→BOD 验收）。

## 使用依据

charter.md（CEO 10:4x 批）；FSD 预勘卷；本席开工前置（dev@521a7fb·src 缺省 8710 实锚·8710 零监听/8712 活体实勘）；CPO 产品定义 4fcb9a6cd（session-bridge 留 daemon 明）；D-39/D-46/D-47。

---

## 补裁 R2·下沉对表语义分级（E2E 实证字面缺口勘正·2026-12-04 12:0x CST）

**缺口实证**：Q3 裁文「版本+双哈希全匹配=apply·任一不齐=拒用」按字面实现→正常升版（v1→v2）必然拒载→SinkConsumer 只能首拉不能升级（FSD E2E 实锚：publish v2→rejected:version_mismatch）。**裁文勘正=（三值语义分级）**：

| 条件 | 判定 |
|---|---|
| fetched.version **>** held.version | **升级面**：selfConsistent(fetched) 自洽即 apply（原子落盘+held 更新）——版本单调来源=OS publish 单调+1 保证 |
| fetched.version **==** held.version ∧ 双哈希全等 | 同版本同体=幂等 no-op（不重复落盘） |
| fetched.version == held.version ∧ 哈希异 | 拒载+告警（同版本异体=篡改/损坏面） |
| fetched.version **<** held.version | 拒载+告警（版本倒退/错序防回滚） |
| 不可达 | 不阻塞·保留现值（既有形） |

**实现形裁**：SinkConsumer 判定面加版本分级；verifySnapshot 保留为「同版本对表」工具（纯等值判定不掺版本语义——职责分离）。fail-closed 总基调不变（任何拒载=保留现值+告警不被清除）。
**白盒要求**：升级 v1→v2 applied／同版本同体 no-op／同版本异体拒／倒退拒／跳版 v1→v3 applied（拉取总是最新体，无需中间版本）五例。
**注**：本次=裁文工程语义勘正（非设计翻案）——真值源以本补裁为准（E2E 抓出的语义缺口=验收②价值实证，FSD 测试盲区自省如实记）。
