# CTO 评估卷·codegraph 保留评估（CEO 22:10:05 口谕·两面板活体实测·结论三选一呈裁）

- 令源: CEO 22:10:05 口谕（BOD 转达 COS 分诊）·活性定性=准备活·候裁不入施工
- 评估: CTO 小狄·2026-12-18 22:11:31 +0800（date 现查 2026-12-18T14:11:31Z）
- 实测: 本拍 PowerShell/tasklist/du/文件 mtime 直测（活体读数非推算·限界如实注）

## 一·利用率面（实测+限界如实注）

**配置面**（实锚）：用户级 ~/.claude.json `mcpServers/codegraph`（stdio·`codegraph serve --mcp`）——**全会话共享配置=每个 Claude 会话启动即拉起一个 codegraph serve 子进程**（13 席+编排会话均覆盖）。

**使用证据面**：
- 本席会话（今晚 20+ 拍值守+施工）：**零 codegraph 调用**（全 grep/read/gh 形——如实录·本席今晚结构性活〔B1 精勘〕走定点 grep 直验未走 codegraph）
- TMV codegraph.db-wal=90MB·mtime=2026-12-18 03:31——**今晚某席会话用过且 watcher 写过**（哪席哪场景不可直证——transcript 属各席·如实注推定限界）
- CLAUDE.md 规则面依赖度：用户级+TMV 项目级双 CodeGraph 节（强规则表述：「Don't grep first」「Trust codegraph」「Answer directly」族）——**制度面强依赖**（裁撤=双 CLAUDE.md 规则面拆改+各席检索习惯迁移成本）

## 二·资源消耗面（活体实测读数）

| 项 | 读数 | 注 |
|---|---|---|
| 磁盘·TMV | **591MB**（db 500+wal 90+shm） | 大头·文档为主仓符号密度存疑 |
| 磁盘·TriMMC | **247MB** | 第二大头 |
| 磁盘·TC/RLC/Pilot/Skill | 9+1+8+1=19MB | 小仓成本可忽略·TC/RLC=本席高频实用仓 |
| 磁盘·TriCode | 无索引 | — |
| **合计** | **≈857MB** | 索引可重建=不可逆损失低 |
| CPU/内存 | 现态**零进程**（tasklist+Get-Process 双查零命中） | stdio MCP=会话期常驻子进程形态——现态无活会话持有=零读数；**会话期开销=每会话一个 serve 进程**（估读禁·如实注不可测） |
| 文件扫描 I/O | watcher 随写更新（WAL 03:31 残留为证） | 会话期活动·非会话期零 |
| WAL 残留 | 90MB 未 checkpoint | codegraph 自身维护面·候清理（不阻评估） |

## 三·结论建议（三选一·倾向=降配·呈 CEO 裁）

**倾向=③降配（按需索引+项目级化）**，依据三：

1. **小仓保（TC/RLC/Skill 合计 11MB）**: 成本可忽略+本席今晚 B1 精勘/M1 勘定类结构性活实绩在谱（TriRLC 勘定 codegraph 语境价值实锚）——全裁=结构性检索能力真损失。
2. **大仓按需（TMV 591+MMC 247=磁盘 98% 大头）**: 文档为主仓符号密度低（TMV docs 面）·索引性价比存疑——候瘦身重建（排除 docs 族）或按需 init（仅施工窗建·毕后清）。
3. **配置项目级化（开销根因面）**: 用户级 mcpServers=全会话拉起（含零需求项目/会话）——迁项目级 .mcp.json（codegraph 域仓配置·非域仓零开销）=开销面根治。

**备选对照**：①全保留=857MB+全会话 spawn 持续付（收益=CLAUDE.md 规则面不动+结构查询全覆盖）②全裁撤=857MB 回收+开销清零（损失=结构查询能力+双 CLAUDE.md 规则面拆改+M1/B1 类勘定效率降级+可重建性使损失非永久但重建窗=施工摩擦）——三选一权衡后倾向③（保留实用小仓+根治开销面+大仓按需）。

**限界注**: 使用频率面证据=单席弱证据（本席零用+WAL 一席痕迹）——各席 transcript 侧使用谱不在本席可测域（如实注）·CEO 裁时可补各席自报使用面（候 COS 征集一轮=评估强化项）。

## 使用依据

- 本拍活体实测（du/tasklist/Get-Process/文件 mtime/配置直读——读数在卷）
- 用户级+项目级 CLAUDE.md CodeGraph 节（规则依赖面实锚）
- TMV CLAUDE.md（CodeGraph Usage 节）·MCP 配置实锚（~/.claude.json 直读）
