# mrg-1/mrg-2 checkpoint·v12 九笔单窗并线+全量联测毕（r-duty-fsd 主刀·COS+COO 联署树 20261207-v12-merge-w62）

- 执行: r-duty-fsd；令面=v12 并线作业树 kickoff（mrg-1/mrg-2·authorization=COS 排窗裁定+COO 联署 11:21·rc.2 点火链最后技术面前置）
- 交付锚: **TriRMC dev a9f644f**（推 sg bare 1c6a732..a9f644f ✓·ls-remote 对表 a9f644f109ba ✓·merge commit 双亲可溯·**rollback=revert 本笔**）
- 现查: 2026-12-07T03:22-03:5xZ（D-47）

## 一 · mrg-1 归一读数（九笔单窗一次·禁分批恪守）

| 冲突级 | 笔 | 处置 |
| --- | --- | --- |
| 高×3 | 173a424/de586b4/d76de17 | **C6 后铸为准**（checkCostPreauth C6 形·cap 三面+version_tier+四态/嵌套解包全含=v12 增量语义已吸收·弃其旧形） |
| 中×2 | 8a35a1a（治三件）/ab853e9（作废件 skip） | 手工归一：interlockExitCode+checkPendingCharterInterlock 全函数补入（INVALIDATED skip+charter_invalidated_skipped journal/mock 双免/TMV 判据位） |
| 低×4 | aa6c65b/d2ad9b0/12103b5/4f4fe24 | 自动并（ignite 成本门+exit 4 映射+--re-verify/--fix-ref 面+runLoop 联锁接线 L633+test v12 增量案 +112 行） |

- 触面=kickoff 谱全中：round_runner.ts（冲突单文件·程序化 resolve+零残标）/round_runner.test.ts（自动）/fade001-ignite.ts（自动）——runLoop 联锁（v12 形）与 C6 点火闸（test 态）并存两闸

## 二 · mrg-2 联测读数（禁只 unit 绿恪守）

1. **tsc**：8 错=v12 并前基线集逐条同款（charter_generator×2/L130/L1331 等）零新增
2. **npm test 全量**：**758 绿/11 红**——7 红名全非 fade001 面（os shell_exec×3/案G build_agent/tag 闸/employees v3/healthz·=v12 触面三文件外·dev 基线预存逻辑实锚）；fade001 全族绿（round_runner/chain_runner/charter_generator/rollback_wiring/c5-c10-gates）
3. **ignite 闸联测**（TRIRMC_IGNITE_HOST env 覆形·sg 活体·四读数）：
   - B：零 preauth 件 → `ignite refused: cost_preauth_missing` + **EXIT=4** ✓
   - C：cost-log 累计 14>cap 10 → `ignite refused: cost_cap_exceeded` + **EXIT=4** ✓
   - D：有效嵌套形 preauth（{cost_preauth:{…}}）→ 过成本闸·进至 activation probe（A1-A4 checks 契约拒=下一门面·非成本域）✓
   - A：FADE_MOCK=1 mock 双免 → 过成本闸 ✓
   - ——gate 拒形/exit 4 映射（interlockExitCode 消费）/嵌套解包/mock 双免 ignite 面活体实证
4. 联测环境注：pythonBin=python3.11 显式（sg 系统 python3 旧·annotations 域）；TRIRMC_IGNITE_HOST=sg hostname 覆（守卫 env 面·产线河源缺省零动）

## 三 · 技术债与候裁面（如实）

1. ignite 成本门=**无条件面**（v12 增量语义·173a424 启动面断言）：非 mock ignite 无 preauth 即拒 exit 4——与 runLoop test 态闸双位并存（点火面严·loop 面 test 态严）——rc.2 点火=preauth 件照签前提（CFO 件已定形）·零冲突
2. mrg-3 归 CTO：判据五条候复核（本卷=mrg-1/mrg-2 面·过=点火链技术面前置全清）
3. 全量 11 红面（非 fade001）=dev 基线预存谱（os/server/registry faces）——候另窗勘（非本树域）
4. resolve 截断一记：首解 head_block 丢 checkCostPreauth 收尾 `}`（TS1005 捕获）——即修+括号深度扫描全文件验证零余失衡

## 四 · 使用依据

v12 并线树 kickoff（COS+COO 联署）+九笔 diff+三文件 touchstat+merge 冲突解+tsc/npm test 读数原样+ignite 联测四案读数原样+dev 基线对照
