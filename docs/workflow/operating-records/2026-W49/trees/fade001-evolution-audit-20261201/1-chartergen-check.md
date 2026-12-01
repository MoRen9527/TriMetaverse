# 环节 1 · 任务书生成（charter generator）检查卷 — CPO 主查

- sourceOfTruth: 本件（环节 1 设计/实现/分工三判+反向约束+改造单）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 工作组派（21:13·后段序启·COO 两条前序环节反向约束）
- 取证面（真读）：`TriRMC/src/fade001/charter_generator.ts` 头注（COS 主笔·五字段强制·缺 target/verify/rollback=退回人工 fail-closed·auto_dispatch 默认不置 true 红线二·生成即 pending_approval 零批准效力）+ `charter_fingerprint.ts` 头注（CAO 批门规范 v1.1·指纹=唯一内容绑定）+ 台账 A6 实锚（build_hint 全零→skipped）

## §一 · 四问

| # | 问 | 答（实锚） |
|---|---|---|
| **D1** | **谁生成** | 三路：①`charter_generator.ts`（**opinions.json→五字段机械映射**·COS 主笔设计·debug 轮 7 席联审驱动）②`maybeAutogenDraft`（test 态草稿）③人工起草（COS·charter-staging）。**生成零批准效力**（产物=pending_approval 态） |
| **D2** | **生成什么** | charter JSON：schema_version 1.0.0·**五字段强制**（title/target/change/verify/rollback）+来源指针（opinion_id/run_id）；**本环节改造新增**：`target_week`（长格式·toWeek）＋`items[].owner_seat`/`build_hint` 非空 |
| **D3** | **怎么算生成对** | 现=缺 target/verify/rollback 任一→**退回人工不生成**（fail-closed 不静默降级）；**新增两反向约束**见 §二 |
| **D4** | **怎么证明** | charter JSON 落卷 + `fingerprintBytes` 指纹（`content_sha256_16`·C 规范四步）+ journal（生成事件） |

## §二 · COO 两条前序环节反向约束（R3/A6 修正形不得在新生成器重犯）

1. **反向约束①·target_week 长格式取 toWeek**：生成物 `target_week` 须 `2026-Wxx` 长格式且取 **toWeek**（R3 `normWeek` 同形——**短格式=fail-closed 拒**·journal `week_format_invalid`·不猜年）。
2. **反向约束②·items 双字段非空**：`owner_seat` 与 `build_hint` **非空**（防 A6「空提示不猜闸挡」从源头流入——今晚 build_hint 全零→施工 skipped 的实锚；owner_seat 定名待 PM 草案裁后统一，字段必填先行）。

## §三 · 检查判

**设计判：成立（两红线好）**——①`auto_dispatch` 默认不置 true（红线二：CEO 批面显式赋予·脚本层兜死）②生成即 pending_approval **零批准效力**（评批分离）。**产品面判语：生成器只做「把意见翻译成可批的件」，不做「替人批」——这条边界守得好。**

**实现判：三条缺环**
| # | 缺环 | 实证 | 级 |
|---|---|---|---|
| ① | **无 `target_week` 字段** | 生成器五字段面不含该键——批后挂载/派工/长格式校验无字段可依 | **高**（与 R1 manifest/R3 normWeek 咬合） |
| ② | **`build_hint` 非空未强制** | A6 实锚：74 items build_hint 全零→施工 skipped；生成侧放行零 hint 件=**源头病**（A6 只在施工侧拦=晚一道） | **高** |
| ③ | **`owner_seat` 可选**（`owner_seat?`·有则校验非空透传） | 接口注释自书可选——若缺，拾取按 owner_seat 拆卡无基 | **中高**（定名待 PM·必填先行） |

**分工判：清楚**——生成设计=COS 主笔；生成器实现=CTO/FSD（TS）；批门校验=CAO（C1-C6）；指纹模块三方共用（charter_generator 签名侧/round_runner 消费侧/测试·零循环依赖）。

## §四 · 改造单（G1-G5·owner 列）

| 单 | owner | 内容 | 验收判据 |
|---|---|---|---|
| **G1** | **CTO 定判 + FSD** | `target_week` 字段落形（长格式+toWeek·normWeek 同形拒绝短形） | 单测：短格式=拒+journal `week_format_invalid`；长格式=通过 |
| **G2** | **CPO 判据 + CTO/FSD** | `build_hint` 非空强制（缺失=fail-closed 退回人工·不生成） | 单测：hint 全零=不生成+退回原因；有 hint=通过 |
| **G3** | **候 PM 定名 + CTO/FSD** | `owner_seat` 由可选升必填（枚举定名待 PM 草案裁） | 单测：缺=不生成；枚举非法=拒 |
| **G4** | **CTO/FSD** | 反向约束入生成器单测（①短形周②空 hint③缺 owner） | 三单测在生成器侧全绿·与施工侧 A6 同源断言对表 |
| **G5** | **CTO** | 与签批链咬合：生成物须可过 C1-C6（task_id 命名/form-complexity 同向/四区块/impl 路径真实/doc 真源件） | 生成物直送签批 dry-run 全过（不人工补块） |

**优先级**：G1/G2（源头病·直接对应 R3/A6 反向约束）＞G3（候 PM）＞G4＞G5。

## §五 · 一句话结论

**环节 1 = 生成器设计边界好（零批准效力/auto_dispatch 不预置），三条缺环（target_week 缺/build_hint 未强制/owner_seat 可选）+两条反向约束须落码。** 产品教训一条：**源头病要源头治**——A6 空提示病在施工侧拦只是第二道闸，生成侧不产空 hint 件才是第一道。

## 使用依据

- charter_generator 头注实读（五字段/两红线/pending_approval 零效力）·charter_fingerprint 头注（批门 v1.1）·COO 反向约束两条（COS 转 21:13）·台账 A6（build_hint 全零）·R3 normWeek（CTO 21:07:08）·PM owner_seat 定名草案（候）

—— CPO 小乔（m-cpo·环节 1 主查）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
