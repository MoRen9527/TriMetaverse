# N6 A-N6 三锚真跑读数卷（真会话窗·CEO 定序①批·FSD 施工·原值全录·负路径如实档）

- 执行: r-duty-fsd；令面=N6 真跑三锚即冲令（CEO 21:29 定序①·M-SG 第一优先·API+会话消耗窗本序批授权）
- 交付锚: TriRMC scripts/n6-real-anchors.ts（真跑 runner·工作区面）+SDK 0.3.337 锁版（d95fee7 装承）
- 现查: **2026-12-10（真跑窗实时·读数原值零缓存）**（D-47）
- 真跑面: sg 本机（M-SG Claude Code 在役·claude 2.1.227+SDK 0.3.337 锁版·真会话消耗窗批授权）

## 锚①前置 · CLI headless 造真会话（暗号登记）

- 命令：`claude -p "登记暗号：TMV-7742。只回答 OK 两个字母。" --output-format json`（cwd=临时工作区·transcript 底座落 ~/.claude/projects 形）
- 读数原值：`rc=0 · session_id=c4365ea0-00df-455a-a019-c488e8e7d00d · 暗号登记应答 ok`

## 锚① · 切换席会话 id 不变 → **负路径如实档（设计对表差·判读归 CTO）**

- 命令：SDK `query({resume:<sid>, options:{maxTurns:2, cwd:WORK}, prompt:"复述暗号原词…"})`（SDK 0.3.337 锁版）
- 读数原值：`cli_sid=c4365ea0-00df-455a-a019-c488e8e7d00d · sdk_sid=a4c48fd5-80a4-4856-b065-d4aa985e4675 · unchanged=false`
- **实锚**：SDK 0.3.337 `query({resume})` 形=**fork 新 session id**（同 transcript 底座延续·非字面同 id）——statemap §一「session id 不变（§一.b/d 实证）」设计假设与 SDK 0.3.337 实际形存在**对表差**（CTO §一 实测底账形=CLI 同 uuid 重入面·SDK resume 面=0.3.x fork 形·如实档判读权归 CTO：锚①语义=字面 id 同值 vs 底座连续等价——**候 CTO 裁**）

## 锚② · 暗号重入全对 ✓

- 读数原值：SDK resume 后暗号问句→`reply="TMV-7742" · passed=true`——**跨形重入全对**（CLI 造/SDK 续·transcript 底座连续实证·CTO 卷 §一 同法）

## 锚③ · 可回退演练一例 ✓（SDK→dsh 切回·上下文连续）

- 命令：`claude -p "复述本会话登记的暗号原词…" --resume c4365ea0-… --output-format json`
- 读数原值：`rc=0 · reply="TMV-7742" · passphrase_answered=true · ok=true`——**SDK→dsh 切回·暗号答出=上下文连续实证**（§4.3 回退面·反向互操作同底座）

## verdict · 负路径如实档（读数卷原值形）

- 锚② ✓＋锚③ ✓（暗号重入全对+可回退演练=跨形上下文连续双实证）
- 锚① 字面 id 不变=**SDK 0.3.337 fork 形差负路径档**（底座连续语义面=暗号/回退双过实证）——statemap 对表差判读权归 CTO（候裁：锚①语义修正形 or SDK 版本勘验窗）

## 使用依据

N6 真跑三锚即冲令（CEO 定序①·消耗窗本序批）+statemap 设计件 §4.2/§4.3/§一+scripts/n6-real-anchors.ts 原值 stdout+SDK 0.3.337 锁版面

—— r-duty-fsd（m-duty-fsd sg）·读数卷落树毕报值席汇录**即转 BOD**（时间敏感面）
