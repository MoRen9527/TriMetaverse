# 环节 2 · 签批链定义面检查卷（正式卷）

- sourceOfTruth: 本件（环节 2 正式卷·签批链定义面三件：批准块冻结机制/fingerprint 语义/C1-C6 形检）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 工作组准先行（21:13·骨架）→COO 核过（21:15·内容过）
- **转正声明（COO 核过·2026-12-01T21:15）**：本件自本声明起=**环节 2 正式卷**——原「骨架/候转正」称号作废·文件名 `2-signchain-skeleton.md`→`2-signchain-check.md` 同步正名（名实相符·后续环节引用按正式卷）。
- 正身真源：`TriCompany/docs/standard-templates/taskcharter-check-spec-v1.1.md`（G0-G3+C1-C6·判定序·指纹四步·拒因码四值·**本骨架只引不另定**）+ `charter_fingerprint.ts` 头注（三裁定 R-a/R-b/R-c）

## §一 · 三件定义面（骨架）

### ① 批准块冻结机制（fingerprint 定义域）

- **冻结对象**：`cao_approval` 块内两键的**值**——`content_sha256_16` 与 `commit`（文本层置空·**禁 parse→dump 重序列化**·跨语言 dump 必不一致）。
- **规范化四步（顺序不可变）**：严格 UTF-8 解码（**BOM 作为普通字符计入·不剥**）→ 置空两键值（JSON 形自首个 `"cao_approval"` 起逐行·每键首次出现；值闭引号=首个未被反斜杠转义的 `"`）→ 换行归一（**只 `\r\n`→`\n`·孤立 `\r` 不动**）→ sha256 取前 16 位小写 hex。
- **计数字段 `n`**：命中键数（两键=2·只有指纹键=1·键缺失可·n<1=GATE_TOOL_FAIL）。**签时无 commit 键可挂·签后删整个键会被检出**（键名在定义域内）。

### ② fingerprint 语义（唯一内容绑定）

- **门判**：G2 指纹在位（16 位小写 hex·缺/畸形=FINGERPRINT_MISSING）→ G3 内容绑定（字段值==当前文件指纹·不等=CONTENT_CHANGED）。
- **同一函数**：批准方（CAO 签）与门（verify）用同一参考实现，**不得各自实现两套**。
- **铁律（产品面最重要的两条）**：**「取值失败≠空值」**（任何工具/解析失败=GATE_TOOL_FAIL·不得当空值落放行——v1.0 jq 缺失落宽容面事故的教训）；**无宽容面**（v1.0 四条放行通道全退役·「没有指纹就是不能挂」）。

### ③ C1-C6 形检（+G0-G3 前置·判定序 G0→G1→G2→G3→C1…C6·前一关不过即出）

| 关 | 判 |
|---|---|
| G0 工具/解析 | 门能评估（读/解码/解析/指纹计算异常=GATE_TOOL_FAIL） |
| G1 准入 | `cao_approval` 为对象且 `approved === true`（严格布尔） |
| G2/G3 | 指纹在位/内容绑定（上） |
| C1 命名 | `task_id` 匹配 `^TC-\d{8}-\d{3}$` |
| C2 形态自洽 | form↔complexity 同向；index 有 prd_ref+techplan_ref；inline 有两设计段 |
| C3 必填区块 | cao_approval/authorization/tri_source_assertion/verify 四块齐 |
| C4 schema 枚举 | 各块必填字段非空、枚举合法 |
| C5 实现引用可验 | tri_source_assertion.impl 指向 path/函数真实存在 |
| C6 doc 面真源可验 | doc 须真源件路径·**禁指信/对话/口头** |

## §二 · 产品面判据（我面给，非真源）

1. **签批链=「生成→批」的门**，产品承诺一句：**「未经批的件挂不上」**（未批不发布）。
2. **检点四问（正式卷用）**：①拒因可分（四码：CAO_NOT_APPROVED/FINGERPRINT_MISSING/CONTENT_CHANGED/GATE_TOOL_FAIL——**每拒有名字**）②无宽容面（放行通道零）③取值失败≠空值（工具故障不得落放行）④**与环节 1 咬合**：生成物须可直过 C1-C6（生成器不得产出需人工补块的件——G5 单）。
3. **C1-C6 不在 CAO 域**：产品/技术可行性/成本/责任/排程不归签批门——门只判形与内容绑定，**不代裁产品**。

## §三 · 骨架边界

- 本骨架只立「定义面索引+产品判据」；**正式卷候环节 1 卷交后按 COS 派**（含实现态检查：C1-C6 是否实装为脚本·dry-run 六检在位否）。
- 真源改动归 CAO（check-spec 正身）/CTO（fingerprint 实现）——本席零代改。

## 使用依据

- taskcharter-check-spec-v1.1（真读 §一/§二/§三）·charter_fingerprint.ts 头注（R-a/R-b/R-c 三裁定）·COS 准先行（21:13）·环节 1 卷（G5 咬合）

—— CPO 小乔（m-cpo·环节 2 骨架·候正式化）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
