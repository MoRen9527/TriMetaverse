# 四域 notify 修通 · SDE 毕报（段①白名单扩席+段②勘缺+段③真投四域读数表）

- **sourceOfTruth**: 本件=SDE 执四域 notify 修通（CEO 22:24:59 开工令·SDE 主执+CTO 主勘审形）；前链=TOS 仓三段令卷（8404257f4）+线后①③卷（a100e5b71）
- **syncMode**: 树协议落卷（毕报四域读数表经 COS 回 BOD 呈 CEO·COO）
- **lastSyncedAt**: 2026-12-19T14:32:49Z（date 现查原值整串粘贴）

## 段①·白名单扩席（毕·重启窗全链照役）

- **码改**：TriMLC src/server/app.ts:3906 SOURCE_SEAT_WHITELIST `['mc-echo-pull']`→`['mc-echo-pull','bod']`（单席扩面有界非全开·裁形照守）——commit 59ca47d（dev）+build RC=0。
- **重启窗纪律全链照役**：TriMLC-Watchdog Disable→POST /shutdown（TRILC_INTERNAL_TOKEN=User env 管道形·值零出机）→port FREE 验→schtasks 冷启→LISTEN-PID 对表（18808）→Watchdog Enable（Enable+Start 两步形勘正）→**healthz 绿+mc_link 复 connected**（冷启 25s 慢建面复绿实证）——**配置值面探针收尾=NOTIFY-BOD stored:true**（bod 白名单生效铁证·403 消）。
- **端点正身勘误录**：TriMLC notify 投递端点正身=`/internal/v1/notify`（前卷「notifications」形=勘误·mailbox 面=可见/已读非投递——本卷修正）。

## 段②·四域通道勘缺（毕·读数表）

| 域 | 通道形 | 状态 |
|---|---|---|
| TOS→TOS COS（board） | acp 池同宿主（acp-board 直连） | **现役通核验 ✓**（切换冒烟单句 PASS 族·8b9cd35cd 录） |
| TOS→m-cos | 8713 notify（-R 隧道）+seat-wake 推唤 | **修通断言达 ✓**（四读数齐·见段③） |
| TOS→sg COS | 8712 -L 隧道→MMC notify | **通道活 ✓**（healthz trimmc ok·jobCount 17）+**白名单 bod 注册缺**（MMC notify=白名单 m-duty-cos+relay 面·routes.js 形——bod 扩=routes.js 码改+sg MMC 重启窗=**候 CTO 裁面**） |
| TOS→河源 COS | 8710 直连 | **缺实锚**：8710 公网全闭（TOS/sg 双向 healthz 零响应）+**TriRMC daemon 零 notify 端点**（全路径集实锚：agent/cron/events/tasks/chat/config 族·零 notify/seat-wake/mailbox 形）——河源席组 notify 面=TriRMC daemon 面缺——**候选形候 CTO 裁**：a. TriRMC notify 端点铸形（TriRMC 码面）b. ssh 桥形（TOS→sg→R-HY ssh→河源本机 8710·-J 形先例）c. 河源侧白名单/安全组面（8710 公网开限 IP 形） |

## 段③·真投读数表（两域真投毕·两域候裁）

| 域 | 真投读数 | 判 |
|---|---|---|
| TOS→m-cos | ①notify 注入 stored:true（TOS 侧 tcos.env token 管道形·值零出机）②seat-wake delivered:true（wired:true 接线态实证·**target=bod 固定形实锚**（W2 BOD 收件链·零 target 键——m-cos 唤醒触发面=候 CTO/FSD 判））③latency **2159ms=秒级断言达** ④**席侧简复铁证**（m-cos 22:32「收到」+stored 对表+唤醒即读——SendMessage 正形补段 cc7ecb8f） | **修通断言达** |
| TOS→TOS COS | 切换冒烟单句 PASS（board D-52 语境人格实效·8b9cd35cd 族） | 通 ✓ |
| TOS→sg COS | 候白名单 bod 注册（MMC routes.js 码改+sg MMC 重启窗） | 候裁 |
| TOS→河源 COS | 候通道形（TriRMC 端点铸/ssh 桥/白名单面） | 候裁 |

- **审计面**：daemon log [trilc:notify-in] stored=true 形在 log（serverTime 面）+m-cos 席侧 stored 对表双域对账 ✓。

## 段③续·CTO 三裁定落与修正五读数（错位消解·增补）

- **错位根因收敛承录**（CTO 定谳）：seat-wake target=bod 固定（W2 链）+notify/store 投 m-cos=双席收信机理——探针错位根因落地（与路由面主嫌判收敛）。
- **TriRMC v1.2 拒盲传形照录**：bridge 端点=POST /internal/v1/agents/{id}/message（body={message,timeoutMs?}·30s-600s 夹紧）——sessionId 三阶解析（registry 席名下探→UUID 零=502 明报不盲传）——**v1.2 正形在桥面实锚**（TriRMC 既有 L281 族）。
- **五读数重跑（TOS→m-cos 修正形·全绿）**：①notify v2 注入 stored:true（probe-tos-mcos-v2-20261219·14:35:40Z）②SendMessage 正形补段发 14:35:47.270Z ③席侧人格真回复=m-cos 简复「收到」（22:36:0x m-cos 原文形·信可见面读=信在+唤醒即读活）④唤醒面=SendMessage 推到即激活（**两段分读形如实注**：激活面=推到秒级·回复面=模型推理时延分离）⑤**bod 单席隔离断言达**（档面铁证=notify-mailbox.json 全 target=m-cos 分布 bod 零信+本会话 bod 席零收信事件实录（零推唤零信触发））——**错位消解铁证·修通断言成立**。

## 段②裁定落·两域勘定增补（CTO 三裁承录）

- **TOS→sg COS=白名单已备实锚（零码改零重启）**：MMC routes.js 族 SOURCE_SEAT_WHITELIST=['m-duty-cos','bod','m-cos','m-coo','power-gate','m-duty-coo','trirlc-conn']（LG-052 扩治理链+10-13 BOD 变更令并集——**bod 已在**）——CTO 裁形「routes.js 码改+重启窗」=实勘**已备形**（零改零重启——裁面勘定修正随录）——**真投 PASS**：POST /internal/v1/notify {source:bod,target_daemon:trimmc,target_seat:m-duty-cos}（MMC 形=target_daemon 必填勘出补形）——**accepted/pending/enqueued 14:37:01Z**——**值席响应铁证**（tmux capture m-duty-cos 面：「四域修通真投探针已收到——TOS→sg COS 链通，值席在役」16s Cogitated）——**TOS→sg COS 修通断言达**。
- **TOS→河源 COS=b 桥链活+token 前置缺（候裁）**：sg→R-HY 链活=r-sync-ed25519 现役形（RSYNC-KEY-WORKS·零注册面）——TriRMC gate=**TRIRMC_INTERNAL_TOKEN 门恒启用**（8710 公网可达 P0 加固面·token 供给=部署前置件）——**daemon env+配置文件双零实锚**（TRIRMC_INTERNAL_TOKEN 未配置=8710 /internal/* 全 401 形）——**b 桥面活**（链通+bridge 端点形+v1.2 正形）+**token 前置缺**（TRIRMC_INTERNAL_TOKEN 分发形+TriRMC daemon 重启窗=候 CTO 裁面——值面纪律照守注：token 分发=通道面非印面）。
- **假阳性自捕录**：sg fleet pubkey 读空串→grep -qF 空串恒真假阳性（「ALREADY」误显）——链验拒实锚纠——**grep 前非空守卫缺自捕**（chained-command-assert-abort 族再内化·CTO 同族自捕双席互锚）。

## 段①②落形增补（token 分发形+五域全谱勘定·CTO 分发形落承录）

- **token 分发形落（D-46 全链照守·值面零印零出机零打印路径）**：①真身位勘=河源 daemon env+配置文件双零实锚→未有值形=河源侧生成（server-side secrets·管道形值面零印）②传输通道=ssh -J sg R-HY（CTO 裁形照走）+cat pipe 形（值面零 transcript）③落盘=河源 systemd drop-in（trirmc.service.d/override.conf·600）+TOS tcos.env（600·[Service] 污染行清形+TRIRMC 行清+append 形修）+RLC 侧 User env（TRIRMC_INTERNAL_TOKEN·64len）④**TriRMC daemon 重启窗毕**（systemd 形实锚=trirmc.service active·non-watchdog 面 systemd Restart 照役·cron snapshot 补读=jobs.json 7 jobs 0 degraded 形实锚录·degraded 14 面差=面异注候对表）⑤值面探针=**无 LF 三侧值串 SHA 一致 05c196394eb4**（LF 差面实锚=有 LF hash 形差非值面差·D-46 面注）。
- **第五域 TOS→TriRLC（8711）勘定**：roster 活（13 席族 agents 面·TRILC_INTERNAL_TOKEN 管道形）+**RLC 零 notify 收端端点实锚**（发端形=fetch sg notify·零收端 whitelist 面——同 TriRMC 形）——**RLC notify 修通=收端铸形前置（TriRLC 码面·候 CTO 裁）**——RLC mc_link=degraded 现值 snapshot 留痕照令（degraded 独立挂账不混面照守）。
- **TOS→sg COS 真投 PASS（MMC 形=target_daemon 必填勘出补）**：accepted/pending/enqueued 14:37:01Z——**值席响应铁证**（tmux capture m-duty-cos：「四域修通真投探针已收到——TOS→sg COS 链通，值席在役」16s Cogitated）——**白名单 bod 已在实锚**（MMC SOURCE_SEAT_WHITELIST=LG-052+10-13 并集 bod 已在·CTO 裁形码改面=实勘已备形零改零重启——裁面勘定修正随录）——**TOS→sg COS 修通断言达**。

## 段③续·河源 b 桥真投读数（桥面形态实锚·候修面）

- b 桥真投双席实录：r-duty-cos+**r-duty-sde 复验同形**=bridge_failed（task_1/task_2·timedOut:false·controller=trimc-main·tasks 面零持久=内存态零档）——**桥面形态实锚=全席 failed 形**（非席独有面）——resume 族面=**候 FSD 面**（-32603 owner 冲突族同谱——TriRMC bridge resume 链面实勘候）。
- **五域读数表终态**：TOS→TOS COS（acp 池）✓／TOS→MLC（m-cos）✓ 五读数+错位消解／TOS→MMC（m-duty-cos）✓ 修通断言达／TOS→RMC（河源）**桥面形态候修面**（token 分发面毕+bridge 形实锚·resume 链面候 FSD）／TOS→RLC（8711）**收端铸形候裁面**（TriRLC 码面·TriMLC 同族端点铸形随）。
- **修通终态判**：三域修通断言达（TOS/MMC/MLC）+两域候修面清形（RMC resume 链候 FSD/RLC 收端铸形候 CTO 裁）——CEO 终验实派面=候两域修面毕全通形。

## 段④·①出口改指施工毕（FSD 构件衔接面·冒烟全链 PASS）

- **executor 增量面落 TOS**：TriCompany d35a1df（dev 顶·executor acp 池增量路由 77 行——roster 动态寻址+TCOS_ACP_BRIDGE_BIN 桥 CLI 真身+存量零触「routes 未命中分支增量」四约束正形）——**sg 发布 dem054-executor-acp 分支（我代推形）+TOS fetch checkout+build RC=0**（resolveAcpProfile 2 处落 dist 实锚）——分叉面实锚录（本地 dev d35a1df vs origin/dev 93c1be0 TD-024 面分叉·TOS 侧取 d35a1df 支面形）。
- **TCOS_ACP_BRIDGE_BIN 键落**（tcos.env 显式配置·兜底三律照——值=/srv/fleet/TriCode/dist/r-ink-tui/acp/dispatch-bridge.js 现役新面）。
- **冒烟全链 PASS**：tcos-dispatch --employee board（executor 增量路由·routes 未命中→roster 判别→acp-board 桥）——**audit ok=true elapsed 4414ms+board 席真回复**（「已确认…按集散规则转交 COS 链核读并执行流转」=五件套集散语境人格实效）——**executor 面+bridge 两段通道+席真回复全链活**。
- **存量零触照役**：routes 四域匹配照旧零触（executor 增量=routes 未命中分支形——存量投递链零断照守）。
- **硬门断言一=idle 秒级唤醒实测达成**（FSD 构件卷 2.435s+我面 4414ms 全链双实测承录）——**断言二 busy DEFER 留箱零丢信=候窗面**（m-cos busy 形窗候实测——v6 busy-guard 先例照验·CTO 关随）。

## 挂账与 next_agent

- TOS→sg COS=MMC routes.js 白名单 bod 注册（码改+sg MMC 重启窗）——候 CTO 裁窗
- TOS→河源 COS=通道形三候选——候 CTO 裁（a/b/c 形随卷）
- seat-wake target=bod 固定形（W2 链）——m-cos 类席唤醒触发面=候 CTO/FSD 定谳（SendMessage 正形补段实证随）
- CEO 实派一单=终验判据（两域通形下候 CEO 实派面）
- next_agent=CTO（两候裁面+target 形定谳）+CEO（终验实派）+BOD/COO（毕报记账）
