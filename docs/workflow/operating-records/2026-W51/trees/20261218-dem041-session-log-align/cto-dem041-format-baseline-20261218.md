# CTO 格式基准卷·DEM-041 自研 cli 会话全量日志 sqlite→jsonl 对齐（首步勘令·CEO 01:52:44 批原文指定）

- 令源: COS 分流判定+首步勘令承转（01:54·「dsh 也是 jsonl 格式吧」候实锚·禁想当然）——闸复核+首步勘一并执行
- 落卷时点: 2026-12-18 01:55:37 +0800（date 现查）
- 勘定人: CTO 小狄（首步勘令归口·格式基准→格式设计/迁移路径后续）

## 一·闸复核结论（分流判读一致性）

**agile 类打标确认一致**——技术改造单件（日志格式对齐）·无跨模块商业面（格式面商业无关）·多仓触面纯技术（TriRLC+归档机制）·批次可承载——技术面分流判读一致·无异议。

## 二·dsh 真实会话日志格式实锚（首步勘·活体直勘 01:54）

### 格式定谳：**jsonl 事件流 + zstd 压缩形（session.v4.jsonl.zstd）**

- **活体样本实锚**（本机 ~/.dsh/sessions/ 直勘）: `--C-Users-jedih-AppData-Local-Temp-dprime-walk-1021--/7c517a9e-.../session.v4.jsonl.zstd`（20301 字节）——`file` 实锚=「Zstandard compressed data (v0.8+)」——**文件名与压缩形=jsonl 事件流 zstd 压缩**。
- **分桶拓扑=与 CC jsonl 同构**: `~/.dsh/sessions/<project-slug>/<sessionId>/session.v4.jsonl.zstd`（project 目录 slug 分桶+sessionId 子目录——CC `~/.claude/projects/<proj>/<sessionId>.jsonl` 同构映射形）。
- **事件面=typed SessionEvent append-only log**（三勘 session.md 实锚 00:0x: 「append-only log of typed SessionEvents—single source of truth…replay is re-derivation from the same events」）——事件词汇表 schema 正身=**persistence-schema.json**（dsh 0.3.0-rc.4 包 docs 面实锚·三勘拉取在 /tmp/dsh-survey）。
- 解压深读注: 本机 zstd CLI/python zstandard 均不可用（实勘两次静默/无库·如实注）——格式头+文件形+schema 正身已足基准定谳——逐事件结构深读候施工段（FSD 面安装 zstandard 或 dsh 侧工具）。

### CEO 问句实锚答

「dsh 也是 jsonl 格式吧」——**是**: dsh 会话日志=jsonl 事件流（session.v4.jsonl）+zstd 压缩形（.zstd 后缀）——**格式同族（jsonl）·压缩形差异（zstd vs CC 裸 jsonl）**。

## 三·格式基准（对齐设计输入·TriRLC sqlite→jsonl 目标形）

1. **行形**: JSON Lines（一行一事件·append-only）——对齐 dsh SessionEvent 语义族（type 判别联合·typed 事件）。
2. **压缩形**: dsh=zstd 压缩（.zstd 后缀）——**对齐基准建议: TriRLC 落 jsonl 裸形或 zstd 压缩形二选一**——建议=裸 jsonl 起步（CC 同形零压缩·resume/attach 读取链零解压依赖）·zstd 压缩=归档面（归档 v2 已有 zstd 形——会话在役=裸 jsonl·归档=压缩——与现役归档体系一致）。
3. **分桶形**: project-slug 目录+sessionId 命名——TriRLC 现役 transcript 形（~/.claude/projects 同构）已对齐——sqlite→jsonl 后保持同构分桶。
4. **schema 正身**: persistence-schema.json（dsh 0.3.0·事件词汇表）=格式设计对表正身（typed 事件族·逐事件 schema 施工时对表）。

## 四·后续路径（勘毕接续·归口我面）

1. 格式设计/迁移路径卷（我归口·下批: sqlite 现状读数→迁移映射表→双写试跑设计→resume/attach 回归方案→切主门禁）
2. FSD 施工（单席双写试跑→全链回归→切主）+SDE 归档联动改形（trirlc 快照特形消失四域统一——归档 v2 接线改）
3. 毕报义务: BOD+CEO 双达承（本卷+基准答随发）

## 使用依据

- COS 分流判定+首步勘令承转（01:54·CEO 01:52:44 批）
- 活体实锚: ~/.dsh/sessions 三 project 桶 ls+样本 file 形（Zstandard v0.8+·20KB 样本）
- 三勘实锚（fa23b1599 线: session.md 事件溯源+persistence-schema.json）·W4 卷（session.v4.jsonl.zstd 原名保持实锚）
