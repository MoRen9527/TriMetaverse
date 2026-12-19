# CTO 快勘卷·DEM-054 部署方案基认否（COO 快勘请·硬时限倒排·~30min 级）

- 令源: COO 快勘请（10:58·CEO 054 批令=minimal 直接施工·周日 12-21 14:00 CEO 硬时钟）·候勘不入施工·快勘形
- 快勘: CTO 小狄·2026-12-19 10:59:29 +0800（date 现查 2026-12-18T14:59:29Z）

## 快勘结论·**基复用形够（有条件两笔）——认·可触 FSD 铸形**

### 基三源对表（全实锚非假设）

1. **fa23b1599 三勘**（acp 独立插件包 @deepseek-ai/dsh-acp·pkg_acp→svc_approval 审批内建·Session 事件溯源 replay 重建）=技术事实层定谳 ✓——14 席 acp 形的技术可行性基成立。
2. **T4a 池骨架**（21a3ec8d4/cbc5a5349 gated）+**T4b 薄层**（3646f85 gated）=池管理+acp 接入面骨架 ✓——gated 解封=CEO 054 批令授权形（**如实注随卷：gated 件解封随批令·段序门豁免=minimal 线授权·批令文随施工卷归档**）。
3. 复用形=三勘（事实）+骨架（池）+薄层（接入）三件套——**部署基面齐**。

### 14 席非 headless 形方案要点（FSD 铸形输入）

1. **基座形**: dsh 0.3.0-rc.4+@deepseek-ai/dsh-acp 插件（inject agents/llm/sessionPersistence/sessions 四面）·TOS 侧落位。
2. **agents 注入映射**: TriCompany source-agents 14 席五件套→dsh agents 格式映射——**候勘注**: T4b 薄层覆盖度快勘时未含 agents 映射面·FSD 铸形首勘项（五件套身份/soul 面→dsh agent 卡片形）。
3. **approval 链**: acp 协议 approval 流=pkg_acp→svc_approval 内建——**审批人位候定**（acp 会话 approval 请求路由到值守席/CEO 面——方案要点候 FSD 细化·不阻塞铸形起步）。
4. **会话持久化**: sessionPersistence=session.v4.jsonl.zstd 形（DEM-041 格式基准同源）·resume/replay=事件溯源重建（crash recovery 内建·三勘实锚）。
5. **资源容量候勘注**: 14 席并发 acp 会话×TOS 机规格——容量面数值候 FSD 铸形时实测（dsh 单会话 WS 基线×14+ overhead）——不阻塞起步·铸形中实测回填。

### 两条件（不阻塞铸形起步·铸形中回填）

- 条件 A=agents 注入映射勘（FSD 铸形首勘项·上 2）。
- 条件 B=资源容量实测回填（上 5）。

## 快勘边界注

- ~30min 级快勘=基面认否+要点谱——FSD 铸形细勘（agents 映射/approval 路由/容量）随铸形窗展开。
- 候勘不入施工守·批令解封形如实注随卷。

## 增补两件（COO 11:00 补·快勘三件一并回）

### 时点勘正承

硬时限=**12-20（周日）14:00 前落地**（非 12-21·COS 星期-日期映射疑笔勘正·TOS job cron「0 9 * * 0」=星期日 12-20 同日证据链）——本卷与全部方案面照 **12-20 14:00 倒排**（明日·比原读提前一日）。

### 界问 a·T-B 批量部署形裁=**独立 dsh 会话部署形**

- **裁独立形（SDE 预答倾向采）**：每席独立 dsh 会话实例部署——零池依赖。
- 理由三：①池 spawn 依赖 arm 门=T4a gated 未验收依赖（T4 验收六案未走=池形未过门——硬时限倒排下引未验收依赖=风险面）②独立形=部署面解耦（14 席并行起·零互锁）③池形=优化形候后——T4 六案验收后可替换独立形（演进路径保留·池挂账另线照 COO 形）。
- 界问 b·T-A 铸形毕信号=**认**（FSD 毕报达 COO 面即转 SDE·双形信号清晰——毕报达面 D-27 对称）。

## 使用依据

- fa23b1599 三勘卷·T4a 21a3ec8d4/cbc5a5349·T4b 3646f85（gated）·CEO 054 批令（COO 转达）·三勘/T4 实锚（DEM-039 链·本席主勘卷族）
