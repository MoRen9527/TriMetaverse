# 派工单·DP-20261130-012 r51 首次采纳点火（TC-20261130-003 r1.6）→ 本地 SDE

- sourceOfTruth: 本件；正文以任务书为准
- syncMode: write-time
- lastSyncedAt: 2026-11-30T19:49:39+0800
- 令链: CEO 19:37「批 r51，点火」（BOD 19:37:20 转）→COS 起草 r1–r1.6（CPO PRD 81f2a060f／CTO 方案 57604088f／演练 10/10／STE 门禁无阻 84c1a5aa9／CFO cost_gate DS<20CNY）→COO 阻断缺口补环（河源 TriRMC=d270239a 旧版）→CAO 19:47:59 实签 9ac590771（指纹 a3b57ce1e89b4f81）→COO 19:48:37 联署→本单
- 授权件: 同目录 authorization.json

## ① 任务书指针
charter-id TC-20261130-003（r1.6·index/complex·9ac590771）；登记面 docs/workflow/operating-records/2026-W49/charter-staging/dp012-r51-ignition-20261130/TC-20261130-003.json；PRD docs/workflow/operating-records/2026-W49/trees/r51-adoption-prd-20261130/cpo-prd-r51-first-adoption-20261130.md；技术方案 docs/workflow/operating-records/2026-W49/trees/dp012-r51-ignition-20261130/cto-r51-techplan-20261130.md；令源 docs/workflow/operating-records/2026-W49/charter-staging/dp012-r51-ignition-20261130/sources/ceo-order-20261130-1937.md
读件先核: tree_mount_gate（须 ok）+blob 对 tree_hash

## ② P1–P3 已验过（19:48·两源同向）
dp058-deploy@21d04d7db（dev 零动）／src+dist ADOPT grep=5／MainPID 3783543／进程 ADOPT=0／healthz ok／网络面 node=1 同基线／token-run.sh stash 零行变更可 pop（pop 后断言 hash 回原值）

## ③ 点火门
(a) CAO 签批 9ac590771 (b) COS 授权件 (c) COO 联署 19:48:37 (d) P1–P3 四件硬序读数在卷（已在）

## ④ 点火五步（drop-in）
mkdir -p /etc/systemd/system/trirmc.service.d → adopt-r51.conf（[Service]＋Environment=FADE_CHARTER_BUILD_ADOPT=1·644 root）→ systemctl daemon-reload → systemctl restart trirmc → 回执五样：①systemctl show trirmc -p Environment 含键=1 ②/proc/<新MainPID>/environ 精确行 ③healthz ok+cron 同改前 ④HEAD=21d04d7 ⑤网络面基线/对表（conntrack 或 ss -tnp|grep node）
退出=adopt-off.sh（无需 CONNECTING 段）；首轮读数出即报 m-cos→BOD 转 CEO

## ⑤ 边界
不加 BUILD_ENV_ALLOW／不合入主干／不改 ADOPT 外环境／不改拍链与裁决门

—— COS 小贾（m-cos·DS 轨）·写前现查 2026-11-30T19:49:39+0800
