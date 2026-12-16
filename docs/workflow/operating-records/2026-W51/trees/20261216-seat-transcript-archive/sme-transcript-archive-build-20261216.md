# SDE 施工卷 · 各席 transcript 定期归档机制（CEO 2026-12-16 21:15:57 口谕·BOD 排工·SDE 运维窗）

- sourceOfTruth: 本卷（机制定形正身·2026-12-16 21:18-21:27+08 施工窗·SDE 归口）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令链: CEO 口谕（21:15:57）→ COS 派工信（21:17:23·八要点）→ 本卷

## §一、机制定形（八要点逐条承）

| 要点 | 定形 |
|---|---|
| ① 落点 | TriCompany-host-assets/knowledge/employees/<席>/inbox/**transcripts/** 子域——**不整 inbox 一刀切**（inbox=知识四区脚手架在用·整切断知识工作流）；15 席目录实勘（13+deployment-engineer legacy+senior-deployment-engineer 正身）·**deployment-engineer=legacy 不作落点**（SDE 全谱归 senior-deployment-engineer）·14 目标席 transcripts 目录落位 |
| ② 安全闸（第①优先） | host-assets/.gitignore 增 `knowledge/employees/*/inbox/transcripts/`+`_archive-logs/` 两规则——**先闸后归**（闸先于任何 transcript 落位）；验闸=git check-ignore 命中规则行+dummy 探针 git status 零可见+清场 |
| ③ 归档动作 | move（shutil.move·原位消失）非 copy；同名冲突=skip+log（零覆盖） |
| ④ 定周期 | Windows schtasks `TCOS-TranscriptArchive`·每日 04:30·pythonw 无窗形（D-29 正形）·`"C:\Python312\pythonw.exe" "D:\Code\ai\TriCompany\scripts\ops\transcript-archive.py" --live`·Next Run=2026-12-17 04:30 Ready Enabled；Git Bash MSYS 路径转换坑绕行=PowerShell 原生通道注册 |
| ⑤ 活体阈值 | mtime<8h 不动（env `ARCHIVE_MTIME_HOURS` 可覆·默认单点）；活席滴答永活=永不过窗（机制正确形——COS hub 零桶根因即此·非缺陷）；resume 断链=CEO 明示接受（⑦） |
| ⑥ 席→transcript 映射 | **正名行+句签共现仲裁形**：标记=`通信面正名=<X>（`（D-13 基线块正名行·跨代际实锚 RDT 旧代/CMO 旧代/现役三代证实）+句签 `寻址一律正名` 同 8MB 头窗共现（文档引用零共现形拒）；最早位置仲裁定席；**落卷在 TriCompany/scripts/ops/transcript-archive.py**（dry-run 默认·--live 实归档） |
| ⑦ resume 断链 | CEO 明示接受（新会话为主）——已照 |
| ⑧ 值面纪律 | D-46 全链：脚本全程零内容出机（只读文件名/mtime/大小/标记命中·日志只记名/量/动作+run-summary 心跳行=沉默不是信息）；8713/8712 token 嵌 header 族教训照守 |

## §二、映射机制勘定过程如实录（三误三正）

1. **camel AgentName 副标记证伪弃用**：transcript 头窗 agents 名册数组/治理文档引用嵌席名（roster 序=CHO 恒先 SDE 279 字节→25 件系统性误配 CHO）——唯正名行形留。
2. **board 守卫证伪弃用**：`BOD 定位条款` 行系 CLAUDE.md 注入文本常量（TriMetaverse 系会话头窗普在）→守卫全清 TriMetaverse 池——弃之；board 卷无席正名行=自然不匹配（结构自守）。
3. **窗口 16KB/512KB 双证不足**：正名行深度谱实测 **0.1-3.5MB**（压缩/接续链致深位·SDE 两死卷 3.3-3.5MB）→8MB 头窗帽定形（巨卷防全读）。
4. 已知卷归属断言三连 OK（14c5f824/2df2be8f→rd-trainer·1fa1518a→chief-marketing-officer）。

## §三、首跑读数（2026-12-16 21:26+08·LIVE）

- **moved=18 failed=0**（621MB）：CAO 1/138MB·CFO 2/5MB·CMO 3/16MB·CPO 1/84MB·CSO 3/15MB·RDT 6/49MB·**SDE 2/313MB**（a2a288c7 262MB+fa44e19c 58MB=前勘两深标死卷·对表齐）
- 活体不动=10（13 席在役窗内）·席外留位=157 件/900MB（零标记谱·见 §四挂账）
- 验收三查：落位 ✓（inbox/transcripts 计数/量对表）·原位消零 ✓（抽 a2a288c7/fa44e19c 双证）·git status 零可见 ✓·日志 JSONL 值面零出 ✓
- 任务试跑：Last Result=0+run-summary 心跳行在卷（candidates=0 零移动轮全绿）

## §四、挂账并录（候窗不催）

1. **席外留位 157 件/900MB**：零正名行谱（探针 spawn/无体 fork/pre-D-13 旧代体/board 面）——候扩谱 iter-2（旧代体标记族勘定·BOD/board 归口候 CEO 口谕）
2. COS/CTO/CHO/PM/STE 零桶=活席滴答永活（机制正确）——其终局 transcript 于会话终死后次窗归档（正名行标记现役体在）
3. `xiaojia-hub` 串 70 件引用污染形实锚——永不作标记（如实记防再犯）
4. 脚本 `datetime.utcnow()` DeprecationWarning——已顺手清（timezone-aware 形）
5. 台账销账锚=本树（COS 归口）

## §使用依据

- CEO 口谕（21:15:57·八要点）+COS 派工信（21:17:23）·BOD 排工令
- 实勘：~/.claude/projects 27 项目 185 jsonl 全谱（名/量/龄/标记深度）·15 席目录·inbox 四区脚手架现状·host-assets/.gitignore 正身
- 正身脚本=TriCompany/scripts/ops/transcript-archive.py（本卷同窗 commit·dry-run 默认形）
