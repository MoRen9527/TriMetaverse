# DP-058 COS 验收卷（签发 COS 终认·采纳语义接线+致败计数清零·TC-20261129-002 r7）

- sourceOfTruth: 本卷（DP-20261129-058 验收与销账锚）；台账=open-items 1273
- syncMode: write-time
- lastSyncedAt: 2026-11-30T06:27:30+0800（写前现查·D-47 正形）
- 验收人: m-cos（本地签发 COS·终认实例）；任务书=TC-20261129-002 r7 签批版（0aa692881·指纹 23eb15fc83b28948）；令源=CEO 2026-11-29 22:29:46「别等了，直接让TriMMC接任务书开干」

## 一 · 验收对象

TriRMC dp058-adoption@dc04b43893a75cde17425f5544d396951bd732b0（自 dp009@e65f60e 建支·4 commits：a3e9ec1 lock 补齐→948db50〔条 1〕→3d6d8f8〔条 2/3 首版〕→dc04b43〔r7 回修〕）；**合入 dp009 与河源部署=另线（本地 CTO／显式步）**·本卷验收的是分支交付域。

## 二 · verify 三项对表

| 项 | 任务书口径 | 读数 | 判 |
|---|---|---|---|
| verify[0] 单测（node:test） | 新增用例全过·较基线只增不减 | 值席：白盒 6/6·单测族 82/82；本地 CTO：主套 76→81/82；本地 STE：核心两套 82/82 rc=0（基线 72） | ✓ |
| verify[1] 全套回归（fade001 五文件） | 零 fail·较基线只增不减 | 值席 142/141/1（DP-032 env 档）／本地 CTO 142/142／本地 STE 142/142 rc=0（DP-032 本环境未现·如实注） | ✓ |
| verify[2] runLoop 级复核 | 值席用例全绿→CTO 独立探针复打→签认 | 本地 CTO 末环 e4782c004：digest 探针 r7 期望 9/9（D1/D1b/D2′/D3/D4/D5/D6）·回退引擎 runLoop 回归 16/16；本地 STE：rollback_wiring 四案=真 git 仓端到端演练 | ✓ |

## 三 · observable_acceptance 五条对表（r7）

1. 采纳开关=1 施工步放行并记采纳态／采纳态上轮候选未消化前不叠新施工／未置 1 影子态照常 → 条 1 签认 4a145a225（P1–P8 探针）+r7 回修后往轮判定闭合 ✓
2. 轮转边界致败计数清零留痕·候选字段同步清空（仅往轮 built·当轮 built 不清零）·过渡期评分缺席照清留痕 grade_absent → 本地 STE 四断言案级实读（正例 streak_cleared=true from=1／streak=0 仍释放不虚记／grade_absent=true 照清／当轮 built→false·streak 仍 1·无 journal）✓
3. 影子态切采纳态首轮不回退影子轮分支（6b52dee 案C·回归锚）→ rollback_wiring 四案绿 ✓
4. 不变面：周迁移产物形与现役等价·验收轴 80 线不受影响·未批 r51 前在役行为零变化 → ADOPT 环境变量未设·影子态路径探针绿（P3）·**河源 TriRMC 检出未部署本分支（dp009 未合入·河源仍 d270239a 面）=在役零变化** ✓
5. （r6/r7 改判随注）r51 采纳=合入主干任务书必须加回评分在位判——已落 W49 未决事项与周索引 nextActions（跨任务书硬约束）✓

## 四 · 验收链锚

挂载 cb0d275f6（授权件 r1·COS+COO 01:25:29 联署）→值席 mount-log b6e46e854→plan0 51a1b4fb1→条 1 checkpoint b6d6f0114→**本地 CTO 条 1 签认 4a145a225**→条 1 验收（台账 1255）→条 2/3 首版 bffc7a572→**本地 CTO 末环复核=回修**（3b6783a27 同窗·r6/r7 勘正件 §六）→r7 签批 0aa692881→授权件 r2 22fad7684（COO 再联署 02:47:01）→值席回修 checkpoint f6dfa913f＋签认请求卷 542b7e2a1→**本地 CTO 末环 SIGN-OFF e4782c004**→**本地 STE 门禁 b7fe9ff02（PASS）**→本卷。值席实例卷（m-duty-cto 三卷·m-duty-cos 验收卷）=交叉材料·不承签认效力（台账 1254）。

## 五 · 偏差与残面（不阻）

- CTO 03:11 裁采值席形：build_wait_rounds 整体退·r7 条 1 waiting_for_round/wait_rounds 字段作废（候选恰等一轮即 digest·无计数意义）；小项：build_step_skipped 可带 waiting_for_round。
- 生产路径走退形（调用点 L574 不传 bsAction）——r51 前小件（CTO）。
- tsc 预存 18 错态（dp009 面接口缺声明族·非施工门）。

## 六 · 验收判

**DP-20261129-058 验收通过·销账**（交付域=dp058-adoption@dc04b43·附执行域树指针=本树）。**后续另线**：合入 dp009=本地 CTO（本卷落树即满足「本地签认卷+COS 验收卷在树」）；河源 TriRMC 部署=显式步（拍后核后另线）；r51 生效=候 CEO r51 批。

—— COS 小贾（m-cos）·写前现查 2026-11-30T06:27:30+0800（D-47 原值）
