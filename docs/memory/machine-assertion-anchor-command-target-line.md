# 机位断言锚·命令目标行禁锚输出内容（D-24 增补）

- sourceOfTruth: TriMetaverse/docs/memory/machine-assertion-anchor-command-target-line.md（auto-memory 随仓镜像）
- syncMode: auto-mirror
- lastSyncedAt: 2026-12-28T02:05:28Z（本地 2026-12-28 10:05:28 +0800·现查原样）

**教训一句**：机位断言（这条命令跑在哪台机上）必须锚 **ssh 命令目标行逐字**（`ssh ... M-SG...` / `-J ... R-HY...`），禁锚输出内容推断——输出内容（路径、主机名相似面）跨机同形，锚错即全链错。

**实证链**（RHY 灾情排查·2026-12-28）：晨检 m-duty transcript grep 实际 5 条全数 SG 直连（ssh 目标行=M-SG），本席在记录/摘要层把命中面误挂为 RHY（D-24 犯）→ 固化成「RHY 席族全灭」假前提 → 误复活 14 席（-n 冷启）→ 终勘揭误撤销（kill-server·零落盘残留·父 mtime 物理锁佐证）。全链证据：排查卷 716ae5986 §2.2（三重证据：projects 父 mtime 冻结 Dec 11 16:39 + .claude 全树零 m-duty + transcript 命令审计 line 6732-7318 全 SG 目标）。

**正形**：
- 记录/转述/卷面引用远端读数时，机位归属只从命令目标行取（ssh 目标段逐字粘贴进卷），不从输出推断。
- 命令审计正形=解析 transcript jsonl 原始 tool_use 命令（python json 解析·非 grep 转义形态），按 `bash -s` 前缀段分类 ssh 目标。
- 物理锁佐证形态：目录 mtime 冻结=「该时刻后无增删」的强证据（删除/创建必更新父 mtime）——矛盾断言先查 mtime 锁再定性。

**链式教训（更毒向）**：记录层的机位错写比探勘错误更毒——探勘错可复勘自揭，记录错会固化成假前提驱动后续动作（本例：假前提→误操作）。落卷前对「哪台机」做一次目标行级自检。

**认采**：CTO 2026-12-28 验收语认采（「与嵌套 ssh 条一并候白天窗沉淀本席 memory 面」）。

**关联**：[拓扑断言禁由恢复源推定](topology-assertion-from-recovery-source-trap.md)（同 D-24 族·活体现探禁推定）；[接令确认先做对象断言](object-assertion-before-confirm.md)（错误框架经确认=传染二传手）。
