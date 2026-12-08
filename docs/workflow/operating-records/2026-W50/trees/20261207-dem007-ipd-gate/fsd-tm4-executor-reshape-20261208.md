# TM4 executor 改形施工卷（TCOS 迁移·m-fsd·COS 派工 2026-12-08T21:39）

- sourceOfTruth: 本卷（m-fsd 施工产出·码改复核候 CTO·回滚形照任务书 §六）
- syncMode: write-time
- lastSyncedAt: 本件 commit 时戳（%cI 代引·D-47 正形零手打）
- 令源链: TCOS 迁移任务书 4d4ec5190（★生效 CEO 21:36:59 批·§九.3 候批窗锚核已销）→COO 拆树 b5b0b2b64（TM1-TM6）→COS TM4 派投（与 TM1 并行）

## §一 码面（TriRMC session-bridge.ts·**3a5bb7e**→worktree 载体续入→sg-server dev 顶 **357852b**）

- **execMode 双形开关**：缺省 'dsh'=现役零变；'claude'=env `TCOS_EXEC_MODE ?? TRIRMC_EXEC_MODE` 双读显式选形（非静默回退——五判据④ fail-visible 精神照守：dsh 探测落空仍具名 fail，不偷换）
- **spawn claude 形**：`claude -p "<task>" --session-id <预指派 uuid>`（randomUUID 预指派即会话 id·--resume 同 id 重入锚·boot 输出非空=链通断言·回文面另核照 probe v2 同语义）
- **send claude 形**：`claude --resume <sessionId> -p "<msg>"`（registry 面 dsh 前缀形 `session-<uuid>` 防抖剥回裸 uuid）
- **resolveClaudeBin 三段**：显式 claudeBin→env `TCOS_CLAUDE_BIN ?? TRIRMC_CLAUDE_BIN`→缺省 `/opt/claude-code/claude`（charter §一期条3 实勘位·env 显式覆盖·兜底三律形）
- **list 面零动**（claude 形注册表源候后续 TM·TM4 令面外照录）
- 白盒自捕自修：resolveClaudeBin 双读 `??` 链空串遮蔽兜底键（env 空串非 nullish 短路）→空串跳过双读正形

## §二 白盒读数（test/session-bridge-claude.test.ts·8 案）

- **本机 Windows**：pass 4（resolveClaudeBin 三态/resolveExecMode 三态/缺省零变回归）+skip 4（POSIX-only mock 形——sh 脚本 Windows execFile 不达·如实标不假绿）·**fail 0**
- **sg Linux 真验**（sg 检出 pull 357852b·node --import tsx --test）：**8/8 全绿**——4 mock 案真跑全验（argv 形断言 `[-p, task, --session-id, uuid]`/`[--resume, 裸uuid, -p, msg]`/前缀防抖剥回/空输出具名败）
- **dsh 回归**：现役 session-bridge-dsh.test.ts 6/10 与改形前完全同值（4 fail=既有 mock 形 Windows 态·非本笔引入）——**现役零回归**
- tsc：session-bridge.ts 本笔零错（仓面 agent-loop 族既有债 dp009 族照录非本笔）

## §三 候面/知悉

1. **码改复核候 CTO**（红线·复核形=357852b diff 全量）
2. **SDE 功能探针并行**（sg claude 2.1.227 --session-id/--resume 语义核·候 SDE 键清单卷对表——TM4 码面不阻探针）
3. **在役零扰**：execMode 缺省 dsh——R-HY 8710 在役 rc.2 零触（双跑期一字不动护栏守）；新拓扑切换=env 一开即切（TM5 起服面）
4. 回滚形照任务书 §六（R-HY 旧态保留·回滚≈0.5 天）

## 使用依据

TCOS 迁移任务书 cos-tcos-migrate-charter-20261208.md（4d4ec5190 生效）；CTO 实勘卷 24bc53767（四发全过+SDK 跨形互认）；TriRMC session-bridge.ts 现役形（v1.2/v1.3/v1.4b 承录）；兜底三律；D-94 五步形。

—— m-fsd（小全）·TM4 executor 改形承办
