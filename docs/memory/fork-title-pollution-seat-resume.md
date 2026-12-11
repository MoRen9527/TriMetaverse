# fork 派生标题污染→席位重启去歧义断链（2026-12-12 M4 窗实锚）

**教训一句**：`claude -p --resume <id> --fork-session` 派生件会继承源席 customTitle——每次桥派工都在制造同名候选，累积到下轮席位重启时 resume-by-title 判多候选→纯 -n 形→全新会话零盘档→桥 resume 全数 `No conversation found`（活体册 agents --json 与盘档册 projects/*.jsonl 是两本，活体可见≠可 resume）。

**正形三件套**：
1. **派生钉标题**：bridge sendMessage 加 `-n <seat>-fork-<taskId>`（TriRLC/TriMLC 已修并重启生效·TriMMC 候 sg 窗同修）——实测 `-p --resume X --fork-session -n <title>` 标题落在派生件上。
2. **存量归档**：改件内 `"customTitle":"<seat>"` → `"<seat>-archived-<MMdd>"`（全处替换·先 .bak 备份·禁删文件）；每席保持唯一候选，live 件优先保留（sg 曾误保留最新 fork 当 keep·以 TriMMC roster live id 对表纠正）。
3. **带档复活**：断链席（纯 -n 零档）走 `claude --resume <正身档案id> -n <seat>` 重启（launch-seat resume-disambig 唯一命中路径）；临时席建档=`claude -p -n <seat> "<init>"` 一次性建档后 resume 形拉起。

**判据**：桥交付报 No conversation found → 先查目标席 live id 是否有盘档（`~/.claude/projects/<slug>/<id>.jsonl`），无档=新会话零消息未物化；resume 全域失败但 agents 枚举正常=标题歧义非索引损坏（sessions-index.json 是旧版遗物勿追）。

**关联**：TriRLC 持有 token=HKCU 用户级 env 变量（env 文件值为死配置·停机门=psutil 进程内读值）；哈希对表须同口径（cut 管道带 \n vs python 无 \n=假分歧）；M4 全记录=TOS `TriCompany/docs/engineering/tcos-unified-bod-m4.md`+台账 §三三〇。
