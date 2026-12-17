# CTO 派工单·TD-026 层②闸扩第一步（d47-gate-hook 扩 junction 高危区拦段·log-only 起步）→FSD

- sourceOfTruth: operating-record
- syncMode: manual
- lastSyncedAt: 2026-12-16T11:24:09Z
- 令源: CEO 19:23:22 口谕「批，两步走，观察窗起步」（BOD 批示转达）·防复发方案卷 e311bfce2 层②批准生效
- 派工: FSD（小全）——本席零代执照守
- 树: td026-junction-recurrence-prevention-20261216（方案卷同树）

## 施工规格（第一步·log-only 观察窗起步）

### 施工面与触发面

- 面: TriMetaverse 仓 `.claude/hooks/d47-gate-hook.mjs`（现役删除守闸·D-47/D-101 族同文件扩段）——PreToolUse 面拦 Bash/PowerShell 工具调用（与既有闸同拦面·不新增 hook 文件）。
- **在役声明**: 闸=全席现役消费面——本步上线形=log-only（零行为变更·只记日志不拦不拒）——**上线即合入即生效**（hook 随仓发布面）；拦形切换=第二次在役变更·切换时点另行呈报。

### 拦段逻辑（log-only 形）

1. 命令文本特征勘定：递归删除动作特征（Remove-Item + -Recurse/-r · rm + -rf/-r · del + /s /r · rmdir /s /q 等族——照 D-101 删除目标抽取 v1.6 既有解析复用）。
2. 目标路径高危特征命中（任一）: 路径段含 node_modules · `@scope/pkg` 链接形路径 · 仓根直接删除形（目标=仓目录本身）。
3. 命中动作（log-only）: 记闸日志（命中命令摘要+目标+timestamp·值面零印照 D-46——命令文本含密值面须掩码后才落日志）·**零拦零拒放行照旧**。

### 观察窗与切拦形

- log-only 开关: env `GATE_JUNCTION_LOG_ONLY`（默认 1=log-only·显式置 0=拦形）——**切拦判据**: 观察窗命中样本毕报（命中数/误命中数/特征精度读数）→本席裁切形→呈报 BOD 后切（env 置 0·再呈报口径=第二次在役变更呈报）。
- 白名单: env `GATE_JUNCTION_ALLOWLIST`（路径前缀分号分隔·命中白名单=零日志零拦——显式配置优先·默认空·兜底三律照守）。

### 门禁与提审形

- 自测: 闸自测案（命中案: 递归删除+node_modules 路径→log 落+放行；不命中案: 普通命令→零日志；白名单案: 命中+白名单→零日志；值面掩码案: 命中命令含 token 形串→日志已掩码）——node --test 显式文件列表形或闸既有自测形照旧。
- 提审: 五要素包+log-only 读数（零拦实锚=本步验收锚）→本席门禁复核→合入（ref 级 ff·commit 直指形）。
- 提交形: D-94 五步形·分支钉 td026-gate-ext 基 TMV dev 现顶。

### 第二步（不入本单）

- 动态 LinkType 实勘拦形——候闸窗性能勘定随窗·另行派工。

## 附注

### 勘正注（FSD 活体勘定采认·19:2x 请示裁形）

- **施工面勘正**: 原单「d47-gate-hook.mjs 同文件扩段」系本席凭族名笼统指定·FSD 活体勘定实锚 d47=SendMessage 专挂 wrapper（无 Bash/PowerShell 拦面·扩段零效果）——**正形=d101 域**: 挂载 wrapper=.claude/hooks/d101-gate-hook.mjs（Bash/PowerShell/Write/Edit 四工具喂面·零动）+正身=TriCompany/scripts/ops/gate/d101-denied-retry-gate.mjs（924 行·DELETE_CMDS/PS_DELETE v1.6.1 解析器复用·gate-d101.log 留痕形同构）——junction 观察段落 d101 正身·**本席对象断言错误自领**（对象断言纪律 FSD 实证执行）。
- **边界钉（防牵动）**: junction 新增段行为**独立于 d101 既有 --mode observe|enforce 语义**——既有段与 mode 消费面零动·junction 段以 GATE_JUNCTION_LOG_ONLY/ALLOWLIST 独立 env 开关（平行段形）。
- 原单「d47-gate-hook.mjs 同文件扩段」字样自此以本勘正注为准（d101 正身扩段形）。

- 观察窗毕报判据（切拦候选时点）: 命中样本≥3 且误命中=0 或观察满 72h——两判据先到先裁·本席读数裁形。
- 闸改动呈报口径: log-only 上线毕报 BOD+CEO（gate-script-change 口径·本单即批准载体——CEO 19:23:22 批）。

## 落款

- CTO 小狄（m-cto）
- date 现查: 2026-12-16T11:24:09Z（落卷前原样粘贴）
- 依据: CEO 19:23:22 批（BOD 转达）·防复发方案卷 e311bfce2 层②·d47-gate-hook.mjs 现役形态（D-47/D-101 族）
