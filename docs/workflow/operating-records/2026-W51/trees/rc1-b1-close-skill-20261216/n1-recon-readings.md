# n1-recon 读数卷·close_skill 文件族现役勘定（rc1-B1 树·只读零触）

- 树: rc1-b1-close-skill-20261216·charter: rc1-B1·节点: n1-recon（dep 零·先行）
- 勘定对象: TriCompany/runtime/cognition/close_skill_spawn.py（1908 行）+notify_done.py（152 行）·HEAD e1d5106 面
- 落卷时点锚=git commit 时戳（D-47）

## 一·五段面行号图

| 段 | 行位 | 现役形 |
|---|---|---|
| 哈希段（evidence_hashes） | L1294-1320 | **扩全卷已落**（run dir 全 JSON 件逐件 sha256_16/sha256 64hex/size/evidence_ref·close.json 破环排除=P1① 去字段破环定义·防 rc.1 自指伪影 404dda4e≠a8a63769 复发注在） |
| recheck 段（evidence_hash_recheck） | L1321-1344 | **全量复算已落**（sha256_16 重算逐件+size 同比+missing/mismatch 清单·排除面=close.json 正当破环）·终写后 audit=_post_close_evidence_audit 含 self 复算载出 |
| 三绑段（three_bindings） | L1397-1405 | **生成五字段已落**（round_count/charter_ref/runid_origin/signed_at/task_book_sha+all_bound·null=缺绑显式）+approval_link（chain-journal approval_chain 回链=D-91）·跨源对表面=_c1_three_bind_gates L938（preflight/plan 三绑在位时逐字比对·divergent→three_bind_divergent 红·**源缺席=不判·C5 preflight 落位后自动咬合**） |
| joint/consumed 段 | L405-436+L461-516 | joint partial 禁发（dp018 item#7·L426-436 run_state=partial 禁发）✓·consumed vs ledger 对表（cto-10·L490-516 **报告形** mismatch 显式标注不静默+三计数同源 cfo-2 L499-514） |
| notify 段 | **notify_done.py L55-101**（非 close_skill_spawn.py） | **收件人空禁发已落**（DP-第二轮 C1/P4 2026-12-07 kickoff·L73-88：to 空=notify_empty_recipient 拒因 status=skipped_empty_recipient·run_state=partial 禁发=skipped_partial·P4 断言 1/2 具名） |

## 二·修形批次谱（rc.1 后已落码面·映射表逐条初判对表）

现役码含 rc.1（12-06）后多批修形：B5 批（closure_rate/closure_chain/verification_anchor/dispositions/requirement_trace/evidence_hashes/round_count·L548）·DP-第二轮 C1（P1① 破环/P4 notify 两拒/P5 全件复算/P6 requirement_trace/P7 三绑派生扩形）·v8 item4（七席强制 partial·L405-425）·dp018 item#7（joint 两段式）·dp020（cto-10 对表）·dp021（cfo-3 复算/cfo-2 三计数）。

**映射表 G1/G4/G5 逐条初判**（gap=◆）：
- cos-4 哈希扩全卷：✓已落（L1294 全卷形）·cpo-5 终写前算：**修法方向异形**——现役=破环排除+终写后 audit 复算（P1①）语义目标等价（自哈希不失真）·消解读数复验面
- cho-10 三绑与 false-pass 阻断：三绑生成 ✓·**false-pass 阻断面 ◆候勘**（_c1_pre_write_gates L996 函数体逐条勘）
- cfo-4 joint partial 禁发：✓双落（close 侧 dp018+notify 侧 P4-2）
- cto-10 consumed 互斥：**报告形已落**（mismatch 显式）·**拒形升级 ◆裁量**（互斥语义=检测+显式 vs 机械拒——施工裁量候）
- cao-6 三绑入卷+时点倒挂：三绑入卷 ✓·**时点倒挂判读 ◆候勘**（_c1_pre_write_gates 函数体）
- cho-2 digest0：◆候勘（digest 面生成位）
- cfo-5 round_count+D-91：round_count ✓（L1290-1293）·D-91 ✓（approval_link）·**落证联动面 ◆候勘**
- G4 cos-0 同源回填：handoff_items=_build_handoff L562 ✓·cos-1 空收件 ✓（P4-1）·cho-60 partial 空收件 ✓（P4-2）·coo-20/cpo-41 对表面 ◆消解读数复验
- G5 全条：cho-8 全量 manifest ✓·cfo-3 单源复算 ✓·coo-6 64hex+run_id ✓（L1313-1315 全量 64hex+run_id_match）·recheck 排除 close 语义：**已勘正形**（排除面=close.json 破环正当项·非「排除 close 漏检」语义——size 13575≠14187 型失真由 P5 size 同比防）
- **三绑源侧 ◆**：preflight/plan 三绑写落位勘定（「源缺席=不判·C5 落位后自动咬合」——rc.1 三绑全空根因=源侧缺位·源侧落位=跨段链面候勘）

## 三·测试基建勘定

- **test/ 无 close_skill/notify_done 白盒案**（grep 零命中·cognition 测试目录缺位）——n6 白盒案族=**从零新建**（量大·非补缺）
- node --test 显式文件列表形：py 码面白盒=python 侧（pytest 形候勘）或 TS 侧桥接——**落位形候 n1 续勘/n6 定形**（TriCompany 测试形态=node --test mjs·py 模块白盒=子进程调用形或 pytest——候施工裁量如实注）

## 四·B1 树工作量结构变化（如实报 COO 复核位）

- **n2-n5 大半转「消解读数复验+残余 gap 修形」**（码面欠账少——rc.1 缺陷族大半已修）·◆ 候勘面收窄清单如上
- **n6 白盒案族从零新建=工作量重心**（测试面全缺）
- 树 brief 不改版（拆树权内执行注记）·n2-n5 施工按 gap 实勘收窄·毕报如实对表

## 五·G4 跨文件面勘定

- notify 收件人组装面在 **notify_done.py**（非 close_skill_spawn.py——映射表 G4「close_skill_spawn.py notify 段」定位偏）·close 侧联动=partial 禁发不触发 notify+escalation 面在 close_skill_spawn L676
- B1 触批面=close_skill_spawn.py+notify_done.py 两文件（同族串行照守·n4 雷钉影响面扩注）

## 使用依据

- 映射表 G1/G4/G5 行（3382n274）·charter rc1-B1·close_skill_spawn.py/notify_done.py 现役活体读数（HEAD e1d5106）
