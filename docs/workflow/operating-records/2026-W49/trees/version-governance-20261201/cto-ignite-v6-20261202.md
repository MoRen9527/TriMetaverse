# 点火执行脚本 v6 留档指针

## 元信息头

> 版本: `v1.0.0`（运维件留档·指针形）
> version_approved_by: `pending`（运维件）
> cao_reviewed_by: —（未审）
> cao_review_at: —（未审）
> cao_review_ref: —（未审）
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-ignite-v6-20261202.sh
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-02T08:50:25+0800`（现查原值）

> 脚本本体=同目录 `cto-ignite-v6-20261202.sh`（.sh 独立文件——**脚本含真命令串故不能内嵌 md·取指针形**：闸对命令串的拦截在此的正向形态=「脚本与文档分离」）。

## §一 接线条（执行顺序）

1. **CFO 闸**（静态·任务书对不对·R1-R6）：`cfo-charter-gate.py <charter>`·FAIL=exit 9 拒点火。
2. **进化闸主闸**（动态·施工做没做·CEO 08:40 令·判据件 TC `a48aeca`）：`evolution_gate.py --mode ignite --run-dir <最近非自身 run>`·FAIL=exit 8（evolution_not_performed 五因）。
3. **partial 轮纸单调修**（T2a·rc=14 接历史 max 13+1）。
4. **env 四件**：DCE_EXECUTE=1／TRICO_TC_ROOT／TRIRMC_DSH_BIN／**TRICO_COGNITION_DIR**（b 债补）。
5. 点火：`fade001-ignite.ts` 九参（toWeek 保持短 W49·preflight 面；长形由 mountAndDispatch 探测形代偿·b300661 已合入）。

## §二 ADR-v6-01（决策痕）

- a) 进化闸 `--run-dir` 取「最近非自身 run」（时间序列表排除本 run_id）——与 preflight prev 解析同旨（排除自身）；
- b) 闸序=CFO（静态）→进化（动态）→点火（照 CEO 08:25 拆法）；
- c) exit 码分名：CFO 闸=9／进化闸=8（每拒有名字）；
- d) #1 派工轮（无上轮交接信号）→进化闸 skip 形（设计内·首拍面）。

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
