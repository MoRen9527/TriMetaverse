# FSD §1648 步① hex log 毕报（fsd-1648-probe·红检速回·零 bump 照裁）

- 时刻面：2026-12-31 晚窗（UTC+8）·令源=CTO 终局勘令（两步走·步①即动+步②并行预备）
- tip=TriCompany 83a2ba0（origin GitHub+sg-server 双腿推成验真 ls-remote）

## 步①铸形（ws.ts data 面入口·一行形照令）

- **client 帧原始 hex log 一行**（WsConnection.data 面入口·首帧零刷面）：`[tcos] ws client 帧 hex（首 N 字节）：xxx（chunk len=N）`——字节级定谳面（pong 帧头到没到/掩码位（0x80）/帧边界碎形一段 hex 定谳）——**stderr 形纪律照守**（console.error——0.9.26 triage 面教训·TAP stdout 零混染·systemd journal 同收）
- hexLogged private 字段（首帧零刷·零刷面照令「首帧/前 N 字节」）
- **hex 读数面=随窗划界**：TCOS rebuild+restart（SDE 面·server 真身路径=cwd /srv/fleet/TriCompany·dist/src/os/ws.js 照 BOD 勘正录）→CEO TUI 重连触发→journalctl tcos.service 面 hex 行读数=字节级定谳随窗毕报（本面零 CEO 面触发=零读数面如实划界）

## 步②方案面预研（node ws 包候选·随步①定谳即裁）

- **候选=ws 包（npm ws·成熟面）**——API 适配三面清单：
  1. **建连面**：server.on('upgrade') 手握手段（wsHandshakeResponse+isWsUpgrade+head.unshift 形）全退役→`new WebSocketServer({ noServer: true })`+`wss.handleUpgrade(req, socket, head, (ws) => wss.emit('connection', ws, req))`（ws 包接管握手/帧层/ping-pong/心跳面）——wsClients 集=Set<WebSocket>（ws 面型）
  2. **广播面**：broadcastCouncil 面 wsClients 遍历 `c.sendText(wire)`→`c.send(wire)`（ws 包 send 面同形·零掩码面零涉——ws 包全交）——council_message/chunk/activity/board_update 四事件面零变（wire JSON 形照役）
  3. **close/心跳面**：WsConnection 自研面（buf/lastPongAt/heartbeat 30s/90s/close 面）全退役→ws 包内置 ping/pong 面照役（`ws.on('close')` 面→wsClients.delete——观测面五点位 log 面=ws 包事件面适配挂形（pong 收=ws 包自动面零显式 log——close log 面照挂）——heartbeat() 调用面退役（ws 包零自研心跳面·零踢面=ws 包 ping 照面候（零参面照守）
- **零依赖纪律面注**：ws 包=依赖增面（RFC6455 零依赖自实现=0.9.19 面——换库=纪律面破面候选——**CTO 裁面候选采面**（换库=bug 系统性面终局·依赖面候选面如实呈）——package.json 面+npm install 面=SDE 面协同（build 面）
- **定谳即裁面**：hex 定谳=bug 简单一行修（decode 面修形零换库）/系统性深换库（ws 包面）——随 hex 读数定谳随裁

## 门禁读数

- tsc/build RC 0·ws 族 **8/8 零破**（hex log 面 stderr 形零混染零断言面零破）·全量面=TriCompany 既有恒态（观测面零功能差）

## 技术债务标记

- 观测先行纪律候窗沉淀（CTO 自领注承接——红检先补观测面再修形——纪律册候窗面候选·CAO 面知会候选）
- 四轮客户端修复修错对象+勘定链同错=勘定方法论教训（观测先行·字节级定谳先行——零推演零语义判定——照录）
- ws 包候选=依赖面破面候选（换库裁面 CTO 面·零依赖纪律面权衡面如实呈）

## 候令面

- CTO 门审（步①铸形+步②方案清单如上）·SDE rebuild/restart 随令（hex log dist 面·83a2ba0）·CEO TUI 重连触发后 hex 读数随窗毕报（字节级定谳）·换库裁面随定谳
