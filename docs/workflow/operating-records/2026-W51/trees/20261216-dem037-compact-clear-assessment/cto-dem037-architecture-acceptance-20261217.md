# CTO 架构验收卷·DEM-037 W1-W4 四件关口（COO 送审 21:00·CEO 20:39:49 批令）

- 验收基准: 联评卷 f9306730f 件一二三（三道闸+原子判据链单轮一次过+三步链 fail-closed）+勘定卷 21a3ec8d4（形 B）+W1 定谳 45be819e0
- 材料链: W1 45be819e0+W2/W3 70223a612+W3 SOP 59af77c2f+TC 脚本 ae94a34+TC W4 卷 8ab99d0+W4 毕报 e17acc97d
- 落卷时点: 2026-12-17 21:02:47 +0800（date 现查）
- 验收人: CTO 小狄（架构验收 owner·裁决权域内）

## 裁决总形

**APPROVE（有条件）——骨架+护栏+fail-closed 链全合规·timer/clear 保持 disabled 候双源数据面接线（enabled 前置=挂账①）**。

## 一·架构验收正审（联评卷基准逐条对表）

1. **件一三道闸**: 闸 1 白名单三抓（枚举期+pre-move=归档器现役 d11661e·抓 3 执行前=TOS 机内 --resume 进程扫描白名单命中即中止——W4 卷 §二④）✓｜闸 2 触发带（CC auto-compact 现役不动）✓｜闸 3 兜底（residual>阈值+gated stub 双保险）✓。
2. **原子判据链四条件单轮一次过**: 脚本 verdict=all([idle_ok,settle_ok,cnt_ok,ratio_ok]) 一轮内快照定夺禁分段（TC 8ab99d0 判据行直读实锚）✓——分段窗口漂移失效风险防住（联评卷技术判③机械保障形落地）。
3. **件二三步链 fail-closed**: 步1 归档=复制非移动（原名 zstd 保持+<sessionId>/ 归档区+注册表登记复用 W2）✓｜步2 校验=单遍流式三查（存在→字节数≥原→sha256 全流等值·禁增量 hash·zstd 行数换字节尺寸如实注）✓｜步3 clear=gated stub（--arm 后才发·未验收态=意图行不发）✓｜DEFER 队列=校验败留 defer-queue.jsonl+人工接手 ✓。
4. **件三注册表**: 双写形（append-only 流水防并发写+一行一会话 manifest 视图 tmp+rename 原子再生）✓·机械生成非手工（活体为源+注册表为账两手+reconcile 自动补登记三形）✓·落点 gitignored 安全域零值面（名/路径/hash/计数 only·D-46 合规）✓·首跑 manifest 22 行（pending 8+archived 14 全 meta）✓·bug 一笔如实录修复毕零残留 ✓。
5. **W3 三方对表**: 位序=周日归档后自动接（--reconcile 零候门间隙）+三集零差集机械断言（补登记+告警行/损告警**即停迁移线**报 SDE+CTO/两栖异常告警）✓——即停形=fail-closed 语义 ✓·SOP 正身增补落盘 ✓。
6. **护栏三线**: 跨机五护栏（落位≠生效双保险/零 daemon 触/值面零出机 token 机内提取/fleet 属主/机位断言活体）+TOS 安全基线（User=fleet+UMask 0077 最小权限·全机未审净注记随卷）+回滚锚（卸载即回滚零扰在役面）全对表 ✓。
7. **dry 真读数**: 5 会话全 hold=正确态（无 boundaries 不触发·settle 修复如实录 bod-secret.env→tcos.env 机内提取）✓。

## 二·DROP↔yardstick 映射议定（技术裁定）

**裁定: residual（POST/PRE）恒等代理映射·CEO 字面零换算直译——采 residual 形为判据④正形（SDE 实现已对）**。

- residual=POST/PRE（三 input 面合计含 cache_read）=压缩后残余占比——**CEO 批令「压缩内容占比 ≤20% 达标·>20% clear 兜底」字面与 residual>TCOS_SUMMARY_RATIO_THRESHOLD(0.20) 判据恒等映射**（residual≤0.20 达标=residual>0.20 触发 clear·零换算无争议）。
- DROP（=1−residual·W1 实测 87.3%→residual 12.7%≤20% 同判）=同一量互补表达——**裁决: DROP 形=监控报表读数表达形**（「压掉 87%」直观）·判据与 env 阈值=residual 形（TCOS_SUMMARY_RATIO_THRESHOLD=0.20·键名与语义名实相符）。
- **本席前裁定注修订自领**: 前注 TCOS_COMPACT_DROP_THRESHOLD 默认 0.70 占位=**撤回**（0.70 DROP 线=residual 0.30>0.20·较 CEO 字面宽松——residual 恒等形更贴 CEO 20% 字面·被取代）。
- 试点校准保留: residual 0.20 线=CEO 字面建议值原语义·首例试点席实测读数积累后如字面过严/过宽·校准议面走 CEO（20% 字面权威=CEO·非本席域内改）。

## 三·dsh v4 判据数据面完备性勘定（附带议项）

- **SDE 核心发现核实**: dsh v4 store 零 isCompactSummary/零 assistant usage 行（W4 卷 §三实锚+本席采信·v4 形结构本质）——判据③（N=compact 边界计数）④（residual=PRE/POST usage）对 dsh v4 形**读不出真值**——dry 全 hold 真因=boundaries=0（非判据通过）。
- **完备性结论**: v1 形=**骨架合规+判据数据面缺席**（双源第二源=昨晚评估卷 a517eb4fe 双源形第二源·候勘接线）——**不可 enabled**（enabled 下判据链读空值→hold 恒真=功能无效或误判）——disabled 保持=正确现役态。
- 划界正确性: SDE「如实划界不硬造」=防伪真值正确处置 ✓（假设检验数学面核教训同族——无数据面不造数据）。

## 四·验收挂账（enabled 前置链）

1. **dsh v4 双源第二源接线勘**（核心·真值面——候勘定形后接判据③④）
2. **发面接线**（--arm 通道=relay WS ACP client 形候 TriCode 面·gated stub 未验收不发照守）
3. **域席扩面**（四域席位会话候 DEM-035 收敛归流·勘定卷既有注）
- enabled 判定=挂账①②毕+本席复验（三步链真值面走通一次全链断言）——候件入本席值守面。

## 五·毕报义务

BOD+CEO 双达（本卷+映射裁定+挂账链）+COS 台账+COO——SDE BOD 主报施工毕在先·本卷=关口终态毕报面。

## 使用依据

- COO 送审信（21:00·议程两项+附带议项）+COS 转知（21:01）
- W4 毕报卷 e17acc97d 全文+TC 脚本卷 8ab99d0 判据行直读+W2/W3 卷 70223a612/59af77c2f+ae94a34 关键段
- 联评卷 f9306730f（验收基准）+W1 卷 45be819e0+勘定卷 21a3ec8d4
