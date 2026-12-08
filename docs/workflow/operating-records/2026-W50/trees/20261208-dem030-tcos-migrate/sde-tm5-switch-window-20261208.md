# TM5 切换窗执行卷·TriRMC rebuild+restart＋probe 补跑＋四锚收口（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem030-tcos-migrate 树 sde-tm5-switch-window-20261208.md）
- syncMode: write-time
- 树: 20261208-dem030-tcos-migrate·COS 切换窗执行令（FSD A 形毕 8da07a63d·解锁件齐）·SDE 施工
- 节点状态: **四锚 4/4 绿＝TM6 收口位达**——真跑④ claude headless 双验收首跑 PASS（跨机全链首跑）

## §一 · ① TriRMC HY rebuild＋restart（照正形链·两处链形微调如实录）

- **对顶勘**：HY 检出=v12-sessionid-resolve 分支 HEAD **a092e56**（FSD 前移毕·TM4 357852b 在链·session-bridge claude 形 3 命中核心位 ✓）——behind 1（远端同名分支多 1·非切换窗面·候窗勘不动）
- **claude CLI 落 HY**（TM4 前置缺口·今补）：HY 原三形全无（/opt/claude-code /usr/local ~/.local 零命中）——`npm install -g @anthropic-ai/claude-code`（2m）→**2.1.337**（≥337 达标·`--session-id` 旗 help 显形 2 命中）→symlink `/opt/claude-code/claude→/usr/bin/claude`（缺省位对齐·DEFAULT_CLAUDE_BIN 零配活）
- **rebuild**：npm ci+build（v22.23.2）——**三 TS 错带错 emit 如实录**（fade001/round_runner.ts 两错=CEO fade-001 自演化在途笔域·app.ts L336 cwd 一错=TM4 邻笔类型漏登记——**码修归 FSD 候窗·运行时面可用**（dist session-bridge.js 新产·claude 形实证 session-id 8 命中/--resume 4 命中））
- **restart 链两处微调**（照令链形勘定后替代·回执注明）：
  1. **TriRMC 无 /shutdown 端点**（app.ts grep 零命中——非 TriRLC 同族形）→**systemctl restart 替代**（SIGTERM 优雅面·非裸杀 D-03 合规）
  2. pidfile 位=**systemd MainPID 权威**（无 *.pid 文件——systemd 形 pid 对表=show MainPID vs ss pid）
- **三断言全绿**：MainPID=**625697**==ss 监听 pid ✓（532605→625697 换新证）·is-active=**active** ✓·journal 启动横幅（cron 7 jobs+store 路径）✓+healthz 200 `{"ok":true,"service":"trirmc","mcLedger":"ok",...}`
- **切形落位**：drop-in `/etc/systemd/system/trirmc.service.d/exec-mode.conf`（**零改主 unit·单键无同键冲突无漂**）——`Environment=TRIRMC_EXEC_MODE=claude`——载入面断言 `systemctl show -p Environment`=**TRIRMC_EXEC_MODE=claude** ✓

## §二 · ② probe v2 同件零改补跑（跨机全链首跑）

- **PASS·RC=0**：`task_id=task-1796740248697-1 agentId=r-duty-sde-probe seat=r-duty-sde-probe`——spawn 形断言①②过（ok:true+agentId 非空·CTO 裁形不等回文）＋断言③④过（audit 双域对账）
- **真活对照**：elapsed **7768ms**（前 502 形 458ms 快拒——7.7s=claude 进程真起真 boot）·audit PASS 行落盘 `{"event":"task_dispatched","ok":true,"elapsed_ms":7768,"daemon_task_id":"r-duty-sde-probe"}`
- 链路全通实证：TCOS 8714(sg)→dispatchAsync 六步→executor→POST TriRMC 8710(HY·跨机)→spawnSession **claude -p --session-id 预指派形**→agentId 回执→audit 双域对账

## §三 · ③ 四锚收口（4/4 绿）

| 锚 | 读数 | 判 |
|---|---|---|
| ① unit | TCOS(sg) enabled+active＋TriRMC(HY) active（restart 后） | ✓ |
| ② healthz | TCOS 8714=200＋TriRMC 8710=200（mcLedger ok） | ✓ |
| ③ audit | data/os/audit.jsonl hash 迁入同＋今 PASS 行落（7768ms） | ✓ |
| ④ 真跑 | probe v2 PASS（claude headless 双验收首跑·改形+迁移双验收） | ✓ |

- **影子期归零重计素材**：sg TCOS active 起=2026-12-08T13:40Z 窗（A 步 start 时刻）·probe 首跑通=14:30Z——CC5 观察窗重计归 COS/CC5 域执（commit 时刻素材供给）

## §四 · ④ 排程面并入（候窗挂账）

1. **sg claude 升级窗**：sg 现 2.1.227（值席活体位——升级须停席窗）→≥2.1.337 对齐 HY（今装实证形）——**候低载窗排程**（我面挂账·升级毕探针确认后摘 dsh 族=CTO 三裁③）
2. **安全组收窄执行窗**：集合 {47.245.122.61} 已清点交付——控制台面候人工/CEO 夜拍低载窗
3. **dsh 族摘除**：候 sg claude 升级毕探针确认后（CTO 裁③形）——HY 侧 dsh 已无（§前卷实锚）=摘除面仅 sg 残留形
4. TriRMC build 三 TS 错（fade001 两错 CEO 域在途+app.ts cwd TM4 邻笔）——FSD 候窗修（运行时面不影响现役）

## §五 · 回滚方案

- 切换窗回滚=drop-in rm+daemon-reload+restart（回 dsh 缺省形——dsh 无=spawn 死回滚无意义）——**正回滚形=整链回 rc.2 前态**（0.5 天·CTO 评估卷 §六 承录）——现势四锚全绿零回滚触发 ✓

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T14:31:30Z（粘贴原值）·卷面时戳=commit 时戳
