# 假 io/桩必须严格等于真实接口

> 2026-11-29 CTO 复核 DP-057b 回退引擎接线级演练（TriRMC 6b52dee）实锚。

**教训一句**：白盒探针里的假 io／假桩，成员集必须严格等于真实接口——接口没有的成员上验出来的行为是假的；施工方和复核方各自造桩会共享同一个盲区。

**事故形**：
- 回退引擎连续两次致败切 debug 写成 `io?.setFlag('debug', …)`——但 `setFlag` 是导出的独立函数（产线两处都是 `setFlag(io, flag, ref, st)` 函数形），`RoundRunnerIo` 接口没有 `setFlag` 成员。真运行器里 `io?.setFlag` 恒 undefined，切态永不发生。
- FSD 演练案B「setFlag 真调用 ✓」和我上一拍案4「通过」，都是各自的假 io 多塞了一个 `setFlag` 方法才过的。两边在同一个产线永不存在的 io 形上，验了同一个产线永不发生的行为。
- 换成严格按接口的 io（只有 queueRoot/chainRunner/nowIso）走 runLoop，R2 立刻红：streak=2·stop=true，flag.json authority 仍是 init、st.flag_state 仍是 test。

**正形一句**：复核方造桩按**接口定义**造，不按对方测试里的桩造；跑一遍「桩成员 ⊆ 接口成员」断言；凡 `io?.xxx` 可选链调用一个接口里不存在的名字，直接判接线缺口。

**同族前一条（同日上一轮）**：函数级探针不够，必须追到调用点门控与同模块内会让前置条件永不成立的拒绝形合看（调用门控 × 前置赋值点 × 拒绝形·三点一线）——那轮回退引擎调用门控 `ADOPT==='1' && last_build_branch` 与施工步 `ADOPT=1 即拒绝` 互斥，函数对但不可达。

**关联**：[键存在性抽验≠值面验证](key-presence-vs-value-validation.md)·[签发入库证据链三坑](sign-commit-evidence-chain-pitfalls.md)·技术记录 §十一（CTO workbench mc-link-degraded-rootcause-20261129.md）。
