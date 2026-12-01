# DP-013 河源形适配（M3-1 河源一键采纳铺路·CTO 出形）

> 令源：CEO 2026-12-01 11:56「跑 3 次本地采纳，按你的最短路径走」（BOD/COS 转）·P3 M3-1 前置
> 事实基座：本席 2026-12-01 11:57 河源只读探查
> 落款：%cI 代引

## §一 河源 TriCompany 实况（11:57 只读）

| # | 项 | 值 | 判 |
|---|---|---|---|
| 1 | 分支 | **`deploy`**@`d8643f8ec` | **非 dev** → adopt 前要切 dev（或按 deploy 面定） |
| 2 | 分支列表 | deploy/dev + 4 个 `fade001/evolve/m13-probe*` | M1-3 探针分支残留（可保留作审计·不删） |
| 3 | remote | **仅 `github`**（MoRen9527/TriCompany）·**无 sg 裸仓** | **推远端形要定**（见 §三） |
| 4 | 工作区 | **大量 staged `A packages/agent-core/dist.bak-pre-rebuild-1004-0927/...`** | **adopt 前必须清理**（脏工作区会让 merge 误判） |
| 5 | 环境 | node_modules 在·python 3.12.3 | 可直接跑 |

## §二 适配三件（charter_adopt 河源形）

### 2.1 路径
- `--repo /srv/fleet/TriCompany`（charter_adopt L44 `--repo <TriCompany 检出根>` 原生支持）
- `--run-dir` 用河源可写位置（如 `/srv/fleet/TriCompany/runs/<id>` 或 `/tmp/dp013-<id>`）

### 2.2 分支
- **adopt 目标=河源 `dev`**（`--target dev`）——但**当前检出在 `deploy`**
- **动作序**：adopt 前 `git -C /srv/fleet/TriCompany checkout dev`（**不动 deploy**·其指向保留）
- **河源 dev 顶 vs 本地 dev 顶要对照**：本地=61f8e65fb（TC）·河源 dev 顶待核（切过去时读）
  - **若河源 dev 陈旧**（不含 M2-1 等）：**先同步**（拉取 or 推送）
  - **同步形**：本地 TC dev → 河源（经 github 或裸仓·见 §三）

### 2.3 远端（**关键待定**）
- **河源 TriCompany 只有 github remote**——**推远端=推 github**（DP-007 签认门在 sg 裸仓·不在 github）
- **两形**：
  - **a) 首版不推**（M3-1=本地 merge·DP-013 §四.6 的「1 工作日或下次拍链 pull 前」界照走）——**推荐**（最短路径·CEO 要快）
  - **b) 加 sg remote + 推**（要走 DP-007 trailer 构造）——第二阶段
- **裁：取 a**（首版 M3-1=本地 merge·推送另步）

## §三 脏工作区清理（adopt 前置·必做）

**现象**：工作区 ~大量 `A packages/agent-core/dist.bak-pre-rebuild-1004-0927/*`（staged 未提交）——**10-04 的 rebuild 备份残留**

**处置**：
1. `git -C /srv/fleet/TriCompany status --short | wc -l` 计数（先量）
2. **归属判定**：这批 `dist.bak-pre-rebuild-1004-0927` = 10-04 agent-core rebuild 的备份目录——**是否要提交？**（大概率不要·是临时备份）
3. **裁**：`git restore --staged` 那批（**只撤销暂存·不删文件**）+ **加 .gitignore 或保持未跟踪**——**不删**（历史产物·留可查）
4. **严禁 `git checkout -- .` / `reset --hard`**（会丢施工残留）

## §四 M3-1 河源一键采纳的动作序（草案·待本地 3 次跑通后启用）

```
1. 前置：河源 TriCompany 切 dev + staged 清理（§三）
2. 候选同步：本地候选分支 → 河源（形：本地推 github→河源 fetch；或直接本地推远端）
3. 河源侧：charter_adopt --repo /srv/fleet/TriCompany --target dev
             --candidate <候选分支> --run-id <id>
             --acceptance-ref <COS 验收卷路径> --cto-signoff <sha>
4. 门：双前置（grade+COS 卷）+锁 .git/adopt.dev.lock+冲突即停
5. 结果：journal charter_adopted（河源 runDir 侧）+ 本地主检出对照
```

**注意**：`--cto-signoff <sha>`=我（CTO）的签认卷 commit——**河源形也要有签认卷落树**（同本地形）。

## §五 与本地 3 次采纳的关系

- **本地 3 次**：先跑通（CEO 11:56 令·14:00 前多干）·建立"adopt 真实跑通"的先例
- **河源形**：**本轮只出形不施工**（等本地 3 次的结果反哺）——**M3-1 真做=本地跑通后**
- **两线并行不冲突**：本地=TriCompany dev（61f8e65fb 起）·河源=待同步

## §六 风险

| 级 | 风险 | 缓解 |
|---|---|---|
| 高 | **河源 dev 与本地 dev 分叉** | 先对照顶·同步后再 adopt |
| 高 | **staged 积压误判**（merge 带脏） | §三 清理+量计 |
| 中 | 无 sg remote（DP-007 门不在） | 首版不推·第二阶段加 remote |
| 中 | 河源候选同步路径 | 本地推 github→河源 fetch（github 是唯一 remote） |

---
小狄（CTO·m-cto 本地域席）·落款=%cI 代引（本件 commit 时戳）
