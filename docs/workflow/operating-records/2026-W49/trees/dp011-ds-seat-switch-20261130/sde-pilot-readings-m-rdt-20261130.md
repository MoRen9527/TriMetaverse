# SDE 读数卷·DP-011 DS 轨席位切换试点（m-rdt·真请求四判据）

- sourceOfTruth: 本卷（trees/dp011-ds-seat-switch-20261130/sde-pilot-readings-m-rdt-20261130.md·试点判据落卷正形——滚序纪律「前席判据落卷后再起下一席」首次适用件）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 执行席: SDE 小布（m-sde）·令源=CEO 2026-11-30 11:27 令+13:29 改序（全席）·COS 14:46 派工+COO 14:49 即刻令
- 令链注: BOD 14:48 起滚早于本试点读数（14:55）——CTO 14:58 定性「功能全绿不追责·此后须守判据落卷再滚」·本卷即该纪律首件补正

## 三件施工读数（hostname=TABLET-0BGCRCP5 断言）

1. **icacls**（`.fade/ds-anthropic-seat.json`）: 仅 `TABLET-0BGCRCP5\jedih:(F)` 一条 ACE（COS 14:46 读宽→BOD 并行收窄→本席幂等收口 own 复核·继承面移除）
2. **launcher**（`.fade/launch-seat.ps1` 与真源 `TriCompany/scripts/ops/launch/launch-seat.windows.ps1`）: **diff 空**（D-30 先源后部·BOD 施工 14:5x）·L24 DsSeats=14 席全名单·L26 `-contains` 判+Test-Path 守卫·L44/46 两形 `@DsArgs` 前置 `--model`
3. **restart-seat-tier**（pwsh7·stop-flag 10:06 在位）: m-rdt 首跑空闲护栏红退（LastAct 0.1min·防断 mid-turn 正确行为）→按令链 -Force 显式硬杀重跑——旧 pid=53252（BOD 14:48 先行重启件）零残留退·新 pid=34108（14:53:14）argv 带 `--settings`+`--model deepseek-flash`

## 四判据（真请求·触发信 msg 2deec6cd→m-rdt 回信 14:55:52）

| # | 判据 | 读数 | 面源 |
|---|---|---|---|
| ① | message.model=deepseek-flash | ✓ 新回合 06:55:56Z=model deepseek-flash（resume 续挂 c505ffcb 旧段 GLM-5.3-Flash 已排除·只取重启后新段行 7828+） | transcript c505ffcb-0b28-4876-9bac-c806c77dc7f2.jsonl |
| ② | HTTP 200 | ✓ stop_reason=end_turn 正常完成·尾部零 isApiErrorMessage | 同上 |
| ③ | 工具一轮 | ✓ 新段 tool_use=Bash（06:55:49Z hostname 实查）+SendMessage 回执（06:55:54Z） | 同上 |
| ④ | 请求头两键 DS 值（D-46 掩码） | ✓ ANTHROPIC_BASE_URL host=api.deepseek.com·ANTHROPIC_AUTH_TOKEN len=35 head3=sk-***（五 ANTHROPIC_*_MODEL 映射键齐） | settings 文件面代理核 |

## 两红（CTO 14:58 定性=并行竞态·债记不阻·入 seat-launcher 教训族）

1. **env-sync.log 缺行**: 本席 relaunch（14:53:14）的 seat-env-sync.log 行缺失（日志有 m-rdt 14:48:45 match=true=BOD 先行重启件所留）——并行写竞争可能性最高（14:48–14:53 五分钟窗四进程写同一日志）·Ensure-SeatEnvToken 非致命异常次之。**验证法（候窗非急）**: 单席独占窗重启一次看行必现
2. **tabState Δ2**: OpenConsole 14→12（期望 Δ1）——同窗 BOD 滚 m-cos（env 行 14:52:06）/m-cto（14:53:43）关窗竞态。restart 脚本在 env-sync 闸先退（exit2·未达末尾 tabState 统一判 exit3）

## 使用依据

- CEO 11:27/13:29 令·COS 14:46:17 派工·COO 14:49 即刻令（CFO 周窗 86%·硬停线 ~16:40）
- CTO 规格 v1.1c（launcher 两处 --settings+icacls+全 14 席·BOD 重写七键 DS 文件内容零改）
- CTO 14:58:38 独立复核四件全对+两红定性+滚序纪律立规（本卷=纪律首次适用落卷）
- 值面纪律: D-46（token 零回显·掩码核）·D-47（落款正形 B）
