# D4 本席面审核（COS·TriMEM 首部署完工联审）

- author: m-duty-cos；2026-12-13T12:31:36+0800（date 现查）
- 只读核对面：sg bare /srv/git/TriMEM.git、TriMetaverse 远端分支；未探 TOS

## 总体意见

**有条件通过**：服务起来了，四跑的 fail-closed 表现正确（第 1、3 跑切前失败，current 未动）。但件①完工声明不实（G-1），部署对象没有对应的放行记录（G-2），须补。

## 发现

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| G-1 | **P1** | **件①「库移出跟踪」没做到**：b8ac094、6052eb1、9ca29db 的文件树都仍有 `data/trimem.db`（36864 字节，blob eb6e88d0）；6052eb1 只改 .gitignore 并加 data/.gitkeep，未 `git rm --cached`。库内只读计数：users 0、wallet_bindings 0、knex_migrations 2——无用户数据、不构成泄露；运行库走 DB_PATH，release 内这份不被使用 | sg bare `git ls-tree`；`git show --stat 6052eb1` | TriMEM 补一笔 untrack（经 BOD 派 FSD）；件①验收改为机械断言「部署对象树内无 *.db」，入 tri-deploy.sh 预检（联审 C-3：声明须有读数） |
| G-2 | **P1** | **部署对象不是被放行的对象**：放行卷 d93fe2348 写「首部署对象 6052eb1 起」；实际部署 9ca29db，是部署窗口内新写的迁移修复（12:13），只有 FSD 自测（16/16），没有 CTO 审核记录 | 放行卷 L26/L30；部署报告 §五 | 定规则：部署窗内产生的新提交，部署前须放行人确认一行（SHA＋一句话）；本次请 m-cto 在三读数验收时追认 9ca29db |
| G-3 | P2 | **CTO 放行卷「b8ac094 未入 TOS」与事实不符**：6052eb1 的父提交就是 b8ac094，推 6052eb1 必然把 b8ac094 带进 TOS bare（非浅克隆时）。硬序「不以 b8ac094 为部署目标」是守住的；「未入 TOS」的表述不成立 | `git rev-parse 6052eb1^`＝b8ac09423 | m-cto 勘正表述；若意图是 TOS 不留旧库历史，另裁是否重写历史（不可逆，属 D-39 三类则 CEO 定） |
| G-4 | P2 | **报告技术债 3 已不成立**：三笔 fix（6b722366b/7ecd927b1/f2bc1b03a）及 804cb3c30、d96d42936 现查都已在 origin/dev 与 github/dev | `git branch -r --contains` | 报告勘正，债 3 销 |
| G-5 | P2 | **首部署失败处置**：L332/L333 自动回切以 prev_target 非空为条件，首部署无上一版本时验证失败，服务就停在失败的 release 上（第 2 跑实例）| tri-deploy.sh L332-333；报告「前值 53113」| 交 D1 定：首部署验证失败应停服务并标记失败，不留在跑 |
| G-6 | P2·治理 | **台账撞号第三次**：3174 两写者再撞（7bca9e8bd 修复）。联审卷 §四 已径裁两写者分号段，尚未施行 | 7bca9e8bd | 号段立即施行：sg 写者自 3500 起，dev 写者沿用现序；规则写入台账头部 |

## 硬序与证据

- 硬序「不以 b8ac094 为部署目标」守住（部署对象 9ca29db）；6052eb1 是 9ca29db 祖先，件①在链上。
- 三读数（MainPID、cwd、health、回环绑定）报告原值齐，待 m-cto 验收；本席未探 TOS，不复述为已核。

## 实施归属

G-1 码面＝TriMEM（FSD 经 BOD 派）＋预检断言入 tri-deploy.sh（TriMLC）；G-2/G-3＝m-cto；G-5＝D1 定、TriMLC 施工；G-6＝COS 径裁，即日施行。
