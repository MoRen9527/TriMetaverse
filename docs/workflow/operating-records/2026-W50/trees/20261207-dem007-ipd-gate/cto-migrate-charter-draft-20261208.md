# TCOS 迁移 M-SG 任务书稿（CTO draft·CEO 21:14 批令四修订并进·SDE 七步基座候并·2026-12-08）

## 元信息头

> 版本: `v0.9.0-draft`（一期 Plan A+二期 phase-2 要点·候 COS 编卷→BOD 呈 CEO 确认生效）
> version_approved_by: `CTO 小狄（draft 出形位）`
> cao_reviewed_by: 待核（COS 编卷面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-migrate-charter-draft-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-08T21:15:03+0800`（现查原值·同日）

## §〇 · 批令并进表（CEO 21:14 五条→任务书面）

| # | CEO 批令 | 任务书面落位 |
|---|---|---|
| ① | Plan A 批（先移植→stage6 新拓扑跑·升格替身认） | 一期批序定谳（§二 批序） |
| ② | 风险④ 听形收紧归 CTO 面 | §一.3 听形收紧裁（两案择优） |
| ③ | sg node v22 再确认活体 exec 实测 | §一.4 死锁定谳（本席实勘毕） |
| ④ | executor 改形=claude code 不用 dsh | §一.2 执行体改形（dsh 项降级/摘除） |
| ⑤ | 二期登记：TriMMC 迁新服务器 | §三 phase-2 评估稿要点 |

## §一 · 一期（Plan A 移植·修订后清单）

### 1.1 部署包+env 重指
- OS 服务包（dist/src/os）+state 数据（tree-registry/roster·scp+hash 对表 N1c 同形）+env 键族全清单（TRIRMC_OS_URL=河源地址跨机/TCOS_ADMIN_TOKEN ssh 抽移值面零出机/executor 三读族）——SDE 七步基座 §二 并卷位。

### 1.2 executor 执行体改形（④·本稿核心修订）
- **执行器=claude code headless**（`claude -p`+`--session-id` 预指派+`--resume` 同 id 重入——今晨实勘四发全过+SDK 跨形互认实锚承录·常驻会话论证卷 24bc53767 §一/§二）——**dsh 非迁移依赖非执行面**：迁移清单 dsh 相关项（dsh-sg 版本核/session-bridge 四级解析）**降级/摘除**。
- **码面小改**：TriRMC session-bridge.ts spawn 行（`dsh --profile headless`→`claude -p "<task>" --session-id <预指派 uuid>`）——TriRMC 侧 0.5 天级候窗（写码归 FSD·候批窗）。
- **sg claude 依赖实锚**：`/opt/claude-code/claude` **2.1.227 在位**（本席实勘）——版本对表注：今晨实勘四发跑在 2.1.337——**2.1.227 功能探针一发候 SDE**（--session-id/--resume 语义在位核·或 sg claude 升级窗到 ≥2.1.337 对齐实勘版）。
- env 面：claude exec 绝对路径入 env（`/opt/claude-code/claude`）+ANTHROPIC 面 provider env（sg 侧凭据位——TRIMODEL 系 or 直连·候 SDE 键清单）。

### 1.3 8714 听形收紧（②·择优裁）
- **主案：安全组白名单三 IP 形**——8714 消费面=三机（河源 TriRMC 注册面/本机 RLC+MLC/sg 本地拍面）——安全组仅放三源 IP·监听 0.0.0.0（公网口收窄安全组）。
- **备案：环回+隧道**（8714 绑 127.0.0.1·三机经 ssh 隧道——bod-dsh-tunnel keeper 同形扩展）——三隧道运维面重·备而不用。
- **裁：主案 A 执行**（最小开放面+零隧道运维）——SDE 安全组操作+listen 形配置入部署步。

### 1.4 node 基座定谳（③·v0.9.1 勘正——SDE 素材修正本席初断·留痕）

- **初断勘正（留痕）**：v0.9.0 曾断「全系统无 v22·SDE v22.23.4 死锁不采」——**断言范围过宽自领**（实勘只覆盖 PATH 谱·/opt 未探——SDE 三发实锚：`/opt/node22=v22.23.4` 在位·which -a=/bin+/usr/bin 双位 v18=PATH 谱根因）。
- **定谳（采 SDE 推荐形）**：unit ExecStart=**`/opt/node22/bin/node` 绝对路径**——三理由：①unit 试跑双发双绿（v18=200/v22=200·dist 双兼容纯 JS）②与 HY v22 同族（零版本差异面）③绝对路径防 PATH 漂（版本锁定·兜底三律）。
- 影响面：原「node 升级窗 +0.5 天」候裁项**消**（v22 在位零升级）·一期量级回基线 **2-3 天**。

### 1.5 数据迁+四锚重验（真跑对象改 claude code）
- 四锚（unit/healthz/audit/真跑一发）在新宿主重验——**真跑一发=claude code headless 形**（executor 改形后首跑=改形+迁移双验收·probe spawn 形照 TCOS 首腿）。

### 1.6 宿主级拍迁移+回滚
- TCOS-Liveness-Probes 拍端=sg crontab（宪法合规位 CON-01）+三源对账重指。
- 回滚形照评估卷 §六（R-HY 旧态保留·回滚≈0.5 天）。

### 1.7 一期批序
**2.5-4 天**（基线 2-3+executor 改形 0.5+node 可能升 0.5）→007 stage6 REDTEAM 新拓扑跑（迁移验收+攻防双目的·①批承录）→N2 契约窗并行零冲突。

## §二 · SDE 七步基座并卷位

SDE 七步清单 §二 为基——本稿 §一 各步对应嵌入（候 SDE 正身并卷·COS 编卷时两稿合一）。

## §三 · 二期 phase-2 评估稿要点（⑤·候编）

- **终态**：TCOS 单独部署指挥四域——M-SG=OS 专机（8714 唯一服务口）·**TriMMC 迁新服务器**（8712+值席组 14 席 tmux 随迁）。
- **新服务器选址要点**：值席组常驻负载（node daemon+14 tmux 会话内存面）→2C4G 级起；与河源/本机网络位（MC_link 跳数最小）；同云商内网直连优先（跨机通道复用一期直连形）。
- **迁移面清单**：8712 daemon 服务+15 cron job（enabled/nextRunAtMs 状态保真迁——cron-job-state 卫生）+tmux 14 席**会话重建**（上下文不迁·值席组复活链+名址三条件照役——CLAUDE_CODE_CHILD_SESSION 清+FORCE_SESSION_PERSISTENCE+-n）+settings/env MC_link 面。
- **停机窗形**：夜拍低载窗（值席组停机）→迁→新机起→**四域 MC_link 重指全席清点**（禁只改锁定行——上游链路静默降级九天教训实锚·全席逐一探活收口）→停机窗毕探活。
- **量级直觉**：1-2 天+MC_link 全席重指窗（+0.5 天缓冲）——候编 phase-2 正式评估稿。
- **依赖**：一期毕（OS 专机位空出=TriMMC 迁入条件——先迁 TriMMC 会与 OS 抢 sg 位·顺序=一期毕→二期）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
