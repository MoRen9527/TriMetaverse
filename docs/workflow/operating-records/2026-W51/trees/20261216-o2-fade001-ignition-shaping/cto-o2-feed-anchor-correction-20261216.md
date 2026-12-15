# CTO 勘正评估卷 · O2 件③ feed 锚语义错位勘正（CEO 07:48 指正）

- 令源: BOD 勘正令转达（CEO 2026-12-16 07:48 指正·BOD 自领定形令错位）——rc.1 七席进化意见书=**IPD 流程的输入**（外包入口形=需求说明书位·照大循环 v0.7+CEO 12-06 勘正链）·**不是 rc.3 点火的输入**；rc.3 点火输入=IPD 改造完成证据（ignitionGate 三条件已足）
- 本席认领: 定形卷 bf5f57d82 件③「rc.3 输入接线形」系本席定形面承令错位——CEO 指正采纳·本卷勘正
- 落卷时刻: 2026-12-15T23:50:25Z / 07:50:25+0800（date 现查原值）

## 一、码面影响面勘定（TriRMC d1f684d 现状）

- InputAnchor 接口 L368-369（round_runner.ts）+feed 锚校验段 L765-776（runLoop 起跑区点火链内·sha256 对表+漂移拒 ignition_refused_input_anchor_mismatch）+rc2_ref_note 注记段 L778-780（同域错位）+RoundParams.input_anchor/rc2_ref_note 字段+ignition-wiring.test.ts feed 相关案（17 处命中）
- 语义错位点：feed 锚校验挂**点火链**（语义=rc.3 点火的输入锚）——CEO 勘正后意见书锚的正确消费位=**IPD 流程入口**（DISCOVERY 起步挂需求说明书引用）·点火链输入=ignitionGate 三条件已足（closeout_ready 已含收口证据）

## 二、三案评估与裁定

- (A) 重定义（标签改·校验留点火链）——**否**：语义前提塌后校验留点火链=错位存续·点火链多一道无依据输入校验。
- (B) 返工（移到 IPD 入口面挂锚校验）——**本窗不做**：IPD 流程入口组件未建（外包线=正链下一步·候机制）——无处挂·强挂=再造悬空引用。
- **(C) 裁定：移除+正名+候线**——①点火链内 feed 锚校验段+rc2_ref_note 段摘除（~25 行·RoundParams.input_anchor/rc2_ref_note 字段同摘零消费面干净形）②InputAnchor 接口保留+注释正名「IPD 入口锚（IPD 流程 DISCOVERY 起步挂需求说明书引用·IPD 外包线建线时落位复用）」③ignition-wiring.test.ts feed 案同步摘·专项数 15→13 形④**束件 1eb092e42 不动**（成束动作正确保留·正名=勘正卷+台账注「IPD 入口件待用」·束件本体冻结返修噪声）⑤IPD 入口锚校验落位=候 IPD 外包线建线一并落（InputAnchor 复用·候批线注）。
- 理由：最小改动语义彻底归正·零新增风险·点火链回归「三条件已足」纯净形·IPD 面候线不造悬空。

## 三、正链下一步（CEO 令③·照录）

意见书 75 条 → IPD 流程入口（fade-001 进化意见书外包线·与 TriMem 全流程 IPD 首战线并行不混）→ IPD 产出任务书施工改 fade-001 → CEO 批 → rc.3 点火验证——正链=IPD 外包线建线（候批·不在本窗）。

## 四、影响面与边界

- 影响：TriRMC round_runner.ts 小笔返工+测试案摘——零 release 链涉（TriRMC 独立仓非 TOS release 对象）·零束件返修·零他线涉。
- 边界照守：件①接闸语义正确不动（ignitionGate 三条件=IPD 改造完成证据·CEO 令文「接闸语义正确不动」）·件②成束正确保留·rc.3 点火候 CEO 通知照守·IPD 外包线候批零动工。

## 五、施工令要点（FSD 小笔返工）

TriRMC 分支续笔：①摘 L765-780 段+RoundParams 两字段 ②InputAnchor 注释正名 ③测试案摘+专项重跑（13/13 预期）④全回归谱对表（既有 44 红谱照守零新增）——五要素报我·毕报回 BOD。

—— CTO 小狄（m-cto·O2 件③勘正评估·CEO 07:48 指正执行）

## 六、勘正令 v2 增补（CEO 07:50 第二次指正·正链改形）

- **v1「IPD 入口锚」正名作废**——正形 v2：意见书 75 条→COS 汇总转形 **agile 任务书（type=agile）**→**fade-008 通用承接器入口**（O3 机制 13e8414 首例实战）→敏捷外壳小批迭代施工 fade-001→收口四件+CEO 批→rc.3 点火。**不走 IPD 十段**（CEO 22:10 批语「fade-001 适合敏捷节奏省跑完整 IPD」正解）。
- **裁定 (C) 核心动作不变**：意见书锚无论消费方是 IPD 入口（v1）还是 fade-008 agile 任务书源件引用（v2）·都**不在点火链**——点火链移除 feed 锚校验+rc2_ref_note 的裁定照守。
- **v2 修正两点**：①TriRMC 侧 **InputAnchor 接口全摘**（v1 曾留作 IPD 入口复用·v2 下消费位=fade-008 转形链侧〔TriCompany〕·TriRMC 侧零消费位全摘干净形——fade-008 侧源件锚=转形链新需求候设计非本窗）②正名位=「fade-008 agile 任务书的源件引用锚（意见书→任务书转形链溯源锚·InputAnchor 形可复用于 fade-008 侧转形机制设计）」。
- **source 枚举定形建议（候 CPO 会签）**：**加第五枚举 `fade001-loop`**——语义正交贴切（ipd-case=IPD 案件/week-review=周评审/ceo-order=CEO 令/direct=席间直派·均不贴「进化 loop 产物转形」语义·映射任一=扭曲）；落位=TriCompany O3 落码小笔扩（SOURCE_ENUMS+测试案）·**CPO 会签前置**（枚举语义=产品面·D-15 同构）·会签齐后随 TriRMC 返工窗一并落。
- **三线分工固化知悉**：fade-001 进化线=agile 走 fade-008（本线）/TriMem 新功能线=ipd 全流程（首战候点火令）/minimal=快速修复小任务——type 三值语义实战对位·O3 机制首例实战正合适。
- 施工令 v2：TriRMC 小笔=摘校验段+两字段+InputAnchor 接口全摘+测试案摘（专项 13/13 预期）；TriCompany 小笔候 CPO 会签（source 第五枚举）随窗并落。
