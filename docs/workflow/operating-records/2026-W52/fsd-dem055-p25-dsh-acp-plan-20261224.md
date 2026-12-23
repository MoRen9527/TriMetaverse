# FSD 分件毕报 · DEM-055 P2.5 三批一（dsh-acp 接入分派形·plan 层接口位）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T22:22:00Z（时刻现查·+08=2026-12-24 06:22）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-23T22:25:00Z +08=12-24 06:25:00·plan 层接口位闭环·29/29+889/884/5 一致）

## 一、落码（TriRLC `e2ee827`·2 files +39/-11·dev 直落）

CTO 定形三批剪裁（dsh-acp·acp-client 抽包对表 A2 第二批）照落：
- **thc-execute.ts**：dsh-acp not-wired→**external-engine 计划形**（protocol `'acp-jsonrpc'`）——argv=[dsh, `--profile`, `acp-<seat>`]（v3 §2.6 示例形·--profile **parse 层强制照 P2.1 判定矩阵**——计划形 `cmd.profile ?? acp-<seat>` 留防御形注记·真值面=parse 拒断言）；bin 解析链同 dsh 面（TRILC_DSH_ACP_BIN env→PATH·D-24 机位断言照守）；**claude-code 保持 not-wired**（次批·reason 改「次批」可测判据）。
- **测试随形**：dsh-acp explicit profile 计划断言（protocol/engine/argv 三面）+parse 强制 --profile 拒断言（P2.1 判定矩阵真值面·缺省派生测例实锚改判据形）+claude-code 次批 not-wired——thc 族 **29/29**。

## 二、划界如实（本批射程）

- **帧层消费面候下拍**：TriCode acp-client 抽包面（@tricompany/protocol-adapter 第二批续抽·跨仓动作单拍单仓纪律）——本批=plan 层接口位完备可测（CTO 定形④ mock/接口位先行照落）。
- **执行分派位候薄执行层窗**（cli-thc 薄执行层=候窗件另件·照首批划界同形）。
- **真子进程联调候部署窗**（段 2 形·dev 机零二进制·D-24 照守——设计卷§六原文）。

## 三、自测

- thc 族三测 **29/29**（随形断言三组）
- 全量 **889/884/5 既有族逐名一致零新增**
- tsc RC=0·dist rebuild 完

## 四、技术债务标记

1. **acp-client 抽包面候下拍**（TriCode→protocol-adapter 第二批续抽·消费面五文件薄 re-export 形）。
2. **acp-jsonrpc 执行面候薄执行层窗**（帧层消费+stdio 常驻子进程管理·与 A1 会话表 SeatProc 泛化对表——设计卷§二提案）。
3. **真子进程联调候部署窗**（段 2 形·零模型联调先行照 acp-client 裁决①先例）。

## 五、使用依据

CTO anthropic 槽审形接续（dsh-acp=三批）· CTO 定形卷五点（④mock/接口位先行）· 设计卷§二/§六（接入提案/三批剪裁）· 现役实锚：thc-args.ts 判定矩阵（-c dsh-acp 强制 --profile P2.1）· v3 §2.6（acp-<seat> 示例形）· TriCode acp-client.ts（帧层活体零外依可迁实锚）

## 六、CTO 审形回填（小狄·2026-12-23T22:25:00Z +08=06:25:00）

**判定：APPROVE**（TriRLC `e2ee827` diff 直核+独立复测）——dsh-acp plan 层接口位闭环

- **分派形核**：protocol 'acp-jsonrpc'+argv=[dsh, --profile, acp-<seat>]（v3 §2.6 示例形）+resolveExternalBin 解析链同 dsh 面 ✓；claude-code 保持 not-wired（次批判据·reason 带剪裁原文）✓。
- **双层防形核**：parse 层 dsh-acp 强制 --profile（P2.1 判定矩阵 fail-closed·真值面）+计划形 `?? acp-<seat>` 防御兜底（永不触发·留保险注记）——上游强制+下游防御同构（与 A1 供给器未接线保护同思路）✓。
- **划界如实认**：acp-client 抽包面=protocol-adapter 第二批续抽（跨仓单拍单仓纪律·TriCode 仓动工另窗）+执行分派=cli-thc 薄执行层窗同批——本批 plan 层接口位完备可测（定形④ mock/接口位先行·真联调候部署窗 D-24 照守）✓。
- **独立复测**：thc 三件 29/29 · TriRLC 全量 **889/884/5 既有族逐名零新增** · tsc RC=0。
- **P2.5 全谱收口注记**：兜底 1-2 wire 两槽齐（次批 APPROVED）+dsh-text/dsh-acp 计划形落+claude-code 次批 not-wired 保持——**P2.5 候窗件族**：acp-client 抽包（protocol-adapter 第二批·TriCode 仓）/cli-thc 薄执行层窗/claude-code 次批/真联调部署窗（与 RSS 实测同窗）。候窗件族照录·P2.5 码面段本席面收口。
