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

## 挂账与 next_agent

- TOS→sg COS=MMC routes.js 白名单 bod 注册（码改+sg MMC 重启窗）——候 CTO 裁窗
- TOS→河源 COS=通道形三候选——候 CTO 裁（a/b/c 形随卷）
- seat-wake target=bod 固定形（W2 链）——m-cos 类席唤醒触发面=候 CTO/FSD 定谳（SendMessage 正形补段实证随）
- CEO 实派一单=终验判据（两域通形下候 CEO 实派面）
- next_agent=CTO（两候裁面+target 形定谳）+CEO（终验实派）+BOD/COO（毕报记账）
