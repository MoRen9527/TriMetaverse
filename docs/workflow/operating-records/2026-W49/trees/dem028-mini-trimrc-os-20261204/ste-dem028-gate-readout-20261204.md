# DEM-028 主码面 STE 门禁读数卷

- **席名**: m-duty-ste（STE 小柯）
- **对象**: TriRMC dev **a39e926**（十笔链 579c9dd→9fcfc24→5d04d20→d816de1→a9c45dc→5eb7c7e→379fe75→f7ef68d→6eff454→a39e926·本地=origin/dev 零漂移）
- **令源**: CTO 门禁正式启动（DEM-028·六验收件主码面全谱达）+COS 节点 8 汇录
- 现查: 2026-12-04T03:50Z / 11:50+08（D-47）
- **结论速览: 六面门禁全绿（判读 PASS）**——收卷 CTO 评审→COS 汇录→BOD 验收销账；一处启用面限制如实注（⑥ auditPath 生产 main 注入面缺）

## §一 ①OS 白盒独立复跑 = 44/44 ✓

- `test/os/*.test.ts` 41 案+`test/os-sink-wiring.test.ts` 3 案=**44/44 pass EXIT=0**（loader 直引形独立跑·与 FSD/CTO 44 口径逐数咬合）。
- 分文件：audit-journal 4/4·sink-consumer 9/9·server/daemon-executor/parity/config-snapshot 等全绿。

## §二 ②回归门 = 前后同款零新增红 ✓

- **本批 a39e926 全仓**：**731 tests/724 pass/7 fail**；**基线 521a7fb 对照**：**690/683/7**——tests +41（OS 白盒+配套）/pass +41/**fail 恒 7 同族**（ctx.cwd TriMC×2/DP-032 R 形/DP-057b/LG-017/registry v3 14 席+1 文件级）——**零新增红实证**。
- **tsc 双门**：`build:os`（tsconfig.os）**rc=0** ✓；主 `npm run check` **7 错 vs 基线 7 错同数**（全数 fade001 域 DP-014 遗留族：charter_generator×2/round_runner×5——与本批 DEM-028 src 面零交集·预存族实证非本批）。
- **口径差如实注**：FSD 报「全仓 145/115/6/24」与 npm test 字面全仓（731）不符——疑为其跑法子集口径（如 sh 无 globstar 展开面）；本席以字面 `npm test` 实跑+基线对照为判据面，其 145 口径不影响结论（同向零新增）。

## §三 ③P1 影子运行零触 = ✓（豁免清单式判定）

- **diff 分解**：骨架笔 579c9dd=纯 src/os+test/os（13 文件零现役面）；现役 src 面命中 13 件全数=**CTO 批准笔**：5d04d20/d816de1 挂接线（CTO 窗序①批）+5eb7c7e 瘦身一段（orchestration/index 收窄+七件 deprecated **头注**·CTO 第一段裁批「即行」明文·parity 锚 5/5 保留）+f7ef68d session-bridge T2 前缀修（**CTO 联测实证入册**·diff 实质=normalizeDshSessionId 纯函数 11 行零现有调用面破坏）——豁免清单形成立。
- **缺省 off 活体实证**：`osSinkEnabled: settingOrEnv('TRIRMC_OS_SINK_ENABLED') === '1'`（代码面）+daemon(1110066) 进程 env 键**零命中**——挂接线缺省=零行为变化 ✓。
- **8710 pid 恒等**：pid **1110066**（门禁全程 26min+ 连续·healthz 逐次同形 `{"ok":true,"service":"trirmc",...}`）✓——在役编排不停。

## §四 ④P2 端口矩阵 = ✓（双法交叉）

- **connect 法**（OS 起时）：8714 **OPEN**/8710 OPEN（基线在役）/8711 拒/8712 OPEN（TriMMC 活体）/8713 拒——**OS 未占 8710-8713** ✓。
- **proc 法**（/proc/net/tcp 0A）：LISTEN 87xx=[8710,8712,8714,8715]——8715=FSD 联测 b 实例（daemon·`TRIRMC_PORT=8715` env 实锚·非矩阵锁死域如实注）。
- **OS 起停冒烟**：起→`/healthz` 200 `{"ok":true,"service":"trirmc-os","port":8714}`→停→8714 拒 ✓（独立起停面含①验收件局部）。

## §五 ⑤R2 语义分级门 = ✓（五态+四佐证 9/9）

sink-consumer 9/9 案逐态：①v1→v2 升级 **applied**（盘更新+回调）②同体 **no-op** 幂等零告警 ③同体异体 v1{a}→v1{b} **rejected 细分 reason**+现值保留 ④v2→v1 **rejected version_rollback**+现值保留 ⑤v1→v3 **applied**（拉取总取最新）+拉不可达告警+途中篡改拒载+boot/周期/stop。**全数与 CTO R2 补裁定稿表逐态吻合** ✓。

## §六 ⑥验收④审计链机判 = ✓（E2E 独立复跑）+一处启用面限制如实注

- **白盒**：audit-journal **4/4**（三事件落读+尾部 limit/register·publish 自动落+读面 JSON+零敏感载荷/未启用 404/成败两路 onAudit 零任务正文）。
- **E2E 独立复跑**（in-process createOsServer+auditPath·假 daemon executor 端）：register 200→publish 200（sink_version=2+manifest 三值）→DaemonDispatchExecutor 派发 ok:true reply=AUDITOK→`GET /v1/audit` **200 三事件全落** `[executor_registered, config_published, task_dispatched]`→**零敏感**：任务正文 'BODY-X' 不入 audit、sk- 形态零命中（D-46）✓。
- **对账锚核**：audit `task_dispatched.task_id`（tk-os-audit-1）与 executor 派发入参 taskId 同串可对上 ✓。
- **启用面限制如实注（非阻塞·候 CTO 裁）**：OS **生产 main 入口未注入 auditPath**（`start:os` 起法 GET /v1/audit=404 audit_not_enabled·代码 `createOsServer({auditPath})` 支持但 main 未接 env）——E2E/测试形可启用、生产起法审计读面不可用。判据面（journal+读面+对账锚）=机判成立；生产 env 注入面候 CTO 裁是否需要（一行级 main 增 env 读取）。

## §七 U 族用例对表（预置 18 案实测映射）

U1 切分 4 案 ✓（7 件在位/index 依赖闭包∩{session-bridge}=∅ 机判——index 两处命中全为注释零 import/OS 包零 session-bridge 件/session-bridge 改动仅 CTO 批 T2 笔）；U2 三端点 ✓（活体 register/executors/snapshot/notify 202）；U3 六案 ✓（首拉 apply/R2 五态拒载链/E2E publish manifest/零敏感）；U5 ✓（OS 源码 dsh 直调零命中/trilc-executor 零 spawn=proxy 形）；P1/P2 ✓（§三/§四）。

## §八 边界遵守

- 只读测试+tmp 探针（/tmp/probe-audit-e2e.mts·tmp 面零改仓）；OS 实例本席起停毕已清理（8714 现拒）；8715（FSD 联测）与 8710/8712 零触碰；零敏感值出机（探针 D-46 断言面同律）。

## §九 使用依据

CTO 门禁令面+评审终裁；五 Q 裁定卷 ac7a51890；FSD checkpoint 八卷；本席实跑 log（/tmp/dem028-{full,base}.log+probe-audit-e2e 输出）；基线 521a7fb 对照跑；用例卷 ste-test-case-preset-20261204（18 案）。

—— STE 小柯（m-ste·测试席）·2026-12-04T03:50Z

## §十 附记·候裁项补笔复核（2026-12-04T03:54Z·CTO 裁「销账前补」后）

- **补笔锚**：TriRMC dev **30a98aa**（resolveOsAuditPath 导出+main 注入·env TRIRMC_OS_AUDIT_PATH 可覆/缺省 cwd data/os/audit.jsonl 绝对路径自动创建·data/ gitignore 实锚 :19）。
- **白盒对表**：audit 族 5/5·**OS 白盒总 45/45** 独立复跑 ✓（44+1 与 FSD 咬合）；`build:os` rc=0。
- **生产起法复核（30 秒级一项·本席独立跑）**：`TRIRMC_OS_PORT=8716 TRIRMC_OS_ADMIN_TOKEN=<probe> node dist/src/os/server.js` →①GET /v1/audit **200**（起态可见既有 config_published 条=缺省 data/os/audit.jsonl 跨实例累积 append-only 设计内）→②POST /v1/config/publish 200（manifest 三值）→③再 GET /v1/audit **200 新增 config_published 条可见**（sink_version=2+三值+ts）→④data/os/audit.jsonl 落盘实锚（488B·git-ignored 零入库）→⑤停 8716 干净（端口拒）。**复核 PASS**——验收④生产判据面至此=生产起法 200+事件可读成立 ✓。
- 实例清理毕（8716 拒·零残留进程）；仓已跟踪面零改动。
