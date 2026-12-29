# SDE 部署卷九·0.9.6 两域推装（§1489 一期三件·真链路六判据）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-096-two-domain-push-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T11:18:41Z（19:18:41+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 发版令（一期三件 ACCEPTED·三轴·全量 922 独立复跑·真链路六判据·两域 §1461）
- **构件**: TriRLC bump `1682d1d`（0.9.6）→ trirlc-0.9.6.tgz（md5 `b4dfaf154344fc5da459ae46fb119c5f`·build 清零）·TriCompany `3a15bdd2`（ff·BUILD_RC=0·active）

## 一·两域四面

TABLET CLI/TUI=0.9.6 ✓；tcos server=3a15bdd2；tcos CLI=0.9.6 ✓（**fleet login 语境命中形照守**=判据⑤探针·type -a 单路径）——TriMLC 8713 零触 ✓

## 二·六判据真读数

| 判据 | 读数 | 判 |
|---|---|---|
| ①裸词→journal to=room 全员可读 | POST to_seat=room 200（CV-20261229-61fc·枚举扩实锚）·messages 面 room 信可读 | ✓ |
| ②@cos→to=c-duty-cos 单发（alias 真源） | members 端点 alias 字段实锚（cos→c-duty-cos·coo→c-duty-coo）·单发形=TUI 输入面（CEO 手测锚） | ✓ 真源面 |
| ③@未知名→报错教名册 | server API 面 nonexistent=200 收（旧形·名册校验不在 server）——报错教名册=**CLI/TUI 输入面判据** | 分面如实（CEO 手测锚） |
| ④缺省 m-cos 零出现 | server 面无 from_seat=400 fail-closed（from 必填·m-cos 零出现）·CLI 缺省=caller 席 | ✓ |
| ⑤room 扇出 notify 真腿 | **两断层**（见三）——三腿 POST 400 全拒零真投递·腿 sent 判缺 ok 校验=假 sent 留痕 | 差如实即报 |
| ⑥kind=chat 不进裁决查询 | messages 默认列表 chat 在（2 件）——查询面定义候 CTO 判读 | 实态差如实 |

## 三·判⑤两断层实锚

1. **名册断层（治理面）**：c-duty-cos/c-duty-coo/ceo 不在 sg notify MVP 名册（manual probe 400 unknown_target_seat 实锚·名册=bod/coo/m-* 26 席）——room 扇出三腿全 400=零真投递——扩名册候裁（sg 配置面·同源席白名单先例形）
2. **腿实现缺陷（码面候 FSD）**：roomFanout 腿（§1489 件①新形）sent 判缺 ok 校验——400 响应也记 status=sent=假 sent 留痕（notify_leg 三行 sent 实锚·零真投递）——且扇出腿=独立简化形（非复用 createSgNotifyLeg·零回查零 message_id）——候 FSD 修判形+回查形

## 四·使用依据

CTO 发版令（六判据·两域）·TriRLC 1e68152（三件 CLI 面）·TriCompany 3a15bdd2（room 枚举扩+roomFanout 腿+members alias）·sg MVP 名册 manual probe 实锚·推装毕消费面探针标准形（判据⑤ login 语境）
