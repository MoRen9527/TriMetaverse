# B8-3 实现段卷（D-7 竞态用例+九项门禁+管理器固化·三件全毕）

- **tree**: 20261213-tos-b8-resident-bridge（BOD 裁③扩席前置·施工段 2026-12-13T12:43-12:56+08·落卷时点见尾戳）
- **operator**: FSD（小全·m-fsd）
- **码锚**: TriMLC 仓 **9f170d8**（seat-resident-keeper.ts 256 行+test 146 行·本地 dev 顶·GitHub 腿网窗挂账）

## 件一 · D-7 三组竞态用例（5/5 PASS·spawn 注入桩形零真进程零挂）

| 组 | 用例 | 断言面 | 读数 |
|---|---|---|---|
| ①exit 回调身份 | 杀旧进程→重启新进程→**迟到旧 exit 重放** | 新 proc 不被删（身份核删 `cur===ref` 才删）+`stale-exit` 事件在卷 | PASS |
| ②stdin/child error 监听 | 写毁 stdin（EPIPE）+destroy 路径 | `stdin-error` 事件捕获·宿主活体（keeper.list() 不炸） | PASS |
| ③sessionStore 原子写 | tmp+rename 连写两轮 | 终态完整 JSON+`.tmp` 残留零 | PASS |
| +拒启面（裁③） | mode 非法/resident 缺 sessionStore/缺 agent | validateEntry 拒+`refuse` 事件+零 spawn（防纯 -n 新档·F-3） | PASS |
| +D-6 钉死形 | buildResumeArgs+env 清面 | `--resume <sid>/--agent/--verbose`+零 `--fork-session`（属主模型）+ANTHROPIC 四变量清 | PASS |

全仓回归 **798/805**（7 fail=既有域 REQ-018/replay-flow/P0 端到端/QA-B/D/FADE×2·零涉新件·逐族归因如实载）。

## 件二 · 九项门禁对照卷（M-1~M-9·联审 M 表口径照 v1.1 吸收面）

| # | 门禁项 | 吸收位 | 实现段状态 |
|---|---|---|---|
| M-1(P0) | 会话属主模型 | v1.1 §〇 形甲 | **已实锚**（灰度首席切换卷·同 id 恒持+两源一致断言） |
| M-2 | 投递确认两段形 | v1.1 ④ | 过渡 waiter 形 keeper 内建（240s 梯语义）·**B7 异步 202/delivered_resident=桥接线候批** |
| M-3 | 超时→interrupt→串轮防 | v1.1 ④+D-3 | 协议真值已勘（error_during_execution）·帧形实证过（首项卷）·**投递面接线随批** |
| M-4 | 身份链 msg_id 去重 | D-4 | 信封定形已承（[TCOS_DISPATCH msg_id nonce source_seat]）·**daemon 去重/journal 记 delivery_form=桥接线随批** |
| M-5 | 输入仲裁队列 | D-5 | **候批**（per-seat 队列+CEO 优先·与 B10 共用层——单独立件面） |
| M-6 | mode 禁热翻 | v1.1 ③ | keeper 内建（roster mode 唯一载·drain→交接流程·拒启不回落）✓ |
| M-7 | 拉起参数钉死 | D-6/D-7 | **全内建**（--agent/--verbose/固定 cwd/清四变量/permissionMode+model roster 字段化+D-7 三正形）✓·TriRLC 参考件 B4 缺陷=BN1 已修（01a38ad） |
| M-8 | 灰度回退可证性 | 门禁④ | 回退演练 1 次已实锚（48s 全环·灰度首席卷）·**基线 J6 采/真实任务接收读数/回退第二演=扩席窗随批** |
| M-9 | 容量 | v1.1 ⑦ | 本机 headless 实测候扩席回填·**sg 实测余量=第二波硬前置** |

## 件三 · 管理器固化（TriMLC 9f170d8·四项手工形注全转正）

| 手工形注（灰度首席卷 §四） | 固化形 | 实锚 |
|---|---|---|
| pid 双源对表 | init 行 session_id 对表更新 sessionStore（属主 id 真值=live 进程持有为准·v1.1 §〇） | 件内建+用例面 |
| permission-mode 对齐 | roster 字段 permissionMode/model 显式化（D-6） | 字段化内建 |
| 自愈自动形 | `checkAndRevive` interval（抖动间隔 env）·exit→检→重拉 resume 同 id | **活体环全绿**：boot pid 20732→kill→exit→**11.2s 自动 revive pid 17340 同 id** restarts=1→live 册 idle |
| 非手工形 | keeper 独立宿主进程（node bin+schtasks 跑形·管理器代码面 TriMLC 仓） | 9f170d8 |

**附加勘障两笔（如实）**：①`claude.CMD` 壳 spawn ENOENT/EINVAL 双面（Node 非 shell 对 .CMD 强制 EINVAL·CVE 面）——**resolveClaudeBin 正形=claude.exe native build 直跑**（D-8 钉死形更贴·`C:\nvm4w\nodejs\node_modules\@anthropic-ai\claude-code\bin\claude.exe` 实锚）+needsShell 精确回退；②esbuild win32-x64 缺装（tsx 跑面）——`--no-save` 补装零 manifest 改。

**零触现役照守**：m-rdt 现役 keeper 任务零改（pid 7288 在役未扰）——验证面=独立测试席 b8-probe-keep（孤儿清毕·验收件不进生产位）。

## 候令面

- 灰度扩席一波（3-5 席·候选序 COS 裁量呈 BOD）——keeper v2 切换形+roster mode 批量落位+回退第二演+真实任务接收读数随批。
- 桥投递接线（M-2/M-3/M-4/M-5 四候批项+B7 异步 202）=下一实现段面。
- B8-4 主测窗候 BOD。

—— 小全（FSD·m-fsd）·落卷时点=2026-12-13T12:56:1x+0800（date 纪律·commit 时戳为准）
