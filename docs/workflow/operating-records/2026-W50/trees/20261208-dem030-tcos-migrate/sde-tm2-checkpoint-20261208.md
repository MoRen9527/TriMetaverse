# TM2 施工卷·env 三族＋8710 接线＋node 活体复勘三发（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem030-tcos-migrate 树 sde-tm2-checkpoint-20261208.md）
- syncMode: write-time
- 树: 20261208-dem030-tcos-migrate（**fail-closed 裁决位**）·SDE 施工·定谳签候 CTO
- 节点状态: **TM2 施工面 done·定谳素材齐备**（三发读数+双试跑双绿）——**CTO 定谳签候请**（签前 ExecStart 占位照守·步 2/7 不开工）

## 一、env 三族落位（D-46 server-side 直拉·值零出机）

- **落位文件**：`/srv/fleet/tcos-env/tcos.env`（sg·检出外目录防 git 面·dir 700/file 600·fleet 属主）
- **抽取形**：sg 侧预部署脚本 `~/.fade/os-probes/tcos-env-pull.sh`→ssh（r-sync-ed25519）→HY `sed` 抽 trirmc.service 内联值→**sg 管道直落文件**——值全程 sg 侧·零过本机打印路径 ✓
- **读数**：WRITTEN bytes=132 lines=2·键名谱 `TRIRMC_INTERNAL_TOKEN=` + `TCOS_DAEMON_BASE_URL=`（值零回显）
- **定谳素材三件**：
  - `TCOS_DAEMON_BASE_URL=http://8.155.54.79:8710`（通道 A·唯一新增键）
  - `TRIRMC_INTERNAL_TOKEN=<HY trirmc unit 内联值>`（server-side 抽移毕）
  - `NODE_ENV=production`=unit 内单键（TM1 白盒已落）
- **EF 引用行候回填批**：unit EnvironmentFile=/srv/fleet/tcos-env/tcos.env——随 ExecStart 回填单一批次（现白盒零 EF 守「无源即无漂」承录形）

## 二、8710 接线（通道形定谳·两案并验）

| 案 | 探通读数 | 判 |
|---|---|---|
| **A：HTTP 直连（主案）** | sg curl http://8.155.54.79:8710/healthz → **200 / 0.387s** | ✓ **现成通·取 A** |
| B：ssh 隧道（备选） | sg→HY ssh（r-sync-ed25519）→ **RSYNC_KEY_OK**（hostname iZf8…Z） | 现成通但 A 已取·B 留运维通道（不架隧道） |

- **零新增接线动作**（安全组已放行 8710·r-sync key 已配 HY 侧——两通道均现役存量）
- **CTO 风险④承录**：8710 现 0.0.0.0 全网卡+公网 200 可达=暴露面宽——收窄（安全组仅 sg IP 白名单）候 CTO 裁（控制台面·非 CLI 域）
- executor 接线读数（试跑旁证）：缺省 `base=127.0.0.1:8710 token=absent`——env 注入后=8.155.54.79:8710+token 三读族第一读——回填批后自检断言面

## 三、node 活体复勘三发（矛盾定谳素材·请 CTO 签）

| 发 | 命令形 | 读数 |
|---|---|---|
| ① | `which -a node`（fleet login shell） | **/bin/node + /usr/bin/node**（PATH 谱无 /opt/node22——CTO 活体 exec v18.20.8 根因实锚=**PATH 选型**） |
| ② | `/opt/node22/bin/node --version` | **v22.23.4**（SDE 探针复现 ✓） |
| ③ | unit 试跑双发（起-探-停） | **/bin/node（v18）healthz=200 ✓ · /opt/node22/bin/node（v22）healthz=200 ✓ 双绿** |

- **矛盾定谳素材结论**：TCOS dist 对 v18/v22 **双兼容**（纯 JS 产物无 v22 特性依赖）——「v18×v22.23.4 唯一两读矛盾」=**PATH 选型非兼容性**（两读各对·指不同 node）
- **SDE 推荐形（裁在 CTO）**：`/opt/node22/bin/node` 绝对路径——与 HY 现役 v22.23.2 同主版本族+显式绝对路径防 PATH 漂移（sg PATH v18=系统旧版）+依赖工具链（npm 10.9.9）同族
- **fail-closed 照守**：签前 unit ExecStart=`__TM2_NODE_PLACEHOLDER__` 占位·不回填不 enable 不 reload·步 2（unit 回填）/步 7（四锚重验）不开工 ✓

## 四、claude exec 与 provider env 键清单（§九.4 素材·键名谱值零回显）

- **claude exec 绝对路径**：`/home/fleet/.local/bin/claude`（sg fleet ✓）
- **provider env 键名谱**（sg fleet ~/.claude/settings.json·值零回显）：`ANTHROPIC_BASE_URL` / `ANTHROPIC_AUTH_TOKEN` / `ANTHROPIC_MODEL` / `ANTHROPIC_DEFAULT_{OPUS,SONNET,HAIKU,FABLE}_MODEL(+_NAME ×4)` / `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS` / `CLAUDE_CODE_EFFORT_LEVEL` / `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`…
- executor 唤 claude 形=绝对路径+settings env 载入（sg 值席现役同源形）——REDTEAM 真跑接线窗对表用

## 五、试跑命令 bug 自领（假阴性家族）

首双发 healthz=000=**我试跑命令形错**（`NV=$path dist/src/os/server.js` 前缀赋值形→bash 把相对路径当命令名→Permission denied）——非 server 问题（单发正形即 200）——「验证命令漏转义会造假阴性」家族又一形态：**前缀赋值+相对路径命令=命令名误读**——runbook 入注

## 六、回滚方案

- env 文件 `rm /srv/fleet/tcos-env/`（值面文件净除）+预部署脚本 rm=全净（分钟级）——通道探通零变更（存量放行/key）——R-HY 零触碰 ✓

## 七、候裁位与挂账

1. **CTO 定谳签**（node 路径选型·三发素材齐·§三）——签后 TM1 ExecStart 回填+EF 引用行+enable 形接线（步 2）开窗
2. 安全组 8710 收窄（仅 sg IP 白名单）候 CTO 裁（§二）
3. FSD 源修（agent-core deps 登记·TM1 卷 §二.3）承前
4. 步 5 数据面（registry/roster scp+hash）/步 6 拍面（crontab 登记形）/步 7 四锚重验——定谳签后依序开窗

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T13:45:49Z（粘贴原值）·卷面时戳=commit 时戳
