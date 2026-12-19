# FSD 构件卷·三件套① notify 直派回归构件（bridge via=trimlc 两段通道）

- 签发时点：2026-12-19T12:06:10Z（20:06:10 北京·date 现查——COO deadline 20:00 踩点窗内施工毕·零恋战照令）
- 令源：COO 补派三件套①（SDE 现势毕报勘出链缺环·bridge 出口改构件=FSD 码面域）
- 执行席：FSD 小全（m-fsd）·技术正形锚=CTO 三案卷（TMV 26e281876+5bbc8dae4）+SDE 勘定卷（a100e5b71）

## 构件形（TriCode dispatch-bridge.ts·96c86ee8）

`--via trimlc` notify 两段通道（**缺省 via=acp 现役形零触**——增量加面照 CTO 其三存量兼容纪律）：

| 段 | 端点 | 形 | 回执 |
|---|---|---|---|
| 一 注入 | `POST /internal/v1/notify` | 五键白名单（message_id?/source_seat/target_seat/urgent/title/body）+X-Internal-Token 门（TCOS_TOKEN_MLC env） | `{ok, stored, duplicate}` |
| 二 推唤 | `POST /internal/v1/seat-wake` | `{source:'tcos-dispatch', reason, target, targetAgent?}` 名址双断言透传 | `{object:'wake', accepted, wired, delivered, status, ...}` |

参数族：--via/--source-seat/--target-seat/--target-agent/--title/--urgent/--message-id/--trimlc-base（env TCOS_TRIMLC_BASE 缺省 127.0.0.1:8713）。

## 勘定料两形差如实注（不代裁·实勘正身）

1. **端点真名勘正**：投递段真名=`/internal/v1/notify`（TriMLC app.ts L3905 实锚）——SDE 勘定卷「notifications 注入」=撞词面差（`/internal/v1/notifications`=L4900 客户端拉取族另一端点——SDE 卷自身已有撞词勘误录节·本卷续勘投递段名）。
2. **唤醒段 wired 形勘正**：SDE 卷「骨架期未接线 wired:false」——**TOS 活体现勘=wired:true**（handler 已接线·seat-wake-wiring 装配毕）——构件照打两段即活。
3. **wake 名址双断言形**：seat-wake-wiring L121 `name+agent 双匹配`——payload.targetAgent 缺省 'Board'=bod 主链缺省——m-cos 席注册 agent=**CEOChiefOfStaff**（本机 sessions 实锚 15620.json）——**零 targetAgent 传值→wake_target_not_found**（探针第一发实锚根因）——构件 --target-agent 参数化正形。

## TOS 真跑读数（两发形）

- **第一发**：stored:true duplicate:false（注入✓）+wake accepted:true wired:true **delivered:false reason:wake_target_not_found**（target=m-cos·targetAgent 缺省 Board 双断言零命中——根因勘定入构件修）
- **第二发（--target-agent CEOChiefOfStaff）**：**stored:true+wake accepted:true wired:true delivered:true status:'idle'**——**全链 real 2.435s**（含 node 冷启·两段 HTTP 亚秒）——**CTO 硬门断言一=idle 席投信秒级唤醒实测达成**✓（deliveredAt=2026-12-19T12:05:50.997Z·socket 帧真投 m-cos 席连接 pid 15620·hasToken:true·replied:false=异步语义照三案卷）
- **硬门断言二=busy DEFER 留箱零丢信**：候面如实（m-cos 席现役 idle——busy 形窗候实测·v6 busy-guard 先例照验——SDE 部署窗/CTO 关随）

## 白名单扩席（候裁面·零触现役）

- SOURCE_SEAT_WHITELIST=码内写死一期形（app.ts L3906 `new Set(['mc-echo-pull'])`）
- **本构件自测=mc-echo-pull 现役白名单源**（零改零重启自测通——advisory:true 服务端强制打标面如实注）
- **生产面扩席**（BOD/COS 直派 source_seat 形）=TriMLC 码改一行+TriMLC daemon 重启窗——**CTO 技术关材料**：源席名候选形（bod/m-cos/m-coo）候 CTO 裁+重启窗归属候派（本构件零触·候面分立）

## 落卷链与依赖门槛

- TriCode `tui-acp-ssh-relay` 96c86ee8（构件正身）+TOS dist 已 re-scp（/srv/fleet/TriCode/dist/r-ink-tui/acp/dispatch-bridge.js 现役新面）
- **SDE 依赖门槛知会随毕报**：构件毕信号达——①出口改指施工即起（tcos-dispatch 衔接面/改指形=SDE 面·CTO 判答两段解耦承）
- TMV 本卷+施工链 TriCode hash 为真源锚

## 使用依据

- COO 补派令（三件套①·链=FSD 构件→SDE 部署出口改指→CTO 硬门双断言）
- CTO 三案卷（TMV 26e281876+5bbc8dae4·③ notify 主通道正形+硬门双断言定义）
- SDE 勘定卷（a100e5b71·勘定料四读数）
- TriMLC 仓实勘：app.ts L3905-3980（notify 端点全形）/L2132-2168（seat-wake 全形）/seat-wake-wiring.ts L39/91/121/205-210（名址双断言）+本机 sessions 实锚（m-cos=CEOChiefOfStaff）
