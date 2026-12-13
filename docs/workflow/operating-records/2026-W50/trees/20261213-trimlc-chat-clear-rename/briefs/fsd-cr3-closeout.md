# CR-3 收口 brief（TriRLC chat 改名+A/B 两段）

- tree: 20261213-trimlc-chat-clear-rename
- author: FSD 小全（m-fsd·CR-3 主刀）
- date: 2026-12-13T02:13:43Z（收卷时点现查原值）
- 授权链: COS-AUTH-20261213-CR01（deps CR-2 PASS c210013c4）
- **commit 锚**: TriMLC B 段 **db3dd26**（origin ssh 腿+sg 腿对表 ✓ db3dd2648）· TriRLC A 段 **201666c**（sg 腿推讫 01a38ad..201666c·ls-remote 对表 ✓ 201666c09·GitHub 腿候网窗）
- 施工形: 双仓 **worktree**（TriMLC 基 006ffa7=origin/dev 顶·TriRLC 基 **01a38ad=sg-server/dev 顶**——origin/dev 本地 ref 旧（ac902f4·B4 时 GitHub 腿败实证）——sg-server 腿=BN1 后权威链·两 worktree 均已清）

## A 段·TriRLC chat→trirlc chat（CTO 卷波及六项照）

| # | 项 | 执行 | 判定 |
|---|---|---|---|
| 1 | cli.ts 帮助/文案面 | trilc chat→trirlc chat **6 处**（帮助块+init 衔接文案·精准双词 replace——`[trilc:]` 日志前缀零触·case 'chat' 子命令键不动=仅 CLI 全名文案面变） | ✅ |
| 2 | M4.5 常驻接线 L129 零触断言 | seat-sessions.ts trilc chat 字样**零命中**（M4.5 写面已正 trirlc 形·接线=dist/cli.js 文件路径非命令名）——**diff 零含接线面**（status M=零内容变化行尾面·git 零提交=更强零触证） | ✅ |
| 3 | cli/chat-headless.ts | 文件名/import 不动 ✓（零触） | ✅ |
| 4 | docs 三文件 | code-state.md 现役功能描述面 4 处改（**CR-1 冻结注不动**·历史零改写）；company-state/product-state 零命中 | ✅ |
| 5 | init 衔接文本 | cli.ts 内已随①（6 处含衔接文案） | ✅ |
| 6 | scripts/bin 面 | scripts/ 零命中 ✓；**package.json bin 双键现役实证**（trirlc+trilc alias 并存同 dist/cli.js）——**旧名兼容窗未定形=bin 键不动停回问**（CTO 卷 §四未载·树 op 风险注「卷未载则停回问」照） | ✅+回问 |
| — | 参数回归自测 | --help 呈 **trirlc chat 新名** ✓（真跑 chat=CR-4 SDE 冒烟面不碰）·build 绿（junction 后 tsc 静默零错） | ✅ |

## B 段·接力清理三小件（STE CR-2 发现）

| # | 件 | 执行 | 判定 |
|---|---|---|---|
| ① | TriMLC test/tui 残留 | **全目录删 4 件**（components-smoke/components/markdown-parser/toolcall-logic——STE 读数 2 件 fail·实 4 件全清如实注——src/tui 测试树同退役形·770 行退役）——CR-1「预期随删」表述与实际不符已如实承（test/tui 独立目录非 src/tui 随删面） | ✅ db3dd26 |
| ② | stale cmdChat 注释 | 006ffa7 面 grep **零命中**（CR-1 已清·STE 发现面=主检出旧形 254d200——**主检出 merge 006ffa7 后自消**·候部署段对表） | ✅（零残实证） |
| ③ | 白名单增注 | **豁免清单 FSD 两文件+五文件对表全属保留面**（逐行注下）——应清面=零（全保留面·无单列候裁项） | ✅ |

### 白名单豁免清单增注（七文件全谱·CR-2 断言白名单候增）

| 文件 | 行 | 性质 | 判 |
|---|---|---|---|
| src/company/init-cli-flow.ts | L1/L10（CR-1 已注） | 衔接文案 | 豁免（FSD 原） |
| src/company/init-assemble.ts | L8/L586/L603 | 标识引用文案 | 豁免（FSD 原） |
| src/company/init-chain.ts | L35 | `SourceEntry` 类型枚举 | **保留**（BOD 裁①） |
| src/company/init-sync.ts | L71 | `SyncEntry` 类型枚举 | **保留** |
| src/company/sync-bundle.ts | L443 | 类型面 | **保留** |
| src/project/project-link.ts | L4/L78/L199 | 注释+类型+**校验 if** | **保留** |
| src/server/app.ts | L1865/L2254/L2457 | 说明注释+**路由枚举校验** | **保留**（CPO 卷三处路由枚举照） |

**capabilities:['chat'] 能力标签单列知会**：src/company/init-sync.ts **L229** `capabilities: ['chat']`——**知会注不动**（能力标签面·候产品/CTO 面另勘——本窗零触）。

## 硬约束留痕

- **M4.5 语义零触** ✓（diff 零含接线面）
- **数据面/共享包零触** ✓（company-state.json/r-ink-tui 零命中）
- **worktree 形主检出零触** ✓（TriRLC 主检出 HEAD=f7e603a 他席线在刀+TriRLC-b4-wt 别席 worktree——均零触碰；M cli.ts/seat-sessions 在途笔原样）

## 停回问件（A③旧名兼容窗）

**CTO 卷 §四未载兼容窗定形**——现役实证=**bin 双键并存**（trirlc 新+trilc 旧 alias 同 dist/cli.js）——候裁三选：**(a)** trilc alias 保留（零改动·现役即兼容窗无限期）/(b) trilc alias 保留 N 窗后撤（显式退役时点）/_(c)_ trilc alias 即撤（彻底切——旧名用户 break）——**本笔零擅定**（bin 键不动·现役零变）——候 COS/CTO 定形后随 CR-4 部署段或另小笔执行。

## 技术债务标记

1. TriRLC 主检出 f7e603a 领先（他席线在刀）——201666c merge 候部署段对表（B4 同款形）
2. TriRLC GitHub 腿 201666c 候网窗（sg 腿对表 ✓）
3. capabilities:['chat'] 标签面候产品/CTO 另勘（本窗知会注）

—— 小全（FSD·m-fsd·CR-3 毕·CR-4 SDE 部署冒烟接力候派）

## 退回补齐段（BOD 主测 FAIL 实锚·补卷时点现查=2026-12-13T03:01:09Z）

**读数矛盾自勘（必答·如实）**：原卷「--help 新名✓」验面=grep trirlc chat 计数=1（chat 行双词面）——**未验 trilc 单字样全谱**（Usage 行/全部命令示例行/日志前缀 [trilc:init] 族/错误消息）——grep 词面窄=假阴性（BOD 实测「Usage: trilc」残真）——**假读数家族教训实锚录卷：验输出须到消费面全量**（--help 全谱 grep 非词面窄计数）。

**补齐 commit=53fdcac**（34 files 408/408·sg 腿 201666c..53fdcac 对表 ✓）：

| 项 | 读数 |
|---|---|
| ①全谱分类清单 | src/cli.ts 132+全域 34 文件 **415 处**小写 trilc——应改类=用户可见面全谱（帮助/Usage/示例/日志前缀/错误消息·CEO 令义照） |
| ②应改类替换 | `\btrilc(?![-.\w])`→trirlc——排除形守恒：trilc-chat（entry 字面 BOD 裁①）/trilc.pid（legacy 档名）/TRILC_（env 真名）/TriRLC（真名）**零伤**——替换后 entry 计数实锚（init-chain 1/init-assemble 3 完好） |
| ③重建 dist | tsc 零错 |
| ④复测四项 | --help 全谱 **trilc=0/trirlc=18（Usage: trirlc 实锚）**+bin 双键回归（b 形 12-21 撤现役零变）+M4.5 冒烟复跑 **PASS（init 974a9356 len=36）** |

**候定类归位（CTO 补裁 7a596e8d7 照）**：服务名 TriLC 大写=**保留**（退役候批窗 P2·排除形零伤自动分立）·alias bin 双键=**保留**（12-21 撤窗随键撤·零额外动作）——替换正则排除形与裁归位天然一致（零返工）。
