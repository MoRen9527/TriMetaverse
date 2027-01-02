# SDE 推装记录 0940：activity 跨仓三端协同窗（TCOS council-acp overlay+TCOS TriCompany 180 截断+TABLET thc 0.9.41）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/sde-0940-activity-crossrepo-threend-20270102.md
> syncMode: 部署收口记录（静态归档·不回写）
> lastSyncedAt: 2027-01-02T19:42:30+08:00

- 执行席：SDE（m-sde）
- 令链：BOD 三端协同推装令（19:39·CTO 双仓三轴全过）+FSD 正式交接单（19:39·含备份 sha/词面细节）——TD-F14 双前置 100% 闭合后的正窗
- 窗时刻：19:39 受令 → 19:42 收针（3min 三端·CTO 裁定序①②③照走）

## 端① TCOS /srv/fleet/council-acp-tos（源=TriRLC e54068a·0.9.41）

- 备份锚：旧 acp-client.js sha256=**6246ab12…**（与 FSD 记录零漂移实锚）→acp-client/daemon/main 三件 .bak-20270102
- overlay 三件落位（fleet 属主）→双侧 sha 对表：87ca01de/0d9fd279/540f0c09 逐字同谱 ✓（本地 e54068a build 19:33）
- root 重启双 unit→**cos: active / coo: active**（新 pid 3417559/3417556）
- 词面：redactSensitiveText ×8+summarizeThoughtText ×2+summarizeToolCall ×2+seenToolCallIds ×3（去重态字段）全在部署件 ✓
- 零新 import（e54068a diff 勘定）→deps 零连带·node_modules 零动

## 端② TCOS /srv/fleet/TriCompany（源=efc7215·rebuild rc=0）

- **wss 防覆双判据**：①活读现役 sha=**f540a11a 零漂移**（今晨 wss 件在位实证）②efc7215⊃7e5f243 祖先（FSD merge-base 实测+本席复断）✓✓
- 备份：server.js.bak-7e5f243（wss 时代锚·12-31 旧 bak 保留）→推新件 sha=**792038a2**（本机 efc7215 build 19:40 逐字同谱）→`.slice(0, 180)` 词面 ×1 ✓
- root 重启 tcos→active **NEWPID=3417865**
- 探针组全绿：8708 healthz ok（uptime 13s 新进程）·**8709 防回退=`0.0.0.0:8709 pid=3417865` 绑址在役**·进程内 TCOS_WSS_ 四键锚·**ws 101/拒双面复测过**（WITH-TOKEN=101 Switching Protocols/NO-TOKEN=destroy——tls+SAN+token 全链过 restart 保真）

## 端③ TABLET thc 0.9.41（源=TriRLC e54068a）

- 备份锚：trirlc.bak-0.9.40-20270102（147 文件全量）→overlay 一步装·TriRLC-DEPS-IDENTICAL
- 探针：`thc --version`=**0.9.41** ✓+`.slice(0, 180)` ×2 ✓+activityLabel/思考中滤旧词面族 ×4 ✓+旧占位直出形（`summary || '工具调用'`）=**0** ✓
- 旁证：seat --list 照常·renderChunkFinal=2·stage↔installed 全等

## D-46 硬门脱敏自检（部署件真身直调·BOD 点名一发）

- 形：summarizeToolCall('Bash','tool_use',{command 含 Bearer token+api_key+password+token_env 四敏感值})
- 读数：out-len 68·REDACTED 标记 ×1·**secret-leak=ZERO-LEAK-PASS**（四值零漏·标记形=[REDACTED] 与源词面族一致）✓

## CEO 实窗终验候面

真实思考摘要 `∴ c-duty-cos 思考中… <真实思考>`+连续多工具 `● c-duty-cos Bash(<真实命令>)` 零吞并·零敏感值泄漏（BOD 知会面）·IPD 骨架窗顺延 0.9.42 照裁

## 使用依据

- BOD 三端令（19:39）+FSD 正式交接单（19:39）·TriRLC e54068a/TriCompany efc7215 diff+发射词面逐项·TCOS 只读勘察（sde-0939 TD-F14 卷）·D-03/D-13/D-46/D-94/D-47·§1755 patch/overlay 纪律族
