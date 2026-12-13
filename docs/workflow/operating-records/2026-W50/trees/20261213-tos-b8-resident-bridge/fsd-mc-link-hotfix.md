# mc 链快修卷（mc_link degraded→connected·避联锁重连形·三锚全实锚）

- **tree**: 20261213-tos-b8-resident-bridge（BOD 急修请托·急修段 2026-12-13T13:56-13:58+08·落卷时点 2026-12-13T14:00:46+0800）
- **operator**: FSD（小全·m-fsd）
- **性质**: mc 重连形（**零重启**——TriMLC 重启窗刚过+keeper 反向腿刚修·避联锁照守）

## ① · 根因勘定（活体直读对表·禁缓存推定照守）

- healthz 活体读：mc_link=degraded+trimc=degraded（ok:true 本地绿——**mc 心跳/拉取面独立降级**·healthz 顶层 ok 不反映 mc_link·家族再证）。
- **根因=18710 正向腿死**（`-L 18710:127.0.0.1:8712`→sg TriMMC·daemon TRIMC_BASE_URL=http://127.0.0.1:18710）——活体探 000+**零 ssh 18710 进程**。
- 持有面勘定：sg-trimc-tunnel keeper（HKCU Run vbs 形·logon 触发）——**log 尾 03:32:39Z（11:32+08）静默停 2.5h**（ssh ServerAlive 3×15s 自然退随动·keeper 死因零 ERROR 行=静默面·非本窗杀面时序勘定）——keeper 停→无 respawn→18710 死→mc 心跳/拉取断→degraded 持续。
- 非面勘定：18713 腿（前修毕 dispatch 通）/凭据面（token 管道形零涉——mc 心跳=18710 连通面非 401 面——healthz mc_peer=trimmc+heartbeat enabled config 齐备）——**连通面单一根因**。

## ② · mc 重连形（keeper 手动触发·零重启）

- `wscript //B tunnel-keeper.vbs` 手动触发（HKCU Run logon 形的手动等价）→keeper 起→respawn ssh `-L 18710` pid=**23276**→**18710→sg8712=HTTP 200**。
- daemon mc 心跳面=**自动重连自愈**（零 daemon API 面/零凭据重载——连通恢复即 connected）——30s 内 mc_link=**connected**+trimc=**connected**。

## ③ · 判据三锚（全实锚）

| 锚 | 读数 |
|---|---|
| 1. mc_link connected | healthz `mc_link:connected`+`trimc:connected`（degraded→connected 30s 内自愈） |
| 2. outbox 拉取复走 | sg notify-outbox.json **messages=8744 大箱拉取面活**（拉取复走实锚） |
| 3. 两封候送达实锚 | `ntf-mxlf174avbx128`/`ntf-mxlfdhbdmpo3qy`（m-duty-cos→bod·B8 联审两信）**status=delivered attempts=1**·delivered_at=05:57:27.869Z/05:57:28.413Z=**13:57:27/28+08 链复活首拉取拍即送达** |

## ④ · 防线补项第八断言候选（3167 形）

- **重启窗勘障清单第八断言：mc_link 活体探**——healthz 亲探后必对 `mc_link`/`trimc` 段值面（degraded 面）+**18710 正向腿独立活体探**（curl 000+ssh 进程断言）——healthz ok:true 不反映 mc_link（家族三证：11-20 凭据漂移/13:23 重启窗降级/本次 keeper 静默停）。
- **keeper 静默死观测缺口如实注**：sg-trimc-tunnel keeper 死零 ERROR 行（log 断尾静默）——keeper 存活断言面（进程断言随巡检清单·与第七断言同形）。
- 附勘：outbox=messages 8744 大箱（id 键=message_id 非 id/msgId——勘形注）·target_daemon=trimlc/target_seat=bod 面（投递面 ledger 分界）。

—— 小全（FSD·m-fsd）·落卷时点=2026-12-13T14:00:46+0800（date 现查原值）
