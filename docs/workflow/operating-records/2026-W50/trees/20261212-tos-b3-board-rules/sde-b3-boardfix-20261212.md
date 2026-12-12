# SDE 修复卷·B3 主测 FAIL（board 数据位缺配）

- **tree**: 20261212-tos-b3-board-rules
- **node**: b3-boardfix（BOD §三四六 f434381e5 修复令转派·SDE 主办·COS 代裁）
- **executed_at**: 2026-12-12T13:32:20Z→13:34Z（现查原值）
- **operator**: SDE（小布）
- **prev_readings**: BOD §三四六·本树 sde-b3-deploy-exec-20261212.md（教训注记承录面）

## 一·根因（承 BOD §三四六定谳·我面实勘一致）

board 数据位缺配：board 数据三件（board-members.json / board-event-log.jsonl / board-member-tokens.env）实位在旧代码仓路径 `/srv/fleet/TriCompany/data/os/`，而 B3 release 在役位=`/srv/deploy/tricompany/current`（release 内无 data/os）——`TCOS_BOARD_DATA_DIR` 未设→BoardStore 缺省 `cwd/data/os`（board-store.ts L244：`env.TCOS_BOARD_DATA_DIR ?? join(process.cwd(),'data','os')`）→members 读空→join 一律 403 board_member_unauthorized（任何成员皆拒）。

**定性**：代码在役·数据面缺——B3 规则形代码无缺（join 路由/authenticate/BoardStore 形全对），缺的是运行态数据指向。家族第三例（B1 AUDIT/DISPATCH_JOURNAL 两键同族）。

## 二·修复执行四步（照令）

### 步 1·board 数据分出迁移+EF 补键 ✅

- 迁移（fleet 纯形·值面零出机·mv 权限保全）：
  - `board-members.json`（1197B·600）→ `/var/lib/tri/tricompany/board/`
  - `board-event-log.jsonl`（2114B·644）→ 同上
  - `board-member-tokens.env`（503B·600·五键明文持有位）→ 同上（600 保全·fleet 属主）
  - `audit.jsonl`（1209B 旧档）→ `/var/lib/tri/tricompany/audit-legacy-20261212dT133220Z.jsonl`（并位归档）
  - 源位目录改名 `/srv/fleet/TriCompany/data/os.moved-20261212dT133220Z`（M-5 形·不直删）
- EF 补键：`tcos.env` append `TCOS_BOARD_DATA_DIR=/var/lib/tri/tricompany/board`（路径值非敏感可显；grep -c=1 断言）
- 四面四根合规形达成：运行态数据离代码仓（/srv/fleet/TriCompany/data/os 违规态清零）

### 步 2·restart+复测 ✅

- `systemctl restart tcos`→PID=28900（新进程读 EF 新键）
- healthz：ok=true / port 8708 / routes_loaded=true / **auth.caller=true / auth.daemon=true**（B1 写入面鉴权形保全）
- `/v1/board/state` GET：members 数组正常读数（member_id=ceo kind=ceo auth_level=full…全谱）+session 面 members_present 四域——BoardStore 读新位成立
- **join 正探=200**（ceo+正确 token·server-side 管道零打印）——403→200 修复达成
- join 负探=403（错 token 拒·负形保全）

### 步 3·成员 token 明文持有位清点+哈希对表 ✅（重铸形不需要）

- 持有位清点：
  - **TOS 侧**：`/var/lib/tri/tricompany/board/board-member-tokens.env`（迁移后新位·600）五键=TCOS_BOARD_CEO_TOKEN / TCOS_BOARD_M_SG_COS_TOKEN / TCOS_BOARD_M_LOCAL_COS_TOKEN / TCOS_BOARD_R_HY_COS_TOKEN / TCOS_BOARD_R_LOCAL_COS_TOKEN——五成员明文持有面活
  - **sg 侧**：`/srv/fleet/TriCompany/data/os` 零输出（sg 侧无 board 数据面·TOS 侧唯一持有位）
- 哈希对表（server-side python·sha256(明文)==token_hash·值面零打印 D-46）：**五成员全 True**（ceo / m-sg-cos / m-local-cos / r-hy-cos / r-local-cos hashmatch=True×5；members json entry_keys=auth_level,enabled,kind,member_id,seat_ref,token_hash）
- 判定：持有面活+对表全等→**成员 token 重铸形不需要**（BOD 令分支判据落定·四域 COS 席侧同步更新不需要）

### 步 4·回执 BOD ✅（本卷+回执即出）

- 回执 BOD 复测 T-G2 主测全谱（正负四块+bod 成员面）→终判→今日三树（b1-writeauth/b2-report-channel/b3-board-rules）一并结清呈 CEO

## 三·教训注记（如实入卷·BOD 令要求）

**「代码在役·数据面缺」家族第三例**。我 B3 执行段卷「数据分出复核在位」复核面未含 board 数据两件——B1 时设的是 TCOS_AUDIT_PATH/TCOS_DISPATCH_JOURNAL 两键，我把「两键已设」等价为「数据分出完成」，漏了缺省落点扫描（release 内 cwd/data/os 无件而源位代码仓有件的错位形态）。

**复核清单口径复盘（候补正形）**：数据分出复核应含——①全部 `TCOS_*_PATH`/`TCOS_*_DATA_DIR` 键族逐一在 EF 在位断言；②**缺省落点扫描**：对每个「env 未设→cwd 缺省」形 store，扫描部署位内缺省路径无件+代码仓数据位有件的错位形态（正形=任一 store 缺省路径命中部署位即 FAIL）。此两条入 J8 九步管线校验段候选，候 COS 裁后补入 runbook 定案。

## 四·使用依据

- BOD §三四六 f434381e5（修复令·四步原文）
- board-store.ts L244（缺省 root 形）/ server.ts L182-192（state 公开读数形+join 头形 x-board-member-id/x-board-member-token）
- J8 部署位置规划案 §三（四面四根·运行态数据 /var/lib/tri/<module>/·凭据 600）
- D-46（值面零出机）/ M-5（旧件改名保留形）
