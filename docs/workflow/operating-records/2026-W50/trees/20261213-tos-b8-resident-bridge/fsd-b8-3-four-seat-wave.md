# B8-3 四席一波切+8713 激活全谱卷（灰度 5/13·回滚第二演带缺口勘）

- **tree**: 20261213-tos-b8-resident-bridge（BOD 照准·施工段 2026-12-13T13:12-13:26+08·落卷时点 2026-12-13T13:26:10+0800）
- **operator**: FSD（小全·m-fsd）
- **码锚**: TriMLC **6adaa1b**（daemon resident 路由）+**a1941da**（接线勘障终批·build 真零错）

## ① · 8713 重启窗激活新链（CR-4 先形六步+勘障三笔如实）

- 链：Watchdog Disable→/shutdown 200（token=TRILC_INTERNAL_TOKEN session 64 位·值面零打印）→**port FREE（healthz 000）**→schtasks 冷启→healthz 200→Enable——全窗 ~13s。
- **勘障三笔（如实）**：①pid 对表伪影——CIM 宽匹配 'TriMLC' 命中 keeper 遗留 node（13392）·**port 监听 netstat=真值面**（daemon 真身 25688→16272 换新链实锚·假读数家族再证）②**build 缺步**——daemon 跑 `dist/index.js` 编译面·src commit 零效直到 build（「构建绿≠运行时通」族再证·dist residentRoute 计数 0→build 后 3）③TS 勘障四笔（accept waiterMs 缺省/import .js ESM-tsc 形/body 类型扩 priority/join 撞名别名）——**管道 rc 假 0 面再证**（`npm run build | tail` 的 $?=tail 的——真 rc 勘=2→修后 0）。
- 值面探针：m-rdt=旧链旁路（pyw keeper 无 roster 面·照设计如实注）——**202 新链断言=四席切后实锚**（下）。

## ② · 四席一波切（cso/cmo/cho/cfo·形甲全同款）

| 席 | 现役勘（idle） | 盘档断言 | 停交互 | 常驻接管（live 同 sid） | 投递真链路（daemon 202） | result |
|---|---|---|---|---|---|---|
| m-cso | pid 22196 | 1816 行 | ✓ | ✓（14884→3256→19164 自愈链） | **202 delivered_resident** | **LINK-OK** |
| m-cmo | pid 4984 | 2628 行 | ✓ | ✓（7704→22232） | 202 | **LINK-OK**（人格面自然语含） |
| m-cho | pid 21972 | 21026 行 | ✓ | ✓（15788→23332） | 202 | **LINK-OK** |
| m-cfo | pid 6796 | 41367 行 | ✓ | ✓（19392→7252） | 202 | **LINK-OK** |

- 两源一致断言全过（mtime 当日·中止条件零触发）；keeper v3 roster 形（mode=resident×4·cwd=TriMetaverse·**m-rdt 留 pyw 旧 keeper 双 keeper 并存如实注·v3 roster 零含 m-rdt 防双拉**）。
- **roster 缺省位勘障**：daemon 读 `TRIMLC_DATA_DIR ?? LOCALAPPDATA/trimlc`（channel cmd env=TRILC_DATA_DIR=trilc-channel——TRIMLC_DATA_DIR 未设→缺省位 ✓）——roster 迁缺省位+keeper 重起 resume 零档损（四席 pid 换新同 sid）。
- 13 席零中断：重启窗=桥线瞬断窗（BOD 照准·13s 级）·其余席零触。

## ③ · 回滚演练（M-8 两演达标·第二演带缺口勘——有价值 FAIL 如实）

- **第一演**（灰度首席卷·m-rdt 全环 48s）。
- **第二演**（m-cso·mode 翻转正形全环 **32.8s**）：roster mode→fork→停常驻→**keeper 零再拉**（mode 生效·禁热翻面 ✓）→回切 resident→**16.9s 自动拉回同 sid**（19164）。
- **缺口勘（FAIL 如实载）**：mode→fork 后 fork 旁路投递=**`agent_not_found`（364ms）**——机理：旧 fork 链依赖活体册行，常驻退后册零行=F-2 两本册面实锚——**回滚 SOP 完整形=mode 翻转+D-9 交互拉起（带档复活）步**——现卷勘定候回滚面补（管理器回滚步或 SOP 文面）——四席现役全 resident 已回切（零断链）。
- M-8「实演两次」达标（单席×2）·全席演候 B8-4 主测窗（扰面大·如实注）。

## 现役态（收口读数）

- 常驻 5/13：m-rdt（pyw keeper）+cso/cmo/cho/cfo（v3 keeper roster 形）——五席同 sid 恒持·live 册 idle。
- 新链活体：daemon 16272（终态 dist 零错 build）→keeper 18719→stdin→result——四席 result 全达（LINK-OK×4·m-cmo 人格面自然语）。
- 挂账：m-rdt 迁 v3 roster 候窗统一（双 keeper 并存）·回滚 SOP D-9 步补面·全席回退演候主测窗。

—— 小全（FSD·m-fsd）·落卷时点=2026-12-13T13:26:10+0800（date 现查原值）
