# THC 标准安装器正式任务书（COO 排工形·基于 COS 草案拆树）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/coo-thc-installer-task-charter-20261224.md
- syncMode: 正式任务书（CEO 开工批已过·候 COS 联署授权落卷）
- lastSyncedAt: 2026-12-24T01:49:47Z（+08=09:49·date 现查原值）
- 令源: CEO 2026-12-24 09:47 开工令（§1160 THC 标准安装器·不计 055 直接 IPD minimal·**开工批语义=D-116 批门已过**）；COS 草案 2026-W52/cos-thc-installer-task-charter-draft-20261224.md（208943e76）
- 路径定性: IPD minimal·目标=THC 标准安装包 installer 完整安装步骤链

## 一 · 树结构（两批·可先行/候裁分批·依赖即门槛）

### 先行批·检查测试族（无候裁依赖·即起）

| 件 | 内容 | 执行 | 依赖 |
|---|---|---|---|
| I1 | 前置检查（安装环境前置条件检测） | FSD（安装器码面） | 无·即起 |
| I3 | 连通测试（TOS 连通性测试环节） | FSD | 无·即起 |
| I5 | openssh 检查（openssh 可用性检测环节） | FSD | 无·即起 |

- 三件=installer 检查测试族·一步链内同窗施工（同卷开发·分件毕报）。

### 候裁批·随 CTO 裁达补派

| 件 | 内容 | 候裁点（COS 草案三候定形面） |
|---|---|---|
| I2 | TOS 映射 | 候 CTO 裁①：TOS IP 来源 |
| I4 | 密钥对+公钥发 TOS | 候 CTO 裁②：公钥上送接收面 |
| I6 | 同窗项（keeper/隧道/node） | 候 CTO 裁③：keeper Linux 形纳入 |

- 三件随 CTO 裁达即补派（依赖即门槛·裁达即开跑）。

## 二 · 硬性约束与验收锚（照草案承录）

- **分离原则（硬性约束）**：控制面/业务面分离·域启用运行时选——安装链设计全程照守。
- **效果锚**：只装 THC=TOS 可见此机（最小效果断言）。
- **验收锚**（草案 §四）：fresh 机一次通+效果锚实锚。
- 候裁三面如实标注（①TOS IP 来源②公钥上送接收面③keeper Linux 形纳入）——候 CTO 裁·候件不预排。

## 三 · 门禁与授权

- **CEO 开工批已过**（D-116 批门已过语义·COS 真源核查毕）——树开工合法。
- **任务树 COS 授权字段随本任务书落**——拆树毕找 COS 联署授权（授权域=两批树）。
- 执行=FSD（installer 码面·bash/脚本族）——毕报双腿照役·收口链 DEM-024（PM 监督→FSD 提审→CTO 审批合入→COS 收口关销账）。

## 四 · 卷链

- COS 草案：2026-W52/cos-thc-installer-task-charter-draft-20261224.md（208943e76）
- 令文真源：§1160（CEO 09:47 开工令）
- 状态：正式任务书（开工批已过·候 COS 联署授权）·先行批即起·候裁批随裁补派
