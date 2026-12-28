# SDE 部署卷三·β 轨 notify 真腿接线（§1426 件② 接窗）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W52/sde-notify-leg-wiring-20261228.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-28T14:07Z 窗内（date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 接窗令 §1426 件②（β 轨细锚定形 a202ef488 §二承接·真腿锚=回查在箱正形照守）+ CTO 代补准（跨域接线配套必需+最小面+留痕追认）
- **前置**: FSD β 腿码面 20ab7b8（createSgNotifyLeg+receiveMessageAsync·mock 面·REST 接线候部署窗）

## 一·接线施工（TriCompany dev 三笔）

| 笔 | commit | 内容 |
|---|---|---|
| 1 | 9d9c5d3 | async 端点 POST /v1/council/messages/async（纯增量·现役五端点零动·env 三键缺 URL=503 fail-closed）+ notifyToken? opts 与两拍 X-Internal-Token 头（代补 1） |
| 2 | e7791fc | 信封对 sg wire 现役形（source_seat/target_daemon/urgent/title/body 替换 from_seat/message/kind/ref——TriMMC routes.ts 必填形实勘对表·代补 2） |
| 3 | 5d8dc75 | target_daemon 缺省 trimmc（daemon_seat_mismatch wire 锚：m-*/bod 族→trimmc·跨面映射候 FSD 定形·代补 3） |

- 测试回归三笔均绿：supreme-council 12/12 + 全量 226/2（既有环境性同录零新增）
- 双推双验三点齐（origin=sg-server=local 各笔）

## 二·TOS 部署与 env 注入

- 生产树 ff：ab0b86e4→5d8dc75（经 sg-server mirror·TOS origin=本机 bare mirror FETCH-ONLY 旧线 93c1be06 如实注——github remote 在册未用）
- build：sudo -u fleet bash -lc 形（**坑如实**：`sudo -u fleet npm` PATH 丢=command not found；且 `| tail` 管道吞退出码致 build 败而 restart 续走旧 dist——改正形=bash -lc+`echo BUILD_RC=$?` 直守）
- tcos.env 注入三键（server-side python stdin 递值·零回显）：COUNCIL_NOTIFY_URL=http://127.0.0.1:8712/internal/v1/notify、COUNCIL_MAILBOX_QUERY_URL=…/notify/outbox、COUNCIL_NOTIFY_TOKEN=（sg /etc/trimmc/trimmc.env TRIMC_INTERNAL_TOKEN·len=64 指纹 ce***·值面零出）；备份 tcos.env.bak-20261228-council
- **通道实锚**：TOS:8712=sameport 隧道→sg TriMMC 真身（healthz body service=trimc 实证）；FSD 卷「18712 通道」现不存在于 TOS/sg 两机（tcos-tunnel-sg.service=dead+disabled since 12-23·其口=8712 sameport 非 18712）——env 按 8712 活口配置
- async 端点在场实锚：错误 token→401 unauthorized_caller（路由注册命中非 404）

## 三·真腿五层根因与终态读数

| 层 | 现象 | 根因 | 处置 |
|---|---|---|---|
| 1 | 回查双败·detail 无 message_id | POST 无 token 头=LG-036 门（FSD「配置注入即通」勘误：mock 面零真 POST 未暴露） | 代补 1（403→401 判序即证 token 补丁有效） |
| 2 | 同上（token 后仍败） | 信封字段名错配（FSD mock 自造协议 vs sg 现役必填形·stub-protocol-mismatch 家族同款） | 代补 2 |
| 3 | 403 forbidden_source_seat | sg 源席白名单（MVP 七席·m-sde 不在——**业务面非码面**） | smoke 改白名单席 m-cos；白名单现状如实列报（ council 白名单外源席=403 failed 留痕 escalation=fail-closed 如实形·扩名单候 CTO/COS 裁） |
| 4 | 400 unknown_target_seat | 目标席 MVP 名册严校验——**死信席形结构性不可行**（CTO 准形前提失效） | 最小扰近似=target m-duty-cos（值班席·明标 SMOKE TEST·一封） |
| 5 | 400 daemon_seat_mismatch | target_daemon 须配席族（m-*/bod→trimmc） | 代补 3 |

**终跑读数（CV-20261228-4608）**：notify_leg 全键={status:sent, message_id:ntf-my7cpcc8fctepo, verdict:delivered, elapsed_ms:1631, retries:0, recheck_at}——细锚①正形（POST accepted→message_id 在箱=delivered）+细锚②全键落痕 ✓；sg 箱 SMOKE 信=0（watcher 已拉取消费=seat-wake-watcher 现役链活体旁证 ✓）；「回查在箱+投递时延 ms+重试计数」三案真形全部实测过。

## 四·候 FSD 复认清单（代补三笔逐行）

1. 9d9c5d3：opts+`notifyToken?: string`；legHeaders 构造+条件加 X-Internal-Token；POST/回查两拍 headers 传 legHeaders
2. e7791fc：信封五字段（source_seat=from_seat·target_daemon=targetDaemon??缺省·target_seat=to_seat·urgent:'normal'·title=subject·body=全文去 slice(0,300) 投影）
3. 5d8dc75：缺省 trimmc+跨面映射注释（to_seat 跨面信的 daemon 映射逻辑候 FSD 定形——当前静态缺省只覆盖 M 面主体）
4. 另：receiveMessage 同步落账含 render_only notify_leg 行（id 偶数行形态）=sync 形固有降级痕——async 端点下双行（render_only+真腿）并存=留痕语义候 FSD 复认

## 五·清理面与扰面如实

- sg 箱：SMOKE 信已消费（0 残留）；m-duty-cos 席收 smoke 信一封（明标【SMOKE TEST 候清】·非业务信）——**COS 面知情候知会**
- 前三跑败信（b756/d7f9/b077·均 400/403 未入 sg 箱·sg 零残留）council.db 留痕 failed+escalation to-COS——**COS 通报面三件**（escalation 标注如实触发·非自动三抄照守）候 COS 收读豁免
- TOS /tmp/patch-council-env.py 候清；18712 口引用已弃（FSD 卷技术债①勘误如实）

## 六·使用依据

a202ef488 §二（细锚定形）·fsd-vline-beta-leg-closeout-20261228.md（码面+三债）·TriMMC routes.ts/outbox 活体实勘·LG-036（X-Internal-Token 门）·bod-sg-dispatch-mailbox 教训（POST accepted≠落箱·回查在箱正形）
