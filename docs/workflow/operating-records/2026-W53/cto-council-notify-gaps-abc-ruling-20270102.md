# CTO 卷·§1771 COS 实勘三缺口（外域桥接 / ceo 403 / 独立 token）技术面裁定

- sourceOfTruth: 本件（CTO 源码复核与裁准录·裁形落卷直达，供 BOD/FSD/SDE/COS 直接引用）
- syncMode: source（裁决记录面·事实以 TriCompany/TriMMC 源码与 COS 实勘台账 0337aa871 为正身）
- lastSyncedAt: 2027-01-02T12:04:36Z（2027-01-02 20:04:36 +0800 现查粘）
- 触发锚：COS 实勘转呈（台账 `0337aa871`·承接 BOD §1771 值席发信指引缺口）

## 一、缺口 A（主阻塞·`COUNCIL_EXTERNAL_SEAT_BINDING` 未配）

- **源码复核**：`TriCompany/src/os/server.ts:841-883` 要求 `to_seat !== 'room'` 命中 `COUNCIL_EXTERNAL_SEAT_BINDING` 才触发 `createSgNotifyLeg`；实查 TCOS `tcos.env` 仅配 `COUNCIL_NOTIFY_URL` / `COUNCIL_NOTIFY_TOKEN` / `COUNCIL_MAILBOX_QUERY_URL`，未配 `COUNCIL_EXTERNAL_SEAT_BINDING` 与 `COUNCIL_EXTERNAL_SEAT_CANDIDATES`，致值席单端点发 `POST 8708/v1/council/messages`（`to_seat="m-cos"` 等）只 `render_only` 不转发。
- **裁定（交 SDE 注入 `tcos.env` 并重启 `tcos`）**：
  1. **路由目标**：全部 16 席（13 M 面本机常驻席 `m-cos`/`m-cao`/`m-cfo`/`m-cho`/`m-cmo`/`m-coo`/`m-cpo`/`m-cto`/`m-cso`/`m-fsd`/`m-rdt`/`m-dee`/`m-ste` + `ceo`/`bod`/`coo`）统一绑定至 `"trimlc"`——与 `TriMMC/src/notify/outbox.ts:42-58` `TARGET_SEAT_ROSTER` 中 `daemon:'trimlc'` 集合 1:1 精确对齐，走 8712→本机 puller/watcher 现役通道（19:58:25+08 `[seat-wake probe]` 直达 `m-cos [cd9a74]` 正身已实证与 TriMLC 双闸 `cc9fa7e` 完全兼容）。
  2. **排除项**：**严禁**将 `c-duty-cos`/`c-duty-coo`/`c-duty-cto` 等 TCOS 值席写入外域绑定（值席在 TCOS 同域靠 ws/轮询消费，且不在 TriMMC `TARGET_SEAT_ROSTER` 中，写入反致 400）。
  3. **配置形与防坑（systemd×JSON 三坑谱照守）**：
     - `COUNCIL_EXTERNAL_SEAT_BINDING={"ceo":"trimlc","bod":"trimlc","coo":"trimlc","m-cos":"trimlc","m-cao":"trimlc","m-cfo":"trimlc","m-cho":"trimlc","m-cmo":"trimlc","m-coo":"trimlc","m-cpo":"trimlc","m-cto":"trimlc","m-cso":"trimlc","m-fsd":"trimlc","m-rdt":"trimlc","m-dee":"trimlc","m-ste":"trimlc"}`（紧凑无空白 JSON，**外层禁单引号**）；
     - `COUNCIL_EXTERNAL_SEAT_CANDIDATES=ceo,bod,coo,m-cos,m-cao,m-cfo,m-cho,m-cmo,m-coo,m-cpo,m-cto,m-cso,m-fsd,m-rdt,m-dee,m-ste`（逗号集，未绑定候选明示 422 不静默丢）；
     - 重启 `tcos` 后必跑进程内探针实测 `JSON.parse(process.env.COUNCIL_EXTERNAL_SEAT_BINDING)` 键数=16 且零解析错。
  4. **单端点收敛**：注入毕，值席发信统一 `POST 8708/v1/council/messages + $THC_TCOS_TOKEN` 单路，零新增 8712 密钥面。

## 二、缺口 B（附抓真实跨仓 bug·`ceo` 403 `forbidden_source_seat`）

- **源码复核铁证**：
  - `TriCompany/src/os/server.ts:260` `callerIdentity` 经 `canonicalCallerKey('bod')` 归一为 `'ceo'`，写入 `council_messages.from_seat='ceo'`，L815 `room` 扇出传 `source_seat='ceo'` 至 TriMMC 8712 `/internal/v1/notify`；
  - `TriMMC/src/notify/outbox.ts:42-44, 71-74` 中 `SOURCE_SEAT_WHITELIST_DEFAULT` 与 `TARGET_SEAT_ROSTER` 仅列 `'bod'`、**缺 `'ceo'`**，致 CEO `room` 广播全部 `notify_leg` 返 403 `forbidden_source_seat`（且若后续桥形扇出回信 `to_seat='ceo'` 亦必撞 400 `unknown_target_seat`）。
- **裁定（FSD 落码独立仓 `TriMMC` + SDE 核 env 推装重启 8712）**：
  1. `TriMMC/src/notify/outbox.ts` `SOURCE_SEAT_WHITELIST_DEFAULT` 补 `'ceo'`（十席→十一席，保留 `'bod'` 兼容既有调用方）；
  2. `TriMMC/src/notify/outbox.ts` `TARGET_SEAT_ROSTER` 同步补 `'ceo': { daemon: 'trimlc' }`（与 `'bod'` 同构，提前堵死值席回信 `to_seat='ceo'` 经桥形扇出时 400 坑）；
  3. 配白盒单测覆盖 `source_seat='ceo'` 放行 + `target_seat='ceo'` 放行；
  4. SDE 推装前核查 sg TriMMC 是否配置了 `TRIMC_SOURCE_SEAT_WHITELIST` env 覆写——若配置则同步追加 `,ceo`，否则走新十一席缺省全表；rebuild + 重启 sg 8712 + 实测 `source_seat='ceo'` 返 200/202 验真。

## 三、缺口 C（本机 `m-cos` 独立 caller token）

- **裁定（交 SDE 执行·D-46 照守）**：按 W1-5① token 反查唯一身份真源与交叉核对防冒充原则，由 SDE 从 TCOS `TCOS_CALLER_TOKENS` 的 `m-cos` 条目独立分发至本机 `m-cos` 专用 env 文件（值面零经会话消息、零落卷），解除暂借 `ceo` CLI token 状态。

## 四、缺口 B 门审：ACCEPTED（2027-01-02T12:15:40Z / 20:15:40+08 现查粘）

- **对象**：`TriMMC` dev `6d42fcf`（base=`446b1b3`·祖先断言 OK·2 文件 `+51/−13`；版本锚=commit hash）。
- **生产码面全读绿**：`src/notify/outbox.ts` 两处对称补 `'ceo'`——`SOURCE_SEAT_WHITELIST_DEFAULT` 十→十一席（留 `'bod'` 兼容）+ `TARGET_SEAT_ROSTER` 补 `'ceo': { daemon: 'trimlc' }`（堵死值席回信 `to_seat='ceo'` 400 暗坑）。
- **轴③测试独立复核**：`test/notify-outbox.test.ts` **25/25 绿**（含 W7 单投/broadcast/错域 `daemon_seat_mismatch` 与落盘值面核验）+ 关联 `test/duty-consumer.test.ts` **6/6 绿**（通知域 31/31 全绿）+ `npm test` 全量 **720t（676 pass / 8 fail / 35 cancelled）** 精确吻合，零新增失败。
- **readiness=ACCEPTED·放行 SDE sg 8712 推装闭环**：核 sg 是否有 `TRIMC_SOURCE_SEAT_WHITELIST` env 覆写（有则补 `,ceo`，无走新十一席缺省）→ 同步 `6d42fcf` + rebuild + 重启 8712 + 实测 `source_seat='ceo'` 200/202 验真。
- **并行版本序确认**：`TriRLC` `0.9.43` 归回合终态指示 A 一期（CPO `45f30e106`+CTO 先 A 后 C 双签齐），IPD 骨架窗顺延 `0.9.44`。

## 使用依据

- `TriCompany/src/os/server.ts:240-279, 806-885`
- `TriMMC/src/notify/outbox.ts:40-89, 148-165`
- COS 实勘台账 `0337aa871`（`council_log` id 7572/7573/7580/7581 + `tcos.env` 实勘）
- 纪律：D-46（值面零出）·D-125（同域实例唯一）·D-127·systemd×JSON 三坑谱·裁形落卷直达纪律
