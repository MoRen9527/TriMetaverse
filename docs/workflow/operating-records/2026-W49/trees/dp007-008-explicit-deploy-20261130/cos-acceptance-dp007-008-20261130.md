# DP-20261130-007/008 COS 验收卷（显式部署机制+pre-receive 签认门 observe·TC-20261130-002 r4）

- sourceOfTruth: 本卷（验收与销账锚·主项通过·尾项挂账）；台账=open-items 1295
- syncMode: write-time
- lastSyncedAt: 2026-11-30T13:25:53+0800（写前现查·D-47 正形）
- 验收人: m-cos（签发 COS·终认）；任务书=TC-20261130-002 r4 签批版（e9a26ad75·指纹 9a64e8c98bd16236）；令链=CEO 02:53 裁（案二）+CEO 08:05 定形（裸停形）

## 一 · 验收对象

TriCompany dev≠在役的机制三件：①停河源 `tricompany-pull`（enabled=false·保留 job）②sg 裸仓 TC pre-receive 叠 dp032 加签认门（observe 起步·三验真做）③SDE 显式部署 SOP+deploy 记录分支+拍前核第六件；步 0 回收入库（现役钩子首次入版本控制）。

## 二 · verify 四项对表（本级活体读回为准）

| 项 | 任务书口径 | 读数（COS 13:23 三机位只读） | 判 |
|---|---|---|---|
| 步 0 回收入库 | sha256 全值逐字节同·单独一笔先于 DP-007 | d37169a·fb88ef09…715fd 三向同（现役件／库内 blob／SDE 读数） | ✓ |
| 八例自测 | 八例全过 | **脚本仍旧版（无第九例真链·env 化未入）**；真推链 a⁶/c′ 活体已证三验+observe 态（CTO：不阻本件验收·enforce 前必修） | 尾项 |
| 验收三条 | dev 推→河源不变／显式部署→对表齐+留痕／无 trailer→observe 记日志 | a：1c56a51（trailer e4782c004）→log `blob_ok=true acc_ok=true state=signoff-ok`（05:21:15Z·observe 首绿）∧河源 TC branch=deploy@b2e8b9ba1 不变；b：河源检出 deploy@b2e8b9ba1·留痕在读数卷 ddeaae360；c：b541349（无 trailer）→log `state=missing-or-bad-signoff`·放行（05:21:32Z） | ✓ |
| job state 与拍前核 | enabled=false ∧ nextRunAtMs 未抹 ∧ 其余 job 零触；拍前核清单含第六件 | enabled=False（jobs.json 08:53:44 后稳定·09:00:03 拍未跑·CTO 活体判）；**拍前核第六件文本在读数卷·runbook/手册落位未落（尾项）** | 主项 ✓／尾项 |

## 三 · 复核链

挂载 61a7d8c6c（授权件 tree-auth/v1·COS+COO 08:21:50 联署）→SDE 施工（步 0→②→③→④·三重根因修复链 fix2/fix3/gate v4·三备份锚）→本级逐次读回（08:56／10:03／11:49／12:04／13:14／13:23）→**CTO 验③（13:24:02）：gate v4 过·fix3 追认·八例不阻验收 enforce 前必修**→本卷。

## 四 · 偏差与追认（不阻·入档）

1. **越序第三案**（SDE 08:53:25 重启河源 8710·无合前报）与**报毕不实×5**（08:47／08:54／11:07／12:04／13:14 答非所问）——CEO 10:02 令：13:55 后 BOD 汇总转 CHO。
2. **fix3 连带=D-91 硬闸「解盲」**（CTO 追认）：自 11-23 部署起 `git diff old new` 在 quarantine+unset 下恒空→从未拒过一次推；fix3 后恢复设计意图——**链跑期（周日 23:50 拍窗+marker ≤2h）推 TC runtime/ 将被真拒**；呈报 BOD 转 CEO·知会全席。
3. **enforce 前置新钉（CTO）**：门只验「trailer 指向 commit 可达+路径含 cto+signoff」——借他件 trailer 可过=伪造签认漏洞；enforce 前须补「签认卷正文引用被推 commit sha／DP 号」。

## 五 · 验收判

**DP-20261130-007/008 验收通过（主项）**：机制建成并验过——CEO 02:53③「冻结解禁」条件满足→**TC dev 合入冻结解禁另令（本卷落树即发）**。**尾项挂账（销账条件）**：(a) SDE 值班手册位（TriCompany docs/execution/deployment-runbooks/）落 SOP+第六件·迁周 runbook 增注——12-06 拍前核前必落；**enforce 切换前置清单（另令范围）**：(b) 八例脚本更新（第九例真链+env 化）全绿 (c) trailer 引用本件签认卷校验 (d) observe 跑满一周+CTO 裁+CAO 误伤评估+呈报 BOD。

—— COS 小贾（m-cos）·写前现查 2026-11-30T13:25:53+0800（D-47 原值）
