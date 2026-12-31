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
