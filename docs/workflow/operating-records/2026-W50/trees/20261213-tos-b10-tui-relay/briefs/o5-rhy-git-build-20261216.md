# O5 河源 git 结构·施工读数卷（BOD O5 续接派工·SDE 归口·件①前半毕+件②③在途）

- sourceOfTruth: 本卷（BOD O5 续接派工令·2026-12-16 00:05:09+08 现查锚·SDE 施工读数正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 勘定面前置卷: `o5-rhy-git-survey-20261215.md`（f0bcb3dd5·本卷接续）
- 施工窗起: 2026-12-15T16:01:53Z（turn 首回合现查原值粘贴）

## §件①前半施工读数（河源·毕 ✅）

| 步 | 命令形 | 读数 | 自检 |
|---|---|---|---|
| B0 | test ! -e 双目标 | 双目标 absent（失败首试零残留） | ✅ |
| 首试教训 | fleet 直接 clone | /srv/git 父目录 root:root 755——fleet 不可 mkdir→Permission denied（零残留） | 正形=同 TriMetaverse.git 先例：root 建空目录+chown fleet:fleet→fleet clone（git 对象全 fleet 写·零 root 残留） |
| B1a | root mkdir+chown | drwxr-xr-x fleet fleet /srv/git/TriCompany.git | ✅ |
| B1b | sudo -u fleet git clone --mirror ssh://fleet@47.245.122.61/srv/git/TriCompany.git /srv/git/TriCompany.git | 建成 | ✅ |
| B2 | bare 自检 | validity=**true**；origin=**ssh://fleet@47.245.122.61/srv/git/TriCompany.git**（fetch+push·流转正路）；refs=**11**（=sg 谱）；HEAD=**refs/heads/dev**；dev@**42bfa58**（hash 级对表 sg ✓） | ✅ |
| B3/B4 | aside 检出 | sudo -u fleet git clone /srv/git/TriCompany.git /srv/fleet/TriCompany-aside；log -1=**42bfa58**；branch dev track origin/dev；属主 fleet:fleet；内容谱 sane（AGENTS.md/docs/packages/scripts/source-agents/src/runtime/test/tricompany.md 等） | ✅ |
| B5 | 现役目录零触断言 | /srv/fleet/TriCompany NO-GIT（fatal: not a git repository=断言读数本体·与勘定卷一致）+mtime 12-11 19:57 未动——**现役部署目录零触碰** | ✅ |

## sg 面活体复核读数（施工前探针·2026-12-15T16:01:53Z 现查锚后窗内）

- 22 bare 全谱在（TriCompany.git 在册）；TriCompany.git validity=true；HEAD=dev@**42bfa58**；11 heads 全谱=deploy/dev/dev-pre-r2-retire/dp003-overflow1/dp022-gate-two-types/fsd-sgb-fix-20261009/hotfix/close-charter-ref-pending/ipd-stage-machine-v0/report/20261020-大表清扫/sgb-obs-20261010/v22-2-auto-segment；size=24M
- 河源 fleet→sg 认证探针：git ls-remote ssh://fleet@47.245.122.61/srv/git/TriRMC.git HEAD→**0fcfd9f3**（PASS·流转通道现役可达）

## 件②缺口发现（先记·细勘在途）

- 河源 /srv/git/TriMetaverse.git bare：validity=true，但 **remote -v=空（无 origin·孤立 bare）**——双机流转面缺口发现（勘定卷「异源面候勘·不动面」定性不变·本卷如实呈报候勘）

## §件② bare 齐全性核读数（毕 ✅·核不动面）

| 面 | 读数 | 判 |
|---|---|---|
| TriRMC 河源检出 | origin=ssh://fleet@47.245.122.61/srv/git/TriRMC.git；fetch 收更新 **dev 4dd2d90→0fcfd9f + dp1-gh-merge a9bb75a→6a87128**（fetch-only·零工作树触）；检出在 dp1-gh-merge@fe6acdf（untracked chain-journal.jsonl+contracts/·现势如实） | 流转面活 ✓ |
| sg TriRMC bare | 13 refs；HEAD=dev@**0fcfd9f** | 对表 ✓ |
| TriMetaverse 检出（河源） | remote 双：origin=**ssh://47.245.122.61/srv/git/TriMetaverse**（sg bare）+ github=https://github.com/MoRen9527/TriMetaverse.git；fetch --dry-run origin 连通证明（dev 3a4e69f1c→f7cac0a42+new branch cos-w50-2847-line 待收·**dry-run 零写**） | 检出↔sg bare 流转面 ✓ |
| TriMetaverse 河源 bare | **refs=1**（dev@491512178·W50→W51 shift 2026-12-14 帧快照）+ **remote -v 空（无 origin）** | **孤立不齐缺口实锤**（vs sg 68 refs·dev 停 12-14·落后多提交）——用途候勘（勘定卷「不动面」定性守）·补齐动作候令 |
| sg TriMetaverse bare | 68 refs；dev@**f7cac0a42**（源面新鲜·remote github=ssh://github-mirror/MoRen9527/TriMetaverse.git） | 对表基准 ✓ |

## §件③ 流转+恢复演练读数（毕 ✅）

- **流转实证（sg→河源 git 级数据移动·三度）**：mirror clone 全量 24M/11 refs ✓ → incremental fetch 复验（零增量·通道活）✓ → drill 重建再拉全量 ✓
- **恢复演练 PASS**：/tmp/drill-tricompany.git（sg 源重建）→ validity true·11 refs·42bfa58·**PARITY-ref identical + PARITY-heads identical**（与主 bare hash 级零差）→ 清场毕（/tmp 零残留）——河源 bare 若失·sg 源全量可重建零差；检出恢复形由 aside 检出背书（bare→checkout clone 活）
- **方向性如实注**：流转设计=sg 为源单向镜像（河源 mirror origin=sg）；河源→sg 推送面未测（非镜像设计面·候勘）
- **R4 隧道腿在役 PASS**：bod-tcos-tunnel-rhy.service（河源起源反向·active running·ssh -N -R 127.0.0.1:8710:127.0.0.1:8710 fleet@39.108.232.105·rhy-tos-tunnel-key）+ TOS 侧直探 http://127.0.0.1:8710/healthz → **trirmc ok:true**（mcLedger ok·cron jobs 7）；同机旁证=TOS:18711/18713 为本机笔记本腿（trirlc/trimlc healthz 绿·schtasks 形指纹）
- git-over-R4 面=隧道仅承载 8710 daemon 口·无 ssh 转发腿→git 级 R4 备援流转**不在役**（如实呈报·候令面；现役灾备流转通道=河源→sg 直连 ssh·已验活）
- 属主全域清点：/srv/git+aside 零非 fleet 属主（唯 /srv/git 容器本身 root·预期形）——零 root 残留 ✓

## §观察项附报（非 O5 域·如实录）

- 本机 TriRLC（TOS:18711 腿探读）mc_link=degraded·trirmc ECONNREFUSED totalFailures=**7914**·alarmSent=false（上游链静默降级家族风险指纹·归 R 面链路域候勘）
- 河源 TriRMC cron=degraded（consecutiveFailures=14·jobs 7·观测经 R4 腿 healthz）

## §件①后半（候窗不动面）

- 部署目录切 git 检出形态：**候 TD-024 release 窗后**·切换动作候窗另呈 BOD（本回合零触现役目录——B5 断言背书）

## §使用依据

- BOD O5 续接派工令（2026-12-16 00:01+08 收令·hook 时戳原值粘贴·self-contained 重发版）+ 勘定面前置卷（f0bcb3dd5）
- 河源/sg/TOS 三面活体探针读数（本卷·sudo -u fleet 形·值面零出机·零现役行为变更·fetch/clone 只读+新增位隔离）

## 纪律守面

- 河源 git 操作全程 sudo -u fleet（禁裸 sudo·对象写入零 root）；值面零出机；现役部署目录/服务零触碰；drill 走 /tmp 隔离位且毕即清场
