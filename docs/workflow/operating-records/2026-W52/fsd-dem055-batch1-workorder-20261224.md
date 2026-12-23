# FSD 工单拆列卷 · DEM-055 批 1 B 族主件码面（公共件→命令族→B4·依赖序）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·回 COO 台账+知会 CTO
- lastSyncedAt: 2026-12-23T16:51:00Z（时刻现查·+08=2026-12-24 00:51）
- author: FSD 小全（m-fsd）
- 令源: COO 批 1 派工单（第一优先级·CTO 技术方案定形 35e875787 在案）·授权=任务书卷 §七（三查毕合规）
- 依据卷: cto-dem055-amend14-thc-command-family-tech-v3（命令族定形正身）+ dem055-amend14-four-party-joint-proposal-v3 + §1133 定形（七分锚）+ 任务书 §四（分锚③三例测化）

## 一 · 件拆列（三段·依赖即序）

### P1 公共件（B1 基座·≈2–3 人日容量）

| 子件 | 内容 | 码面落点（TriRLC） | 现役快照（实勘） | 增量 |
| --- | --- | --- | --- | --- |
| P1.1 seat contract | 席进程↔域 daemon 合同帧正形 | src/orchestration/seat-sessions.ts（handleProtocolLine 行协议）+ src/contracts | 现役=自定义 JSONL 行协议（type:user/result/tool_use…·proto log） | 升格正式 contract 模块（帧 schema+版本+校验·域 daemon/席壳双侧同构） |
| P1.2 SendMessage 端点+journal+inbox | 跨席/跨域消息投递面 | src/letter-store（SQLite 在役）+ src/tools/send-message.ts + app.ts HTTP 路由 | letter-store+send-message 工具+letterStreamTargets SSE 直推**已在役** | 对齐 seat contract 帧+journal 落盘形+message_id 全链读数（七分锚④：双向≥2 席+message_id 全链） |
| P1.3 registry | 席注册面（席=进程注册表） | src/orchestration/seat-sessions.ts（loadSessionStore/seats-rlocal） | seats-rlocal.json 名册+session-store SQLite 在役 | 域 daemon 侧统一 registry 视图（进程 pid/seat/status/live 探针） |

### P2 THC 命令族（B3·≈1–2 人日容量）

| 子件 | 内容 | 码面落点 | 定形依据（v3 卷） |
| --- | --- | --- | --- |
| P2.1 thc bin+argv 语法层 | package.json bin: thc → dist/cli-thc.js（Windows .cmd shim）+ 新语法解析 src/cli/thc-args.ts | TriRLC 仓 | v3 §2.1/§2.7（复用 trirlc cli argv 层·不新写引擎） |
| P2.2 判定矩阵（fail-closed） | 二模式互斥/无 -n 非常驻/无 --daemon 非守候/未知域名·未知 -c 值 usage 退出 | src/cli/thc-args.ts | v3 §2.3 矩阵照抄+分锚③三例测化（thc tos 直启/thc --daemon 守候/thc -n r-cos 席拉起） |
| P2.3 域模式 | 五域名枚举（tos/trimmc/trimlc/trirmc/trirlc）·域自动带 daemon·总编排缺省（tos=开余关）·席位档按域（trirlc=daemon+14 常驻 15 进程） | src/cli/thc-domain.ts（域配置单一来源·防 R18 多档散写） | v3 §2.2/§2.5/§三 |
| P2.4 命名会话模式 | -n/-p/--daemon/-c 四旗组合映射现役 spawnSeat/懒拉起形 | 映射 seat-sessions 既有拉起链 | v3 §2.2/§2.4 示例表 |
| P2.5 -c 四值枚举+薄适配器面 | thc（缺省自研）/claude-code/dsh/dsh-acp 四值 fail-closed；-c 出现⇒THC=watchdog+注册/投递壳（seat contract 仍由壳承担） | src/cli/thc-engine-adapter.ts（薄适配器·拉起+协议翻译→contract 帧） | v3 §2.6（dsh 类裁已收=四值维持） |
| P2.6 help 文本 | thc --help/--version（二模式+四旗+五域名） | 同入口 | v3 §2.7（help 即真源） |

### P3 B4 模型信息同步读面（≈并入 P1 容量）

| 子件 | 内容 | 码面落点 | 定形依据 |
| --- | --- | --- | --- |
| P3.1 域 daemon 读面端点 | GET /internal/v1/domain/model-config（+/status）·三档生效（卡→env→出厂）读出 | src/server/app.ts 路由+src/config/key-cache 三档求值面 | 增补十六/十七定谳+COO 编排规划卷 8ee35eaf5 |
| P3.2 协议维+轮界快照 | 协议维入载（wire protocol 维度）+轮界快照条件（thc daemon 形放宽） | 读面返回体+消费侧 | 增补十七·与本仓 wire-protocol 面（TriModel）对表 |

## 二 · 验收锚对位（七分锚·随各段毕报自检读数）

| 分锚 | 对位工单件 |
| --- | --- |
| ①bin 可达 | P2.1（thc --version/--help） |
| ②域模式 15 进程 | P2.3+TriRLC 试点（thc trirlc=daemon+14 常驻） |
| ③四旗 fail-closed 矩阵（三例测化） | P2.2（thc tos 直启/thc --daemon 守候/thc -n r-cos 席拉起+非法组合拒） |
| ④SendMessage 双向≥2 席+message_id 全链 | P1.2（含跨域 journal 链） |
| ⑤兜底+重启自愈 | P1.1/P1.3（resume/懒拉起+registry 活探针） |
| ⑥B4 读面 | P3.1/P3.2 |
| ⑦零退化锚 | 全段（现役 14 席/trirlc chat 旧语法零破坏回归） |

## 三 · 排工（deadline 形·本窗序）

P1 公共件（本窗编码起手）→ P2 命令族 → P3 读面（P3 可与 P2 并行·码面独立）。逐件毕报（双腿）·B1 码面批毕后 SDE 部署批接（B2/B2 分工面）。资源账硬约束（R17）：15 进程上线前实测单席 RSS 随 P2.3 毕报呈。

## 四 · 风险承接（v3 R15-R18 照录）

R15 语法面→判定矩阵+fail-closed+help 即真源；R16 外引擎壳→薄适配器·先 thc 引擎后外引擎（dsh/claude-code 协议实勘先行）；R17 资源→RSS 实测先行；R18 多档→域配置单一来源。

## 五 · 使用依据

v3 命令族定形卷（CTO 正身）· §1133 定形（七分锚+三例测化）· 任务书 §四/§五门槛现势 · TriRLC 现役实勘（seat-sessions 行协议/letter-store SQLite/send-message 工具/app.ts HTTP 路由族/seats-rlocal 名册）
