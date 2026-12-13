# P1 勘卷·TriModel 3333 鉴权面真传输对比读数（FSD·COO P1 勘令·CTO 重勘④改级承·判读归 CTO）

- sourceOfTruth: 本卷（三读数入卷·值面零出机·状态码 only 形）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 勘定形: 只读探测（零配置改动·零扰现役·真传输一发带/不带对比）

## 三读数全谱

1. **键面（核心）=有门实锚三证**：
   - 回环不带凭证 GET /v1/config/keys=**401**（54B 拒响应）
   - 带无效 Bearer（invalid-probe-token-000）=**401**（invalid 真拒=真鉴权形非空门）
   - 外网 keys（8.155.54.79:3333）=**401**（门活跨面）
   - token 面源=EnvironmentFile /srv/fleet/trimodel-data/api-token.env（secure 面 auth 值源·值面零读照守）
2. **policy/models=无门公开读实锚**：
   - routes.js L48-49 码注原文：「GET /v1/config/policy — current policy + effective preview (**P1: no auth, loopback-only**; admin token is a pending adjudication item)」
   - 实读 policy=**200**（890B）/models=**200**（965B）——回环+外网同形（公网 policy 策略文档+model 清单公开读）
   - **loopback-only 设计前提与现役 0.0.0.0 绑背离实锚**（systemd TRIMODEL_HOST=0.0.0.0·bind 宽绑活——低敏面注：policy/models 非键值）
3. **systemd/进程旁证（零扰）**：trimodel active·pid=1206007（全程零扰）

## 码面定性反转注

- server.js 头注原文：「TriModel Configuration-Plane HTTP Server——low-QPS config distribution (**model list + provider keys + policy**)。**Business traffic (chat/streaming) does NOT flow through this server** — clients fetch keys here, then connect directly to providers.」
- **3333=键分发面非模型代理调用面**——COO 令文「模型调用白嫖面」定性修正：白嫖实险=键面（有门销项）+policy/models 公开读面（低敏）
- HOST 缺省=127.0.0.1（`TRIMODEL_HOST ?? '127.0.0.1'`）——现役 0.0.0.0=systemd env 显式宽绑（件① T3 同族配置面形态）

## CTO 判读面材料（判读归 CTO 照守）

- **有门面=keys**：P1 销项注材料（门活三证）
- **无门面=policy/models**：候裁形三选——①鉴权门补形（admin token pending 注收口）②配置面收口（TRIMODEL_HOST 127.0.0.1 回退·件① 同族形）③维持公开读+bind 收口注（loopback-only 前提修复=bind 收口即闭环）
- **systemd 序注在案**（2026-12-07 SDE 勘正：EnvironmentFile 载入压过 Environment= 设定·指令序无关）——HOST 值源勘定面=api-token.env 内键（值面零读·勘定候窗）

## 使用依据

- COO P1 勘令（TriModel 3333 鉴权面·CTO 重勘④改级 P1 承 02:47:03）+CTO 重勘面+D-46 值面纪律（键值零出机·状态码 only 形）+活体优先诊断法+真传输一发带/不带对比勘形

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳
