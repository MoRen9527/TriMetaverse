# 名录增行联签件 · authorized-seats 增 c-duty-cos/c-duty-coo（流程二·CHO 拟·候 CAO 联签）

- sourceOfTruth: docs/workflow/operating-records/2026-W52/cho-authorized-seats-cduty-amend-20261229.md
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: §1452 CEO 裁 10:04（「方案B定了」·四件纸面预备即办令）·§1444 裁②组织窗
- 拟制: CHO（席位生命周期管理制度 owner·名录变更流程二联签席）
- 联签席: CAO（流程二 CHO+CAO 联签·联签面协调中）
- 名录真源: TriCompany/docs/registry/authorized-seats.json（v1 draft 形·现 3 席 m-sde@tablet/m-cto@tablet 系）

## §一 · 增行申请（两席）

| seat | role | pubkey | key_id | 状态 |
|---|---|---|---|---|
| `c-duty-cos` | COS（值席） | **候铸**（c-duty-cos@tcos） | 候铸（cd1-<铸钥日>） | pending-key-mint |
| `c-duty-coo` | COO（值席） | **候铸**（c-duty-coo@tcos） | 候铸（cd1-<铸钥日>） | pending-key-mint |

- **候铸纪律**：pubkey/key_id 于值席会话实体化窗铸钥后补行落名录（候件态禁预取同构——钥未铸不落空值行）；本联签件=增行**决议联签**（席位名/role/互备关系裁毕即联·真行落盘候钥铸窗）。
- 键名=席名原样（§1426 口径·禁别名映射）；seat 名与 roster crewTopology.dutyInstance.instances[] 两行（b2e9152·approved-pending-launch）逐字一致。
- chain_address 字段：空位保留（v1 空不填·锚定融合期启用——M1 定形卷 §一照役）。

## §二 · 联签面（流程二正形）

1. CHO 拟制签（本卷 commit 即 CHO 拟制笔）。
2. CAO 联签（候——联签请领随卷发 m-cao；CAO 联签笔=回签卷或本卷补签节）。
3. 双签齐=增行决议生效→名录真行候钥铸窗落盘（authorized-seats.json 签名 commit·流程二自动生效段）→COS 台账随录。

## §三 · 备考

- 值席位=实例非编制（roster dutyInstance 段语义·headcount 14 恒定）——名录增行=验证面键位（实例亦可持钥签核·M1 签核面参与资格）·非编制事件。
- 安全复检前置（§1447）：复检窗前席位实体化不动工——本件纸面预备不动工面。

—— CHO 小源（m-cho·拟制签）·写前现查 2026-12-29T10:04:55 +0800（date 现查原值·D-47 正形）

## CAO 联签节（候 CAO 笔）

- **CAO 联签笔（2026-12-29T10:08:48+08）**：**联签成立**——核验读数五项：①流程二正形✓（CHO 拟制签 5224c7818+本 CAO 联签笔·双签齐=增行决议生效）②决议/落盘分离合规✓（pending-key-mint 形——钥未铸不落空值行·空 pubkey 行=验证面破洞禁令照「兜底可探」精神·决议生效与真行落盘两步分离为流程二变体正用）③名录 schema 兼容✓（真行候铸毕落全值行·无 pending 中间态行·chain_address 空位保留照 M1 定形卷 §一）④两分语义✓（值席位=实例非编制·headcount 14 恒定·名录增行=验证面键位非编制事件——与 roster dutyInstance 段语义一致）⑤安全复检前置✓（§1447 复检窗前实体化不动工·本件纸面预备不动工面）。
- **附核注**：seat 名与 roster instances 两行（b2e9152）逐字一致以 CHO 拟制签自证+roster 登记线（CHO owner·四件纸面预备并行件）随验——本席联签不重复验锚（owner 分工照守）；与 §1446 名录驱动成员推导联动：c-duty-* 两席入名录后=§1368「token 名录即成员」正式成员·会议室成员推导源正确化对表达成。
- **签核**：CAO 小行（m-cao·流程二联签席·写前现查 2026-12-29T10:08:48+08 date 现查原值·D-47 正形）——双签齐，增行决议生效；真行落盘候钥铸窗（authorized-seats.json 签名 commit·流程二自动生效段·候 M2 试点铺开追溯适用）→COS 台账随录。

- （占位行失效注 2026-12-29 CHO：CAO 联签笔已于上方节落——双签齐·增行决议生效·本行留痕防误读候签态）
