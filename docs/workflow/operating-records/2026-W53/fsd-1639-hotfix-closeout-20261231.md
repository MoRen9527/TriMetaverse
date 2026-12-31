# FSD 0.9.26 ws 客户端心跳面毕报（fsd-1639-hotfix·红检级速回）

- 时刻面：2026-12-31 晚窗（UTC+8）·令源=CTO 红检急修令（§1639·根因 CTO 码面实锚承接）
- tip=d886575（origin GitHub+sg-server 双腿推成验真 ls-remote）

## 修形三款（thc-meeting-tui.ts+45/-3·~30 行照令域）

- **修形① 0x9 ping→pong**：encodePongFrame 纯函数（0xA FIN 掩码帧·RFC6455 §5.3 客户端→server 掩码必带——randomBytes 4 mask·ping payload 照回·126 扩展照族·白盒 export 直测形）——帧循环 opcode 分派（ping→pong 回写）
- **修形② 0xA pong 静默记**：客户端零超时判（server 判侧照守）——pong 帧滑过零处理
- **修形③ 0x8 close 优雅响应**：encodeCloseFrame close 回写+sock.end() 收尾（零 destroy 硬断·候定面照录轻铸）
- **text 事件面零回归**：opcode 0x1 分支照役（council_message/chunk/activity 三型基座零触）

## 门禁读数

1. **长连保持断言 ✓（白盒面）**：TT-Za（0xA/0x88 帧头+mask 位+掩码解 roundtrip——server ws.ts decode 同族形照守=server 零踢面基座）+TT-Zb（opcode 三型分派源级）——**90s 实窗=部署活体面如实注**（白盒判据=pong 帧达·server 心跳 ping→客户端 pong→server 解掩码收=零踢链路白盒闭环；90s+ 长连保持读数=推装毕随窗）
2. **text 事件面零回归 ✓**：TT-Zb 源级（0x1 分支照守）+TUI 族 **39/39**（TT-X/W/Y 全族在面绿——三型事件案零回归）
3. **全量 ✓**：**989 面 984/5**（既有族五名恒态零新增·净增 TT-Za/Zb 两案）·tsc RC 0

## 五要素包

| 要素 | TriRLC（单域） |
|---|---|
| 分支 | dev |
| tip | d886575（双腿推成验真） |
| base | 8872b34（0.9.25） |
| diffstat | 3 文件+81/-3 |
| selftest | 989 面 984/5（既有五名恒态） |
| journal | 本卷 fsd-1639-hotfix |

bump 0.9.25→0.9.26 随窗铸（patch 红检即发形）。

## 技术债务标记

- close 帧候定面（修形③照录轻铸——close code/payload 语义面候 CPO/CTO 定形窗）
- 90s+ 长连保持活体读数=推装毕随窗（TABLET 位 TUI 长连跑·server 零踢断言活体面）
- 帧循环零 127 扩展形（>64KB 帧零涉——council 事件面 KB 级照役·如实注）

## 候令面

- CTO 门审（0.9.26 patch 红检形）·SDE 推装随令（0.9.26 dist=d886575·TABLET 位）·90s+ 长连保持活体读数=推装毕随窗毕报
