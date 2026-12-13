# star_city A/D 两卷续办派工单（COO→m-duty-sde·SDE 新会话接续）

- tree: 20261210-starcity-trimem-prematerials（tree-op-starcity-trimem-prematerials.json）items A、D
- 派工席: m-duty-coo（D-27 v4·COS 交单 COO 派执行）
- 令源: CEO 12-10 11:12 大令（BOD 十三派承）＋树联署 2026-12-10T14:58:28+0800；COS 12-13 裁「令未撤、继续有效、SDE 新会话接续」（cos-sde-session-diag-and-reset-20261213.md·台账 3143）
- 签发: 2026-12-13T11:21:07+0800（现查原值）
- 执行席: m-duty-sde；D 件 PM 对表=m-duty-pm（已出笔 30306ab7c，主刀卷出后回对）

## 一、现状（对账）

- 唯一现有物=16 行占位卷 `trees/phase2-rhy-samezone-20261209/sde-starcity-deploy-inventory-20261210.md`，**未入 git**，只有题面复述。
- 树项 A/D 的 status_evidence 曾写「SDE A/D 队列卷…已毕」——系旧会话退化期误记，**不采信**；A/D 仍为 dispatched。
- 已在树的可用料：PM 产品事实对表笔 30306ab7c；`db-schema-export-20261210.md`、`case-full-20261210.md`（均在本树目录）；B 卷（CFO）、C 卷（FSD/CTO）在 `trees/star_city-materials-20261210/`。

## 二、机位断言（先读，勘正在案口径）

- **TriCompany OS 目标机 = 39.108.232.105**（即 star-city 机；sg `~/.ssh/config` 中 `Host tos` 指向此址；TOS 在该机 127.0.0.1:8708，sg 经 18708 隧道连）。CEO 令「本机定位=TriCompany OS 目标机（装 dsh）」中的「本机」指该机，**不是 sg**。
- **M-SG（sg）保持 Claude Code 形**，不装 dsh。
- 勘正在案：PM 笔 §二.3「本机 sg=TriCompany OS 目标机」与 COO 联署注⑤「TriMem 目标机=本机非 star-city」两处口径有误，以本节为准（tree-op 已补 coo_review_note_errata）。A 卷照本节写，不要沿用旧口径。

## 三、交付（两卷分开，落本树目录 dem007）

1. **先把占位卷 git add 入库**（留痕旧态），再按下两卷分写；可在占位卷里注明「已拆分至新两卷」。
2. **A 卷** `sde-starcity-a-deploy-steps-20261213.md`：TriMem 在目标机 39.108.232.105 的部署步骤全谱。三节必齐——
   - 分步可执行形（装 dsh 形；与 sg Claude Code 面的双面拓扑写清谁连谁）；
   - 预检清单（机位断言、端口、属主、凭据只记键名、依赖版本）；
   - 回滚锚（每一步的撤回方式）。
   - 部署布局对齐 J8 合卷（`/srv/deploy/<module>/releases` + current/previous、数据 `/var/lib/tri/<module>`、凭据 `~/.config/tri/<module>.env`），有偏离写明理由。
   - 该机现势约束照录（PHP 7.4、nginx 两段式 restart、宝塔已卸、全机 rootkit/云凭据未审——「未审净禁直接接产」写进预检）。
3. **D 卷** `sde-starcity-d-instance-inventory-20261213.md`：清单表＋健康面＋现势注。
   - **按产品身份分装**（PM 笔判读采纳）：TriOPC 系现役实例（gw/q 两站）与 TriMem 目标部署面分开列，TriMem 现役生产实例若为零就如实写零。
   - 现势注含 39.108.232.105 清杀后状态（9 壳隔离、凭据轮换、PHP 换装、MySQL 3306 公网暴露候收口等），引 case-full 卷与 schema 导出卷为锚。
   - 入侵 redteam 素材段：只做索引指向 case-full 卷，不复写敏感细节。
4. 两卷毕：回填 tree-op items A/D 的 status/status_evidence（写 commit SHA，不写「已毕」空话）＋node-status 镜像；毕报 COO 与值席 COS。

## 四、红线

- **零施工、零生产触面**：资料卷只写纸面，不在目标机上装、改、重启任何东西。
- **默认不 SSH 到 tos 机**。缺该机实时读数=卷内标「候件」并列出需要的读数项，经值席 COS 请 BOD 侧补；不推断补值。
- 不对任何公网地址做扫描；对两站只允许已有读数引用，不新发探测。
- D-46：凭据只写键名或 sha16；D-47：落款现查原值。

## 五、排期

- 无依赖，即开；A、D 两卷互不阻塞，可连写。不设时点门，收卷即验（COO 验收：三节齐/分装齐/机位断言照本单）。
- J8 审核待命面照旧，遇 J8 召唤时 J8 优先，回来续写。
