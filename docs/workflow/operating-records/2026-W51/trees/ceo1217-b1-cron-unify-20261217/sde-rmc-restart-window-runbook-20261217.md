# SDE 执窗 runbook · RMC 门生效重启+ALLOWLIST 注入（COO 部署小单·COS 交单承 18:35·候 bod 准 d1b7a7e4）

- sourceOfTruth: 本卷（执窗正身 runbook·候准态·SDE 归口）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 状态: **备料毕·候 bod 准**（准达即执窗·今夜窗内未毕=候下窗零恋战）

## §〇、备料读数（2026-12-17 18:36:10+08 现查锚后窗·单连接活体勘）

| 面 | 读数 |
|---|---|
| healthz 基线（重启前） | ok=true·jobCount=**7**·degraded cf=14（与 n4 一致） |
| 落位 md5 对表 | allowlist-gate.ts=**f6e534f3** ✓·routes.ts=**8dc1357c** ✓（=brief 双锚）·回滚锚 routes.ts.bak-b1-n4-20261217T103032Z 在位（fleet 644） |
| gate 语义 | env 键=**TRIRMC_CRON_COMMAND_ALLOWLIST**·逗号 split+trim+精确等值 includes——**空 env/缺键=fail-closed 全拒形**（非空 command 一律拒）→②注入必须先于①重启（串行硬序） |
| unit 形 | User=fleet·Restart=always·EnvironmentFile=**/srv/fleet/trimodel-data/api-token.env**（单一真源·注入落点）·ExecStart=node dist/src/index.js |
| ALLOWLIST 键现势 | **零**（api-token.env 无键·现值零出机未勘→本次创键） |
| jobs 现量 | 7 ✓ |
| watchdog 旁证面 | /var/lib/trirmc 零独立 watchdog.log 形——完工三断言旁证位=**systemd journal 代之**（如实注） |

## §一、②注入定形（先于①·值面零出机）

1. 备份 api-token.env（cp -p → .bak-b1-n4-allowlist-<ts>）
2. 机内 python：读 jobs.json 7 作业 command 字段 → trim 去重 → **含逗号命令单列勘定**（逗号=gate 解析分隔符·含逗号命令不可表示→如实排除+计数·不打印命令内容）→ 逗号 join 成值 → **TRIRMC_CRON_COMMAND_ALLOWLIST='<值>'** 写入 api-token.env（fleet 属主+权限保持·单键原子写）
3. 输出面只报：命令总数/去重数/含逗号排除数/键写入 OK 布尔——零命令内容

## §二、①重启四步（TriRLC 同族·systemd 形适配如实注）

1. **优雅停**：POST /shutdown（token=TRIRMC_INTERNAL_TOKEN 机内提取·头形先 grep routes.ts 定形·零值出机）→ 轮询进程退
2. **port FREE 验**：8710 轮询空（systemd Restart=always 使停/启界窗收敛——等效冷启=单元重启·如实注）
3. **冷启**：systemctl start trirmc（root 形·env 刷新）
4. **生效断言**：新 MainPID≠旧+/proc/<pid>/environ 含 TRIRMC_CRON_COMMAND_ALLOWLIST 键名面（机内断言·值掩码）+uptime 重置+healthz ok
5. **生效探针（fail-closed 双面）**：addJob 投非白名单 dummy 命令→期望 403（gate 活）+jobCount 仍 7（store 零扰）；投白名单命令+非法字段→过门后 400（gate 开路径证·store 零扰）
6. **完工三断言**：生效探针读数+jobCount 7→7 对照+pid/CIM 对表·journal 旁证（watchdog log 形缺席代之如实注）

## §三、回滚锚

- env：api-token.env.bak-b1-n4-allowlist-<ts> 还原+重启（gate 回 fail-closed 空形=旧行为? 注：回滚=删键即旧进程行为（重启前无键=零门）——等义旧态）
- 码：routes.ts.bak-b1-n4-20261217T103032Z 还原+重启（FSD 备料锚）

## §四、窗令门

- **候 bod 准（d1b7a7e4 在途）——准达即执窗；今夜窗内未毕=候下窗零恋战**
- 分段即报：本卷=第一段（备料+runbook 定形）·执窗段毕报 COO+BOD 双达+COS 台账（生效探针读数+jobCount 对照）
