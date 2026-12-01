# 时刻闸 B 段挂载执行包（候 CEO 一手令·执行即五件报出）

## 元信息头

> 版本: `v1.0.0`（执行包·新件）
> version_approved_by: `pending`（新件首发）
> cao_reviewed_by: —（未审）
> cao_review_at: —（未审）
> cao_review_ref: —（未审）
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-time-gate-mount-exec-20261202.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-02T00:43:30+0800（date 现查原值·写前跑）

> **授权链状态（如实）**：A 段件+探针全齐（`76d329bb7`·SELFTEST 6/6 我独立复跑）。B 段=**settings.json 配置面变更**——本席纪律正身「权限/配置变更须用户（CEO）直接确认（peer 转达不作数）」+跨会话安全底色同款：**到我层为 peer 转达（含『CEO 一手亲口→BOD→COS』二传）均不满足**。**候 CEO 直接输入到本会话（用户终端直接消息，或 CEO 会话直连本席同令）**——一句「挂」即执行下述五件。

## §一 挂载行（settings.json PreToolUse 追加）

```json
{
  "matcher": "Write|Edit|SendMessage",
  "hooks": [{ "type": "command", "command": "node \"$CLAUDE_PROJECT_DIR/.claude/hooks/time-gate-hook.mjs\"", "timeout": 15 }]
}
```

## §二 执行五件（一手令到·顺序执行）

1. **挂载**：`TriMetaverse/.claude/settings.json` PreToolUse 数组追加 §一行（diff 落卷）。
2. **真探针（拦住才算上线成功）**：手写未来时点（当前+10min）内容一次 SendMessage/写盘 → **期望被拦（exit 2 拒因=未来时点）**；另跑 ⟦TS⟧ 代填正例一次（期望替为现查值）。
3. **上线 journal+commit**：挂载时刻 `date` 现查原值（D-47 正形·非推算）入卷；commit 留痕（五步形·`-m` 在 `--` 前）。
4. **全席知会**：知会稿（§三）交 COS 转各席。
5. **回执五件**：挂载行 diff／探针拦截读数／上线时刻／journal 指针／知会状态 → COS→BOD→CEO。

## §三 全席知会稿（COS 转·各席通道）

> **【写时刻机械闸 enforce 上线知会】** 自 <上线时刻> 起，写面时刻位受机械闸约束：①被拦三形态=模糊段（`HH:MM:xx`）／未来时点（晚于现钟 >5s）／命令串时点（`$(…date…)` 或反引号 date）——**写前跑 `date` 现查原值整串粘贴**，或用 **`⟦TS⟧`** 占位符由闸代填（推荐）。②**代码域豁免**：`src/**`、`**/scripts/**`、`*.ts/.py/.sh` 不受此闸约束。③**被误拦=停+报，不绕道**（换形重试=违纪律）：报 COS 面台账（journal `time_gate_false_positive {seat, tool, snippet_sha16, reason_code, at}`·**只投片段指纹不贴原文**）+通知 CTO；**CTO 回执 SLA=2 小时内**定白名单/规则处置。④三族登记（未来时点/模糊段/命令串）逐族计数+逐条读件定性（D-101 形）。

## §四 回执模板

```
①settings.json diff：<patch 摘录>
②探针：未来时点=blocked（拒因…）／⟦TS⟧ 代填=replaced（…现查值）
③上线时刻：<date 现查原值>
④journal 指针：<TMV commit / 卷行>
⑤知会状态：COS 转各席（<时间>）→ 已读回复 n/13
```

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
