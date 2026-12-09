# N3b 逐锚读数卷（双跑真链对照一例真跑+loop restart 路由勘定·FSD 施工·值席汇录）

- 执行: r-duty-fsd；令面=N3b 开工令（CEO 01:43 三令①承·loop 准重启）+A-N3 后半（真跑读数卷 hash 对表一致+零变更断言）
- 交付锚: **TC dev f7994bb**（推 sg bare f3ed61a..f7994bb ✓·ls-remote 对表 f7994bb4378e ✓）
- 现查: 2026-12-09T17:47-18:0xZ（D-47）

## ① loop restart 路由勘定（三探读数·跨机面如实档）

| 探 | 读数 | 结论 |
| --- | --- | --- |
| sg ps loop 面 | **PS_HIT=0**（停转属实——收口回执承录复验） | 现役 loop=零在跑 |
| sg loop-runner 目录 | runner.log 末行=2026-11-15T14:57Z「STOP：8 轮封顶（防失控保险丝）」status=capped round=8 | **W45 legacy py runner 面**（非现役 fade-001 loop·非重启对象） |
| heyuan API 降级面 | 8.155.54.79:8710/healthz=**200** | API 面可达（报文/降级读数形） |
| heyuan SSH | root@8.155.54.79 **Permission denied (publickey)** | **零凭据**（进程重启操作不可达） |

- **路由结论（如实档）**：fade001 loop 现役产线=heyuan（host 闸 IGNITE_EXPECTED_HOST=河源·CEO 12-06 令 sg 拒跑形）——restart 路由=**heyuan 值席窗面**（进程操作零凭据·本席零越权零代执行）；CEO 明示通道执达=CEO→heyuan 值席（或通道化排工）。本席面=勘定+档+②③真跑面执行（sg 可达域）

## ② 双跑真链对照一例真跑（读数原样）

- **形式**：同一 stub cognition 根（双脚本名并写形·stageExecTable 真名映射）→ **OS 驱动链**（runOsChain·CSD-01..08 契约驱动）与 **RMC 在役链**（makeChainRunner·rc.2 形）各跑一链（真实 python 子进程十段·零 mock spawn）
- **对照读数**：compareArtifacts 非redirect 产物逐件 sha256_16 对表 → **`dual_run_hash_equal`**（plan.json/dce.json/verify.json/score.json/score-skill.json/close.json/manifest.json/notify_done.json 全件等）——**两驱动编排语义等价实证**（A-N3 后半真跑读数·hash 对表一致达锚）
- redirect 族（preflight.json/qualify.json）=stdout 分叉形不入对表（读数卷如实注·两驱动各自落卷面语义一致）
- 白盒：test/n3b-dual-run.test.ts **1/1 绿**（TC dev f7994bb）

## ③ rc.2 在役零变更断言

- rc2Snapshot（前）→双跑执行→rc2Verify（后）：TriRMC fade-001 现役件（round_runner.ts/chain_runner.ts）sha256_16 **前后对表零变**（§十.c 红线·真跑实证·violations=[]）

## 候面与链位

- **生产环境真跑对照（heyuan 现役 CLI 形）**=heyuan 值席窗候面（本表 stub 形=编排语义等价实证层·现役 CLI 形对照随 heyuan 窗）
- loop restart 实执行=heyuan 值席窗（CEO 通道·本席零代办）
- N3b 毕→N3 收口候（CTO 验收门）

## 使用依据

N3b 开工令（CEO 01:43 三令①）+N3a 断言件（78a0bd8+f3ed61a·compareArtifacts feed）+TriRMC makeChainRunner 跨仓断言面+三探读数原样+白盒读数

—— r-duty-fsd（m-duty-fsd sg）·毕报值席汇录（攒批形）
