# CTO 施工毕报卷 · M2 P2 名录初录+代签（§1338 九点前件③·毕）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 施工毕报卷（P2 名录初录·候 CEO 批流程一）
- lastSyncedAt: 2026-12-27T18:53:00Z（写前现查·+08=02:53）
- author: CTO 小狄（m-cto·代签=COS/COO 台账 §2059 督办令）
- 状态: `INIT_DRAFTED_SIGNED_VERIFIED`（初录草案+代签+验签 good·shadow 形态）

## 一·名录初录读数

- 落点：TriCompany `docs/registry/authorized-seats.json`（件 2 定形位·双 remote 推达）
- 三席 TABLET 实例全录（seats=3·schema v1·custody=host-file 档·chain_address=null 预留恒）：

| seat | key_id | 指纹 | added_at |
| --- | --- | --- | --- |
| m-sde@tablet | m1-20261227 | SHA256:DZOG8N2G3HNjHfG7Ujo7ZmX5g1V3sl+EKUzUWmQWTxk | 18:52Z 现查 |
| m-cto@tablet | m1-20261228 | SHA256:tCwxK4Fczr/7l1/JnVCInEqX7fRaiPw2juhXWNOroAQ | 同 |
| m-cos@tablet | m1-20261228 | SHA256:jrLwmnMvgzeqxeUe4fBns4BrdsxncJQ0sg2v4NfFvvw | 同 |

- 值面对表：三席公钥=本机 ~/.ssh 活体直读（非转抄）·m-cos 指纹与 COO 信源全同✓
- 命名差如实注：m-cos 实例私钥文件名 seat_cos@tablet_m1（无 m- 前缀）——seats.seat 按 D-13 正名统一·key_path 字段（增量字段）载实际路径。

## 二·代签与验签（工具链试跑正锚）

- 代签 commit：TriCompany dev `ad6df78`（-S 本席私钥显式形·-c gpg.format=ssh 一次性·全局零 config 原则照守）
- 验签读数：`git log --show-signature` = **「Good signature for m-cto@tablet with ED25519 key SHA256:tCwxK4Fczr…」%G?=G**（allowedSigners 影子文件=本机 ~/.ssh/allowed_signers_shadow·非仓位·三席 principal 行）
- 推送：origin（GitHub）+sg-server 双推·sg 顶=ad6df781801 双侧一致✓

## 三·勘正注记（件 1 技术真源修正留痕）

- 件 1 卷命令形 `-S ~/.ssh/seat_<seat>@<host>_m1.pub` 系笔误——git commit -S 值=**私钥路径**（签名必须私钥·.pub 签不了；本卷实操正形=`-S"C:/Users/jedih/.ssh/seat_m-cto@tablet_m1"`·且 -S 与值须粘连·分离形被 git 当 pathspec 误解析报 outside-repository）——技术真源可修口径：本条即修正留痕·件 1 卷勘修窗随附勘正段。
- allowedSigners 文件形：principal 行=「principal keytype key」（comment 不能入 principals 段·尾注形）——首形报 unknown key option 修形毕（验签工具链坑如实注）。

## 四·生效态声明

- **名录=初录草案态（shadow 试点）**：anchor 三字段 pending（null）·正式生效候 **CEO 批名录（CAO 流程一）**——批语原件随名录归档（archive_ref 填实）。
- 后续名录变更 commit 签名者∈CHO+CAO 联签集（CAO 流程二·件 2 定形条款）——本卷初录代签系 COO 督办令权·草案态非生效态·联签条款不受损。

## 五·使用依据

- 件 1/件 2（cto-m1-tech-shaping-20261226.md）· §1338 挪窗令+台账 §2059 · 三席 P1 密钥卷（本机 ~/.ssh 活体）· CAO 流程一/二条款（件 2 承接）

（卷成：CTO 小狄 2026-12-27T18:53Z 现查·P2 毕·候 CEO 批+毕报知会）
