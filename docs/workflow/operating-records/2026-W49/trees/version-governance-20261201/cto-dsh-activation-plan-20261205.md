# dsh 面激活方案（dsh gateway 通道·现状静态在未激活）

## 元信息头

> 版本: `v1.0.0`（激活方案·交 SDE/STE）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（方案件）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-dsh-activation-plan-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T16:30:38+0800`（现查原值）

- 令源：CEO 六件序 ④（CTO 出方案·SDE 执行·STE 测）。
- 现状（活体探）：dsh **0.2.0-rc.2** 在位（`/srv/fleet/dsh/node_modules/.bin/dsh`）；session-bridge spawn 形=`dsh --profile headless -n <employeeId> "<task>"`（headless profile·受限工具集）/list=`~/.dsh/sessions` 扫描；`TRIRMC_DSH_BIN` env 面在。

## §一 激活链（三步）

1. **接线核**（SDE 首步·只读）：daemon `agents message` 桥（tj 联调正例入口）→ **是否真调 session-bridge spawn**——读 `src/server/app.ts` message 桥段+`src/orchestration/session-bridge.ts` spawn 调用链**接线真接**（非桩）；若接线缺=**补一小件**（桥→spawn 一次调用）。
2. **探针**（不启真任务·**v1.1 勘正：无 `-n`**——SDE/STE 实测 CLI `dsh [--profile] <name> [options]`·生产 buildArgs=`['--profile','headless',employeeId,task]` 无 -n——**v1.0 的「-n」=照 session-bridge 旧注释抄录笔误·自领**）：`dsh --version`=0.2.0-rc.2 ✓／`dsh --profile headless probe "Reply with exactly one word: ok2"` 单跑→output=ok（headless 会话 boot+受限工具集实证）。**注**：探针另暴露**凭据面**（dsh 实际送达 key=已 revoke 旧位 6863——与 refs.值分歧=读取位待勘〔DSH_HOME/.env/profile config/env 遗传三面〕）。
3. **真链路**（最小真任务）：daemon dispatch 一真任务（时间/回显类命令·非 echo 桩）→session-bridge spawn dsh headless→**output 回**→audit 双 id（task_id/daemon_task_id·接 tj 台账面）。

## §二 健康面/回滚

- **健康探针**：daemon healthz ok + `~/.dsh/sessions` 会话文件面（低频监控·会话数增长=清理纪律联动）。
- **回滚**：dispatch 侧开关（同 tj 形 `TCOS_*` 系）——关=退化（不 spawn·直接回 fail-closed）·子进程无残留（spawn 毕即退）。

## §三 风险

1. dsh headless=**工具集受限**（安全面设计内·真任务需核工具集够用——最小任务面不需工具）。
2. **@tricompany 包缺**（FSD 环境同款）：dsh 侧若同缺=探针先暴露（如实报）。
3. 会话文件面增长（~/.dsh/sessions）——清理纪律（低频巡检）。

## §四 排期/施工形

- **SDE 执行**（接线核+探针+真链路）≈**0.5-1 天**（若接线已真接=纯探针级更轻）；**STE 测**（真链路案+回滚案）。
- **窗**：接线核/探针=**只读+子进程面（不改 daemon 码·不重启）**——**若接线需补件**（码变）=候窗（拍后）·**若已真接=零码变**（拍前可跑探针）。
- 交 COO 拆树（若成树）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
