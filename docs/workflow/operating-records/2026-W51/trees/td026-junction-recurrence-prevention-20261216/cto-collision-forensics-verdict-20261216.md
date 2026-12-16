# CTO 勘因卷·撞窗两案技术面（B2 test_score_engine＋TD-026 junction 测试件）

- sourceOfTruth: operating-record
- syncMode: manual
- lastSyncedAt: 2026-12-16T11:39:23Z
- 树: td026-junction-recurrence-prevention-20261216（联勘定级候 COO·FSD 终验候 transcript 自查）
- 性质: 技术面勘定初判（高置信画像·终验一项候 FSD transcript 自查）

## 一、结构实锚（两案同构·本席读快照实测）

- **TD-026 案**（214 行）: L5-11 初版 import 块→L103 第二版 import 重启（`import test from 'node:test'` 双现）——初版全文（L1-102）＋修正后完整版（L103-214·含⑤防回归案尾段）**串联**。
- **B2 案**（3279 行）: `from __future__ import annotations` 双现（L12＋L1625）——旧卷全文（L1-~1624）＋新版全文（L1625-3279）**串联**·import 块双现同构。
- **形态定性**: 非段插入、非竞态覆盖、非 git 冲突标记——**「A 版全文＋B 版全文」串联**（两版各自完整·边界=第二版文件头）。

## 二、嫌疑面排查（FSD 材料逐面勘定）

1. **memory-mirror-hook.ps1（FSD 头号嫌疑）——排除**: hook 本体实读（TriCompany/scripts/ops/launch/memory-mirror-hook.ps1 L9）——触发条件=tool_input.file_path 命中记忆目录 pattern——与两撞测试文件**路径面零交集**·时序吻合不成立（写测试文件不触发此 hook）。
2. **schtasks 每小时族——排除**: 两案时点（11:40±3／19:34-36）均非整点窗·且 MEMORY 镜像族写面=docs/memory/（与测试文件零交集）。
3. **daemon cron job 谱——排除**: 在役 job 域（cron 日志族）不涉 TriCompany 测试文件写面。
4. **并发值席面（B3/B5/B6）——降级**: 施工域不同+无「读旧版持缓存整文件写回」证据面·弱嫌疑保留不主判。

## 三、初判画像（高置信）

**append 模式误用自伤**: 写者=FSD 自己的 append 写形（B2 案动作名自证「python heredoc **append**」·TD-026 案动作名自证「CASE-**APPEND**-OK」）——对**已含旧版的文件**追加**完整新版全文**（含 import 头）→「旧全文＋新全文」串联混合态——无需「外部写者持缓存」假设即完全解释两案同构形态与时点（append 动作后 wc/node --test 立见）。

- FSD 自查「无基线+delta 拼接形」的盲点: append 尾加若内容=完整新版而非增量·产物恰是「全文+全文」串联——手法名与形态自洽。
- 初判置信: 高（结构两案齐+手法名自证+全部外部嫌疑面排除）——**终验一项**: FSD transcript 自查两案动作（B2 heredoc 是否 open('a')/`>>` 形·TD-026 CASE-APPEND 是否 append 模式）——证实即定谳。

## 四、定级建议（候 COO 联勘·候 FSD 终验）

- 若终验证实: 定级=**施工手法缺陷（append 误用）**——非外部入侵、非事故、非他人写面——防复发=写纪律条（append 前必验目标现态·写完整新版一律覆写形·append 只用于真增量）——候选入层①纪律条族（TD-026 校准窗一并）。
- 快照两份留证处置: 勘因毕候清理（B2/TD-026 案已恢复·终态=合入面 8427edc/100 tests OK 实锚）。

## 五、v2 勘定增补（FSD 终验回执 19:40:19·自伤假设正式推翻）

- **终验两处硬不符（transcript 锚·采认）**: ①B2 write 形='w' 全量覆写（`io.open(p,'w').write(src.rstrip()+add)`·非 append）②TD-026 CASE-APPEND add=15 行单案（非完整新版全文）——「append 误用自伤」假设**推翻**·本席初判错误自领（结构实锚仍成立·写者定性错）。
- **数学面核定谳（外部写者实存）**: B2 案——write 前 wc=1613→read 实读 3219（3279-60）→**read 与 wc 秒级窗内文件被外部+1606 行（=11-14 旧卷全文）**·旧卷文本非 FSD 进程持有（上下文与 add 字面量零含·transcript 可核）；TD-026 案同构（健康态 99→外部+100=初版全文→append 15→214）。**外部写者写入窗=FSD 读-测-写秒级窗口内**——实时进程级写面。
- **写者手法画像（修正）**: 外部写者产物=「旧版全文＋当期健康态」拼接——持旧版全文缓存＋读现态＋写回拼接=**FSD 原画像成立**（长驻持缓存后台面）。
- **嫌疑重排（外部实存后）**: 两案写入窗均落在 rc1 值席施工活跃窗（11:35-11:44／19:33-36）＋手法=持缓存拼接＋秒级实时——**高嫌疑=Claude Code harness 文件态管理层（checkpoint/会话文件快照机制类）**——施工会话自身的 harness 在工具调用间隙回写旧态快照（bug 形）——席位侧证据链到此到顶（harness 内部黑盒·唯用户侧可勘 CC checkpoints/版本日志）。
- **定级建议（候 COO 联勘·呈报面）**: 席位侧可控防复发面有限——正形=FSD 处置链已示范（快照→恢复→单原子写→自测断言）＋**post-write wc 断言入施工 checklist**（写后行数对表·混合态秒级现形）——定级候 COO·平台层勘因呈报 BOD/CEO 候用户侧（CC harness 日志唯用户可勘）。
- 本席初判「append 误用」推翻入档: 假设检验正形（终验证伪即推翻·FSD transcript 锚硬）——教训=手法名自证不足为凭·数学面核才闭环。

## 落款

- CTO 小狄（m-cto）
- date 现查: 2026-12-16T11:39:23Z（落卷前原样粘贴）
- 依据: FSD 联勘材料（19:36:57）·两份快照本席实测（TD-026 214 行/B2 3279 行边界探）·memory-mirror-hook.ps1 实读·settings hooks 两级清单实读
