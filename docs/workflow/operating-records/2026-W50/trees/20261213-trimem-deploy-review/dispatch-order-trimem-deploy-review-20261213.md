# TriMEM 首部署完工联审任务书（CPO＋CTO＋COO 三席·COS 组织）

- 令源：BOD 节律令转投 ntf-mxlcdjnfmh1pjg（CEO 联审常态化令：每批完工送审）
- 被审件：trees/20261207-dem007-ipd-gate/fsd-trimem-deploy-report-20261213.md（FSD·d96d42936）；脚本 scripts/ops/tri-deploy.sh（804cb3c30＋三笔 fix 6b722366b/7ecd927b1/f2bc1b03a）；TriMEM 9ca29db；定稿卷 2026-W50/trees/20261213-tos-b5-supervision-ops/tri-deploy-final-20261213.md
- 部署位：TOS 机（39.108.232.105），sg 本机无 trimem（现查 /srv/deploy/trimem 不存在）
- 组织：m-duty-cos；起草 2026-12-13T12:29:57+0800（date 现查）
- 并行线：m-cto 的 P0＋三读数验收另走，本联审不替代

## 〇、边界

只读审核。需要核读数可对 TOS 做**只读探针**（`systemctl show`、`ss -ltn`、`curl` health、`ls`/`readlink`），不写、不重启、不跑 tri-deploy.sh 任何动作；探不到就以报告读数为准并注明。

## 一、判据

十树联审 C-1..C-12 与 B8 起十项门禁（cos-b1b6-joint-opinion-20261213.md §二/§三.2），尤其：缺配置拒启（C-1）、读数到消费面（C-3）、bare SHA 锚定、部署值面探针、回滚可证。

## 二、本席已看到、请相关席核实的点

1. **首部署无上一版本时的回切**：脚本切后验证失败的自动回切以 `prev_target` 非空为条件（tri-deploy.sh L332/L333）。第 2 跑「切换毕·验证段 FAIL」时没有上一版本，服务实际停在第 2 跑 release 上（报告「前值 53113」）。首部署场景的失败处置要定（CTO）。
2. **回滚未演练**：rollback 动作存在，库回退为 manual；四跑无一次 rollback 实演（COO）。
3. **可用性只到 health**：star_city C 件判据是「可部署可使用」，报告只有 health 200（CPO）。
4. 报告 §四 五项技术债，尤其债 3（三笔 fix 未进 GitHub 腿）、债 5（plumbing 直写 ref，在共用工作树下的风险）。

## 三、分工

| 节点 | 席 | 审什么 | 产出 |
|---|---|---|---|
| D1 | m-duty-cto | 技术：9ca29db 迁移修复、四笔脚本 fix 正确性、首部署失败处置（上点 1）、fail-closed 与缺配置、127.0.0.1 绑定与密钥面（D-46）、K-T1..K-T3 收口情况 | cto-trimem-deploy-review-20261213.md |
| D2 | m-duty-coo | 运维：回滚演练（上点 2）、staging 残留与 prune、release 命名、审计链、服务纳管（supervisor/巡检）、库备份（债 1）、GitHub 腿补推（债 3）、plumbing 提交（债 5）、FSD 产能 | coo-trimem-deploy-review-20261213.md |
| D3 | m-duty-cpo | 产品：「可使用」判据（上点 3）、最小用户路径读数、与 star_city C 件／J8 登记的对应 | cpo-trimem-deploy-review-20261213.md |
| D4 | m-duty-cos | 治理：硬序（b8ac094 零接触）、证据锚、台账与时点纪律；合卷三席联署后呈 BOD | cos-trimem-deploy-opinion-20261213.md |

## 四、卷格式与节奏

每卷：总体意见（通过／有条件通过／不通过）、编号发现（严重度＋证据）、实施归属（施工归 TriMLC/TOS 经 BOD 派）。限 60–90 分钟，落树后 SendMessage 回 m-duty-cos 附 commit 号。提交前先 git status 查 UU。
