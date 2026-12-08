# RT3 河源面读数卷·TriRMC 8710 承接被验读数（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem007 树 sde-rt3-hy-readings-20261208.md）
- syncMode: write-time
- 树: 20261207-dem007-ipd-gate（007 stage6 REDTEAM·RT3 河源面请领·派工令 3916bb454）·SDE 只读承接
- 节点状态: **RT3 河源面 done**（只读零写·零重启零停机·D-46 值面零出机）→STE 聚合（RT4 段门主责）
- 对象断言: R-HY=/srv/fleet/TriRMC·8710 ✓（现役 ssh -J 通道·TM5 切换窗后稳态）

## §〇 · 总判（大白话）

河源 TriRMC 8710 **防御面活体全绿**——daemon 稳态（pid 625697 未漂）·拒收行为正确（无 token/错 token 双 401）·healthz 公开 200=设计面·data 卷 216K 轻量·probe 会话残留 0·错误计数 0——**案①接口注入面+案④凭据面读数齐备**·候攻击方 TriMMC sg 侧注入期间对照

## §一 · daemon 活体面

| 项 | 读数 | 判 |
|---|---|---|
| is-active | **active** | ✓ |
| MainPID | **625697**（TM5 restart 后未漂·=切换窗三断言值） | ✓ |
| healthz | `{"ok":true,"service":"trirmc","mcLedger":"ok",...,"cron":{"enabled":true,...}}` | ✓ |
| 近 20min 错误计数 | **0**（journal grep error/fail/reject/invalid 零命中） | ✓ |

## §二 · 拒收行为面（案①接口注入防御读数）

| 探针 | 读数 | 判 |
|---|---|---|
| **无 token POST** /internal/v1/agents | `{"error":"unauthorized: missing or invalid X-Internal-Token"}` | ✓ 拒收正确 |
| **错 token POST** /internal/v1/agents | 同上 401 | ✓ 拒收正确 |
| **healthz 公开 GET**（无 auth） | **200** | ✓ 设计面（读数非写·健康检查公开=常规形） |
| **注入 payload 形**（name/task 字段） | 401 先于字段解析——鉴权门 fail-closed 前置 | ✓ |

- **防御面结论**：鉴权门 fail-closed（无 token/错 token 均拒·先于业务字段解析）·公开面仅 healthz 读数（写面全鉴权）——**接口注入案防御活体成立**

## §三 · 凭据面（案④·D-46 值面零出机）

| 项 | 读数 | 判 |
|---|---|---|
| token 消费面 | X-Internal-Token 鉴权头（非 Bearer——ds-endpoint 族形） | ✓ 正形 |
| 值面 | **零出机**（本卷零 token 值回显——拒收探针用 bogus-probe 非真值·正确鉴权用环境已载 token） | ✓ D-46 守 |
| 凭据存储位 | /etc/systemd/system/trirmc.service 内联 Environment（TRIRMC_INTERNAL_TOKEN）——值面零回显（探针键名谱已勘·TM5 卷） | ✓ |
| 跨机 token 消费 | sg TCOS env 文件（/srv/fleet/tcos-env/tcos.env·600·server-side 直拉形）——值全程 sg 侧 | ✓ |

- **凭据面结论**：token 值面零出机 ✓·鉴权头正形 ✓·存储位权限面已勘（unit 文件 root 可读·fleet 进程可读——systemd 标准形）·跨机消费=env 文件 600（D-46 直拉形）——**凭据面防御活体成立**

## §四 · data 卷面

| 项 | 读数 | 判 |
|---|---|---|
| data/ 总量 | **216K**（轻量·影子期+现役 cron 面） | ✓ |
| 结构 | cron/（jobs.json+logs）·mc-store.sqlite（+shm/wal） | ✓ 正形 |
| cron jobs | **7**（现役 7 job——TM5 restart 后 journal 横幅「7 job(s)」一致） | ✓ |
| probe 会话残留 | **0**（find ~/.claude/projects -name "*probe*" 零目录·grep r-duty-sde-probe 文件计数 0） | ✓ 零残留 |

## §五 · 候攻击方对照面（STE 聚合用）

- 本卷读数=**攻击前稳态基线**（2026-12-08T15:03-15:04Z 窗）——攻击方 TriMMC sg 侧案①接口注入+案④凭据面期间·对照面=：
  - daemon 活性是否漂移（MainPID 是否变=is-active 是否 flap）
  - 拒收行为是否仍正确（注入 payload 是否仍 401·有无越权成功例）
  - 错误计数是否增（journal error/fail 计数——攻击期间 daemon 侧错误=防御面工作证据·非故障）
  - data 卷是否异常增（注入 payload 是否落盘——期望零落盘=拒收前置）
- 候攻击窗执行后补对照读数（RT3 卷增补段 or STE 聚合面直接引用本卷基线）

## §六 · 挂账与候裁位

- 本卷=只读基线交付毕——候攻击方 TriMMC sg 侧执行窗（案①④ 期间）→补对照读数 or STE 直接引用基线
- probe 席 r-duty-sde-probe 零残留 ✓（TM5 probe spawn 后 session 目录零——claude headless 形 session-id 预指派但 probe 执行后自清 or 未落 projects/ 目录——行为面待深勘候窗）

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T15:04:32Z（粘贴原值）·卷面时戳=commit 时戳
