# N2b/N2c 逐锚读数卷（FSD 施工·A-N2 七件锚 7/7·值席 COS 转呈）

- 执行: r-duty-fsd；令面=N2b/N2c 开工令（树 op-dem030-n2 联署成立·COO 护栏注①恪守）+A-N2 七件锚终稿对表
- 交付锚: **TC dev 7de5709**（推 sg bare 8391f29..7de5709 ✓·ls-remote 对表 7de57091fd27 ✓）
- 现查: 2026-12-09T02:1x-02:3xZ（D-47）
- 施工触面=声明范围恪守: TC src/os/contracts 三契约+src/os/pickup-governance.ts 驱动+test 白盒——**零触 S 链 runner 面**（TriRMC fade-001 现役·锚 7 守）零触 cognition 生成器（锚 6 前半守）

## 逐锚读数（白盒 7/7 全绿·test/os-pickup-governance.test.ts）

| 锚 | 读数（原值） | 证据位 |
| --- | --- | --- |
| 1 拾取经 OS 契约驱动真跑 | r1.code=**pickup_ok**（实树 A 三门过·ledger+journal 落）→r2.code=**pickup_idempotent_noop**（同件二次拾取=no-op·SO-08 同源） | run_dir/pickup-ledger.json+pickup-journal.jsonl（pickup_gate/pickup_enter/pickup_noop 三事件） |
| 2 入口链真跑+三门负路径 | 正案三门逐门 ok:true（json 读数留痕）·负路径①缺登记件→**gate1 exit=2**/②重复 id（兄弟树登记面查重）→**gate2 exit=2**/③域外→**gate3 exit=2**——三拒绝路径各自 exit=2 且拒因具名 | 逐门 gates[]读数卷（白盒断言行） |
| 3 收口检查真跑 | 四件逐项 verdict：brief/checkpoint/**artifact_commit sha16 形断言**/resume_point——正案 closeout_ok·缺件案 closeout_incomplete:<件名具名> | 逐项 verdict rows |
| 4 负路径=无契约调用即拒 | contractPath 空→**contract_absent_refused exit=2**（拒绝路径读数·PSM-04/CSH-06） | 拒绝路径读数 |
| 5 fade-008 通用化 | 语义体（clauses+title+face）+驱动源 **grep 零实例命中**（DEM-007/DEM-030/树名零在——溯源面 dispatch_order/extracted_from=现役契约先例形合法 provenance）+**第二实例同契约真跑** ok（n2 tree-op 件面·同契约同门同链） | grep 读数+第二实例实跑 |
| 6 CODING 外壳形 | shell→cognition 生成器族 CLI 调用链真跑（**chain.rc=0**·ipd_stage_machine status 现役 CLI·stdout 含段位读数）+**cognition 零 diff**（watch hash 前后对表·git status 断言同源·生成器零迁改） | 调用链读数卷 |
| 7 rc.2 在役零变更 | TriRMC fade-001 现役件（round_runner.ts/chain_runner.ts）sha256_16 **前后对表零变**（driver 运行前后双读·rc2_rows 读数留痕） | 在役件 hash 读数 |

## 施工面清单（TC dev 7de5709）

- 三契约（实例无关语义体·裁决留席条款载·extracted_from sha 溯源形照现役先例）：pickup-state-machine（PSM-01..06）/entry-three-anchor-gate（ETG-01..06）/coding-shell（CSH-01..06）
- 契约驱动器：src/os/pickup-governance.ts（三锚门/状态机幂等/收口四件/外壳 DI 端口可换壳）
- 白盒：test/os-pickup-governance.test.ts（七锚逐件·tsc -p 零 pickup 错）

## 护栏与留席承录

- **COO 护栏注①恪守**：触面=三契约+驱动+白盒（声明范围）·零触 S 链 runner 面（TriRMC 零 diff·锚 7 守）
- **裁决留席**：G0/G1/G2 分流裁决/验收语义/销账权（COS 三权）零入 OS——两契约 ruling_stays_with_seat 条款载
- **锚 6 前半并行守**：cognition 生成器零迁改（watch hash+git status 断言双形）·**锚 7 并行守**：rc.2 在役零变更（真跑读数在卷）
- 契约稿 93bee95bd 对表注：v1.1 五扩块=CTO 终审线（N2a 并行）——本施工契约= v1 现役 schema 形（终版落盘后对表随窗）

—— r-duty-fsd（m-duty-fsd sg）·毕报值席 COS（逐锚读数卷随报）
