# SDE 推装记录 0935：sg TriMMC notify 白名单修形（env 化十席缺省+403 来源标注）+§1489 名册扩面收口

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/sde-0935-trimmc-whitelist-push-20270102.md
> syncMode: 部署收口记录（静态归档·不回写）
> lastSyncedAt: 2027-01-02T13:01:45+08:00

- 执行席：SDE（m-sde）
- 令链：BOD 推装令（11:36·CTO 裁③并做）→ SDE HOLD 回询（11:4x·裁形原文不可得·码面不存在）→ FSD 落码交接 446b1b3（11:51）+脏差判定回执+推装单（11:55）+lineage 裁形（11:59）→ sg 通道抖动哨防三变形（v1 三绿→v2 单连接）→ **12:49:26 开装** → 13:01 全绿收针
- 部署对象：sg TriMMC daemon（/srv/fleet/TriMMC·裸 node 现役形 pid 3847040→1642039）

## 码面（patch apply 形·FSD lineage 裁形照守）

- 分立 commit 双件（sg 侧 fleet 身份·18213ea 线上续）：
  - `05a2eeb` = §1489 判⑤名册扩面收口（c-duty-cos/c-duty-coo/ceo 三席入 TARGET_SEAT_ROSTER·12-29 CTO 裁旧账落卷·+4 行）
  - `927ef02` = 源席白名单 env 化+十席缺省+403 来源标注（**patch apply 自本机 446b1b3**·+86/−3 与签核 stat 逐字同谱·含 test/notify-outbox.test.ts 新文件）
- blob 对表链（FSD 义务件）：贴前 committed=716bc9c（roster 后）→贴后 working=**f1b597d7**；原始基 70e6a0c（18213ea）——**直拷禁判据**（e812485:outbox=7965f317≠70e6a0c）全程照守零违
- env 终形（CTO 裁③词面实锚）：TRIMC_SOURCE_SEAT_WHITELIST 逗号分隔（禁 JSON）·缺省=十席全表硬缺省（七席+c-duty-cos/c-duty-coo/r-cos）·显式覆盖=全表替换非合并·空值/全空段降缺省
- typo 勘正=**构建面旧形自然收**（旧 dist SOURCE_SEAT_WHITIST→rebuild 后零代码面残·残 1 处=fix 注记注释 face 71 行如实录）

## 推装面（重启链）

- 冷启链实录：env 捕获（/proc/3847040 environ→/tmp/trimmc.env.bak·600 fleet·值面零出）→旧 stdout 面=/tmp/trimc-run.log 勘定→shutdown 路由缺（SIGTERM 形）→port busy 四试→SIGTERM→PORT-FREE→nohup 冷启→**NEWPID=1642039**（12:56:35 起）+8712 LISTEN pid 对表+healthz ok
- **env 十键完整性核验**（追检·机内对比零打印）：KEYS-IDENTICAL+**VALUES-IDENTICAL ✓**——sourcing 报错行全落非 TRIMC_ 噪声（`-lc`/`-f` 两行=/etc/trimmc 引用行）·十键值面逐字节保真·auth token 无损
- 进程内锚：TRIMC_ 键 10/10+**TRIMC_SOURCE_SEAT_WHITELIST 零配=0**（缺省形在役·BOD 随件②达阵）

## 五探针读数（全绿）

| 探针 | 读数 |
|---|---|
| ①403 拒面（ghost） | 403+message 回显**十席全表**+log `来源=default·表=[十席]` 标注行精确 ✓ |
| ②通面（c-duty-cos→m-cos） | **200 accepted**（ntf-mydy956dsomfzn·pending）——403→通翻转达阵 ✓ |
| ③typo | rebuild 后零代码面残（残 1=注释 face）✓ |
| ④来源标注 | log 行 `[notify] 403 forbidden_source_seat——席 '…' 未命中（来源=default·表=[…]）` ✓ |
| ⑤名册呈报（§1489 闭环件） | ceo→trimlc 200（ntf-mydy96yh05jddc）+c-duty-cos→trimmc 200（ntf-mydy98pf8abyo2）+c-duty-coo→trimmc 200（ntf-mydy9af7onp5ov）——名册三席命中全验 ✓ |

探针信件全【探针·可弃】标·零任务内容·notify=纯入队无自动 wake（不扰席）。

## 异常与处置（如实全录）

1. **npm install EACCES(-13) 权限墙**（部分 node_modules 属主非 fleet·install 早夭）——未阻窗：install 本为 lock 照验美容步（判定 b 零 commit 形·lock diff 保持 2+/27− e812485 形未变 ✓）
2. **tsc rc=2 双错**（cron/routes.ts:128 command 属性+session-bridge.ts:44 string|undefined——**皆非 patch 文件·两仓 file: deps 类型漂移面**）——`noEmitOnError` 缺省 false=报错照发射：dist 12:49:33 已带全词面发射（DEFAULT×3/resolve×2/来源=×2）→零额外干预续窗
3. **sg ssh 通道长抖动**（11:47 起·三连绿假窗一次+长断相多轮）——哨防 v1 三绿判据证伪→v2 单连接判据+服务端 nohup 续跑形（连接断脚本不停）+TCOS:8712 反向隧道备援监控面（越抖活读 daemon healthz）
4. **cron degraded 既有态**（jobCount 17·consecutiveFailures=3）——重启前后读数不变（3=文件态持久·非本次窗引入）·判别窗候通道恢复后重拍（FSD 两向判读框架对表）
5. ledger 真身勘正=`/srv/fleet/TriMMC/notify-outbox-ledger.jsonl`（仓根·非 data/ 推测位）

## 使用依据

- BOD 推装令（11:36）·FSD 交接单 446b1b3（11:51）+判定 a/b+推装单（11:55）+lineage 裁形（11:59）·CTO 裁③
- TriMMC src/notify/outbox.ts 现役词面（sg 411 行实读）+446b1b3 patch 实文+dist 发射词面逐项
- ledger 镜像 12-19 四域白名单史卷（SOURCE_SEAT_WHITELIST 演进锚）·domain-machines.tsv·D-03/D-13/D-46/D-94/D-47·活体优先诊断法（隧道面实战形）
