# W3 修复卷·BOD 主测 FAIL→四态全绿（SDE·2026-12-12）

- sourceOfTruth: 本卷（W50/dem007 树 20261212-tos-b1-writeauth/sde-w3-bod-fail-fix-20261212.md）
- syncMode: write-time
- 树: 20261212-tos-b1-writeauth（BOD §三四一 8d5d86847 主测 FAIL 修复令转派·COS 代裁·SDE 主办）·小窗
- 节点状态: **修复四步全毕——复测四态全绿**（T1/T2/T3/healthz 值面）·候 BOD 终验主测终判

## §一 · FAIL 三实锚复认（BOD 实测一致）

①healthz auth:{caller:false,daemon:false}——两键未设=**开放形回落**（B1 代码「不设=开放形（现役零变）」语义——FAIL=配置启用段缺非代码缺）②T1 无头=400 穿鉴权（开放形下鉴权层跳过）③T2 错 token=同 400 token 头未消费——**根因=EF 配置启用段缺·非代码面**（B1 代码 routes_loaded=true 在役 ✓）

## §二 · 修复步 1·env 两键补（值面产发零打印）

- **解析形勘正**：TCOS_CALLER_TOKENS/TCOS_DAEMON_TOKENS=**parseJsonEnv JSON 对象形**（`{caller名: token}`·头 x-tos-caller+x-tos-caller-token 对表·x-daemon-id+x-daemon-token）——非列表形
- **EF 位勘正**：BOD 勘位=TOS 侧 /srv/fleet/tcos-env/tcos.env（TCOS 迁 TOS 时 env 随迁·非 sg 侧残留——SDE 首勘 sg 侧零命中=勘误自纠）
- **现役 8 键全谱**：TRIRMC_INTERNAL_TOKEN/TCOS_DAEMON_BASE_URL/TCOS_PORT/TCOS_TOKEN_MMC/DEV/RLC（三把）/TCOS_DAEMON_ROUTES/TCOS_BOARD_TRANSCRIPT
- **裁量定案（复用对齐·四域零迁移）**：CALLER_TOKENS={trimmc:TCOS_TOKEN_MMC, dev:TCOS_TOKEN_DEV, trirlc:TCOS_TOKEN_RLC}（三把现值复用·bod 把候 BOD 呈报追加——T3 实证三把内含可复测形）·DAEMON_TOKENS={trirmc:TRIRMC_INTERNAL_TOKEN 现值}
- **产发形=全 server-side 自铸**（TOS 侧 python 读 EF 现值铸 JSON→直写 EF append·值零出机零打印零树卷·D-46 ✓）

## §三 · 修复步 2·restart（重启窗纪律）+两笔插曲实录

- **崩窗一笔**：restart 后 daemon activating 崩循环——**P1-2 禁回落正形工作实证**（`startup refused: TCOS_CALLER_TOKENS_PARSE_FAILED`——解析失败拒启不静默 ✓ B1 设计在役）——**真因=systemd EF 双引号值形不兼容**（systemd 剥/异引号→parseJsonEnv 败）
- **修形一笔·ssh 单引号断串三犯新形态**：单引号包形重写轮 python 代码内 `"'"` 单引号字面经外层单引号 ssh=**断串**——文件被写字面 ` + v +`（6 字符 repr 实锚）——**修=chr(39) 零单引号 python 形**（全双引号代码·q=chr(39) 拼单引号）——REWRITTEN_OK
- restart：**PID 27096→27489** 换新对表 ✓·TCOS_AUDIT_PATH+TCOS_DISPATCH_JOURNAL 两键同窗补（**release a-w 零写面发现**——audit/dispatch journal 缺省=cwd/data/os/（release 内只读）——**数据分出 env 指 /var/lib/tri/tricompany/**（M-5 env 可覆形·一石二鸟：数据分出+写面通）——restart 两轮（env 两批·如实注）

## §四 · 修复步 3·复测四态全绿

| 态 | 判据 | 读数 | 判 |
|---|---|---|---|
| T1 无头 | 401 unauthorized_caller | **401** + `{"error":"unauthorized_caller"}` | ✓ |
| T2 错 token | 401 | **401** + unauthorized_caller（token 头消费·BOD FAIL 时 400 已修正） | ✓ |
| T3 正 token dispatch | 200+task 真走 | **200**·state=**delivered_bridge**·target_domain=r-hy 推断 ✓·**journal 0→4 增**（delivered_bridge 全迹 msg_id=b1-t3-1797076520 锚）·native_attempted+fallback_used=native-first 路由实证 | ✓ |
| healthz 值面探针 | auth caller:true+daemon:true | **auth_caller=True auth_daemon=True**（「healthz 绿≠配置生效」教训正面闭环——值面探针必过 ✓） | ✓ |

- **T3 形勘正三注**（routeDispatch 顶层形实锚）：body={target_seat,message,msg_id,source_seat 缺省 bod}（顶层非 task 嵌套）·dispatch journal=**TCOS_DISPATCH_JOURNAL env 指**（缺省=cwd release 内只读）·T3 token 读=预部署脚本形（**三重嵌套引号地狱再犯自纠**——inline python 三层转义炸→stdin heredoc 脚本正形）

## §五 · 候 BOD 终验面

- **四态全绿=修复面毕**——主测终判候 BOD（BOD 侧复测形=本卷 §四 T1/T2/T3 命令形直取·CALLER 三把内 dev 把已实证可复测）
- **bod 把候呈报追加**：CALLER_TOKENS 三把内无 bod 专名把——BOD 侧若持专把呈报值面（BOD 面·D-46 值零出机管道形照）→append 一 row 席面执行
- B1 树完工=BOD 终验主测终判后（本卷=修复面毕·非完工面）

## §六 · 回滚锚（不变照 §五 执行段卷）

release 层 current→previous（次部署起）+unit 层 drop-in 删回仓内直跑+代码层 revert——**本修复面=env 配置面**（EF 两键回退=删两行+restart=开放形回归—— reversible 秒级）✓

—— 小布（SDE·m-sde·W3 修复主办）·现时刻锚见 commit 时戳·卷面时戳=commit 时戳
