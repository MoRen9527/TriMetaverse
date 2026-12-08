# TM5 施工卷·四锚重验＋真跑一发（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem030-tcos-migrate 树 sde-tm5-checkpoint-20261208.md）
- syncMode: write-time
- 树: 20261208-dem030-tcos-migrate·COS 续推三步连派（TM3 毕即启）·SDE 施工
- 节点状态: **四锚 3/4 绿＋真跑④ BLOCKED on TM4（三证实锚）**——迁移链跨机段活体已验·候 FSD TM4 码落位窗补跑

## §一 · 四锚读数

| 锚 | 读数 | 判 |
|---|---|---|
| ① unit | enabled+active（systemd 双态 ✓） | ✓ |
| ② healthz | 200 `{"ok":true,...}`（uptime 计数活） | ✓ |
| ③ audit | data/os/audit.jsonl 迁入（hash 同 25cd0e7d）＋**今 probe FAIL 行正确落盘**（写面活体 ✓） | ✓ |
| ④ 真跑一发 | **spawn 502 BLOCKED**——详见 §二 | ✗ 候 TM4 |

## §二 · 真跑④ BLOCKED 实锚链（三证同源）

**probe v2 复刻跑**（tcos-probe.mjs spawn 端点形=CTO 裁改·rc.2 首腿同件·probe 席 r-duty-sde-probe 零扰值班面）：

- env 载入活 ✓（`base=http://8.155.54.79:8710` tcos.env 进程面读数）→dispatchAsync 六步管道走通（classify/estimate/route/budget 过·单员工预载必中形）→**POST TriRMC /internal/v1/agents → 502 spawn_failed（458ms）**
- **三证同源**（502 根因=执行体缺非链缺）：
  1. **HY 机器 dsh 二进制不存在**（~/.local/bin /usr/local/bin /srv/fleet/dsh* /opt/dsh* 四路径全零命中）——TriRMC spawnSession 旧形（`dsh --profile headless`）无可执行可起
  2. **TriRMC session-bridge spawn 行仍 dsh 形**（`claude -p` 全仓 grep 零命中·HEAD 8519ab5）——**TM4 码面未落 TriRMC 仓**
  3. audit 对照行：12-07 rc.2 首腿=ok:true（5875ms·当时 dsh 在位链活）vs 12-08 今=ok:false spawn_status_502——**时间差实锚**（dsh 于 rc.2 后被清·现势无）
- **fail-closed 判**：真跑④=候 TM4 码落位（TriRMC session-bridge claude 形）＋TriRMC 重启窗——**不越域代写码**（FSD 域）·不合成假 PASS

## §三 · 跨机链活体证据（真跑④外衍读数·迁移链主体已验）

- TCOS(sg)→TriRMC(HY) **跨机 POST 通**（502 应答=TriRMC HTTP 面活体+错误通路）
- token 鉴权活：无 token 对照 POST=401 unauthorized（鉴权面工作 ✓）——token 对=502（过鉴权达 spawn 层）
- probe v2 断言形工作正常（FAIL 路径 audit 落行+exit 2 语义——exit 码经管道被吞 PROBE_EXIT=0=管道尾命令假象·FAIL 行权威）
- 附：**claude 2.1.227 功能探针答读**（CTO 稿 §1.2 候 SDE 项）：`-p/--print` ✓ 在位·`--resume` ✓ 在位（"with --resume or --continue"）·**`--session-id` 未在 help 显形**——TM4 码落位素材：候 sg claude 升级窗到 ≥2.1.337 对齐实勘版·或改形走 `--resume <uuid>` 替代形（首跑 spawn+resume 重入两段）——**候 CTO/FSD 定形**

## §四 · 候裁位与挂账

1. **TM4 码落位窗**（FSD：TriRMC session-bridge.ts spawn 行 dsh→claude 形+TriRMC 重启）——CTO 复核 PASS=设计面已签·**执行面（码落位）候窗**——毕后 TM5④ 补跑（probe v2 同件复用·零改）
2. sg claude 版本对齐（2.1.227→≥2.1.337）或 --resume 替代形——候 CTO 裁（§三）
3. 影子期归零重计（CC5 重置）——**候裁位声明**：sg TCOS enabled+active 影子运行即起（本卷 commit 时刻起算素材）——CC5 观察窗重计归 COS/CC5 域执
4. probe 席 r-duty-sde-probe 河源侧残留（spawn 失败无进程残留——502 即拒无 spawn 成功面·零清理需求·如实录）

## §五 · 回滚方案

- probe 只读面（spawn 失败零进程零值席扰+audit 追加行 append-only 留痕）——回滚=零动作（审计行保留=实锚记录）✓

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T14:12:42Z（粘贴原值）·卷面时戳=commit 时戳
