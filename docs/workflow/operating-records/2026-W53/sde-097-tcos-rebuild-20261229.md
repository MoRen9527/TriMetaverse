# SDE 部署卷十·0.9.7 tcos 单域+判⑤名册扩/腿修收口（双件联动销证）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-097-tcos-rebuild-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T11:23:34Z（19:23:34+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 0.9.7 发版令（tcos 单域·TriRLC/TABLET 零涉判读）+CTO 判⑤两断层裁（名册扩采 SDE 面改+腿修 0.9.7）

## 一·0.9.7 部署（tcos 单域）

TriCompany `52161abf` ff（BUILD_RC=0·active·healthz 200）——TriRLC/TABLET 零涉照守·TriMLC 8713 零触 ✓

## 二·件一名册扩（SDE 面·CTO 裁采）

- **形**：sg TriMMC outbox.ts TARGET_SEAT_ROSTER 增三行——`c-duty-cos→trimmc`/`c-duty-coo→trimmc`（照 m-duty 形）/`ceo→trimlc`（照 m-cos 形）——ALLOWLIST 精确等值形·注释缀裁源
- **备份**：outbox.ts.bak-20261229-roster（可回滚）
- **sg TriMMC restart（D-03 教训正形适配）**：
  - 停前锚：旧进程 1383213（PPID1 裸守护·12-17 起·/shutdown 端点不存在实锚 404）→**SIGTERM 优雅停**（非裸杀·标准信号）
  - port FREE 验（0 监听）→**冷起 env 复原形**（`set -a; source /etc/trimmc/trimmc.env` 照 systemd EnvironmentFile 语义——首试零 env 形撞 8710 缺省实锚教训：守护重启必复原全套 env）
  - 新 pid=3847040 对表·healthz 200·17 cron jobs 状态零漂移（consecFailures=3 重启前后同值）·**服务零中断窗**（SIGTERM 前旧进程照役）
- **名册三席 probe 200×3**：message_id 三枚（ntf-my8m9a2w1otfaz/my8m9at2bpd5yr/my8m9bhqiv8s8m·pending 在箱）——名册扩生效实锚 ✓

## 三·件二 0.9.7 腿修读数（room 复测 CV-20261229-87d2）

- c-duty-coo 腿=**sent·回查在箱 attempt=1 delivered 正形** ✓
- c-duty-cos 腿=**sent·delivered 正形** ✓——**两腿真投递实锚**（0.9.6 零真投递→0.9.7 双腿 delivered=判⑤主锚销证）
- **腿修两点实锚**：①ok 校验=ceo 腿 400→failed 如实留痕（审计零失真·「非 ok=failed」实证）②createSgNotifyLeg 复用=回查+message_id 全形 ✓

## 四·残点候 FSD（CTO 残点裁 19:23）

ceo 腿 failed 真因=**扇出腿 target_daemon 硬码 trimmc**（未照名册 per-seat·ceo 名册=trimlc 正确映射）——**0.9.8 采=扇出构造照名册 per-seat 形**（roomFanoutTargets 读名册 daemon 位一行改+白盒 per-seat 案）——tcos 单域照 0.9.7 判读随令——不阻 CEO 复测（主锚达·c-duty 双订阅场景不受残点扰）

## 五·呈报与扰面

- **在役行为变更显式呈报 BOD**（b7a638d3·CTO 裁+呈报照守形·裁语随附）
- 扰面：probe 三信+room 复测信（【验锚】标·候归档窗）——ceo/c-duty 双席信箱轻扰候归档
- 0.9.6 卷（判据六读数）同窗落卷随推

## 六·使用依据

CTO 判⑤两断层裁+残点裁（0.9.8 per-seat 形）+0.9.7 发版令·TriMMC outbox.ts 名册实勘（L42 形+m-duty/m-cos daemon 分面）·D-03 trilc daemon restart 教训形适配（SIGTERM/env 复原/pid 对表）·bod-sg-dispatch-mailbox 教训（POST accepted≠落箱·回查在箱正形）

## 七·0.9.8 残点销证附段（b3865c17·19:2x 窗）

- TriCompany b3865c17 ff（BUILD_RC=0·active）·tcos 单域照令
- **残点销证三腿全绿**（room 复测 CV-20261229-f25d）：c-duty-coo（trimmc）/c-duty-cos（trimmc）/**ceo（trimlc 命中）**——全 sent·delivered 正形·target_daemon 三值照名册 per-seat 逐位一致——0.9.8 小件销证位达成·判⑤全链销

## 八·§1498 勘验附段（非断链定谳·域标注候补形）

- BOD 双探「本机 thc=0.9.6」勘验=**照令终态非断链**：0.9.7/0.9.8=TriCompany server 单仓件（CTO 两令域判读原文在案·TABLET 零涉照守）——TriRLC origin/dev 顶=1682d1d（0.9.6 bump 终）零 0.9.7/0.9.8 改动
- **全域状态同步表**（候补条款形）：TABLET thc=0.9.6（cli 终态）/ tcos server=b3865c17（0.9.8 在位·healthz 200）/ tcos thc=0.9.6（fleet login 单路径）——全域 cli=0.9.6 一致·server=0.9.8
- 候补条款：单域修毕报附全域状态同步行（各域 cli/server 版本终态一行表）——教训随卷候窗沉淀
