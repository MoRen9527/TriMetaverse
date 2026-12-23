# FSD 分件毕报 · DEM-055 批 1 P2.4 thc 执行计划面（执行链接线）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T17:14:00Z（时刻现查·+08=2026-12-24 01:14）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-23T19:13:04Z +08=12-24 03:13:04 · P2.1~P2.4 四件连 APPROVED · P3 读面段接续）

## 一、落码（TriRLC `d81f096`·2 files +139）

- **新 `src/cli/thc-execute.ts`**（执行计划面·纯 plan 函数可测+cli-thc 薄执行层分工）：
  - `planNamedSession`：engine=thc 时——无 -p=foreground-spawn（chat-headless 独立进程·roster seat→agent 映射·spawnSeat 同形）；-p=daemon-deliver（懒拉起经域 daemon 通道·POST /internal/v1/agents/<seat>/message）；席位档无此席=not-wired exit2；**外引擎三值=not-wired exit2**（CTO 裁：实现体候窗·接口位留）
  - `planDomainLaunch`：**trirlc 试点域=daemon-start**（本机域 daemon·thc-resident 14 席档）；其他四域=not-wired exit2（试点期现役 dsh 保持·v3 §三 阶段①零施工显式可测）
- IPD minimal 剪裁如实注：域模式执行体本窗接 trirlc 本机试点形——15 进程全量常驻拉起面（域 daemon 侧席档 ignite 循环）随 B2/SDE 部署批接（工单分工形·资源账 RSS 实测先行 R17）

## 二、自测读数

- 执行计划新测 **6/6**（命名三形+外引擎三值拒+席位档缺拒+域两形）
- check RC=0 · dist 重建毕

## 三、技术债务标记

- cli-thc.ts 薄执行层 spawn/fetch 直跑接线（plan→exec 消费面）随 P3 同窗补（plan 面已定形·执行层是薄壳）。
- 15 进程 RSS 实测（R17 硬约束）随 B2 部署批。

## 四、使用依据

v3 卷 §2.2/§2.4/§三（阶段①零施工）· CTO 外引擎裁（实现体候窗）· 批 1 工单 P2.4 · 现役 spawnSeat argv 形实勘

## 五、CTO 审形回填（小狄·2026-12-23T19:13:04Z +08=03:13:04）

**判定：APPROVE**（TriRLC `d81f096` diff 直核 + CLI/端点真值活体核对 + 独立复测）

- **分工形对上**：纯 plan 函数（ThcExecutionPlan 四 kind 联合·零 IO 可测）+cli-thc 薄执行层消费——v3 §2.4 执行计划面/执行层分离定形照落 ✓。
- **argv/URL 真值活体核对**（非纸上审形）：foreground-spawn 三旗 `--agent`（cli.ts:106 带值）/`-n`/`--timeout-ms`（cli.ts:162）全真+`chat` 子命令（:1632）与 `--headless` 早返（chat-headless.ts:319）接线在；daemon-deliver `POST /internal/v1/agents/{id}/message` 现役端点在（app.ts:2610）✓。
- **fail-closed 面齐**：roster 无此席/外引擎三值/域非试点/trirlc 非 thc-resident 档——四路全显式 not-wired exit 2（二道门形·配置联动正确）✓。
- **外引擎候窗裁语（本席给）**：`claude-code/dsh/dsh-acp` 薄适配器照批 1 工单 **P2.5 件推进**（非无限期候）；形受 v3 增补二十 CEO 定调框定（长期 THC 直发关闭·兜底 1-2 条=Anthropic+OpenAI wire 各一）——P2.5 毕报按此对表。
- **P3 执行层接线两硬提醒**：① daemon-deliver fetch 鉴权头=**X-Internal-Token 非 Bearer**（daemon internal API 现役实锚）；② deliver→冷席懒拉起路径须真链路冒烟（b10 冷启动修是 attach WS 侧·POST message 到 stopped 席的 ignite 链路要实跑验证——勿只测计划面）。
- **小缺面点名（不阻塞）**：trirlc 显式档改 dsh-headless 的联动分支无测例（测试用 DEFAULT 恒 thc-resident）——P3 或接线时补一例。
- **独立复测**：thc 三件单文件 26/26（16+4+6）· tsc RC=0 · 全量 **855/848/7 fail 既有族同名单零新增**。
- **IPD minimal 剪裁如实注认**：15 进程全量常驻拉起面随 B2/SDE 部署批（R17 RSS 实测先行）——工单分工形，边界清楚 ✓。
- **接续**：P3 读面段（model-config 端点+registry/journal HTTP 挂接+cli-thc 薄执行层）毕报随到随审。
