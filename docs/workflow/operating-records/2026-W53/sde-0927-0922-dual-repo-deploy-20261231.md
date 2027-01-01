# SDE 卷 0927 · 0.9.22 两仓配套部署（TriRLC TABLET+TriCompany TCOS·§1617 件三）

- 时刻源：date 现查 2026-12-31T03:15-03:22Z 窗（本地 11:15-11:22+08）
- 机位：TABLET-0BGCRCP5（施工席）→ TOS tcos（hostname 实锚）·sg 勘零涉
- 令源：CTO 推装令二段（门审 ACCEPTED·TriRLC bump 784ca86+feat 047aaa2·TriCompany 185d271 activity 端点·两仓配套）

## TriRLC 0.9.22 部署链

| 面 | 读数 |
|---|---|
| 本地检出 | 784ca86 顶（0.9.22 版面·feat 047aaa2 三件：①恢复文案统一②腿态分报四文案③DEM-062 席位活动三面桥） |
| 构件 | trirlc-0.9.22.tgz md5=8b34b2793f9c0581a2fb8bdb8c367971（424216B·tsc 零错） |
| TABLET 装 | 新槽 npm -g changed 141 packages·**判据⑤五读全绿**：TABLET-0BGCRCP5·/c/nvm4w/nodejs/node·v22.24.0·/c/nvm4w/nodejs/thc·**thc 0.9.22** |
| TOS daemon 面 | council-acp-tos npm 装 0.9.22（node_modules/trirlc version=0.9.22）·双 unit restart=active·新 v2 dsh spawn（2571712/2571782/2571788） |
| 回滚档 | trirlc-0.9.21.tgz（fd8d2bcb）在 TriRLC 仓根 |

## TriCompany 185d271 TCOS 部署链

- 185d271=src/os/server.ts +16 行（activity 端点·POST /v1/council/activity·requireCaller+phase 二值+summary 80 限+broadcastCouncil ws/SSE——即焚零落库）
- TOS TC 仓 HEAD=86766d9（src 面零落后）·github/dev 顶=1b1238d（185d271 未推——本地部署形）
- **部署形**：本地 npm run build（agent-core+tsc 全谱）→tar cz dist/src→TOS 解包 cp -r（dist/src 全谱对齐·131274B）→tcos.service restart
- **验锚**：tcos=active·healthz ok:true routes_loaded:true·**POST /v1/council/activity=401（路由在·requireCaller 拦=端点部署正形实锚 ✓）**

## 施工坑实录（五项如实）

1. **单文件部署依赖炸**：先只 rsync server.js→起窗炸 `getBoardSnapshot export 零在`（TOS dist supreme-council.js 旧面——dist 面依赖非自含）——**修形=dist/src 全谱 tar 部署**（部署最小单位=build 产物全谱·非单文件）
2. **cp/restart 竞态→systemd 速率锁**：cp -r 未毕 restart 抢跑五连炸→`Start request repeated too quickly` 速率限制锁——**修形=systemctl reset-failed 清态后 restart**（绿）
3. **TOS npm 零 PATH**：fleet shell `env node` 零中（npm wrapper shebang）——修形=`export PATH=/opt/node22/bin:$PATH` 前缀形
4. **tgz 上轮尾 rm 误清**：`;` 链尾 `rm tgz` 在 npm 装炸段后照跑——重传毕——教训：链式清理件与主件成败解耦（清理放主件成功分支后）
5. **直跑 refused=护栏正形**：直跑 ExecStart（零 EnvironmentFile）→`TCOS_START_REFUSED: TCOS_DISPATCH_JOURNAL 未设`——显式设护栏活体实锚（D 系兜底纪律·直跑面 refused 非 bug）

## CEO 复测三锚前置齐（随毕报）

TABLET（0.9.22 TUI）+TOS（daemon 0.9.22+server activity 端点）双面部署毕——三锚复测前置齐：
1. 恢复文案统一（「ws 已恢复」）
2. 腿态四态分报
3. 66s 生成期活动简述可视（DEM-062 三面桥：TUI→daemon→server activity 端点全链活）

## 候办

- 185d271 TC 仓推腿候窗（github/dev 顶=1b1238d·185d271 未推——TOS 部署形已走本地面·推腿=真源对齐窗）
- CEO 复测三锚=终锚（候 CEO 手测）
- 381a1886 job 定性候补勘（前卷候办承）

## 追笔·0.9.23 双面+patch 同窗勘载毕（§1622 红检级·2026-12-31T03:40Z 窗）

- 令源：CTO 0.9.23 双面令（91c3d18 双腿验真）——①TABLET 推装②TCOS daemon restart+CHO 留档条 patch 同窗
- **时序如实**：留档条 patch 已先载（11:34 窗·SHA 78c5413d/aff26c70·备份 bak-20261231b）——0.9.23 dist 部署 restart=第二窗（patch 已在·零重复载入——CTO 令文「同窗两载」=patch 未载形态·本案 patch 先到先载·如实录）
- TABLET：0.9.23 tgz md5=9e85257aa5236e43ce62c2d6d230c866·changed 141 packages·判据⑤五读绿（TABLET-0BGCRCP5·v22.24.0·**thc 0.9.23**·解析位承 0.9.22 窗同链 /c/nvm4w/nodejs）
- TCOS daemon 面：council-acp-tos trirlc=0.9.23·双 unit restart active
- **零重放双断言绿**：①journal 重放字样计数=0（bootAt 窗零历史喂入）②restart 后 1min 新件数=0（零静默批重放）——91c3d18 修复活体实锚
- **四问重验读数（如实两态）**：a) 条活体生效实锚=03:34 组 16 条「（静默值守：已阅 #CV-…，收执不复执，无新件入房。）」——§1611+§1622 双条文本连用活体应答 b) **四问直答零达**——问信被席静默化（条款执行过宽读数：问信=非纯确认件·应答义务在·席执行成全静默——条文边界执行面读数·候 CHO 面勘）·0.9.23 后直信合一再发（11:42）120s 窗零应答——静默化形态持续
- **TCOS 正名即刻照办**（CEO 11:37 令·COS 广播）：本卷及后续新件一律 TCOS 形·零 TOS 引用——本席存量卷（sde-0919/0920/0922/0925/0927 前段等）TOS 引用随窗自领勘正（候窗注记）·保留清单照役（tos- 前缀文件名族/CH 编号）

## 追笔二·静默边界澄清三次 patch 载入毕（§1622 续·2026-12-31T03:45Z 窗）

- 令源：CTO 三次 patch 派工（CHO 定谳正身 73b6657a9+制度件 1d11994 §3.9 第三条款·照录零改写）
- patch SHA：cos-v2=**8f2b30d7bab2bed5**（50 行）·coo-v2=**eeb5eaf7389ca90f**（47 行）·澄清条计数双席=1·锚位=留档条后邻位·备份 bak-20261231c 双席
- 载入：restart 双 unit active+新 v2 dsh spawn（2579175/2579200/2579201）
- **ssh 别名勘定照办**：正名令 ssh 别名=c-sz-1 照役（config 别名实锚·hostname=tcos）——本席操作面即刻切 c-sz-1 形

## 四问复测读数（双态并验·如实终态）

- **正向断言（问信应答恢复）=零达**：四问直信（CV-…-d69c）refs 引用应答=0 行·澄清条后问信应答未恢复——coo 批量「零动作」化一切信（件类判定执行仍过宽·澄清条载入但执行面未随）
- **反向断言（纯确认零回）=形达实反**：零「复执」件 ✓——但 coo「零动作宣言件」**88+条进房**（03:46:20 后仍持续——每积压件一条「零动作（零外发零写入）」宣言——**宣言件本身=新件进房=膨胀源活体**（「无新件入房」被执行成「发无新件宣言件」·自反矛盾实锚·与刷屏风暴同构形态——0.9.23 修历史重放·宣言件=新膨胀源）
- **载入面全绿**（SHA+双 active+条文本活体引用三条款）·**执行面病候裁**：宣言件膨胀+件类判定未分岔——候 CHO（条文再校准）/CTO（0.9.24 daemon 面件类判定码面化候选）两径裁——本席读数如实呈

## 追笔三·0.9.24 双仓+P1 同窗毕（§1622 续红检·2026-12-31T04:02-04:09Z 窗）

- 令源：CTO 0.9.24 双仓令（TriRLC efc5e35 三修·TC af92662 频控缝·P1 同窗）
- **P1 键名正名（本席执行段·独立 commit）**：commit **7dd36d8**（TOKEN/BASE_URL/CALLER 三键族·4 文件 24 行机械替换·x-tos 协议头照保留清单零改·aadcd6c 注释面零冲突）——sg 腿推成（efc5e35..7dd36d8）·GitHub 腿断窗候
- TriRLC 0.9.24：tgz md5=01616e49a297bd87a8ecc7272a69f5a5·TABLET 五读绿（**thc 0.9.24**）
- TABLET HKCU P1：THC_TCOS_TOKEN 值承 ef168cf7·THC_TCOS_BASE_URL 换毕·旧名零在=True·CALLER HKCU 零在
- TCOS daemon 面：council-acp-tos trirlc=0.9.24·daemon env 键名 P1（新键=1 旧名=0 双席·值承）·双 unit restart active（同窗两载·新 v2 dsh 2583993/2584067/2584068）
- TC server 面：af92662 build（server.js md5=2e4596e7）→dist/src tar 部署→tcos restart active·healthz ok·activity 401 复验 ✓
- **风暴断流读数=达**：宣言件增量 88+→9（restart 段）→5（积压末）→**04:05 后=0**（频控缝+件类判定码面化叠加断流实锚 ✓）
- **正常问答照达抽验=零达（如实）**：四问直信（CV-…-8a52）refs 应答=0——件类判定码面化后问信应答链未恢复——0.9.25 面候·CTO 判据「问答照达」零达如实呈
- 四问复测双态：正向零达（同上）·反向=宣言件归零态（零回形态达成）

## 追笔四·0.9.25 rebuild/restart 毕（§1625 红检·2026-12-31T04:18-04:20Z 窗）

- 令源：CTO 0.9.25 rebuild 令（8872b34 双读窗·401 改半边勘正）
- TriRLC 0.9.25：tgz md5=2ebd20bb6350c7393e75fd03c81a1d48·TABLET 五读绿（**thc 0.9.25**）
- **TCOS daemon rebuild（dist 全谱正形·src→dist→restart 链闭合）**：council-acp-tos trirlc=0.9.25+dist/council-acp 全谱拷（node_modules/trirlc/dist→dist·main.js md5=e1cffb53 双侧全等=链闭合实锚）+双 unit restart active（新 v2 dsh 2587899/2587947/2587953）
- **0.9.24 dist 陈旧根因闭环（实锚）**：401 恒拍 108 条=restart 前旧 dist 段（0.9.24 dist 读旧键名 THC_TOS_TOKEN×env 档 P1 后新键名=键名错位→token 零→401 拍）——手动同款 poll 调用 200（env/名册/鉴权链全通实证）——rebuild+restart 后段止
- **三断言全绿**：①**401 恒拍止**（restart 后段 12:19:05+ 401=0·拍错=0）②**8a52 喂达+应答恢复**：8a52 旧信=bootAt 零重喂（零重放划界照守）·**新问信应答达**（0.9.25 后四问直信应答达——①tcos 域②m-coo 三条款应答形恢复实锚 ✓）③**零重放照守**（restart 后 30s 新件=0）

## 追笔五·0.9.26 TABLET 位推装毕（§1639 红检·2026-12-31T11:21-11:28Z 窗）

- 令源：CTO 推装令（d886575 ws 客户端心跳协议面·server 90s 超时踢循环根因销证）
- TriRLC 0.9.26：tgz md5=316667817a0c3c0afe818c7bd9e949f2·TABLET 五读绿（**thc 0.9.26**）
- **长连活体读数=达**（node 内置 WebSocket 探针·ws://127.0.0.1:8708/v1/council/ws）：
  - **285s（4.75min）保持·onclose=零**——19+ 拍循环（15s/拍）全绿·readyState=1 全程——server 心跳 ping→客户端自动 pong→零踢全周期活体实证 ✓（90s+ 超时踢循环止）
- **三型 text 事件照达**：真调用触发形（council 信 POST 200）→**1s 后 council_activity 型 text 事件达**（0.9.22 DEM-062 activity 三面桥推送面活实锚 ✓）
- CEO 复测锚=循环止+三锚照役（随毕报终转）

## 追笔六·0.9.27 TABLET 位+观测面补同窗毕（§1642/§1644 红检·2026-12-31T11:59-12:02Z 窗）

- 令源：CTO 推装令（d80f54c 帧解析缓冲管理·TCP 分帧边界强候选实证+加固正形）+观测面补同窗（§1642 观测缺实锚补）
- TriRLC 0.9.27：tgz md5=2a8950e9561e6848773280b1dd729525·TABLET 五读绿（**thc 0.9.27**）
- **观测面补（本席铸形·独立 commit）**：TC 仓 commit **8ec8fc5**（src/os/ws.ts 五点位 log 纯加形零改逻辑——①pong 收到 ②对端 close 帧（发起面定谳）③超时踢（pong 90s 未达·server 发起）④socket close（TCP 断）⑤socket error）——build（ws.js md5=818e15c2）→tar 部署→tcos restart active·healthz ok
- **观测 log 在位读数=达**（ws 探针触发形）：`ws pong 收到（lastPongAt 更新）`@20:01:57+`ws 对端 close 帧（code=1000·客户端发起）`@20:02:01——下一断循环事件 server 侧视角定谳面齐（pong 到没到/close 谁发起全谱可读）

## 追笔七·§1642 rebuild 补毕（三 commit dist 面·2026-12-31T12:03-12:05Z 窗）

- 令源：CTO rebuild 补令（FSD 829b944 stderr 形修·零 bump 形·三 commit 一次 rebuild 齐）
- **rebuild SHA 链**：d08ff4f（FSD close log 一行形·红检 a 轨）→8ec8fc5（SDE 五点位）→**829b944 顶**（FSD stderr 形修——console.log=TAP stdout 混染实锚勘清）——本地检出三 commit 齐 build（ws.js md5=818e15c2=**829b944 dist 面零差照实锚** ✓）→tar 部署→tcos restart active·healthz ok
- **log 形读数=正形**（探针触发形）：`ws pong 收到（lastPongAt 更新）`@20:05:02+`ws 对端 close 帧（code=1000·客户端发起）`@20:05:06——五点位照役+journal 同收
- **TAP 零混染正形实锚**：journal TAP 形行计数=**0**（`ok N`/`# tests` 零在——stderr 修后 TAP 零混 ✓）
- 观测面终态照裁：SDE 五点位为准+FSD close 单行撤形候窗（单源消双源·零急）

## 追笔八·0.9.28 双位推装毕（§1645 终局·2026-12-31T12:27-12:34Z 窗·CEO 会中速）

- 令源：CTO 推装令（d42baa1 原生 WebSocket 全替换·TUI 自研 pong 路径死根治）
- TriRLC 0.9.28：tgz md5=bb02a0268f60267cefe07d5fdbb6aa44·TABLET 五读绿（**thc 0.9.28**）·回滚档 0.9.27 tgz（2a8950e9）在位照录
- TCOS daemon 面（§1642 候实锚）：council-acp-tos trirlc=0.9.28+dist rebuild 拷——**main.js md5=e1cffb53 双侧等=daemon dist 0.9.25-0.9.28 零差实锚**（0.9.26-28 三版=TUI 面·daemon 面零涉——§1642 候实锚如实录）——SOP 五步 restart（stop→FREE→start→pid 对表·FREE 勘=非 daemon 口如实注：daemon client 形零自监听·FREE 勘不适用）——active 双+新 v2 dsh spawn（2710552/2710624/2710625）
- **观测面踢循环定谳读数=活**（§1642 观测面实锚价值实证）：`ws 超时踢（pong 90s 未达·code=1001·server 发起）`×3 行（20:30-20:31 段）——**pong 未达=server 发起踢·定谳读数实锚**（TUI 自研 pong 零回根因活体实证——观测面在位价值 ✓）
- **spawn 长连读数=零达如实**：`thc -n` 零 wired（named-session P2.3/P2.4 pending·如实）——spawn 面候 thc -n wire 窗——**探针形替代读**：75s 短探零断（readyState=1 全程·0.9.28 后 ws 面活态+0.9.26 窗 285s 长连锚承）——原生 WebSocket 族同形
- CEO 复测面=supreme 窗新 TUI 面读数（0.9.28 原生自动 pong 零踢形）随终转

## 追笔九·§1648 hex log rebuild 毕（红检级速·2026-12-31T12:49-12:51Z 窗）

- 令源：CTO rebuild 令（FSD 步① 83a2ba0 client 帧原始 hex log 一行形·红检二分先行·零 bump）
- **rebuild SHA 链**：83a2ba0 顶（hex log·pong 帧头/掩码位/帧边界碎形字节级定谳面·首帧零刷·stderr 纪律照守）——build（**ws.js md5=0920ae7e 新面实锚**）→tar 部署→SOP 五步照守（stop→**8708 FREE=0** 净形→start→**pid=2715950** 对表）——ws.js md5 双侧等（0920ae7e）
- **hex 行在位断言=达**（探针触发形实锚）：`ws client 帧 hex（首 6 字节）：8a80d1da194b（chunk len=6）`@20:50:19——**帧头 0x8a=fin+mask+pong opcode·掩码位形字节级读数实锚**——五点位形照役（pong 收到行同拍）——字节级定谳面活（帧边界碎形/掩码位全谱可读）
- CEO TUI 重连触发后 hex 读数=字节级定谳随窗（观测面在位·二分面齐）

## 追笔十·§1650 三读面双仓同窗毕（红检级速·2026-12-31T13:01-13:03Z 窗）

- 令源：CTO rebuild 令（①TC 8a67ab1 来源标识 log·accept 面四读 ②TriRLC 236244f TUI onclose code+reason 读数 log·0.9.28 版零 bump 照裁形）
- **①TCOS rebuild**：8a67ab1 顶 build（server.js md5=2589182c 新面）→tar 部署→SOP 五步（**8708 FREE=0** ✓）→active
- **②TABLET 推装**：236244f 在包（0.9.28 零 bump·tgz md5=**13457ddd** 新包实锚——观测 log 增量 commit 在包）·五读绿（**thc 0.9.28**）
- **accept 四读 log 在位=实锚**（探针触发形）：`ws accept——path=/v1/council/ws·caller=(零)·ua=(零)·remote=127.0.0.1`（前窗连·零差面如实注候选随勘）+`…caller=(零)·ua=node·remote=127.0.0.1`@21:03:09（探针连——**四面读齐·三分可读形活**（探针=ua node·TUI/值席 daemon=各自面——下一连接事件=来源三分定谳 ✓）
- **CEO supreme 重开/下轮重连触发=三读定谳读数随窗**（踢轮次连接真身+TUI onclose 触发源+入集态——根因定谳·修形随裁）

## 追笔十一·0.9.29 TCOS daemon 面毕（§1654 双病线·2026-12-31T13:29-13:35Z 窗）

- 令源：CTO 推装令（3e4de4d daemon ws 腿原生全替换·自研 ws 退役线第二处——pong 缺位实证同病同药）
- TriRLC 0.9.29：tgz md5=893985e0ac399d45541cdc83fa47bb7d
- TCOS daemon rebuild（dist 全谱正形·src→dist 链照守）：council-acp-tos trirlc=0.9.29+**acp-client.js md5=9b3230c2 双侧等**（daemon ws 腿面 0.9.29 新形实锚·main.js 零涉）——SOP 五步 restart（FREE 勘形照守如实注：daemon client 形零自监听=不适用）——active 双+新 v2 dsh spawn（2726218/2726287/2726288）
- **生效实锚判据全绿**：
  1. **ua=(零)→ua=node 换形** ✓（accept log 实锚：21:30:16 旧腿段 ua=(零)→21:30:28 新腿段 **ua=node×2** 双席新腿原生形）
  2. **踢循环止** ✓（新腿段 pong 达后**踢行=0**（21:31:30 后窗）——过渡段 21:30:44 一行=旧腿末尾重连窗如实录）
  3. **值席 ws 推送腿首活** ✓（pong 面持续达×6·双席同拍形——原生自动 pong 回活·零踢态实证）
- CEO 实测读数随达即析面照录（观测面三读+hex 面在位·定谳全谱可读）

## 追笔十二·0.9.30 TABLET 位毕（§1650 线① readiness 放行·2027-01-01T03:02-03:04Z 窗）

- 令源：CTO 推装令（a64faf9 缺省 URL 路径+caller 双面补——0.9.22 缺省翻转面零路径铸面坐实根治）
- TriRLC 0.9.30：tgz md5=962000c7c01dc7ea30fe5c7965fdcf05·TABLET 五读绿（**thc 0.9.30**）
- **CEO 重开窗实锚=真 TUI 进程轴终锚**（随窗）：server accept 行出现·**ua=node+path caller=tui 可辨识**（§1650 accept 四读 caller 面=tui 形——四轮根因真身收口判据）+三锚照役
- CEO 终锚读数随毕报终转
