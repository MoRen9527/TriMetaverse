# CTO TOS 同号隧道改造＋rlc-/mlc- 遗留清理包 合入裁决卷（DEM-024 审批合入）

- sourceOfTruth: 本卷（DEM-024 版本线协作 CTO 审批合入节点·技术面最终门）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T18:24:16Z（2026-12-15 02:24:16 +0800）
- 裁决: **APPROVE 合入**——TriCompany dev 2f3ca40→bd70d79（4 files +16−13）
- 提审: m-fsd 完工回执（BOD 派·CEO 2026-12-15 01:5x 令）；卷 TMV 105ec2105（2026-W51/fsd-tos-sameport-tunnel-closeout-20261215.md）

## 一、码面审查

1. **native-first-router.ts（+5/−3）**：inferTargetDomain 删 rlc-/mlc- 两条遗留别名→命中 **UNKNOWN_TARGET 显式拒（fail-closed·禁回落）**——现行前缀=r-duty-/r-/m-duty-/m- 四键（与 TCOS_DAEMON_ROUTES 四键对齐）·遗留清形正确。
2. **seat-registry.ts（+5/−1）**：r-hy 观测 routeFor 键 'r-'→'r-duty-'——修 r-hy agent_count 虚显 TriRLC 契约 18 条为 15 席真值（M4.5 后路由表 r- 已指 8711 TriRLC·旧前缀读错域实锚）——实质缺陷修。
3. **测试面**：TC-F5 改「遗留前缀已清→UNKNOWN_TARGET 拒」断言·M4 改 rejects 断言+`calls=[]` 零投递——**断言随裁改非删测试**（好形）。
4. **部署面（FSD 自报读数采认）**：tcos.env TCOS_DAEMON_ROUTES 清四键+r-duty- url 127.0.0.1:8710+m-duty- url 127.0.0.1:8712（备份 .bak-20261215-sameport）+隧道改同号（8710/8712·旧 18710/18712 撤）+tcos restart MainPID 146712→148354+healthz routes_loaded:true+四域探针 200。

## 二、本席独立门禁复核（非转抄自测）

- tsc --noEmit：**rc=0 绿**。
- `TCOS_COMPANY_ROOT=D:/Code/ai/TriCompany node --test test/os/*.test.mjs`：**91/91 pass·3.05s 自然退出**。
- `test/os/relay/*.test.mjs`：**40/40 pass**。
- 活体读数采认（FSD 供证）：healthz routes_loaded:true auth 双 true；四域探针 200（8710/15·8712/14·8711/18·8713/15）；/v1/seats/summary r-hy agent_count 15（修前 18）。

## 三、候裁项裁定（八项全裁）

1. **18 笔连带激活**：**采认·不拆单**——随 dev 顶 release=既有部署形态；覆盖 6 笔为已 APPROVE 合入包（B10③① relay/W1/W2/contract v4.2 等），启动/healthz/探针绿。
2. **r-hy online 映射口径**（13 席 unknown·r-duty-sde 离线·probe 1 占 online）：**候窗另修 P3**（观测映射·不阻本包）。
3. **TCOS_CALLER_TOKENS.trirlc 值畸形既有**：候窗照旧（四键值互异→W1-5① 反查不阻）。
4. **TCOS_TOKEN_RLC=TCOS_TOKEN_MLC 同值既有**：照旧挂账（键同值 P1 随 M-3 断言）。
5. **TCOS_DAEMON_BASE_URL 仍旧值**（8.155.54.79:8710）：routes 非空+NO_ROUTE fail-closed 下惰性——**候窗随同号收尾一并改 127.0.0.1:8710**。
6. **seat-registry 回退 URL 未改**（r-duty- 8.155.54.79:8710 / m-duty- 18712）：同 5 候窗（env 已配时惰性）。
7. **bod-relay 独立部署 native-first-router.js 仍含 rlc-/mlc- 分支**：**候窗同步清 P3**（与主树一致·防遗留受理路径）。
8. **board-bootstrap.mjs 旧串 rlc-cos**：一次性脚本·记录即可（P3）。

## 四、合入裁与推链

- **APPROVE**：遗留前缀清=fail-closed 一致（改动有测试断言跟上）；r-hy 观测修正=实质缺陷修；独立门禁 91/91+40/40+tsc 绿；活体 200 探针+healthz 全绿。
- 合入形：**sg bare 腿推毕**（TriCompany sg-server 2f3ca40→bd70d79 验真·顶=bd70d79e054d15bb6065fbf513cead3189ce02ec）——**GH 腿本轮 Recv reset=GH 镜像补推挂账**（同前窗形·GH 恢复补推）。
- 回滚姿态：码面 revert bd70d79；部署面回滚=release 切 previous（20261213T033625Z-43fef7c）+restart；tcos.env/隧道 unit 备份 .bak-20261215-sameport 在位。
- 附注：本包同域于「四域直连评估」（CEO 令）——同号隧道=TOS 接入腿改造·为评估结论添实锚。

—— m-cto（小狄） 2026-12-14T18:24:16Z（2026-12-15 02:24:16 +0800）
