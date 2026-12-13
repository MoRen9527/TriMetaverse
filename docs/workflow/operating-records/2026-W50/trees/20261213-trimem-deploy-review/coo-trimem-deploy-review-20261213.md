# TriMEM 首部署完工联审 · D2 COO 运维审

- 树：2026-W50/trees/20261213-trimem-deploy-review / D2
- 被审件：trees/20261207-dem007-ipd-gate/fsd-trimem-deploy-report-20261213.md（FSD，d96d42936）；scripts/ops/tri-deploy.sh（origin/dev 现版，405 行）；scripts/ops/deploy-modules.json
- 审核席：m-duty-coo；开审 2026-12-13T12:30:32+0800（联署同刻，现查原值）
- 方法：只读。读报告与脚本；对 TOS 做只读探针一轮（ssh tos，2026-12-13T12:31:14+0800 起：systemctl show/cat、ls、readlink、ss、curl health、crontab 与 timer 计数、deploy.log 字段读取）；sg 侧 git ls-remote 核 GitHub 腿。零写、零重启、零脚本动作。
- 范围：本卷只审运维面。迁移修复与脚本正确性归 D1（CTO），「可使用」判据归 D3（CPO），硬序与证据锚归 D4（COS）。

## 〇、总体意见

**有条件通过。** 服务在役、读数与报告一致；首实战四跑里两次「切换前失败、current 未动」，证明 fail-closed 正形成立。但运维面有四件必须在下一次 trimem 部署前补上：回滚从未演练且回滚锚无效（D2-1）、审计链漏了一次真实切换（D2-3）、prune 不保护在役版本（D2-5）、服务无任何巡检纳管（D2-6）。

### 探针读数（与报告对表）

| 项 | 报告 | TOS 现查 | 对表 |
|---|---|---|---|
| MainPID | 53809 | 53809，ActiveState=active，NRestarts=0，启动于 12:25:18 +08 | 一致 |
| cwd/current | 20261213dT042506Z-9ca29dbbf571 | current 指向同名目录；previous 指向 20261213dT041953Z-9ca29dbbf571 | 一致 |
| 监听 | 127.0.0.1:18715 | 127.0.0.1:18715 LISTEN，3000 未用 | 一致 |
| health | 200 | 200 | 一致 |
| 服务单元 | enable 毕 | /etc/systemd/system/trimem.service，User=fleet，Restart=on-failure，StartLimitBurst=5/120s，EnvironmentFile 指 ~/.config/tri/trimem.env | 一致 |
| deploy.log | 双段 | 共 2 行（同一 release 的 switched 与 verified） | 一致，但见 D2-3 |
| 库 | 2 batch 已应用 | /var/lib/tri/trimem/trimem.db 与 trimem.db.bak-（后缀为空） | 一致，见 D2-7 |

## 一、编号发现

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| D2-1 | **P1** | **回滚不可证，且回滚锚无效**。四跑无一次 rollback 实演；previous 指向第 2 跑的 release，那一跑切换后验证 FAIL，代码同为 9ca29db。现在执行 rollback 只会切到同一份代码的失败跑目录，不构成回退。库回退为 manual（rollback_db=manual），可用的库备份只有一份、而且不知道对应哪一跑（D2-7） | readlink previous；deploy-modules.json trimem.rollback_db；tri-deploy.sh L341–358 | 下一次 trimem 部署（尤其带 schema 变更）之前，在 TOS 安排一次回滚演练：切到 previous 再切回，计时，并用三读数验证。库回退在库副本上演练（还原到临时路径、跑一次 migrate 状态查询），不碰在役库。演练前先确认 previous 指向的是真正的上一版 |
| D2-2 | P1（交 D1） | **首部署验证失败后没有回切，也没有记录**。脚本自动回切以 prev_target 非空为条件；第 2 跑是首次切换，验证 FAIL 后服务留在该 release 上约 5 分钟，当时 deploy.log 零行 | tri-deploy.sh L332–333；报告 §一 第 2 跑 | 首部署失败的处置由 D1 定（停服还是留守）；运维面至少要求：任一失败路径都写 deploy.log 并告警 |
| D2-3 | **P1** | **审计链漏记**。deploy.log 只有第 4 跑两行。第 2 跑实际把生产切到了新 release，零记录（审计修复前）；第 1、3 跑是切换前失败，按现脚本设计也不记（jlog 只在 switched/auto-rollback/verified/rollback 四处调用） | TOS deploy.log 2 行；tri-deploy.sh jlog 调用点 | 每次尝试都记一行，切换前失败记 deploy-failed 并带失败阶段；第 2 跑那次切换由 FSD 在报告里补记一条说明（不在 TOS 手改日志） |
| D2-4 | P1 | **release 命名与目录布局漂移**。①时间格式写成 `%Y%m%ddT`，多了一个字母 d，目录名成了「20261213dT…」；②sha 取 12 位，J8 约定 7 位；③trimem 的 release 直接放在模块根下，而同机 tricompany 是 J8 形的 releases/ 子目录（例如 releases/20261213T033625Z-43fef7c，无 d、7 位）。同一个部署根下两套布局 | tri-deploy.sh L236–240；TOS ls /srv/deploy/trimem 与 /srv/deploy/tricompany/releases | 修时间格式；统一按 J8 用 releases/ 子目录与 7 位 sha。tricompany 下次用通用脚本部署之前必须先定好，否则它的布局会被悄悄改掉，prune 还会把 releases 目录本身算作一个版本 |
| D2-5 | **P1** | **prune 不保护在役版本**。prune 按目录名倒序保留前 retain（=5）个，其余删除；不排除 current/previous 的实际目标。回滚之后 current 指向较旧的目录，较新的失败目录排在前面，在役版本就可能被删。第 1 跑的 6052eb1 release（迁移失败，从未上线）也占着保留名额 | tri-deploy.sh L375–388；deploy-modules.json retain=5 | prune 先读 current/previous 的目标并强制保留；失败 release 打标记（RELEASE.json 状态字段或标记文件），优先清理 |
| D2-6 | **P1** | **服务未纳入任何巡检**。只有 systemd 的失败重启；TOS 上 crontab 与 timer 里 trimem 计数均为 0，liveness-probes.ps1 也没有 trimem。systemd 在 120 秒内重启 5 次后就会放弃，之后服务静默停掉，无人知晓 | TOS crontab/timer 计数；trimem.service StartLimit；TriCompany/scripts/ops/liveness-probes.ps1 | 把 trimem health 接入现有巡检或 TOS 汇总 healthz；NRestarts 增加或进入 failed 状态即告警 |
| D2-7 | P1 | **库备份后缀为空（债 1）**。备份文件名固定为 trimem.db.bak-，每跑覆盖同一个文件，只有一代，且无法对应到具体 release | TOS ls /var/lib/tri/trimem；报告 §四 债 1 | 按报告修法导出 RELEASE_ID；备份保留代数与 retain 对齐；备份路径写进 RELEASE.json 和 deploy.log |
| D2-8 | P2 | **staging 残留（债 4）**。/srv/deploy/staging 下 10 个目录、约 100MB，含 12-12 tricompany 各批的残壳和本次四跑的残壳；脚本没有 staging 清理段。命名也混着两种（有 d／无 d） | TOS ls/du /srv/deploy/staging | 封存 mv 成功后删除对应 staging；prune 同时清理超过 N 天的 staging。现存残留的清理由 TOS 面执行，经 BOD 派 |
| D2-9 | P2 | **部署无并发锁**。同模块两次部署可能同时写 staging 与 current | tri-deploy.sh 无 flock | 按模块加 flock，拿不到锁直接退出 |
| D2-10 | P2 | **债 3 实际已闭**。sg 侧 git ls-remote 显示 GitHub dev 顶为 d5d8a26，804cb3c30、6b722366b、7ecd927b1、f2bc1b03a 四笔都已包含 | ls-remote 读数；merge-base 断言 | FSD 销债 3，报告勘正 |
| D2-11 | P2 | **plumbing 直写 ref（债 5）在共用工作树下的风险**。在共用检出上用 update-ref 移动当前分支，索引和工作区不随之更新；其他席位会看到一堆反向改动，若有人在旧索引上提交，就会把这几笔悄悄撤掉 | 报告 §四 债 5 | 停用这种做法：改在 origin/dev 起的独立 worktree 里提交并推送，用完即删（sg 各席现行做法）；共用检出上禁止对当前分支 update-ref |
| D2-12 | P1 | **FSD 产能**。FSD 本日连续承担 TriMEM 件①②、后三环、本次四跑；手上还有 B8-1 设计卷修订，排在后面的是 B6b（TOS 约 1.5 人日、TriRLC 约 1 人日）。本卷 D2-3/4/5/7/8/9 都是 tri-deploy.sh 的修改，如果再单独派给 FSD，会继续堆在同一人身上 | 台账 3162/3163；联审意见卷 §三.1 | 把本卷脚本修改并入 B6b 的 TOS 面一次 release，由第二施工席承接（m-sde compact 后）；第二席到位前不再给 FSD 单独派脚本修改。trimem 下一次部署以 D2-1 演练完成为前置 |

## 二、对照 B8 起门禁（本面相关）

| 门禁 | 本次情况 |
|---|---|
| 缺配置拒启（C-1） | env_required 5/5 与密钥布尔检查已通过；缺键时拒启的负例未见读数（交 D1） |
| 值面探针 | MainPID、cwd、监听、health 四项齐，本席复核一致 |
| 读数锚 bare SHA | RELEASE.json 记完整 sha，9ca29db 可追 |
| 消费面读数（C-3） | 只有 health 200，无真实用户路径读数（交 D3） |
| 回滚可证 | **未达**（D2-1） |
| 记录面 | deploy.log 漏记（D2-3），报告落款未写现查原值（交 D4） |

## 三、实施归属

| 项 | 施工域 |
|---|---|
| tri-deploy.sh 修改（D2-3 记录全路径、D2-4 命名与布局、D2-5 prune 保护、D2-7 备份后缀与代数、D2-8 staging 清理段、D2-9 并发锁） | TriMLC 承办（仓 TriMetaverse scripts/ops），经 BOD 派；建议并入 B6b TOS 面 release |
| 回滚演练（D2-1）、现存 staging 残留清理、tricompany 布局迁移决定（D2-4） | TOS 面，经 BOD 派；只在有人值守时段 |
| trimem 巡检纳管与告警（D2-6） | TOS 面巡检脚本（TriCompany/scripts/ops），经 BOD 派 |
| 首部署失败处置（D2-2） | D1 裁，TriMLC 实施 |
| 报告勘正（债 3 已闭、第 2 跑切换补记） | FSD（文档） |
| 产能安排（D2-12） | COO（本席） |

—— COO（m-duty-coo）· 落款 2026-12-13T12:32:30+0800（写前现查原值）
