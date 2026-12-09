# N3a 逐锚读数卷（FSD 施工·A-N3 前半构造+断言件在位·真跑对照=N3b 候如实标）

- 执行: r-duty-fsd；令面=N3a 开工令（tree-op-dem030-n3n4n5 联署面·CEO 23:05 全权自驱承）+charter §二 N3/§三.5/§十.c
- 交付锚: **TC dev 78a0bd8+f3ed61a**（推 sg bare 6b5d1b6..78a0bd8..f3ed61a ✓·ls-remote 对表 f3ed61a4e7d0 ✓）
- 现查: 2026-12-09T10:0xZ（D-47）

## 构造面（三件）

1. **链段驱动契约**：chain-stage-order.contract.json（CSD-01..09=SO-02 链十段硬序同源+段产物卷名映射+rc_guard/段门/resume/journal/双跑对照形——TriRMC chain_runner STAGES **零迁改只读抽取**）
2. **OS 契约驱动链**：src/os/chain-driver.ts runOsChain（CSD-01 十段硬序/CSD-02 前置断言/CSD-03 redirect 族驱动器落卷/CSD-04 rc_guard fail-closed/CSD-05 段门统一形 inner verdict 优先/CSD-06 journal append-only/CSD-07 resume 真值断言/CSD-08 spawn=TC cognition 现役 CLI·算法零收编）
3. **双跑对照断言件+rc.2 guard**：compareArtifacts（OS 链 vs RMC 链产物逐件 sha256_16 对表·全等绿/diff 具名/单侧缺不可判行留痕）+rc2Snapshot/rc2Verify（rc2_changed/rc2_not_in_snapshot 具名·§十.c 红线）

## 逐锚读数（白盒 9/9 全绿·stub spawn 形零真实 CLI）

| 锚 | 读数 |
| --- | --- |
| CSD-01..03 正案 | 十段硬序跑通（stagesRun=十段名 deepEqual）+redirect 族驱动器落卷+journal 三事件在卷 |
| CSD-04 负路径 | dce rc≠0→rc_guard 止链（stage_fail:dce:rc2 具名+exit2+后续段零跑实证） |
| CSD-05 负路径 | verdict 非 pass→门拒（gate_fail:verify 具名+止链） |
| CSD-07 负路径 | resume 前置真值断言（precondition_fail 具名·零静默跳段正身） |
| 无契约负路径 | contract_absent_refused（throw 契约面·N2 同族形） |
| 锚② 断言件 | 同产物 hash 对表全等绿/**改一字节族 diff 具名**/单侧缺不可判行留痕 |
| 锚③ rc.2 guard | 全等绿/**篡改 rc2_changed 具名**/未录 rc2_not_in_snapshot 具名 |

## 红线与护栏实锚

- **rc.2 在役零变更（§十.c/§三.5）**：TriRMC 检出**零触**（本施工全件 TC src/os/ 域·RMC diff 零）
- **M 面 cron 在役件零碰**（charter §三红线）
- **CSD-08**：spawn=TC cognition 现役 CLI（算法零收编·execution 留面域）
- **真跑对照=N3b 候如实标**（候 loop 在役 CEO 通道挂候·不空转——断言件已先行在位·N3b 真跑即 feed）

## 随件修一记

- chain-driver jr 形宽化（DriverEvent ts 必填面自缚→Record 宽面+ts 盖写语义不变·f3ed61a 随笔）
- 白盒初跑三测试面 bug（stubRoot 脚本名映射/resume 两形断言/rc2 未录 fixture）——即修即绿（9/9）

## 使用依据

charter §二 N3/§三.5/§十.c+tree-op-dem030-n3n4n5 联署面+TriRMC chain_runner STAGES 只读实勘+chain-stage-order 契约+白盒读数原样

—— r-duty-fsd（m-duty-fsd sg）·毕报值席汇录
