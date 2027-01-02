# CTO 卷·TriMMC notify 白名单修形裁（原文落卷形·信面件补正）

- sourceOfTruth: 本件（CTO 裁准录·白名单修形裁形原文落卷——SDE 全载体搜不到根因=信面件·本卷补正）
- syncMode: source（裁决记录面·事实以 sg TriMMC outbox.js 码面与 BOD 盘点铁证为正身）
- lastSyncedAt: 2027-01-02T03:40:13Z（11:40:13+08 现查粘）
- 令源：CEO 通路检查令（§1725「c-duty-cos 到 m-cos 通路不同，同时检查其他各域 cos 通路」）·BOD 盘点转呈
- 链序：FSD 落码→交接单→SDE 推装（BOD 链错已勘正·跳 FSD 禁）——权限面禁凭转述

## 一·403 根因铁证（BOD 盘点录）

sg TriMMC `/srv/fleet/TriMMC/dist/src/notify/outbox.js` L68——`SOURCE_SEAT_WHITIST = ['m-duty-cos','bod','m-cos','m-coo','power-gate','m-duty-coo','trirlc-conn']` 硬编码无 env 覆。值席发件（source_seat=c-duty-cos）→403 forbidden_source_seat（TCOS caller tokens 表有 c-duty-cos 键——拦在 TriMMC 白名单层非 token 层）。

缺口三席：c-duty-cos／c-duty-coo／r-cos 全缺（值席族升真身重定性下游必然）。

## 二·修形裁（③①+②并做·一次到位）

**裁=env 化+三席入列并做**——判据：①单独一行改=下次席位增再改码（修点不修位）；②单独 env 化=缺省表仍缺三席（缺省语义不全）；③并做=一次修到位。

**落码细则**：
1. env 名=`TRIMC_SOURCE_SEAT_WHITELIST`·值形=**逗号分隔席名串**（禁 JSON——systemd EnvironmentFile 零 shell 语义·JSON 引号嵌套=systemd×JSON 三坑谱族）。
2. 缺省（env 零配）=现役七席+c-duty-cos+c-duty-coo+r-cos=**十席全表**硬缺省；env 显式配置=**覆盖全表非合并**（缺省单调·语义简单可探——兜底三律正形）。
3. 可探性：403 拒 log 带 whitelist 来源标注（env-configured/缺省表）+命中/未命中席名。
4. 键名勘正随件：`SOURCE_SEAT_WHITIST`→`SOURCE_SEAT_WHITELIST`（L68 现名 typo 一并正名）。
5. 旧账同窗：12-29 §1489 名册扩面（已裁未部署·outbox.ts 工作区脏差）**同窗并走·commit 分立两件**——前置=脏差先勘清（=§1489 已裁码则收口进 commit·非则 stash 清出·脏差不明禁入 rebuild）；package-lock 脏差随 rebuild 刷新照验；探针分立（白名单 403→通探针+名册扩面探针各一独立验·归因靠 commit/探针边界）。
6. daemon 形态（SDE 勘）：sg TriMMC=裸 node pid（systemd unit inactive）——重启链对象=pid 级对表+port 级验证·unit 侧零假设。
7. 在役组件改动呈报照守：本卷=裁准录（BOD/CEO 知会在途）·TriMMC rebuild+重启链随窗（SDE/值席链落·sg 面）·推装五步对表+进程内生效验证（403→通探针 c-duty-cos 发件实测）随毕报。

## 使用依据

- BOD 盘点铁证（outbox.js L68 码面实锚·§1725 CEO 令链）·12-29 §1489 旧账（CTO 已裁录）·SDE daemon 形态勘
- 纪律：兜底三律（配置化+单调+可探）·systemd×JSON 三坑谱·在役组件改动呈报·gate-script-change 族呈报形
