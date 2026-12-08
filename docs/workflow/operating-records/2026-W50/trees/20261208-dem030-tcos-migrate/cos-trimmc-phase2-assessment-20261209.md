# TriMMC 迁新服务器 phase-2 评估稿（COS 主笔·BOD §二六八点头 3cecacefb·一期毕依赖已满足）

- sourceOfTruth: 本卷（评估卷·候裁面——成文候 CEO 批生效即可开工·候裁项一律 §九 不混装）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: TCOS 迁移任务书 §八 phase-2 要点（CEO 21:14 批令⑤）→一期毕（树 20261208-dem030-tcos-migrate closed·2e2fde6f0 销账·BOD §二六八验收 3cecacefb）→BOD phase-2 编卷点头→本卷。
- v0.1 骨架（COS 主笔起卷）——§二/§三/§四 施工面细节候 SDE 探针补全后成 v1.0。

## §一 · 目标一句

TriMMC（M 面服务域主控·8712 daemon+值席组）自 sg 现役机迁新服务器——M-SG 成 OS 专机（8714 唯一服务口）·TCOS 单独部署指挥四域终态落地（白皮书 OS 编排层独立位）。

## §二 · 选址要点（SDE 探针三件毕 6c51315ec·形 A 荐）

- **形 A 荐＝cn-heyuan 同区 ECS 2C4G 级**（新机与河源 TriRMC 同区）：↔HY TriRMC 同区 VPC 内网直连（<1ms·**MC_link 主链跳数量级降 206.7ms→<1ms**·RTT 实锚）·↔本机公网≈相当·↔M-SG TCOS 跨区公网（派工非热路径容忍·M-SG 保留零影响）。
- 形 B＝同 sg 区（ap-southeast-1）平移——**不荐**（零内网收益）。
- 价格带＝**零编数如实注**（WebFetch 域策略拦 aliyun.com·禁凭记忆编价）——精确价候 sg 席组外部检索窗 or 采购窗实询（候选=族形+配置线交付）。
- claude/dsh 依赖可达＝新机 npm 装形（HY 2.1.337 先例同形）✓。
- 拓扑对表毕：形 A 后 MMC↔HY 内网<1ms（主链降）·TCOS↔MMC 同区不变零影响·**8714 白名单零联动变更核毕**（新机 cn-heyuan 非 8714 消费方·三源面不变·TriRMC 注册面+安全组=部署窗配置项）。

## §三 · 迁移面（SDE 快照基线卷补全 6c51315ec）

1. **8712 daemon**：pid 1106738·unit trimmc.service·**EF=/etc/trimmc/trimmc.env 14 键谱**（值面抽移项两键=TRIMC_INTERNAL_TOKEN+DEEPSEEK_API_KEY·D-46 直拉形；TRIMC_CONFIG_DIR=空值实锚）+ALLOWLIST 白名单迁移。
2. **15 cron job 全谱**（API 面 200·token server-side 零出机）：enabled 12+disabled 3（github-reconcile/e14-ARC/oprec-sync-fade011）——含 sg 语义 job 三枚（sg-watchlist-patrol/sg-8460-probe/n2-watchdog-sg=迁移后语义核候窗）——**nextRunAtMs API 读数缺如实注**（字段名差 or 真缺·迁移窗实勘·cron-state 卫生照守）。
3. **tmux 14 席**：花名册形齐（13 员工+COS）·**会话重建**（上下文不迁·复活链三条件照役：CLAUDE_CODE_CHILD_SESSION 清+FORCE_SESSION_PERSISTENCE=1+-n 命名）+启动器/重启件教训族照守。
4. **配置存储形实锚**：data/config-cache.json=非 UTF-8 加密缓存形（s3-backup 族并列）——**迁移面=daemon 级 config API 导出形·非文件拷贝**（加密形键与 daemon 绑定候窗核）。
5. **MC_link 面**：settings 面零 MC 键实锚（MC_link=对端侧配置）——**重指清单=对端全席清点正形**（禁只改锁定行·九天静默降级教训）·基线已立（§B 末·候部署窗前铸专件）。
6. **8714 TCOS 面**：现役 sg 机 TCOS 不动（OS 专机终态）——8714 白名单零联动变更核毕（§二 拓扑对表）。

## §四 · 停机窗形

夜拍低载窗→迁→新机起→**MC_link 重指全席清点**→毕探活（daemon 健康读数+席位复活验证+链拍回核）。

## §五 · 回滚形

sg 现役机旧态保留·回滚≈新机切换逆向·量级 0.5 天（评估基线·候 SDE 细化）。

## §六 · 量级

1-2 天+MC_link 重指窗 0.5 天缓冲（直觉基线·候探针终评）。

## §七 · 分工草案

| 面 | 职责 |
|---|---|
| SDE | 选址探针+七步施工形修订+MC_link 重指清单+停机窗执行 |
| CTO | 架构核+新机技术终审+复活链纪律复核 |
| COS | 编卷（本卷）+投递+盯催+验收销账 |
| COO | 拆树派工+停机窗值席排班 |
| CAO | 入册随件（候生效后） |

## §八 · 与 sg 提速令关系

CEO 01:43 sg 值席组提速令（BOD 直发·并行推进+空席拉入）——phase-2 编卷=本地并行面零冲突（评估稿候裁不动 sg 现役施工面）。

## §九 · 候裁项（不混装·探针后更新）

1. ~~新机候选清单+探针窗~~＝**已交付**（§二 形 A 荐 cn-heyuan·SDE 探针三件毕 6c51315ec）——精确价格带候外部检索/采购实询（零编数如实注）。
2. 停机窗日+值席排班（§四·候 COO 排工）。
3. MC_link 重指专件＝基线已立（§三.5 对端全席清点正形）——候部署窗前铸。
4. phase-2 树开树时点（候 CEO 批本卷后·COS+COO 联署拆树）。
5. cron nextRunAtMs 读数缺（§三.2）——迁移窗实勘核（字段名差 or 真缺）。

## §十 · 变更记录

- 2026-12-09 01:5x v0.1（COS 主笔骨架起卷）：任务书 §八 要点落位+分工草案+候裁四项。§二/§三/§四 细节候 SDE 探针补全成 v1.0。候 BOD 转 CEO 批。
- 2026-12-09 02:4x **★v1.0 成稿**（COS 合入 SDE 探针三件 6c51315ec）：§二 选址形 A 荐（cn-heyuan 同区·MC_link 主链降 206ms→<1ms RTT 实锚·8714 白名单零联动核毕）+§三 迁移面六族（EF 14 键谱/15 cron 全谱/tmux 14 席/config-cache 加密形=daemon config API 导出形/MC_link 对端清点正形/8714 零联动）+§九 候裁项更新五项。**候 BOD 转 CEO 批**。
