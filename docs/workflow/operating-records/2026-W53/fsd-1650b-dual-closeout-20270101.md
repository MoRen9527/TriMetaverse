# FSD §1650 BOD 值守双线毕报（fsd-1650b-dual·红检级速回·CEO 双令）

- 时刻面：2027-01-01 午窗（UTC+8）·令源=BOD 值守派工（CEO 10:40 双令·两线）
- tip=TriRLC a64faf9（origin GitHub+sg-server 双腿推成验真 ls-remote）

## 线①根因坐实+修形（码面读形+服务商实锚链零矛盾）

- **根因坐实**：0.9.22 缺省翻转面铸形=缺省 URL「ws://127.0.0.1:8708」**零 /v1/council/ws 路径**——TUI env 零配（env 文件 THC_TUI_COUNCIL_WS_URL 键零面·零配面）→缺省零路径 URL→GET / 零 pathname→server upgrade startsWith('/v1/council/ws') 判零中→socket.destroy()→**零 accept 行**（log 在判后面=零 handshake 到达面实锚）→code=1006（零握手 abnormal）→重连循环——**BOD 实锚链零矛盾+码面读形吻合=面坐实**（四轮修复修错对象根因链终态面）
- **修形（a64faf9·0.9.30）**：缺省面=ws://127.0.0.1:8708/v1/council/ws?caller=tui（路径面补=upgrade 判面达+caller query 形）——**caller 可辨识面照 BOD 验收锚**（accept log 行 path 面=query 面+caller=tui 面——X-Caller header 面=原生 WebSocket headers 参零面如实注·query 形正形）——CA-L1 随改（路径+caller 双面断言）
- **排查面四项答面**：①undici agent/headers 差异=零涉（根因=URL 路径面非 agent 面）②onclose 重连参数=同 URL 面照形（零差零涉）③连接池=原生面零池面零涉④caller 标识=query 形正形（X-Caller 零达面如实注）
- **验收锚基座**：TUI 真实进程建连=server accept 行出现（ua=node+path=...caller=tui 可辨识）——推装后随窗实锚面（TABLET 位 SDE 推装+CEO 面重开 TUI）

## 线② A 案方案面（最小改动·候 CTO 裁面）

- **端口形态面**：**8709 独立 wss 端口**（最小改动面——8708 照役零 TLS 面〔内网 poll 面·daemon 面零触〕·面增新 server 面——8708 TLS 化面=现役零动面反·独立面面面零）
- **server 侧改造面**：env TCOS_WSS_PORT（缺省 8709·零配=零 wss 面照役零破——兜底三律）+TLS 自签证书 env TCOS_WSS_CERT/KEY 路径面（证书生成=BOD/SDE 面·openssl 零值面）——https server 面+WebSocketServer（ws 包面〔§1648 步②裁面随定谳面〕or 现役自研面 TLS 附面候——ws 包面=换库裁面候 CTO 面）——upgrade 面=同一 /v1/council/ws 路径面照面（鉴权面=ws 面 token 面候·公网暴露前鉴权面=CTO 面）
- **TUI 侧零改面**：env THC_TUI_COUNCIL_WS_URL=wss://39.108.232.105:8709/v1/council/ws——undici 原生 wss 照面
- **自签校验面**：NODE_TLS_REJECT_UNAUTHORIZED=0（env 面零代码面——CEO thc 起面 env 面）——**面面候 CTO 裁**（全局面 TLS 零校验面·LE 正式证书窗=零校验退役面·面面零害面候裁）——或 undici dispatcher 面候（原生 WebSocket options 面·面面零涉候）
- **安全组面**：BOD 侧照令（改造毕+CTO 确认后 BOD 再开——TLS+鉴权面=公网暴露前置面照守）

## 门禁读数

- TUI 族 **38/38** 零破（CA-L1 随改）·全量 **989 面 984/5**（既有五名恒态零新增）·tsc RC 0

## 五要素包

| 要素 | TriRLC（线①） |
|---|---|
| 分支 | dev |
| tip | a64faf9（双腿推成验真） |
| base | 3e4de4d（0.9.29） |
| diffstat | 3 文件+9/-5+bump |
| selftest | 989 面 984/5（既有五名恒态） |
| journal | 本卷 fsd-1650b-dual |

bump 0.9.29→0.9.30（线①红检面）·回滚=0.9.29 dist 照录。

## 技术债务标记

- 缺省 URL 零路径铸面=0.9.22 缺省翻转面面检面漏面（路径面未含=四轮根因链面真身——0.9.22 面面检面入卷面面）
- wss 面=8709 独立形+NODE_TLS 面=CTO 裁面候（面面零动现役面）
- LE 正式证书=候窗挂账照录（BOD 面）

## 候令面

- CTO 门审（线① 0.9.30+线②方案面候裁）·SDE 推装随令（0.9.30 dist=a64faf9·TABLET 位）·验收锚=TUI 真实进程建连 server accept 行面（推装+CEO 重开随窗）·线②改造面随裁随窗
