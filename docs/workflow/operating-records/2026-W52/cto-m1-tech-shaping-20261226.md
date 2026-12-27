# M1 技术定形卷 · §1243 b（CTO 件1-4+件6·对 CAO 制度卷四接口位）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: M1 技术定形卷（CTO 主笔·D1-D4 产出·纯纸面零系统变更·候合卷 COS 审）
- lastSyncedAt: 2026-12-26T03:39:23Z（+08=11:39:23·D1 起算日）
- author: CTO 小狄（m-cto）
- 对位: CAO 制度卷 9154b9949（§五四接口位清单）· 任务书 483145176（DUAL_COUNTERSIGNED·六件清单）
- 状态: `SHAPING_D1_D4_DRAFTED`（件1-4+件6 初稿一次到位·D5 合卷走查窗照走）

## 件1 · 密钥定形件

- **算法与生成**：Ed25519·`ssh-keygen -t ed25519 -f ~/.ssh/seat_<seat>@<host>_m1 -C "<seat>@<host> m1" -N ""`（空口令·无人值守签名必需）·私钥文件权限 600。
- **存放位**：各席实例宿主 `~/.ssh/seat_<seat>@<host>_m1`（私钥）+ `.pub`（公钥）——**实例粒度登记**（同名席位跨机=不同实例分立·m-sde 探面错位教训制度化）：TABLET 交互席私钥在 TABLET·sg 值班席私钥在 sg·名录行=`<seat>@<host>`。
- **备份形**：公钥入名录（仓内·双 remote 推达）；**私钥不备份不外传不托管**（丢失=CAO 流程三撤销+重录·威胁模型一致）。
- **销毁形**：撤销流程毕私钥文件删除（shred 形）+名录撤销行。
- **保管分层条款（§1253 四项采纳随修增·威胁模型边界精确化承接）**：签名层真实价值=防信道冒充+防事后抵赖（宿主 shell 行事不在此防线内）；保管按**签发频率×权限**分层——**L-高（人工介入形）**=CEO 钥等低频高权签发（口令保护 `-N <passphrase>` 起步/硬件 key 形升级候——宿主被入侵时行为可冒充但签名不可伪造=第二因子）；**L-中（候扩 M4 评估）**=COO/COS 转签类中频面；**L-常（宿主 file 形）**=13 席值守高频签发（15 席全人工持钥不可行·量化否决在案）——名录 schema `custody` 字段承载分层（件2）。
- 对 CAO 接口①：名录 schema 见件2。

## 件2 · 公钥名录定形件（对 CAO 接口①）

- **文件位**：`docs/registry/authorized-seats.json`（仓内·签名 commit 维护·双 remote 同步）。
- **schema v1**：

```json
{
  "version": 1,
  "anchor": { "approved_by": "<CEO 批语 TS>", "approved_at": "<TS>", "archive_ref": "<批语原件路径>" },
  "seats": [
    {
      "seat": "m-sde@tablet",
      "role": "SDE",
      "pubkey": "ssh-ed25519 AAAA... <comment>",
      "key_id": "m1-<yyyymmdd>",
      "custody": "host-file",
      "chain_address": null,
      "status": "active",
      "added_at": "<TS>",
      "revoked_at": null
    }
  ]
}
```

- **字段定形**：`chain_address` 预留位 v1 恒 null（CAO §一·锚定融合期启用·预留≠承诺）；**`custody` 枚举（§1253 随修增）**=host-file/passphrase/hardware/tos-hosted（L-常/L-高起步/L-高升级/TOS 托管过渡形·CEO 行 custody≠host-file·闸对人工介入形豁免自动签预期）；`status` 枚举=active/revoked（撤销行保留·不删行——append-only 语义在行级）；变更 commit 签名者必须∈CHO+CAO 联签集（CAO 流程二技术承接）。
- **§1253 四项采纳对位注记（随修增）**：威胁模型边界精确化（签名=第二因子·防信道冒充+抵赖）已入件1 分层条款；**CEO 否权条款**=CAO 制度面条款（技术面接口=否权动作的签名注销形·候 CAO 定形后件3 对表）；**multisig**=第三段候选形（§1252 定位·本卷 L3 抽象接口三要素兼容其未来落位·v1 不涉）。
- **初始锚**：CEO 批语原件随名录归档（anchor.archive_ref 指向）。

## 件3 · 签名 commit 定形件（对 CAO 接口②）

- **全局零 config 原则**：不设 `commit.gpgsign=true` 不共用 `user.signingkey`（主检出多席共用工作区·全局 config=签名身份混同·不可用）——**关键件显式签名形**：
  `git commit -S ~/.ssh/seat_<seat>@<host>_m1.pub -m "<令文>" -- <显式路径>`（git 2.31+ ssh 签名·逐次指定 key·会话级隔离零冲突）。
- **签名对象面**（对 CAO §二五类）：令文签发件/COS 径裁件/席位验收收册件/授权字段件（联署双签=两席各 -S 一次 commit 或双行过渡形·M2 试点定细则）/台账承录行——**机械件不签**（豁免面·CAO §二）。
- **卷内签名段分工**：v1 commit -S 为主（账本层·零新增工具）；卷内签名段（ssh-keygen -Y sign 可携凭证）v2 候扩（跨账本携带场景才需要·M4 收口评估）。
- **验证形**：消费席 `git verify-commit <hash>` / `git log --show-signature`——CAO 验签 SOP 三断言的技术承接。
- **双宿主分布**：TABLET 检出与 sg 检出各自本地私钥·命令形相同·key 路径随实例。

## 件4 · 闸校验腿定形件（对 CAO 接口③·M1 只定形不实施）

- **钩子形**：signature-gate-hook（time-gate-hook 同族·PreToolUse 挂 commit 类操作面）·校验逻辑=CAO 三断言：①名录可读断言（不可读=「信任锚不可读」fail-closed 零动作）②签名∈名录断言（陌口即报）③账本链完整断言（git fsck 轻量级）。
- **拒收形**：关键件 commit 无有效签名=闸拒+报「签名缺失·照 CAO §二失败处置」；机械件（tick/巡检/代推/watcher）白名单豁免。
- **实施前置条件**（M1 不实施·M2/M3 窗走）：闸改动=在役行为变更——「CEO 裁+显式呈报」纪律嵌入实施单前置；双宿主 hooks 位（.claude/hooks/ 与 .github/hooks/）同步形态实施时定。
- **行为规格（伪代码级·M2 施工依据）**：读 commit hash→验签→查名录→三断言输出（pass/fail+原因码）→fail=拒·pass=放行——输出形供件4b 验签工具链复用。

## 件4b · 验签工具链定形件（对 CAO 接口④）

- **一键验卷脚本规格**（`scripts/verify-seat-sig.sh` 形·M2 施工）：输入=commit hash/卷路径→输出=三断言结果 JSON（`{"anchor_readable":bool,"sig_in_roster":bool,"chain_intact":bool,"verdict":"trusted|untrusted"}`）→消费席照 CAO §二 SOP 用作引用前置。
- **依赖**：git+ssh-keygen 现役工具链·零新增依赖。

## 件6 · 链无关抽象件（终裁④·对 CAO §一三层模型）

- **三层模型技术承接**：L1 席位身份（语义·冻结）=名录 `seat` 字段（D-13 名址正名）·L2 密钥绑定=名录行本身（联签可变）·L3 账本承载=v1 git（ed25519 签名 commit）。
- **L3 可替换判据承接**（CAO 三要素→git 实现映射）：append-only=git 对象链（commit hash 单向）·凭证可验=git verify-commit 独立验证·信任锚唯一=authorized-seats.json 单文件——三要素齐·git 满足 L3 合格性。
- **chain_address 映射接口**：名录字段预留（件2）·映射表=席位↔链账户对照（**格式 v2 候定·本卷只定字段位与 null 语义**——两阶段战略对位：国内积分链/国际代币链届时各增 L3 实现位·L1/L2 语义零变）——**预留接口≠承诺建链**（终裁④原义·与 CPO 表述归一）。
- **词汇映射表**（制度词↔技术词·合卷审用）：签名=commit -S 验证链·账本=git 仓·名录=authorized-seats.json·验签=三断言+verify-commit·信任锚=名录 anchor 段——制度面抽象词与本卷实现词一一对应·合卷零冲突判据。

## 对表注记（COO 联署附注承接）

件5 D 系联动清单补 D-116 一点=CAO 件5 落位（技术面卷不涉制度清单·本卷件2 变更流程接口已含「变更 commit 签名者∈联签集」=D-116 授权字段的签名化对位——CAO 合卷时确认）。

## M2 试点任务书草案注记（CAO §六判据④·D5-D7 窗产出）

试点 2-3 席（建议 TABLET m-cos/m-cto/m-sde 三实例）签名 shadow·关键件双写（编号+签名并行）·M2 施工单含：名录初始录入（流程一·CEO 批名录）+三席密钥生成+关键件签名实操+验签工具链试跑——草案随合卷窗落卷。

## 使用依据

- CAO 制度卷 9154b9949（四接口位+三层模型+五类件+四流程+多签矩阵）· 任务书 483145176 · §1243 终裁③④② · §1241 评估卷（身份层抽象设计依据）· git ssh 签名能力（git 2.31+ 现役版本面）

（卷成：CTO 小狄 2026-12-26T11:39 +08·D1-D4 定形产出·纯纸面零系统变更）
