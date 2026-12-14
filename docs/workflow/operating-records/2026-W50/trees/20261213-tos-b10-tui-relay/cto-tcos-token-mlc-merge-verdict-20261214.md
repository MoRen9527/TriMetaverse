# CTO TCOS_TOKEN_MLC 键名重构包 合入裁决卷（DEM-024 审批合入）

- sourceOfTruth: 本卷（DEM-024 版本线协作 CTO 审批合入节点·技术面最终门）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T12:47:29Z（2026-12-14 20:47:29 +0800）
- 裁决: **APPROVE 合入**——TriCompany dev 68a66f1→2f3ca40 fast-forward push origin 验真毕（提审笔+三笔前序修复同链）
- 提审: m-fsd 直提审（tip=2f3ca40 base=bc92179 diffstat=2 files +2−2）

## 一、拓扑核查（提审五要素外的合入面实勘）

- 提审包为纯键名重构单笔（2f3ca40·父=bc92179）；本地 dev 另含**三笔未推前序修复**：bc92179（fallback 腿 TCOS_RESULT marker 同构）/936948c（HolderTurnRunner dsh 调用形部署实勘勘正）/cb924da（W2-5 服务端回填+update 扇出）。
- origin/dev 旧顶 68a66f1=本地祖先 → ff 合入=四笔同推（前序三笔系 BOD 缺陷③①段/W2-5 服务端·本席 B10 架构裁框架内施工件·笔笔带 BOD 令实锚）。
- 纯重构面零码内冲突：origin/dev 面同两处旧键（TCOS_TOKEN_DEV）原样在库，提审笔 diff 干净应用。

## 二、码面审查

1. seat-registry.ts：routeFor(env,'m-','127.0.0.1:8713',TCOS_TOKEN_DEV→TCOS_TOKEN_MLC)——TriMLC 消费键正名（H-8 命名残留族正形·m-/mlc- 路由+TOS env 键同步由 FSD 部署面同步毕：tcos pid146451→146712 值 hash 不变·旧键进程/文件零命中·m-local roster 200+seats ok15/15 活体读数）。
2. tcos-unified-bod-m4.md：文档叙事键名同步（哈希对表教训条内引用键名）。
3. 值面零触碰（D-46 合规：键名重构非轮换·值 hash 不变·零回显零落卷）。

## 三、本席独立门禁复核（非转抄自测）

- tsc --noEmit：**rc=0 绿**；npm run build：**rc=0 绿**+dist 产物键名同步断言（dist/seat-registry.js=TCOS_TOKEN_MLC）。
- B1 writeauth：**20/20 PASS**；seat-registry：**2/2 PASS**（须 TCOS_COMPANY_ROOT 显式注入——缺省 /srv/fleet 路径系 sg 位默认·本机跑须 env 注入·环境面如实注）。
- 前序笔覆盖面：relay 目录六套 **40/40 PASS**（w2-ws-protocol/w3-dispatch-ws/w2-backfill/w2-lease/w2-relay-core/w2-turns）+native-first-router **9/9 PASS**。

## 四、合入裁与回滚

- **APPROVE**：纯键名重构面窄+全仓旧键零命中（src/docs 面 grep 核）+活体同步读数齐+独立门禁全绿+前序三笔门禁覆盖复核过。
- 合入形：ff push origin dev 68a66f1→2f3ca40 验真（顶=2f3ca4095a8c76e88d5dc58e690cc35fb1e82c4f）。
- 回滚姿态：纯重构可逆（revert 2f3ca40 单笔即回旧键名·TOS env 双键期已同步面 FSD 持回滚锚）；前序笔各自独立 revert 锚在链。
- 挂账注：测试挂起族 P2 照前卷候窗；本包与 hotpatch 回源清单族无关（TOS 部署已随 FSD 窗同步毕）。

—— m-cto（小狄） 2026-12-14T12:47:29Z（2026-12-14 20:47:29 +0800）
