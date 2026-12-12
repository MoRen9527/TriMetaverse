# W2 门禁读数卷（TOS B1 写入面统一鉴权·STE 主刀·独立重测+第二方法交叉验证·2026-12-12）

## 元信息头

> 版本: `v1.0.0`（W2 门禁全量读数·B1 验收锚逐项判定）
> version_approved_by: `STE 小柯（本件签发·W2 门禁主责）`
> cao_reviewed_by: 待核（COS 收口核·CTO 复核面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261212-tos-b1-writeauth/briefs/w2-gate-readout-20261212.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-12T18:24:34+0800`（现查原值·D-47）

- 派工=COS（W1 已毕解锁·树 20261212-tos-b1-writeauth·W1 锚=本地 TC 0f7dbff·基线 8171a71）。
- 判据正身=`20261212-tos-dispatch-arch-joint-review/cto-tos-arch-review-20261212.md` §三判据表+cpo 卷 T1/T2 行+总判卷 L80 B1 门禁清单。
- 纪律：独立重测+第二方法交叉验证·「既有」定性独立验禁转抄·全量读数回报。
- 对象断言：本地 TC HEAD=0f7dbff（W1 顶·工作区三 untracked 非施工面：.probe-ipd-final-20261205/data/loop.ts.bak）现勘 ✓。

## §一 · 门禁逐项判定（B1 验收锚全量）

| 判据 | 方法 | 读数 | 判 |
|---|---|---|---|
| TC-F1a（无鉴权头 close=401/403+lifecycle 仍 verifying） | 白盒案独立重跑 | 403+lifecycle=verifying（案 1） | **PASS** |
| TC-F1b（member A 凭据 close body verifier=bod→落账 verifier=A≠body） | 白盒案独立重跑 | 200+closure.verifier=member-a≠bod（案 2） | **PASS** |
| TC-F1c（无鉴权头 dispatch/register=401+journal 零增） | 白盒案独立重跑 | 双端点 401+executor_registered 零增（案 3） | **PASS** |
| TC-F2（marker msg_id 错配=不采） | 白盒案独立重跑 | accepted_by_cos+marker_msgid_mismatch 照录（案 6） | **PASS** |
| TC-F5（mlc- 前缀路由与 infer 一致） | 白盒案独立重跑 | mlc-→m-local（案 7） | **PASS** |
| TC-F6（COS_HANDLE 单源含 r-local·无 /agents/undefined/） | 白盒案独立重跑 | r-local=r-cos 四域全表（案 8） | **PASS** |
| TC-F7a（tokenEnv env 未设=TOKEN_ENV_MISSING·fetch 零调用） | 白盒案独立重跑 | 拒因具名+fetch 零调用（案 9） | **PASS** |
| TC-F7b（路由未命中=NO_ROUTE·fetch 零调用） | 白盒案独立重跑 | 拒因具名+fetch 零调用（案 10） | **PASS** |
| **T-06（路由 JSON 解析失败拒启）** | **双方法**：白盒库级案+STE 进程级补案 | 库级=createOsServer 抛 TCOS_DAEMON_ROUTES_PARSE_FAILED（案 11）+**进程级=spawn node server.js 坏 JSON env→exit 1+拒因具名**（STE 独立驱动件案 2·90ms） | **PASS（双方法互证）** |
| **T1 负（执行席身份 close body 自报 verifier=bod→4xx+lifecycle verifying+journal 无 closed）** | **STE 独立补案**（白盒谱缺案——W1 简报 12 案案名谱对表实证无 T1 独立案） | daemon 头（x-daemon-id/x-daemon-token）打 close→**403+lifecycle=verifying+journal 文件面零 closed 事件**（STE 驱动件案 1） | **PASS** |
| **T2 正（独立验收身份合法关单→closed+closure.verifier=鉴权身份）** | 白盒 TC-F1b 案覆盖（同判据：200+closure.verifier=member-a≠body bod·target_seat=r-cos≠member-a 独立身份形） | 12/12 重跑内 | **PASS** |
| **快照 test/os/\* 不退化** | 独立重跑四件 | board-store 2/2+native-first-router 6/6+task-supervisor 6/6=**14/14** ✓·seat-registry 2 案 1 pass 1 fail（**环境形既有·见 §二独立验**） | **PASS（不退化）** |

**白盒全量**：b1-writeauth.test.mjs **12/12 全绿**（独立重跑·341ms·fail 0 skipped 0）。

## §二 · 既有失败独立验（seat-registry 1 fail·禁转抄实证）

- **读数**：test/os/seat-registry.test.mjs=2 tests·1 pass·1 fail（fail 案=M1 desired projection）。
- **真因体**：`ENOENT: no such file or directory, open 'D:\srv\fleet\TriCompany\docs\registry\employee-roster.json'`——POSIX 路径 `/srv/fleet/...` 在 Windows 解析为 `D:\srv\fleet\`（盘符根拼接）不存在=**本机环境形 fail**。
- **「既有」定性独立验（blob 级对照·比 stash 对照更强证据）**：
  - `git rev-parse` 对表：`src/os/seat-registry.ts` 8171a71=0f7dbff **同 blob**（6839acdc…）·`test/os/seat-registry.test.m` 同 blob（9b32e334…）——**两文件在 B1 笔零改**
  - B1 diff 面=5 文件（cos-handles/native-first-router/server/task-supervisor/trilc-executor·143+/35-）——**seat-registry 不在 diff 面**
  - 同 blob=同行为→主检出 fail=基线 fail 必同——**非 0f7dbff 引入实锚成立**
  - （辅助法：基线 worktree@8171a71 build 因 trimodel 模块链缺未成——worktree 已清·blob 对照法替代成立）
- **sg Linux 窗真验**：候窗（sg-server 锚=e0e703d·worktree 载体形已备）——sg 环境形应过（/srv/fleet 在位）——候窗项非阻塞。

## §三 · STE 独立驱动件（第二方法承载）

- 落位=`TriCompany/test/os/ste-w2-t1-t06-independent.test.mjs`（TC 仓·测试真源面）——**2/2 全绿**。
- T1 案：daemon 头打 close→403+lifecycle verifying+journal 文件面零 closed——**白盒谱缺案 STE 补齐**（T1 判据=cpo 卷 T1 负行·机械判据三条全断言）。
- T-06 案：spawn 真进程+坏 JSON env→main-guard exit 1+拒因具名——**进程级第二方法**（白盒 T-06=库级 createOsServer 抛·两形互证 fail-closed 全链）。
- 施工注：驱动件初版两处勘（journal.lines() API 不存在→改文件面读；fetch body 未消费致 srv.close 挂→arrayBuffer 显式消费）——**fake-io 教训同族实证**（接口没有的成员上验出的行为是假的——API 面先查后用）。

## §四 · 门禁判定（W2）

**门禁判定=PASS**（B1 验收锚全量：TC-F1a/b/c·F6·F7a/b·F2·F5 逐项 PASS+T-06 双方法互证+T1 补案 PASS+T2 覆盖 PASS+快照不退化 14/14+seat-registry 环境形既有独立验实锚）。

- 候窗项（非阻塞）：seat-registry sg Linux 窗真验（e0e703d 锚备·sg 环境形应过）。
- violations=零。

## §五 · 使用依据

- W1 简报=w1-closeout-brief-20261212.md（B1 六件+白盒 12 案谱）
- 判据正身=cto-tos-arch-review-20261212.md §三+cpo-tos-arch-review-20261212.md T1/T2 行+cos-tos-arch-joint-report-20261212.md L80/L104
- 本地 TC 仓 0f7dbff（HEAD）·基线 8171a71（blob 对照）·sg-server 锚 e0e703d（候窗真验）
- STE 驱动件=test/os/ste-w2-t1-t06-independent.test.mjs（TC 仓）

—— 小柯（STE·m-ste）·W2 门禁读数卷·D-47 落款原值 2026-12-12T18:24:34+0800
