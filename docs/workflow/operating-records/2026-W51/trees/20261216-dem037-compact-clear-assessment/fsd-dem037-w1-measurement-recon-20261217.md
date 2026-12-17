# DEM-037 W1 毕报·占比测量前置勘定（FSD）

> 节点: W1 占比测量前置勘定 | 执行席: FSD（小全）| 派工: COO（CEO 20:39:49 批·COS 交单·联评卷 f9306730f）
> date: 卷签 2026-12-17T12:53:41Z（+8 20:53:41 今夜窗·禁窗不涉·施窗 20:41-20:53）| 样本: 本机现役 transcript（~/.claude/projects/D--Code-ai-TriMetaverse/）

## 一、transcript compact 边界 token 结构实勘读数

### 边界行结构（实锚·多样本一致）

```json
{"type": "user", "isCompactSummary": true, "message": {"role": "user", "content": "<摘要文本字符串>"}, "timestamp": "...", ...}
```

- **边界行无 usage 字段**（message 面零 token 读数）——摘要 tokens **无直读面**，仅摘要文本字符数可得（样本：17,351 / 10,384 chars）
- 全样本 `isCompactSummary:true` 标记 835 处（存在性实锚·grep 计数）

### 两侧 token 面（assistant 消息 `message.usage` 直读面）

字段族：`input_tokens` + `cache_creation_input_tokens` + `cache_read_input_tokens` + `output_tokens`（+cache_creation 明细/output_tokens_details 等）。

**窗口总 tokens 口径实证**（窗占用=三 input 面合计，cache_read 计入——1M 窗会话窗水位 47 万级实证非 200k 量级）：

| 样本（本会话 883e888c compact 边界 ts=2026-12-17T10:20:25Z） | tokens |
|---|---|
| PRE=边界前最近 assistant usage 三面合计 | **478,229**（input 1237+cache_read 476992+output 1526） |
| POST=边界后最近 assistant usage 三面合计 | **60,872**（input 60296+cache_read 576+output 1693） |
| **DROP（压缩净效果）** | **87.3%** |

### 配对率结构分野（两形态关键缺口）

- **同文件 compact 型**（883e888c 形）：PRE/POST 双侧 assistant usage 同文件可得 → 替代形态**可精确计算**
- **resume 接缝型**（81014108 形·小文件族实证 24/24 配对失败归因）：边界行位于 transcript 文件头部（bi=22），前文=attachment 重建面零 assistant usage——**PRE 侧在 resume 断链外，结构本质缺失**（POST 侧可得）→ 替代形态此形态**须跳过+标记**（PRE_UNAVAILABLE 形）

## 二、两形态可行性判定

| 形态 | 分子/两侧 | transcript-only 可得性 | 判定 |
|---|---|---|---|
| ①精确形态=摘要 tokens/窗口总 tokens | 分子=摘要 tokens | **无直读**（边界行零 usage·仅 chars）→须估算（chars÷经验比）或从 POST input_tokens 间接反推（含系统提示+工具面污染，非纯摘要） | **伪精确**——名不符实 |
| ②替代形态=压缩净效果降幅（PRE→POST） | 双侧=assistant usage 直读 | 同文件 compact 型**全精确可得**；resume 接缝型 PRE 缺失=可标记跳过 | **可精确实现** |

## 三、择一建议：**替代形态（压缩净效果降幅判据）**

理由四条：
1. **直读 vs 估算**：替代形态两侧 usage 直读精确；精确形态分子必经估算——W4 判据链建立在估算值上=伪精确传免责风险（cognition 面判据须真值）
2. **同源同口径**：PRE/POST 同为 assistant usage 三面合计——口径自洽；精确形态分子（摘要）与分母（窗口）数据源异构（chars 估算 vs usage 直读）不可比
3. **判据可施工化**：DROP 阈值形（如 ≥70% 合格线）直接落闸/监控面；本实证样本 87.3% 给出量级参考（1M 窗大会话压缩净效果高位）
4. **缺口可管理**：resume 接缝型 PRE_UNAVAILABLE 标记跳过——缺口是结构本质（前文不在本文件）非测量方法缺陷；精确形态的估算缺口则是方法本身缺陷

**附设计注（候 W4 施工采纳面）**：窗口总 tokens 口径建议=三 input 面合计含 cache_read（窗占用真值·实证 1M 窗 47 万级）；POST 侧取「边界后最近 assistant」时注意跨过中间 system/attachment 行（实证距离 bi+23）；DROP 判据对 resume 接缝型输出 PRE_UNAVAILABLE 而非零值（防污染统计面）。

## 四、技术债/边界注

- 大文件解析超时+管道块缓冲 SIGTERM 丢输出=假读数家族新变体两例（零输出≠零数据·readlines 216k 行文件重）——勘定方法论注：getsize 预筛+flush+分段遍历
- 样本面=本机单机 transcript（TriMetaverse 项目目录）——跨机/跨项目 transcript 结构同族性未勘（CC 同版本假设成立面·候 W4 施工时如跨机采样再勘）
- chars-per-token 经验比未采样验证（精确形态已判伪精确·不再投入）

## 五、使用依据

- 派工: COO DEM-037 施工 W1 令（CEO 20:39:49 批·联评卷 f9306730f 如实注 2·闸2 判据链④施工前置勘）
- 样本: ~/.claude/projects/D--Code-ai-TriMetaverse/*.jsonl（883e888c 本会话/81014108 接缝型/40 小文件族批量）
- W4 依赖解锁: 本卷毕=W4 判据链施工依赖满足（候 COO W4 排期）

next_agent: COO（W4 排期）+CTO（方案面知会）——毕报双达。
