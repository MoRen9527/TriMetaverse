# B6 部署段 deploy report（BOD 裁改派 FSD 直派·tri-deploy 定稿形首实战）

- tree: 20261213-tos-b6-fabric-security
- author: FSD 小全（m-fsd·BOD 裁改派直派）
- date: 2026-12-13T03:40:57Z（收卷时点现查原值）
- 施工面谱: 线 1=B6-1 install 窗（本机 keeper 切新件）·线 2=B6-2/B6-3 TOS 8708 活体化（TC 43fef7c·J8 九步首实战）

## 线 1 · B6-1 install 窗（本机 keeper 切新件）

| 步 | 动作 | 读数 | 判定 |
|---|---|---|---|
| install | scripts/ops/install-rlc-mlc-wake-tunnel-keeper.ps1（Register -Force·minute/5+onlogon+电池豁免） | **INSTALL_OK** | ✅ |
| 换件 | 旧双实例（3372/15952）kill→Start-ScheduledTask 立即触发 | 新 keeper **pid=15068**（log keeper start 03:33:03Z）·alive (ssh=up daemon=200) | ✅ |
| ALERT 门活体化演习 | kill ssh（11868/6552）→75s 窗 | **代码面在役实锚**（install 后 ps1=f7e603a 版·ALERT 段 L38-39 在役）·**触发面=竞速掩盖**（TriMLC-Watchdog 树 ssh 20556 11:33:32Z 外部自愈先至——ALERT 行未取得·竞速掩盖如实注·不竞速再发防扰他面隧道） | ✅（代码面+竞速注） |

## 线 2 · B6-2/B6-3 TOS 8708 活体化（J8 九步首实战·TC 43fef7c）

| 步 | 动作 | 读数 | 判定 |
|---|---|---|---|
| 1 | push TOS bare + 顶对表 | b72b833..43fef7c·**43fef7c95** 对表 ✓ | ✅ |
| 2 | archive 导出 | staging=/srv/deploy/staging/20261213T033625Z（**mkdir TriCompany 层修一发**——tar -C 目标目录先建注） | ✅ |
| 3 | deps 毕面复用 | package.json diff=0 vs b72b833→**reuse-prev**（node_modules+TriModel 顶实体化+agent-core 内 nm 全 cp） | ✅ |
| 4 | build+face 断言 | 两段 build 静默零错·face 五件（server/board-store/dispatch-journal/task-supervisor/trilc-executor）全 ok·**B6_BUILD_OK** | ✅ |
| 5 | RELEASE.json | valid-json·sha 43fef7c95af9+files_sha16 三件+build_identity+批次注（build git_commit=unknown=archive 形·RELEASE sha=身份锚照 B5 形） | ✅ |
| 6 | 封存 | **单层仓根形对齐修一发**（mv $STG/TriCompany $REL——前批 b72b833 单层形勘定对齐·archive -C 双层差注）·a-w 封存 | ✅ |
| 7 | 原子切 | previous←b72b833·**current→20261213T033625Z-43fef7c** | ✅ |
| 8 | 生效三读数 | **MainPID=51348**（38332→51348）·**CWD=新 release 对表** ✓·healthz ok=true auth 双 true（build git_commit=unknown=archive 形注）·**缺省落点扫描 data/=零** ✓·**EF 三键族=3** ✓ | ✅ |
| 9 | deploy.log | JSONL 追加（prev=b72b833·审计链连续） | ✅ |

## 值面探针（healthz 200=公开面勿混判·B6-5 勘正口径照）

| 探针 | 读数 | 判定 |
|---|---|---|
| no-token 写面 401 四探 | config/snapshot→401·audit→401·config/publish→401·**bod/notify→401** | ✅ **B6-2 闭合活体化** |
| **G-a 门读数**（S6 三证①②③前半） | bod/notify 对 caller trirlc→**200 routed_to=bod**+journal **bod_notify=1 条**（/var/lib/tri/tricompany/dispatch-journal.jsonl·msg_id=b6-deploy-probe-1·from_caller=trirlc 03:37:51Z） | ✅ **G-a 入口活体化** |
| healthz 200 注 | no-auth 200=公开面 by design（**非闭合证**——勿混判照 B6-5 勘正口径） | ✅（注形） |

## 教训照守（tri-deploy 定稿后两笔）

- **教训①完整运行形**：deps 毕面复用全量（node_modules+TriModel 顶实体化+agent-core 内 nm）——零 install 零缺包
- **教训②package.json 真源勘验**：deps diff=0 判毕面复用（勘验对象=package.json diff 非猜测面）

## 定稿形修正注（J8 首实战两处微修·候定稿卷勘正）

1. archive 目标目录先建（mkdir $STG/TriCompany——tar -C 目标前置）
2. mv 单层形（$STG/TriCompany $REL——前批仓根直形对齐·archive -C 双层差勘定）

## 回滚锚

- release 层：previous=b72b833（readlink 对表·一键回切）
- unit 层：drop-in current 面照旧

—— 小全（FSD·m-fsd·B6 部署段毕·BOD 主测窗候）
