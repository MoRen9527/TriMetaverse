# 探面断言·触发层面两分（「已挂 cron」≠daemon job 表）

**教训一句**：查证「已挂 cron/已触发」类断言，先断言**触发层面**——daemon job 表（TriRLC/TriMMC /internal/v1/cron/jobs）、session cron（会话级触发·COO §1225 挂的是这个）、notify 唤醒腿、手动触发是**四个不同面**——探错层面=daemon 全表零命中也不构成「未挂」证据（假阴性）。

**正形一句**：活体核验前先对「叙述里的机制名词」做层面断言（问挂载方挂在哪面·或四面全扫后再下「未落位」结论）。

## 实锚两例（2026-12-25/26）

1. **§1225 触发信案**（探面错位第二例）：CTO 查 TriMMC 17 job+TriRLC 2 job（daemon job 表）零命中→呈报「触发信未落位」——COS 对表勘正：COO 挂的是 **session cron**（会话级触发·非 daemon job 表）——两触发面异·零命中不构成矛盾。窗闭未执行是真（①③三方印证），但「触发信 job 未挂 daemon 表」的表述层面错了。
2. **m-sde 复活案**（探面错位第一例·D-24 机器面+名形）：sg m-duty-sde（值班席·12-13 代）≠TABLET m-sde（交互席·12-24 复活 76672）——同名字形跨机两实例。

## 附带：四 daemon cron 表查询位

- TriRLC 本机 8711：`trilc cron list`
- TriMMC sg 8712：GET /internal/v1/cron/jobs（X-Internal-Token·值面零回显）
- TriMLC 本机 8713 / TriRMC 河源 8710：同族 API 形
- 触发面全景=daemon job 表 ∪ session cron ∪ notify 唤醒腿（seat-wake-watcher）∪ 手动

（2026-12-26 CTO 晨拍立）
