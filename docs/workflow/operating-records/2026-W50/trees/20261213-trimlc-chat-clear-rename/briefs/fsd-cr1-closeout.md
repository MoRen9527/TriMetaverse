# CR-1 收口 brief（TriMLC chat TUI 清除·第一段）

- tree: 20261213-trimlc-chat-clear-rename
- author: FSD 小全（m-fsd·CR-1 主刀）
- date: 2026-12-13T01:59:04Z（收卷时点现查原值）
- 授权链: COS-AUTH-20261213-CR01（COS 派工）+COO 联署 5591e7dc2+BOD 三项处置定谳+CEO 双段施工令 09:39
- **commit 锚: TriMLC 006ffa7**（origin ssh 腿+sg 腿双推讫·ls-remote 对表 ✓ 006ffa71·254d200..006ffa7）
- 施工形: **worktree**（BN1 先例·基底 254d200 干净——主检출在途 untracked 笔面零触碰·worktree 已清=node_modules junction 断链先于 remove）

## 步骤逐条（派工令五条照）

| # | 步骤 | 执行 | 读数 |
|---|---|---|---|
| ① | 删 src/tui/ 全目录 | git rm -r src/tui——**git 管 209 文件全目录清**（CTO 卷「35 文件」=ts/tsx 代码面描述·全目录删形含档面=209·差异如实注卷）·1.8M 面退役 | ✅ 213 files -32754（总 diff） |
| ② | cli.ts 四处接线删+衔接边清 | chat 帮助行（L40）+--agent 参数行（L58）+**cmdChat 函数体（实勘 L455-585·CTO 卷「约540」估差如实注）**+case 'chat' 分发+L740 提示行——边界断言（removed 含 runInitCliFlow=整块） | ✅ -5917 chars |
| ③ | code-state.md 冻结形加注 | 文首注一行「**[2026-12-13 CR-1]** trilc chat 已清除 2026-12-13·历史记载保留（BOD 裁②…）」——历史记载零改写 | ✅ |
| ④ | 三项处置零触确认 | company-state.json **零命中 diff**；r-ink-tui **零命中 diff**（hardRules 机械闸过）——init-cli-flow 模块+entry='trilc-chat' 字面值零触（BOD 裁①·CPO 卷「entry 改名非删除」照） | ✅ 违=FAIL 双闸零触发 |
| ⑤ | 构建绿+deps 候勘清 | tsc 零错（两轮：删后+deps 清后）；**tui-only 依赖八键清**（@alcalzone/ansi-tokenize/bidi-js/cli-boxes/chalk/auto-bind/react/yoga-layout/@types/react——逐键消费面勘=删后 src 零 import·lock-only 收敛 **node_modules 零触**）；key-cache.ts=daemon 通用**保留**（L541 文案微改 chat→CLI·TUI removed 注） | ✅ |

## 门禁面预演（CR-2 独立验候）

- **chat 命令注册面零残留 grep**：case 'chat'/cmdChat/命令表=**零命中** ✓；init-cli-flow/init-assemble 文案面残留=**豁免清单随卷**（entry='trilc-chat' 字面值+衔接文案——BOD 裁①数据面/CPO 卷「标识改名非删除」承——CR-2 断言白名单候增此两项）
- **快照回归**：worktree 840 案 832 pass 8 fail——**8 fail 全既有族**（dedup×4=qa-json-runtime-stub 族/replay-flow/P0 端到端/FADE-ASSESS×2=并发隔离族——**主检出基线 7 fail 同族对表**；FADE 文件单跑两环境 38/38 零 fail=隔离族实证）；案数差 29=tui test 族随删（预期面）
- **init 独立可达注**：cmdChat 为 init-cli-flow 唯一 CLI 入口——删除后 CLI 面 init 入口缺=**CPO 卷「CEO 重开业 TriPilot 单入口」观察项承**（CPO 卷不裁挂观察——本段零新增 init 命令照步骤五条；TriPilot 入口独立存活实证=tripilot entry 独立枚举）

## 硬约束留痕

- **主检出在途笔零触**：worktree 施工（junction 断链先于 remove·PS 穿链接教训防）——主检出 status 残余=原 untracked 族原样
- **M4.5 常驻接线语义零触**：TriMLC 面 M4.5 接线（session-bridge 族）不在本笔任何 diff——零触 ✓
- **值面/数据面零触**：company-state.json 数据面/entry 字面值/r-ink-tui 共享包全零命中

## 技术债务标记

1. init CLI 入口缺（CPO 卷观察项承·CEO 重开业场景 TriPilot 单入口——候产品面另勘）
2. package-lock 与 node_modules 收敛差（lock-only 形——npm i 全量收敛候部署段 CR-4）
3. CTO 卷行号估差如实注（cmdChat 585 非「约540」/209 非 35——清单勘定面供 CR-2 对表）

—— 小全（FSD·m-fsd·CR-1 毕·CR-2 STE 门禁接力候派）
