# W1 收口简报（TOS B1 写入面统一鉴权·m-fsd 主刀·COO 联署 1444420c1）

- sourceOfTruth: 本卷（W1 收口简报·施工面=本地 TriCompany src/os/·HEAD 8171a71 基线）
- syncMode: write-time
- lastSyncedAt: 本件 commit 时戳（%cI 代引·D-47 正形零手打）
- 方案正身: 20261212-tos-dispatch-arch-joint-review/ 总判卷 L80 B1 批定义+cto-tos-arch-review §三判据表

## §一 交付锚（commit 锚=本地 TC 仓·B1 六件）

**commit：待本卷同窗提交后回填（D-94 五步形·见 §四）**——施工面四文件+白盒一件：

1. **件A·P1-1 COS_HANDLE 单源**：新增 `src/os/cos-handles.ts`（四域全表含 r-local）——native-first-router/task-supervisor 两处 import 单源化（旧 supervisor 表缺 r-local=TC-F6 /agents/undefined/ 实锚修复）
2. **件B·P1-2 禁回落**：native-first-router 未路由域=UNROUTED_DOMAIN 显式抛；trilc-executor routes 非空未命中=NO_ROUTE（fetch 零调用·不回落 8710）+tokenEnv env 缺=TOKEN_ENV_MISSING（fetch 零调用·不回落 TRIRMC_INTERNAL_TOKEN）；routes 空表=未配部署形保原回退（现役零变·渐进切窗照 J8）
3. **件C·P1-3 marker 校验 msg_id**：native-first-router 错配 marker 不采（journal marker_msgid_mismatch 照录+accepted_by_cos——TC-F2 判据形）
4. **件D·鉴权中间件四路**：server.ts authenticateWrite 三形——caller（dispatch/register·TCOS_CALLER_TOKENS 头 x-tos-caller/token）/daemon（heartbeat/submit·TCOS_DAEMON_TOKENS 头 x-daemon-id/token）/board（close·现役 boardStore.authenticate 403 形）——**verifier 取鉴权身份**（close 落账 closure.verifier=actor·body 覆写不采 TC-F1b）；启用/开放双形（token 表 env 设=启用·不设=开放形现役零变——部署切窗 env 开）
5. **T-06 fail-closed**：TCOS_DAEMON_ROUTES 解析失败=构造抛拒启（main-guard exit·不静默回落空表）+healthz 增 routes_loaded/auth 字段
6. **白盒**：test/os/b1-writeauth.test.mjs 12 案（TC-F1a/b/c·F2·F5·F6·F7a/b·T-06+正路径两案+回归锚）

## §二 自测读数（两绿）

- **B1 白盒 12/12 全绿**（TC-F1a 403+lifecycle verifying/F1b 落账 verifier=member-a≠body bod/F1c 401+journal 零增/F2 accepted_by_cos+marker_msgid_mismatch/F5 mlc-→m-local/F6 r-local=r-cos 四域全表/F7a TOKEN_ENV_MISSING fetch 零调用/F7b NO_ROUTE fetch 零调用/T-06 坏 JSON 拒启）
- **快照回归**：native-first-router/task-supervisor/board-store 三件 14/14 全绿（**快照不退化**✓）；seat-registry 件=既有环境形 fail（/srv/fleet POSIX 路径本机不存在·**stash 基线对照实证改前同 fail**——非本笔引入·sg Linux 窗真验照 W2）
- os 面 tsc 零错（仓面 resolver 债照挂 dp009 族）

## §三 纪律四条自检

①sg 运行位零触（全施工本地 TC 仓·diff 面=src/os 四文件+test 一件）②test/os 快照不退化 ✓（环境形 fail 基线对照实证）③M 面接线零动（diff 面无 M 面文件）④技术拿不准走 COS 代裁面——本笔零越界项（marker 错配采「照录+accepted_by_cos」照 TC-F2 判据两可形第一选项·key-cache 类凭据缝未涉）。

## §四 commit 锚

**本地 TC 仓 dev 顶=0f7dbff**（feat(tcos): B1 写入面统一鉴权中间件四路+P1-1/2/3 同批修·D-94 五步形·383+/35- 六文件）——已随卷提交（推 sg 面=部署照 J8 案走 SDE·本笔零推 sg 运行位）。

## §五 候面

- W2 STE 门禁（全量清单 TC-F1a/b/c·TC-F6·TC-F7a/b·TC-F2·TC-F5·T-06·T1/T2+快照）解锁——本简报即解锁件
- 部署照 J8 案走 SDE 面（W3 已 done 对表卷在树）
- 快照 seat-registry 件 sg Linux 窗真验（W2 面注）

—— m-fsd（小全）·W1 主刀收口
