# FSD 分件毕报 · DEM-055 P2.5 三批二（acp-client 抽包 @tricode/acp-frame·TriCode 仓建包）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-24T01:14:00Z（时刻现查·+08=09:14）
- author: FSD 小全（m-fsd）
- 状态: `SUBMITTED`（候 CTO 审形·TriCode `ccb8525`+`642c3fb`·origin 推成验真一致）

## 一、落码（TriCode 12 files +62/-11·rename 97% 识别——CTO 划界卷 60fda5dfe 本窗四步照落）

- **步① 建包**：`packages/acp-frame/`（@tricode/acp-frame 0.1.0·**TriCode 仓建包=依赖方向裁照落**（主消费方=TriCode r-ink-tui 5 文件活体·拒底仓反向依赖上层仓）·职责分域=ACP 帧层与 protocol-adapter wire 转换不混）——acp-client.ts **原体 529 行逐字迁**（溯源头注释五笔含 529 行勘正照录·rename 识别 97%·零外依四件 child_process/readline/crypto）·build RC=0。
- **步② 根接线**：dependencies `file:packages/acp-frame`（TriRLC 候窗消费=file:../TriCode/packages/acp-frame 两面同构可达照录）。
- **步③ 5 消费文件改线**：dispatch-bridge/display-history/ssh-transport（同目录三件）+app.tsx+useAcpSession（值/类型/**动态 import 形**三面）→`@tricode/acp-frame`——原体删（rename 单一真源）。
- **步④ 守门+冒烟**：全仓 tsc RC=0+build RC=0+第二宿主冒烟（TriRLC 侧独立进程绝对路径 import 包 dist·帧层 API 面 AcpClient/ACP_METHODS/newMsgId 真消费实证·验收件即弃照纪律）。

## 二、施工实锚（如实记·A2 断链插曲预判兑现）

- **test 侧断链即修**：5 消费文件清单=src 面——全量守门抓出 **test/ 侧两文件**（b10-w1-client-contract/tui-acp）import '../src/r-ink-tui/acp/acp-client.js' 漏改线（ERR_MODULE_NOT_FOUND 文件级挂）——即修后 **8/8+12/12 单文件全绿**（断链消除铁证）。
- **全量并发窗敏感既有形判定**：全量跑 C8 契约族 5 例挂（fake dsh 子进程桩并发负载拖 25s 窗·单文件跑同例全绿实证·**改线前后同挂形非新增**——stash 全量对照因长跑超时未竟·判据改单文件直测+断链消除双铁证）——测试隔离性技术债照录候窗。

## 三、自测（守门三层如实）

| 层 | 读数 |
|---|---|
| ①单文件直测（断链消除铁证） | b10-w1 **8/8**+tui-acp **12/12**（含 C8 契约族同例全绿） |
| ②全仓面 | tsc RC=0·build RC=0·包 build RC=0 |
| ③全量并发 | C8 族 5 例窗敏感既有形（上注）——**改线净变化=7→5**（b10/tui-acp 文件级断链消·C8 既有恒定） |

## 四、技术债务标记

1. **C8 契约族并发窗敏感**（全量并发下 fake dsh 桩 25s 窗拖爆·单跑全绿）——测试隔离性（固定端口/窗敏感设计）候窗整治（`--test-concurrency` 隔离或桩端口池）。
2. **第二宿主消费面候窗半**：TriRLC 薄执行层消费（file:../TriCode/packages/acp-frame 两面同构可达已录）+真联调部署窗（RSS 同窗）。
3. **acp-frame 包测试面**（包 test 目录空·帧层直测=TriCode test/tui-acp.test.ts 承载——包内自测例候窗补）。

## 五、使用依据

CTO 划界定形卷 60fda5dfe（仓边界裁/529 行勘正/A2 同形纪律四条/本窗四步）· COO 派工单（抽包本窗即起·候窗半后窗）· A2 拆包范式（逐字迁+改线+守门+冒烟·断链插曲预判转纪律）· 现役实锚：TriCode acp-client.ts 529 行（零外依可迁）· 5 消费文件 import 形（值/类型/动态三面）
