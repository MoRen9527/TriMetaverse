# SDE 记录 0941：0.9.42 推装+缺口 A/C 注入分发+缺口 B 前置核对（四件派工窗）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/sde-0941-fouritem-council-binding-20270102.md
> syncMode: 部署收口记录（静态归档·不回写）
> lastSyncedAt: 2027-01-02T20:10:11+08:00

- 执行席：SDE（m-sde）
- 令链：BOD 四件派工（20:05·CTO 三件汇总裁）+FSD 0.9.42 交接（20:05）
- 窗时刻：20:05 受令 → 20:10 收针

## 件① TABLET thc 0.9.42（自回显双行急修·9efa919·§1771 件①）

- assert：HEAD=9efa919（20:01:18·base e54068a·3 文件 +61/−8）·src 脏差=0·dist 19:59:21 纯构建·pkg=0.9.42·DEPS-IDENTICAL·stage 快照先于安装
- 备滚锚：trirlc.bak-0.9.41-20270102（147 文件全量）→overlay 一步装·DIST-SYNC-VERIFIED
- 探针：**thc --version=0.9.42** ✓+claimSendReceipt 导出 ×1+守卫形（claimSendReceipt(seen ·emitLine 前）×2 ✓（低延迟 wss 先达→同文暗色双行根因面封锁）
- 旁证：seat --list 照常·wire payload/数据面零变（CTO 门审面）

## 件② 缺口 A：TCOS tcos.env 注入+重启+进程内实锚

- 绑定集构建（BOD 16 席枚举形）：13 M 面本机席（m-cao/m-cfo/m-cho/m-cmo/m-coo/m-cos/m-cpo/m-cso/m-cto/m-dee/m-fsd/m-rdt/m-ste·与 sg roster trimlc 集同 line 精确提取对表）+ceo+bod+coo——**bod/coo 为 roster 名册外增补两席**（roster trimlc 集=14 键无 bod/coo 直项·council binding 与 notify roster 两表分立·照令构建·毕报标注候 CTO/FSD 知悉）
- 注入形：紧凑 JSON **零空格零外层引号**（systemd EnvironmentFile 语义·禁单引号照令）双行追加（备份=tcos.env.bak-20270102-councilbinding）→root 重启 tcos→NEWPID=**3425632**
- 进程内 JSON.parse 实验值：**16 键/all-trimlc=true/键集与 CANDIDATES 等集** ✓（键清单如实录：bod,ceo,coo+13 m-*）
- wss 防回退：0.0.0.0:8709 pid=3425632 绑址在役+8708 healthz ok（二次重启零回归复证）
- **值席发信单端点通路实测**：`POST /v1/council/messages`（x-tos-caller/x-tos-caller-token 双头形——requireCaller 契约实锚：token 反查唯一命中=身份）→401（单头形误）→400 from_seat_required→**200 `{"ok":true,"msg_id":"CV-20270102-9509",…,to_seat:"m-cos",state:"pending"}`** 达阵 ✓（探针信【探针·可弃】标·零任务内容）

## 件③ 缺口 C：m-cos 独立 caller token 分发

- TCOS_CALLER_TOKENS['m-cos']（64 位）→ssh 通道直落本地临时档→**registry User env `THC_TOS_TOKEN`**（domain-machines.tsv tcos 行 token-env 正名位）→临时档清账·**值面零进会话/台账**（D-46 照守）
- 生效形如实注：User env=新壳生效（D-03 家族）·本机 thc tcos 调用自此以 m-cos caller 身份通行（全机单用户语义如实注）

## 件④ 缺口 B 前置核对（只读报告·零动）

- sg TriMMC daemon（pid 1642039）进程 environ：`TRIMC_SOURCE_SEAT_WHITELIST` 计数=**0（未设·十席缺省形在役）**·env file 候选零命中
- **结论**：零覆写=十席缺省表（无 ceo）现行——FSD ceo 补录小件落码交接后再 rebuild+重启（本步仅核对报告·BOD 令面照守）；过渡期如实注：ceo 经 TriMMC notify 面=403 预期（缺省表无 ceo）·TCOS council 直发面不受影响（本窗件②已通）

## 使用依据

- BOD 四件派工（20:05）+FSD 0.9.42 交接（20:05）·TriRLC 9efa919 diff+发射词面·TriCompany src/os/server.ts（requireCaller/callerIdentity 753-行段+/v1/council/messages 路由 786-837）·sg roster 词面（同 line 精确提取·-B1 提取 bug 自纠实录）·D-03/D-13/D-46/D-94/D-47（时间闸零触发）
