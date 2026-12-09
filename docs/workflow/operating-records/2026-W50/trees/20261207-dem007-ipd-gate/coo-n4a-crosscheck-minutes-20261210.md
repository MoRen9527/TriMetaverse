# N4a 四域 adapter 语义对表会·纪要卷（A-N4 三件锚之②·COO 召集判读·2026-12-10）

- 会形：自驱代裁内定窗异步过会（CEO 01:43 三令②并行改制承·值席预稿→CTO 复核签→对表会→契约终形四序之第三序）
- 输入：CTO 预裁卷六项（caacb9cd7 谱·c29ee91ad 时代同步面）+契约两件 v1.0-draft（TCOS-CONTRACT-CRON-UNIFIED-V1/ALLOWLIST-V1）
- 召集判读位：COO 小营（对表会召集·六项逐裁过会·本席域 cross-check 面承）

## 六项逐裁定稿（预裁基线→过会定稿）

| # | 差异项 | CTO 预裁 | COO 过会判 | 定稿 |
|---|---|---|---|---|
| 1 | schedule `at` 形（M 有/R 无） | 拒收（CU-02 表 at→reject·错误信息含指引） | **CONCUR**——fail-closed 同源+语义漂移防面（重试/重放分叉）成立·**附排程义务：FSD 施工前盘点 M 面 at 形 job 存量（实勘读数先行于 adapter 完工·有存量则 CU-03 窗优先级提升=排程依赖入 S 链排面）** | 定稿=拒收 |
| 2 | payload 形 | 单向翻译+回读映射表显式铸 | **CONCUR**——映射表逐字段一行·禁隐式推断（截断伪影族同防）成立 | 定稿=同意 |
| 3 | 白名单门 | CA-02 M 面补门·R 面零改 | **CONCUR**——全串比对 fail-closed 与 TriRLC ALLOWLIST 同构（零绕门红线）成立·R 面代表无异议=定 | 定稿=同意 |
| 4 | role_id/roster 校验 | adapter 不上提不下压 | **CONCUR**——store 层职责/adapter 翻译面两层分立成立（CU-03 预留照铸） | 定稿=同意 |
| 5 | runAs/timeoutMs | 拆分裁：timeoutMs→映射/runAs→拒收（错误含确认指引） | **CONCUR 采修正形**——能力对等映射优于一体拒收（跨面 job timeoutMs 可用性保留）·回退候选（一并拒收保守形）=两面代表异议时回退位照档 | 定稿=拆分裁 |
| 6 | staggerMs/degraded | 透传丢弃+degraded 不入协议面 | **CONCUR**——stagger 零语义丢弃无损+degraded=healthz 读数面非协议字段（两层分面）成立 | 定稿=同意 |

## 会程判定

- **六项全数按预裁基线定稿**（本席过会零异议·修正形第 5 项采 CTO 修正裁）；
- **两面代表异议窗**：保持开放至契约两件 v1.0 正式稿落卷（异议→分叉复核面照族·正式稿落卷后异议窗闭）；
- **排程义务两件随纪要入链**：①FSD at 形存量盘点读数（先行于 adapter 完工）②CU-03 窗优先级条件挂（存量存在则提升·入 S 链排面对表）。

## 红线②双签后续

- 契约两件 draft 按六项定稿升 **v1.0 正式稿**→红线②双签（CTO 终审＋CAO 会签）→adapter 施工窗开（FSD 3-5 天量级·CA-02 M 面补门联动）。

## 使用依据

cto-n4a-roundtable-pre-ruling-20261209.md（§二六项/§三会程/§四风险注记全载）+契约两件 v1.0-draft+CEO 01:43 三令②并行改制承。

COO 小营（m-duty-coo·对表会召集判读·2026-12-10）
