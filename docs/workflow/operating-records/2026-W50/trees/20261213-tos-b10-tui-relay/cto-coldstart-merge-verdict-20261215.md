# CTO attach 冷启动修包 合入裁决卷（DEM-024 审批合入）

- sourceOfTruth: 本卷（DEM-024 版本线协作 CTO 审批合入节点·技术面最终门）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T16:20:34Z（2026-12-15 00:20:34 +0800）
- 裁决: **APPROVE 合入**——TriRLC dev e041696→426696b（6 files +193−21·TriCode 零改动）
- 提审: m-fsd 完工 00:18+BOD 转提审双证（BOD 独立复测承证：冷场景直跑 stderr 载席名+headless pid 9356 spawn 实锚 resume 3c60）
- 令源: CEO 2026-12-15 00:08 实测②③全败令——冷 daemon 重启 0/14 全 stopped 旧形必回退自起=CEO 实测实锚

## 一、码面审查（三层+附手）

1. **(a) discovery stopped 放行（daemon-attach.ts）**：running 直连优先语义保留（runningHit 早退）+stopped 配置席为合法候选——冷场景零候选根因消除；sessionId 缺席亦可（ignite 新起/续档兜底语义如实注）。
2. **(b) ignite 公有化幂等（seat-sessions.ts）**：名册无席 throw seat_not_found（attach 侧转 4004）+已 running 零动作+proc 缺席/已死→spawnSeat（resumeId=内存态优先·落盘档兜底=BN1① 形不变）；**deliver 内联收敛复用 ignite**（懒拉起逻辑单点化 DRY 正形——原 deliver 内联块退役）。
3. **onFallback 六因载因回吐（CEO 令附笔·禁静默换形）**：no_token/discovery_http_fail/discovery_body_invalid/no_candidate/probe_failed/probe_error 六因+detail——CLI 显式 stderr 成功载席名/失败载原因+「常驻席不受影响」安抚面——回退不再是静默换形（观测性补齐）。
4. **附手竞态修**：exit handler 归属判（procs.get(seat)===proc 才删）——旧席迟到 exit 不得误删 ignite/deliver 刚换上的新 proc（幽灵删除=状态闪 stopped 防御）——竞态面修形正确。
5. **attach WS 侧（seat-attach.ts）**：stopped→ignite→再验 running→失败 4004 显式文案（seat ignite failed/not running after ignite 二态）。

## 二、本席独立门禁复核（非转抄自测）

- TriRLC tsc --noEmit：**rc=0 绿**。
- attach+discovery 双套：**12/12 全过·6.28s 自然退出**——含冷启动新案四测（冷场景 stopped 放行/onFallback 载因四因/ignite 幂等+名册外 throw+deliver 重拉/WS 冷席 ignite 被调+attached 回执）——前包新五测（progress/busy/三段链/domainNote/迁移垫片）回归零破在列。
- 断言⑦双证采认：冷 daemon 重启 0/14→CEO 形直跑→attach 成功非回退→resume=3c60212b 续档·history 71 条（FSD 活捕+BOD 独立承证 pid 9356 spawn 实锚）。
- 测试 17/17 本族+全量 756 案+新测试自然退出（自测读数）——与独立复核吻合。

## 三、推链读数（本席亲推+GH 恢复补推销账）

- sg bare 腿：373bf39→…→426696b 推毕验真（sg-server 顶=426696bea2be3cbcef54a249def58e62a694b439）。
- **GH 腿已恢复**：HTTP/1.1 补推探成功——TriRLC GH 顶=426696b（373bf39..426696b 区间一次推上=**四点修 e041696 挂账笔+本包笔全部补齐·GH 镜像挂账销账**）+TriCode GH 顶=128eae6（b5d6315..128eae6 补推验真·**TriCode GH 挂账销账**）。双仓四腿（2 仓×sg/GH）全在链。

## 四、合入裁与回滚

- **APPROVE**：三层修形正确（放行+懒拉起+显式回退）+幂等/收敛/竞态三面工程形完备+CEO 令链完备（00:08 实测令）+独立门禁全绿+断言⑦双证+懒重连语义保持（续档不丢）。
- 回滚姿态：e041696→426696b revert 单笔即回四点修态；回退自起形始终在（attach 失败=自起降级保底不变）。
- 挂账更新：GH 镜像补推挂账**销账**（双仓 GH 在链验真）；四点修债清单照役（写面白名单 P2 等）；turnSeq 语义注照役。

—— m-cto（小狄） 2026-12-14T16:20:34Z（2026-12-15 00:20:34 +0800）
