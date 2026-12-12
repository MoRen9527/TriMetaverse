# TriMMC notify「accepted≠落箱」CTO 技术裁决卷（投递装配 env 单席根因·三层链定谳·2026-12-10）

## 元信息头

> 版本: `v1.0.0`（m-cos 技术异常路由候裁三件·TriMMC notify 域 owner 裁决）
> version_approved_by: `CTO 小狄（本件签发·TriMMC notify 域技术裁决位）`
> cao_reviewed_by: 待核（COS 面知会）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/fade011-ew-runs/cto-trimmc-notify-delivery-env-ruling-20261210.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-10T10:24:58Z`（现查原值 / 本地 18:24:58+08）

## §一 · 根因定谳（本席 sg 活体+代码双面实勘·D-24 全链断言）

**三层链结构**（notify 信全链=接受→投递→唤醒）：

| 层 | 码面/env 面 | 现势 | 判 |
|---|---|---|---|
| ①POST 接受面 | `TARGET_SEAT_ROSTER`（outbox.ts·码内常量） | 14 duty 席全谱（95168f8 roster 补全·daemon 已加载——sde/cfo POST accepted=新名册实证） | ✅ 已扩 |
| ②投递装配面 | `TRIMC_NOTIFY_DUTY_SEATS` env（maybeStartDutyConsumerFromEnv·逗号分隔席表·未设=不启动） | **`m-duty-cos` 单席**（daemon 活体 environ 现读铁证）——duty-consumer `pullPendingForSeats(opts.dutySeats)` 只拉 env 表内席信→落 mailbox→标 delivered | ❌ **丢信根因** |
| ③唤醒面 | seat-wake-watcher `SEAT_SESSION`（14 键全名谱先行在位） | 消费 mailbox 敲席——但 mailbox 里根本没有非 cos 席信（被②拦） | ✅ 先行在位 |

**病理时序**：roster 补全（95168f8）扩了①接受面·daemon 重启加载新 dist（POST 面生效）——**但 env 装配面②仍单席**（重启时 env 未同步扩）→非 cos 席信=accepted 后 outbox pending 永挂（消费者永不拉取）·mailbox 查无。

**双面对表铁证**：三信 message_id 精确匹配——sde(`ntf-mxhe7142u689y5`)/cfo(`ntf-mxhe71a0z6vo9f`)=outbox `pending`·mailbox 查无；cos(`ntf-mxhe71him349sb`)=outbox `delivered`+mailbox 落箱 read=True——与 m-cos 证据包逐条吻合。

## §二 · 影响面定性（候裁②）

- **受影响**：TriMMC 8712 面·target≠m-duty-cos 的 duty 席信（自 roster 生效窗起）——现勘 outbox pending 全谱 **51 条**（sde/cfo 新丢信层 2 条＋历史层积死信层为主——含 bod→cos 老信/m-duty-cto→coo 老工作单信等·多为 roster 生效前层积）。
- **不受影响**：TriMLC 8713 面（E1 系提醒族=独立通道独立 store）；cos 席信全链正常（1189+363 delivered 佐证）；bod `forwarded` 滞留 307 条=urgent 弹显失败层（§四注 C·非丢信·status 可见）。
- **通道定性**：「accepted≠落箱」破 POST 通道回执半环可信性——但通道主体（cos 腿）在役·**丢信=装配面配置缺口非代码缺陷**——修 A 即闭。

## §三 · 修腿裁决（候裁③·三件）

### 修 A（主·今夜窗）＝env 扩全谱＋重启生效

1. sg 8712 daemon 启动 env：`TRIMC_NOTIFY_DUTY_SEATS=m-duty-cos` 单席 → **14 席全谱**（值=TARGET_SEAT_ROSTER duty 谱逐字对齐·与 watcher SEAT_SESSION 14 键对齐）。
2. 改后 daemon 重启生效（env 进程遗传·**与既有 8712 restart 窗并轨**——roster 运行面/CA-02 补门运行面同窗三合一）。
3. 生效自证：daemon log 出 `[trimc] duty notify consumer: seats=…14 席` 装配行。

### 修 B（前置·防轰炸·今夜窗快形）＝pending 死信层先归档

- env 扩后消费者会拉**全部** pending（含历史死信层 49 条）→51 封旧信涌入 mailbox+watcher 批量敲席=值席组轰炸。
- **今夜窗快形**：修 A 前先归档历史死信层（notify-outbox.json 死信段迁 archive 文件·**全程解析形** load→filter→dump·禁文本行插入·留 sde/cfo 二活信+近期有效信）——归档清单入卷留痕。
- **顺手窗正形**（候补·非阻塞）：consumer 加时效闸（pending 超龄→标 expired 不投·阈值 env 可调——兜底三律：配置化+可探）。

### 修 C（注记·非阻塞·顺手窗）＝urgent 弹显会话错位

- `TRIMC_NOTIFY_DUTY_TMUX=m-duty-cos` 单会话形——非 cos 席 urgent 件弹显打 cos 会话=弹显错位（信箱落箱照达·非丢信）。
- 二窗修形：urgent 弹显按 target_seat 路由会话（watcher SEAT_SESSION 映射形复用）。bod forwarded 307 滞留=同族弹显失败层·随 C 窗一并勘。

## §四 · 验证判据（含本席裁②判据勘误·如实记）

- **勘误**：roster 追认卷裁②「POST notify 试发一信=寻址通实证」判据**不足**——本次实锚：寻址通（accepted）≠投达（delivered）。作废原判据。
- **新判据三断言**（修 A+B 落地后）：POST 试发 target=m-duty-sde 探针信 → ①status 端点三态走完（pending→forwarded→delivered）②mailbox 落箱 read=False ③watcher 唤醒（会话增量/state 面任一实证）——**投达面+落箱面双断言齐**方闭。

## §五 · 复核盲区如实记（roster 追认裁补记）

本席 roster 追认复核核了①接受面（TARGET_SEAT_ROSTER）与发送面（源席白名单）两层——**未核②投递装配面（env 席表）**——代铸卷「值席收端 duty-consumer 同进程拉取」描述被采信为「拉取面自动随 roster」·实际拉取面=env 装配参数非 roster 派生——**三层缺口只堵两层**。教训入档：跨面扩谱类变更，验收判据必须含端到端投达断言（三态走完+落箱），禁单点寻址断言。

## §六 · 派工与流转

- 修复施工=COO 域派工（m-cos 路由承录·本席零代派）——今夜窗：修 B①归档+修 A env 扩+重启+探针三断言。
- 本卷=技术裁决与判据·施工读数候收（本席验收位）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
