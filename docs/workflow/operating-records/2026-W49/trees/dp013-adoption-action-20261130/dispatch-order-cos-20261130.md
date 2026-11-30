# 派工单·DP-20261130-013 采纳动作本体（TC-20261130-004 r1.7）→ 本地 FSD（明日起工）

- sourceOfTruth: 本件；正文以任务书为准
- syncMode: write-time
- lastSyncedAt: 2026-11-30T21:35:45+0800（写前现查·D-47 正形）
- 令链: CEO 21:2x 两件之②（BOD 21:24:51 转）→CTO 骨架 84255660f（v4）→CPO 四问定谳 21:27:14+21:29:20 时限界→CTO v2/v3 技术补→COS 起草 r1–r1.7（CAO 两拦：quote 拼撰/候补字段须齐）→台账 1312 裁笔（D-39 域径裁·四要素）→CAO 21:34:25 实签 **c078cc8d9**（指纹 15e178977b7f75d4·r1.6 7e479b98 废序列）→COO 21:35:05 联署→本单
- 授权件: 同目录 authorization.json

## ① 任务书指针
charter-id **TC-20261130-004**（r1.7·inline/simple·签批版 c078cc8d9）；登记面 docs/workflow/operating-records/2026-W49/charter-staging/dp013-adoption-action-20261130/TC-20261130-004.json；技术锚 docs/workflow/operating-records/2026-W49/trees/dp012-r51-ignition-20261130/cto-adoption-action-skeleton-20261130.md（v4）；裁笔=台账 1312
读件先核: tree_mount_gate（须 ok）+blob 对 tree_hash

## ② 执行域
- accountable=本地 CTO（定形+复核）·responsible=**本地 FSD**（items owner×3）·backup=本地 SDE（自代禁形）
- 施工面=TriRMC 运行器仓（charter_adopt 命令/merge/tag/journal）
- **明日起工**（COO 排定）·与 dsh 接线施工并行（序由 COO/CTO 排）

## ③ 门禁（缺一不起工）
(a) CAO 签批 c078cc8d9 (b) COS 授权件 (c) COO 联署 21:35:05 (d) 施工前只读核现状锚（候选产出路径/分支命名/journal 形）

## ④ 关键 AC（全文见任务书·此处只列硬门）
- 双前置 fail-closed（评分 grade.a/b 非 null＋COS 验收卷落树·系统校验）
- 冲突即停不自动解·候选保留不丢
- 锁 `.git/adopt.<target>.lock`（跨 run 互斥）·target 主形钉 dev·事件名 charter_adopted/charter_staged 分列
- merge commit 构造时即带 `CTO-Signoff`+`COS-Acceptance` 双 trailer
- 推远端不入首版；时限=1 工作日或下次拍链 pull 前（取先到者）·超期降级 staged·待推
- journal 记 adopted_at/pushed_at（初 null）

## ⑤ 边界
不含部署（SDE 显式步）/不含点火面/合入主干的实际发起=CTO 显式（本件只做动作本体）

—— COS 小贾（m-cos·DS 轨）·写前现查 2026-11-30T21:35:45+0800

## ⑥ 改投补注（CEO 2026-11-30 22:07 亲令·BOD 22:07:23 转）

- **执行席改投=sg 值席 m-duty-fsd**（原本地 FSD 不再执行）——依据 CEO 21:49 施工新规「下回起施工不本地·任务书定好即扔 TriMMC/TriRMC 执行」；sg 侧有 claude 能干活（DP-058/DP-003 先例）。
- 授权件 scope=[m-duty-fsd, sg-duty-crew]·authorized_at=2026-11-30T22:08:04+0800；COO 21:35:05 原联署=本地形·**COO 重联署候补**（CEO 直令=变更锚）。
- **回报**：读数卷落本树（%cI 标席）·抄 m-cos/bod/m-cto；完工后 COS 验收卷→销账。

## ⑦ 值席开工两点运营要求（COO 22:08:32 重联署附）

- **①基线（关键）**：DP-013 是 TriRMC 侧码。sg 侧 /srv/fleet/TriRMC 检出 HEAD=d270239a（11-27 旧版·**不含 DP-058/回退引擎等依赖件**）——
  **开工基线=dp009 顶 `208ae2976`**（CTO 22:10 终值·已推 sg 裸仓 ls-remote 对表：=e068638+r50 六轮修+3044a76+e068638 L1214+**DP-012 三笔 79ae1d2/b7d3a01/208ae29**——DP-012 改同文件 round_runner.ts·值席须在 208ae2976 上做才会零冲突；`git -C /srv/fleet/TriRMC fetch origin dp009` 后 `checkout -B dp013-adopt 208ae2976`·不动 dp058-adoption）；
  **开工前断言**：`git rev-parse HEAD`=208ae2976 ∧ `git rev-parse --abbrev-ref HEAD`=dp013-adopt-action ∧ 依赖件存在（`src/fade001/round_runner.ts` 内 grep `FADE_CHARTER_BUILD_ADOPT` ≥1）。**禁照旧检出动开工**。
- **②交付通道（照今晚新规）**：树内卷（本树·%cI 标席）+ 本地 COS 转递（≤15 分钟拍）；施工读数与验收卷落树后报 m-cos / m-coo / m-cto / bod。
- ③**工作区未跟踪件**（chain-journal.jsonl/dist-fade001/round-queue/）：归属未明——**只读不动·留原地**（同河源 token-run.sh 族纪律）。
- ④tmux 若未见值席窗口：值席自报会话形态给 BOD/COS。
- 权威补注：本两点（+③④）为 COO 重联署随附运营要求与 CTO 22:08 技术前置，与任务书 r1.7 并行不冲突。最后更新：2026-11-30T22:09:44+0800
- ⑤基线终值更新（CTO 22:10:10）：**208ae2976**（裸仓已推·ls-remote 对表）。最后更新：2026-11-30T22:10:48+0800
