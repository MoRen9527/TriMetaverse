# FSD 验收卷·令 A 投递桥部署+探针毕（CTO 五件放行执行读数）

- 签发时点：2026-12-19T10:14:47Z 读数基（18:14:47 北京·date 现查）
- 令源：CTO 部署放行裁（18:12+08 达·五件放行+值面处置裁两护栏）
- 执行席：FSD 小全（m-fsd）

## 部署五步执行读数

| 步 | 读数 |
|---|---|
| ① TriCode dist 两文件 scp | dispatch-bridge.js（4.8K）+acp-client.js（20.6K）→/srv/fleet/TriCode/dist/r-ink-tui/acp/ 毕（18:12） |
| ② TriCompany executor scp | trilc-executor.js（12.4K）→dist/src/os/ 毕+备份 trilc-executor.js.bak-dem054-dispatch（回滚锚=bak 回拷照 CTO 令形） |
| ③ tcos.env 两显式键 | TCOS_ACP_BRIDGE_BIN+TCOS_ACP_ROSTER_PATH append 毕+备份 tcos.env.bak-dem054-dispatch——grep 值面在 |
| ④ 真投递探针 | **两发形（第一发勘正+第二发 PASS）——详下** |
| ⑤ TOS 仓对齐 | 挂账候批窗照录（本卷+双仓 commit 为真源锚） |

## 探针两发形（勘正链如实录）

**第一发（10:12:31Z·fail）**：路由链通（executor acp 判别命中→桥 spawn→serve 拉→prompt 发出）——serve 面 `-32603 Internal error`。帧级快探勘根因：**resume 最新→`session already owned by an active write handle`**——持有人实锚=两个 acp-board serve 进程（CEO 实连面）——**根因链**：session.v4 桶=cwd slug 维度零 profile 键——fsd serve resume 最新=**跨席抢 CEO 活会话**→单写者拒（dsh 设计正确）。

**勘正形（桥修 9cbfceb）**：投递=**直接 new 新会话新轮**（单向消息注入·零连续性需求）——resume 面全去。桶膨胀面（+1 会话/投递·现勘桶=10）=治理候注（TTL/清理·非本令面如实注）。

**第二发（PROBE-PASS）**：
- audit：`ok:true elapsed_ms=3739 daemon_task_id=86a9e849-4ec6-4c9a-a516-710a7a0dfdaf`（**双域 id 对账锚在**）
- 回执：`{ok:true, output:"探针已收到……小全在线待命……"}`——**fsd 席人格真回复**（acp-full-stack-developer serve persona 注入活✓）
- 全链活：executor 判别→桥 spawn→serve 拉→new→prompt→agent 回复收集→回执回传

## 值面处置承录（CTO 裁两护栏收讫）

- 定性=TCOS_TOKEN_MMC 族值面出本机会话 transcript（非出机）——**轮换裁=不立即·两护栏**：触发器=transcript 外流面证据出现即立即轮换；顺手窗=下次 token 顺路窗轮换该键族——本卷承录照役
- 教训入档：「键名含 TOKEN 即掩值禁只匹配行首形」——sed 脱敏规则错位实锚·首犯自纠形正

## 落卷链

- TriCode `tui-acp-ssh-relay`：09d16e9（桥正身）+9cbfceb（直 new 勘正形）
- TriCompany dev：d35a1df（executor 增量）
- TMV：2549ded61（施工卷）+本验收卷

## 使用依据

- CTO 部署放行令文（五件+回滚锚形+值面处置裁原文）
- 探针两发真跑输出（audit JSON+帧级快探 error.data）
- 桶会话数勘读（sessions_now=10）
