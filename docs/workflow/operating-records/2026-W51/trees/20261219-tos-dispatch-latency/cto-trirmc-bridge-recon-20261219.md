# CTO 实勘卷 · TriRMC 无 acp 14 席互通（CEO 20:01:51 令·三问答）·候 CEO 裁

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·经 COS 回 BOD 呈 CEO
- lastSyncedAt: 2026-12-19T12:03:45Z（date 现查原值整串粘贴）

## 实勘面（河源活体·ssh -J sg R-HY 通道·D-24 机位断言）

- TriRMC daemon 8710 healthz=ok（trirmc·mcLedger ok·cron 7 jobs degraded=14 consecutiveFailures——degraded 独立挂账非本面）
- 仓=/srv/fleet/TriRMC（独立仓·src 含 agent-loop/comm/orchestration/cron 面）
- **bridge 端点实锚**：src/server/app.ts L281 `await sendMessage(_rid.sessionId, body.message)`——daemon 内建 POST bridge 面（registry 席名三阶解析→UUID·v1.2 ae9b5d15d+STE 红修·502 拒盲传）
- **sendMessage 实现实锚**：src/orchestration/session-bridge.ts L331——`claude --resume <sessionId> -p "<message>"`（TM4 claude 形·同 id 重入·claude 认裸 uuid·dsh 前缀形剥回）/dsh 形=`dsh --profile headless --session-id <id> <msg>`；同步 execFile 等 reply·timeout 梯形 30s-600s·SIGKILL

## ① 实现形态答

TriRMC bridge=**「CLI resume 重入形」**：daemon=寻址 registry（席名→sessionId 三阶解析）+投递触发器；每次投递 spawn `claude --resume <id> -p msg`（同会话 UUID 重入=接回既有会话档上下文+新消息处理+print 模式 stdout 回 reply）——**会话状态载体=会话档文件（非 daemon 进程内存）·进程=按需重入形**（与 dsh v3 按需机理同构族——CLI=claude vs dsh 差·机理同「每投递一进程·档随会话存」）。投递=daemon bridge 端点·寻址=registry 三阶解析·唤醒=resume 重入即完整轮处理（**注入+唤醒天然一体**——-p 消息即触发轮·无 idle 睡信面）·reply=同步 stdout 回。

## ② 「跨宿主」叙事修正/补充

**修正**：TriRMC 14 席=**dsh 会话形**（CEO 20:14:46 指正勘正·本卷初稿「CC 会话」=载体面推定笔——session-bridge.ts 代码两形分支（claude/dsh resolveExecMode）≠现役席形态·活体席形态未验即推定=防幻觉断言教训族实锚）·daemon 同机（河源）——**同机同宿主段**结论不变（dsh 与 daemon 同机·会话档同机）——TriRMC 形**不是跨宿主互达实例**·验证的是「同宿主内 CLI resume 重入形」正形（dsh --session-id 重入·dsh session.v4 档接回——机理结论「resume 重入=注入唤醒一体」不受载体面勘正影响）。「跨宿主必须走对端宿主 API」叙事**维持成立**（TriRMC 不构成反例）。

**补充（关键架构洞察）**：TriRMC 形揭示**触发器与通道两段解耦**——对端宿主触发器不止「daemon 进程内 API」一形·**「CLI resume 重入」=等效触发力**（`--resume -p`=注入消息+唤醒完整轮+回 reply 三合一·天然注入+唤醒一体——CEO 19:49 追问的唤醒面在 resume 重入形下结构性地存在）。跨宿主段=通道（隧道/网络到对端机）+触发器（对端机任一形式的重入/API）——两段独立选形。

## ③ 三件套①可复用性判断（实现路径改形候选·候 CEO 裁）

**判断：可参照复用·改形候选成立**——

**勘正段（2026-12-19 20:15 CEO 指正+三问确认·载体面勘正+权重修正）**：三问确认全——①claude -p resume 重入=可用形（会话档 jsonl 持久）✓②**resume 重入不如 SendMessage 高效确认**（每投递冷启+全量历史重载税 vs 常驻零投递税——席在场时 SendMessage 严格更优）✓③fork 邮递员不如 notify 确认（notify=纯 API 双 POST 零 LLM 轮次·**2.435s 实测**·fork=多一层 agent 冷启+至少一轮 LLM）✓。**排序定形确认：SendMessage 直达>notify API>fork 邮递员>resume 重入**——三件套① **notify 直派形维持·fork 邮递员不采纳**。本卷③「TriRMC 参照移植改形候选」**降权为备用参照**（resume 重入每投递冷启税·非首选实现路径——机理结论「注入唤醒一体」不变·效率面 notify API 优）·notify API 直派形=首选正形维持。席侧收信形态对照（notify 注入 vs SendMessage 等价性）=施工毕报附带项照录。

- **TriRMC session-bridge.ts 形=对端宿主触发器现成正形参照**：三阶解析/timeout 梯形/registry 形/同步 reply 回全有（v1.2 红修后成熟态）——TriMLC daemon（本机 8713）加 bridge 端点=参照移植（非零自研·构件面现成）·TOS bridge 出口改指该端点。
- **与三件套①原形对照**：原形=daemon notify/注入 API+唤醒段绑定（注入与唤醒两段绑定设计）——TriRMC 参照形=resume 重入端点（**注入+唤醒结构性一体·零绑定设计面**）——实现面更简（一个端点+一个 resume 调用·两段问题消失）。
- **差异如实注**：TriRMC 形=同步 RPC（投递者等 reply·分钟级 timeout 梯形）vs notify 异步形（投递即回·常驻席异处理）——TOS bod 投递面若采同步形=TOS bod 等 reply（真任务协作语境合理·探针语境=实测读数自然）·若需异步=daemon 端点异步化薄改（task 面参照 TriRMC taskController 形）。
- **分叉挂账注**：TriRMC=独立仓（tri-lineage-divergence 族·TriRLC 双线分叉在案）——移植面=TriMLC 仓构件参照 TriRMC 形新写（非直接 copy 跨仓·仓向断言 D-24）。
- **预算影响**：三件套①自研面从「daemon 注入+唤醒 API 新建」降为「TriRMC 参照移植+TOS bridge 出口改指」——工时降·风险降（成熟形参照）。

## 与既有候裁面关系

- 三案卷③（notify 直派回归荐·26e281876+5bbc8dae4）：TriRMC 参照形=③的实现路径**具体化改形候选**（notify 直派正形的目标触发器=resume 重入端点 vs notify API——两形候 CEO 合流裁：架构方向（回归常驻席直派）不变·实现路径二选一）。
- 验收硬门（idle 秒级唤醒+busy DEFER 零丢信）在 resume 重入形下：idle 唤醒=resume 即处理（结构性满足·实测照验）·busy 面=CC 会话重入并发面候 SDE 勘（同会话并发 resume 行为=CC 侧锁形候实勘——DEFER 留箱形 TriRMC taskController 参照）。

## 使用依据

- CEO 20:01:51 实勘令（COS 路由 20:02:18）
- 河源活体实勘三锚（healthz/app.ts L281/session-bridge.ts L331 直读）
- 三案卷 26e281876+5bbc8dae4（notify 直派回归+唤醒段补勘）·tri-lineage-divergence 挂账族·D-24 机位断言
