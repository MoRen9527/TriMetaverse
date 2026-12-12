# W3 终验修复卷·r-local 腿凭据漂移对齐（SDE·2026-12-12）

- sourceOfTruth: 本卷（W50/dem007 树 20261212-tos-b1-writeauth/sde-w3-bod-finalfix-20261212.md）
- syncMode: write-time
- 树: 20261212-tos-b1-writeauth（BOD §三四二 c1244ebb9 终验修复令·荐形 a·COS 代裁·SDE 主办）·小窗
- 节点状态: **修复四步全毕——T3 r- 路复测 200 delivered_bridge（r-local 腿 escalated 消·漂移修正实证）**·候 BOD 终复测主测终判

## §一 · P0-1 终验 PASS 复认＋新缺陷实锚（BOD 深读数一致）

- **P0-1 四态独立实测全绿**（BOD 终验 PASS·修复面毕确认 ✓）
- 新缺陷：T3 深读数 **r-local 腿 escalated**——TOS env TCOS_TOKEN_RLC（sha8 76f3e3533a38）≠dev TRILC_INTERNAL_TOKEN（sha8 **b6f72424d7a7**·恰与 TCOS_TOKEN_DEV 同值）=**凭据漂移**（M4.5 RLC 值与 dev 对齐·TOS 部署段复制时漂移）·链形三段隧道全通·纯 token 值不匹配

## §二 · 修复步 1·RLC 值对齐（值面管道形零打印）

- **值源定位实锚**：dev TRILC_INTERNAL_TOKEN=**bash 继承 env**（Windows user env→子进程继承形——TriRLC 根面零 .env/cmd·grep 递归 node_modules 炸二犯自纠）——`$TRILC_INTERNAL_TOKEN` 直读 **SHA8=b6f72424 对表 ✓**（LEN=64·SRC=bash-inherited）
- **管道写形**：`printf '%s' "$V" | ssh tos python3 stdin 读→EF 单键替换`——值全程 bash 内存+ssh stdin·**零打印零命令行零树卷**（D-46 ✓）——**RLC_ALIGNED** ✓

## §三 · 修复步 2·restart＋healthz 探针

- **PID 27553→27719** 换新对表 ✓·active ✓
- healthz 四读数全过：ok=True·routes=True·**auth_caller=True·auth_daemon=True（保持）**·**uptime=3（重置 ✓）**

## §四 · 修复步 3·T3 r- 路复测（target r-cos·对照 r-hy 通形）

| 面 | 读数 | 判 |
|---|---|---|
| T3D_CODE | **200** | ✓ |
| 路由 | target_seat=r-cos→**target_domain=r-local**（**FAIL 同腿实弹**） | ✓ |
| state | **delivered_bridge**·lifecycle=accepted | ✓（BOD 期待值精确命中） |
| native/fallback | native_attempted=false·**fallback_used=false**（对照首 T3 r-hy 形=native+fallback 双 true） | ✓ 纯 bridge 直投形 |
| **escalated 面** | BOD FAIL escalated→修后 **delivered**（漂移修正实证） | ✓ |
| journal | 6→**8 增 2 行**（delivered_bridge 全迹·msg_id=b1-t3r-1797077178 锚） | ✓ journal 有增 |

## §五 · 步 4·候 BOD 终复测

- 修复面毕（四步全毕）——**BOD 终复测 T3 后出 B1 主测终判·全绿=完工**
- 边界照令：形 b（dev daemon 门值）不动 ✓·TCOS_TOKEN_RLC/DEV 语义重叠（双键同值异名）候治理窗不扩大 ✓·m-duty-/mlc- 两腿不启用不测（防成环令·CEO 主测路径=两 R 路）✓

## §六 · 回滚锚

EF 单键回退（TCOS_TOKEN_RLC=76f3 漂移值回写+restart）秒级+三层锚照执行段卷不变——本修复面=单键值对齐（reversible 秒级）✓

—— 小布（SDE·m-sde·W3 终验修复主办）·现时刻锚 2026-12-12T12:06:47Z（粘贴原值）·卷面时戳=commit 时戳
