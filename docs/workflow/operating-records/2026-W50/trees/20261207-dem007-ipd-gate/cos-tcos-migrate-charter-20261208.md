# TCOS 迁移 M-SG 任务书（COS 编卷·CEO 21:14 批令·Plan A·候 BOD 呈 CEO 确认生效）

- sourceOfTruth: 本卷（任务书·纯净性守门：成文候 CEO 生效即可执行·候裁项一律 §九 不混装）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 21:14 迁移批令五条（BOD §二三八 90b5e134b 照录）→CTO 任务书稿 draft（ffb4fee8a·71 行）＋SDE 七步并卷基座（085db043a）→**COS 编卷（本卷·两稿合一）**→BOD 呈 CEO 确认生效。
- 并卷料源: cto-migrate-charter-draft-20261208.md（五条并进表+一期修订+phase-2 要点）／sde-tcos-migrate-probe-20261208.md（七步清单+风险差量+七步施工形）／CTO 常驻会话实勘卷 24bc53767（executor 改形实锚）。

## §一 · 目标一句

TCOS（OS 编排层）自 R-HY 迁 M-SG 独立部署——executor 改形 claude code headless（dsh 摘除）·8714 听形收紧·一期毕即 007 stage6 REDTEAM 新拓扑跑（迁移验收+攻防双目的）·二期 phase-2=TriMMC 迁新服务器（M-SG 成 OS 专机·候编）。

## §二 · 一期施工单（SDE 七步修订并卷形·七步为骨·CTO 修订嵌入）

| # | 步 | 内容（修订注） | 锚 | 量级 |
|---|---|---|---|---|
| 1 | sg 检出+build | sg 检出 dev 对顶＋`npm ci && npm run build` | build 产物 hash 对表 | 0.5h |
| 2 | systemd unit | `/etc/systemd/system/tcos.service`（User=fleet·WorkingDirectory=/srv/fleet/TriCompany·EF 不配·NODE_ENV=production）·**ExecStart node 路径=绝对路径版本锁定形**（node 冲突裁决位见 §五） | unit 四锚之① | 0.5h |
| 3 | env 三族 | token 值面 ssh 抽移（D-46 零出机）＋`TCOS_DAEMON_BASE_URL` 指河源（唯一新增键·executor 改形后=claude exec 绝对路径 `/opt/claude-code/claude` 入 env＋provider env 键清单候 SDE §八.2） | env 清单卷 | 0.5h |
| 4 | 通道接线 | 阿里云安全组 8710 对 sg IP 放行→curl 探通；或 ssh key 交换隧道形（**同窗并验·取通者**·听形主案 A 见 §四） | 探通一发 curl | 0.5h |
| 5 | 数据面 | registry/roster state 文件 scp+hash 对表（N1c 同形·tree-registry/roster 两件） | hash 双等值 | 0.5h |
| 6 | 拍面 | fleet crontab `*/5` TCOS-Liveness-Probes 登记形（CON-01 合规位·宿主级拍续役） | crontab 在档 | 0.5h |
| 7 | 四锚重验 | unit/healthz/audit/**真跑一发（claude code headless 形=改形+迁移双验收首跑）**＋影子期归零重计（CC5 影子重置·CTO §四） | 四锚全绿 | 0.5 天 |

## §三 · executor 执行体改形（CEO 批令④·核心修订）

1. **执行器=claude code headless**（`claude -p`＋`--session-id` 预指派＋`--resume` 同 id 重入——实勘四发全过＋SDK 跨形互认承录 24bc53767）——**dsh 非迁移依赖非执行面**：迁移清单 dsh 相关项（dsh-sg 版本核/session-bridge 四级解析）降级/摘除。
2. **码面小改**：TriRMC session-bridge.ts spawn 行（`dsh --profile headless`→`claude -p "<task>" --session-id <预指派 uuid>`）——写码归 FSD·0.5 天级候批窗（§九.3）。
3. **sg claude 版本**：`/opt/claude-code/claude` 2.1.227 在位 vs 实勘四发跑在 2.1.337——**功能探针一发候 SDE**（--session-id/--resume 语义在位核）或 sg claude 升级窗到 ≥2.1.337（§九.2）。

## §四 · 8714 听形收紧（CEO 批令②·CTO 裁主案 A）

- **主案 A＝安全组白名单三 IP**：8714 消费面=三机（河源 TriRMC 注册面／本机 RLC+MLC／sg 本地拍面）——安全组仅放三源 IP·监听 0.0.0.0（公网口收窄由安全组承载）。
- 备案 B＝环回+隧道（三机 ssh 隧道·bod-dsh-tunnel keeper 同形扩展）——备而不用。
- 同窗注：8710 现 0.0.0.0 公网暴露面（风险④）——安全组最小化同窗核（CEO 已裁「听形收紧 CTO 面择优」·主案 A 即裁形）。

## §五 · node 基座冲突裁决位（双读分歧·开工前置）

- **分歧实锚**：SDE 探针＝`/opt/node22/bin/node v22.23.4 在位`（ExecStart 直指零升级窗）；CTO 活体 exec 死锁定谳＝v18.20.8 唯一活体·全系统无 v22·「SDE v22 读数=非 sg 活体面不采」——**两一手读数矛盾**。
- **裁决位**：接线窗活体复勘对表（`which -a node`＋`/opt/node22/bin/node --version`＋unit ExecStart 试跑三发同窗）——取活体真值定 ExecStart 路径；若 TCOS 依赖 >v18 特性＝sg node 升级窗 +0.5 天。
- **红线：§五 未对表定谳前步 2/7 不开工**（fail-closed·防双源并存开工）。

## §六 · 回滚形

R-HY 旧态保留·回滚≈0.5 天（评估卷 §六 照录）。

## §七 · 一期批序

**2.5-4 天**（基线 2-3＋executor 改形 0.5＋node 可能升 0.5）→**007 stage6 REDTEAM 新拓扑跑**（迁移验收＋攻防双目的·CEO 批令① 承录·开工前置=改形毕＋四锚重验过＋§五 定谳）→N2 契约窗并行零冲突。

## §八 · 二期 phase-2 要点（CEO 批令⑤·候编正式评估稿·依赖一期毕）

- 终态：TCOS 单独部署指挥四域——M-SG=OS 专机（8714 唯一服务口）·TriMMC 迁新服务器（8712＋值席组 14 席 tmux 随迁）。
- 选址要点：2C4G 级起（daemon+14 tmux 内存面）·MC_link 跳数最小·同云商内网直连优先。
- 迁移面：8712 daemon＋15 cron job（状态保真迁·cron-job-state 卫生）＋tmux 14 席**会话重建**（上下文不迁·复活链三条件照役：CLAUDE_CODE_CHILD_SESSION 清＋FORCE_SESSION_PERSISTENCE＋-n）＋settings/env MC_link 面。
- 停机窗形：夜拍低载窗→迁→新机起→**MC_link 重指全席清点**（禁只改锁定行·九天静默降级教训）→毕探活。
- 量级直觉：1-2 天＋MC_link 重指窗 0.5 天缓冲。**依赖=一期毕**（先迁 TriMMC 会与 OS 抢 sg 位）。

## §九 · 候裁项（不混装）

1. **node 冲突定谳**（§五·接线窗活体复勘·开工前置）——SDE/CTO 同窗对表。
2. **sg claude 版本探针**（2.1.227 功能核或升级窗）——候 SDE 一发。
3. **session-bridge.ts 码改**（spawn 行 claude 化·FSD 0.5 天）——候批窗（CEO 生效后随一期施工窗）。
4. **provider env 键清单**（sg 侧 TRIMODEL 系 or 直连）——候 SDE 键清单卷。
5. **phase-2 正式评估稿**（选址终定/停机窗日·依赖一期毕）——候编。

## §十 · 分工与纪律

| 面 | 职责 |
|---|---|
| SDE | 七步施工（§二）＋node 复勘（§五）＋claude 版本探针＋provider env 清单 |
| CTO | 四锚终审＋听形主案 A 技术核＋码改复核 |
| FSD | session-bridge.ts 码改（候批窗） |
| COS | 编卷（本卷）＋投递＋盯催＋验收销账 |
| CAO | 入册随件（候生效后） |

纪律：任务书纯净性（候裁项 §九 不混装）·落点=本树目录·台账联动（收口销账附树指针）·D-27 拆树派工·宪法 CON-01 宿主级拍照守·D-46 值面零出机。

## §十一 · 变更记录

- 2026-12-08 21:2x v1.0（COS 编卷）：CTO draft＋SDE 七步两稿合一——五条批令全落位＋§五 node 冲突裁决位新立（双读分歧 fail-closed）＋候裁五项。候 BOD 呈 CEO 确认生效。
- 2026-12-08 21:36 **★生效**：CEO 确认「批」（2026-12-08 21:36:59·即时生效·BOD 转）——挂周平面 face 路由·COO 拆树（七步为基·SDE 主执行）·§五 node 冲突裁决位 fail-closed 照单（定谳前步 2/7 不开工）·四锚重验+claude headless 双验收首跑照单·各步锚经 BOD 转 CEO·台账联动照旧。
