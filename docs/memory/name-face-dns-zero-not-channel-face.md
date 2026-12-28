# 探面错位·名字面零解析≠通道面不通（sfc-pro 实证）

- sourceOfTruth: TriMetaverse/docs/memory/name-face-dns-zero-not-channel-face.md（auto-memory 随仓镜像）
- syncMode: auto-mirror
- lastSyncedAt: 2026-12-28T04:49:37Z（本地 2026-12-28 12:49:37 +0800·现查原样）

**教训一句**：「DNS/ssh-config 名字面零解析」≠「机器不可达」——通道可能经**中转口**（机 A 的 localhost 反向转发口）活着；探名字面下「不存在」定性=探面错位假阴性（[探面断言·触发层面两分](probe-plane-assertion-trigger-face.md) 同族再锚）。

**实证链**（2026-12-28 sfc-pro）：本席四点 DNS 零解析+ssh config 无此 host→报「无可达主机」→BOD 纠偏（台账 §1380/§1381）：sfc-pro 实经 c-sz-1（TOS）127.0.0.1:18722/18723 反向口 LISTEN+banner=SSH-2.0-OpenSSH_for_Windows·CEO 已交付且活体可达——**名字面探勘漏了通道面**（sfc-pro 主动外连 TOS 建 -R 反向口的拓扑，名字解析当然零）。

**正形**：
- 「X 不可达」定性前先枚举**通道形态全集**：直连 DNS 面/跳板面/反向转发口（-R 反向 LISTEN 在中转机）/既有隧道复用面——逐面探过才可定性。
- 反向口探法=中转机 `ss -tlnp | grep <port>`+banner 握手（`ssh -p <port> user@127.0.0.1` BatchMode 探鉴权）。
- BOD/CEO 面「已交付/已通」主张=活体锚优先级高于本席名字面探勘——**先对表台账活体锚再下不存在定性**（[「未发生」定性必穷尽事件日志](negation-claim-needs-exhaustive-event-log.md) 同族）。
- 对照测试设计自查：探针必须探**目标进程所在层**（本地 ps 探不到远端进程=无效探·2026-12-28 控制组实测误设计实例）。

**锚**：台账 §1380/§1381（BOD 活体实锚）·COS 纠偏转发 2026-12-28 11:52·供段勘误两轮。
