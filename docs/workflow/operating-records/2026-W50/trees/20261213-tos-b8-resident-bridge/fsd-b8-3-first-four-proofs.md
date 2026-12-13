# B8-3 首项·四实证测试卷（fsd-b8-3-first-four-proofs·全部 PASS）

- **tree**: 20261213-tos-b8-resident-bridge（B8-3 首项·v1.1 卷 a3f9eb6b0 §三.1 正身）
- **date**: 2026-12-13（落卷现查 2026-12-13T12:35:21+0800·实证跑段 12:31-12:35）
- **operator**: FSD（小全·m-fsd）
- **约束照守**: 测试会话零触现役（独立临时会话 `-n b8-probe-*` 冷起新 id·专用 cwd=Temp/b8-probe·非任何现役席·13 席值班链零中断硬门禁 ✓）；原生 CLI 不走 SDK（D-11）✓
- **探针件**: Temp/b8-probe/{probe1-concurrent,probe2-multiturn,probe3-interrupt,probe4-reach}.py（python 驱动 spawn claude.CMD·stream-json 双向·本机 2.1.346）

## 实证 1 · 并发 resume 行为谱 — **PASS（行为谱拿全·D-1 必要性实锚）**

形：A 常驻持有（stream-json）→B `-p --resume <A_sid>`（非 fork）→C `-p --resume --fork-session`→A 后续回合。

| 相 | 读数 |
|---|---|
| A 持有 | sid=`42128689`·turn1 回 A1·档 42 行 |
| B 非 fork resume 同 id | **rc=0 成功回 B1·A 档 42→56（Δ=14 行插入）**——同档并发写·官方不拒无锁 |
| C fork resume 同 id | rc=0 成功回 C1·**A 档 Δ=0**（分叉新 id 零触原档——fork 语义正形） |
| A turn2 | 回 A2 正常（内存态无扰） |

**定谳**：非 fork 并发 resume=同档并发写实害（A 档被 B 静默插行·若 A 正写中=交错损坏窗）——**官方零并发保护·D-1 一会话一属主=行为学必需纪律**（「live 册+盘档增长断言不一致中止」有行为学依据）；fork=安全分叉面（同伴消息的安全路径=经管理器队列 D-5·非直 resume）。

## 实证 2 · `-p --resume` 同 id 三连回合 — **PASS（案 B 核心假设成立·R-1 消）**

读数：三 send→**三 result（P1/P2/P3 精确回·全 success）**·**session_id=`27b5c5a2` 三 init 行同 id 全程不变**·elapsed 36s·rc=0·盘档**单档 63 行单调增长**（零派生档——F-3/F-5 根治实锚）。

**定谳**：`--input-format stream-json` 多轮持续输入语义=真（EOF 前三发全处理·进程常活）——设计卷 R-1（多轮语义与预期差）**实证消解**；非 fork 写回原档=席位档连续性成立。

## 实证 3 · 超时→interrupt→aborted result 时序 — **PASS（v1.1 ④协议真值实锚+语面勘正）**

读数：t+0.8 init→长任务（bash sleep 20）跑→**t+4.0 发 interrupt 帧（`{"type":"control_request","request_id":…,"request":{"subtype":"interrupt"}}`）→同拍 control_response（subtype=success·still_queued=[]）→同拍 result 终止事件到达**。

**语面勘正（如实）**：v1.1 ④ 语面「result（aborted）」——协议真值=`subtype: error_during_execution`·`is_error: true`（非独立 aborted 值）——**「等本回合 result 到了才释放席位」的判定面=收到 result 终止事件（subtype=error_during_execution/is_error=true）为准**——B8-3 施工按协议真值实现。

**定谳**：interrupt 帧形有效+处理即时+result 终止事件确定到达——两段形（waiter≤240s 超时→interrupt→等 result→才重启/释放）协议链完整可行；timeout 后**必须等 result 再动作**（先 kill 后=串轮窗·D-3）。

## 实证 4 · SendMessage 送 `-p` 常驻进程可达性 — **PASS（D-1 live 册取适用面+正跑中并发定谳）**

面 1（live 册收录性）：常驻 -p 会话**被 `agents --json --all` 收录**（total=22 含 A·row=`{pid:25668, kind:"interactive", sessionId:…, cwd:…}`）——**D-1「live 册取」对常驻 -p 形适用**（属主交接断言面成立；kind 标注 interactive=headless 同族标注·卷面如实注）。

面 2（正跑中并发）：A 跑 sleep 15 长任务中→B `-p --resume` 同 id 并发进→**B rc=0 回 PEEK 成功·A 回合未被打断（DONE t+23.4 正常回·result 完整）**——正跑中并发 resume 亦不拒（本次零损坏实锚·但并发写档竞态窗与实证 1 同面）。

**定谳**：同伴消息直 resume=可达但走**旁路写权**（D-5 管理器队列独占输入=正形；直 resume 仅限属主交接/管理器授权面）。

## 门禁面结论（B8-3 后续定向输入）

1. **案 B 四核心假设全部成立**（多轮复用/同 id 不变/interrupt 帧/live 册收录）——铺开面绿灯。
2. **D-1 属主模型=行为学必需**（官方零并发保护·双实证静默并发写实锚）——管理器纪律是唯一防乱面；属主交接断言（live 册取+盘档增长·不一致中止）按 v1.1 §〇 照行。
3. 语面勘正一项：aborted→协议值 `error_during_execution`（B8-3 施工按真值）。
4. 门禁四增补余项：竞态三组用例（D-7）+九项门禁=实现段随批；首灰度席定向候本卷（无人值守低频席·不选值席）。

—— 小全（FSD·m-fsd·B8-3 首项）·落卷时点=2026-12-13T12:35:21+0800（date 现查原值）
