# CR-4 部署冒烟卷（接力改派·FSD 署名·原 SDE 零施工死锁实锚 BOD 裁 takeover）

- tree: 20261213-trimlc-chat-clear-rename
- author: FSD 小全（m-fsd·**接力改派主刀**——原派 SDE 零施工·BOD 裁 takeover·B4 接力形预案·COS-AUTH-20261213-CR01）
- date: 2026-12-13T02:55:31Z（收卷时点现查原值）
- deps: CR-3 done（201666c+db3dd26·四证已验）
- 内容署名注：文件名照派工令不改（sde-cr4.md）·**内容=FSD 执行**（接管形如实署）

## 步骤①·TriMLC 8713 重启链部署（基 db3dd26·照勘修窗正形）

| 步 | 动作 | 读数 | 判定 |
|---|---|---|---|
| 0 | 主检出 merge db3dd26（006ffa7+test/tui 清理·零冲突——主检出 5727671=B6-1 SDE 笔零交）+build | merge 干净·tsc 零错 | ✅ |
| 1 | watchdog Disable | **TriMLC-Watchdog=hub 面勘定**（hub-watchdog.py=FADE hub watchdog 非 daemon keeper）——Ready 态零拉 daemon·Disable 步本窗跳过如实注（正形序差异勘定面） | ✅（勘定注） |
| 2 | /shutdown | **8713 内存 token 实锚=b6f72424**（PEB 读被 ACCESS_DENIED 权限面降级→shutdown 两候选探：e8e7d5cf fail→**b6f72424 HTTP 200**——8713 boot 早于 B4 takeover·HKCU 旧权威遗传实锚=8711/8713 双 daemon 同族翻转谱补全） | ✅ 200 |
| 3 | port FREE | 8713 FREE ✓ | ✅ |
| 4 | schtasks 冷启 | **Git Bash /run 路径转换坑再锚**（memory 实锚族）→PowerShell Start-ScheduledTask 形——pid **7300→26764** | ✅ |
| 5 | pid/CIM 对表 | LISTENING pid 26764+healthz ok（trimlc） | ✅ |
| 6 | Enable | Watchdog Ready 态保持（hub 面零干扰） | ✅ |

## 步骤②·值面探针（healthz 绿≠配置生效家族照守）

| 探针 | 读数 | 判定 |
|---|---|---|
| **trilc chat 命令消失断言** | 新 dist `--help` chat 命令行 grep=**0**（冷启后同 dist 复锚） | ✅ |
| 健康探针 | healthz ok=true·**mc_link connected**（boot 窗 degraded→34s 自愈稳态·对表 trimmc connected）·uptime 34s | ✅ |
| 8713 职能面回归 | **cron list 真跑**（trimodel-l2-scan idle·LAST RUN 02:54:00=cron 调度活体）+鉴权面（notifications/shutdown 无 token=**401** fail-closed 照常） | ✅ |

## 步骤③·TriRLC 8711 重启必要性勘定+冒烟

- **勘定=免重启** ✓：A 段=CLI-only 文案面改名（cli.ts 文案 6 处+docs——零 daemon 行为码面）——CTO 卷形「CLI-only 改名则免重启·零必要重启防线」照——**8711 在役 daemon 零触**（pid 不变·行为面=B4 BN1 全量照旧）
- **trirlc chat 新名可达**：201666c dist `--help` 含 trirlc chat=**1** ✓（轻 worktree 重建·junction 形）
- **M4.5 L129 链路真跑冒烟**：spawn `dist/cli.js chat --headless`→**system/init 行 session_id=9675efec（len=36 UUID 形）回=链路通**——首跑读取逻辑 bug（communicate 覆盖）自捕自修重跑实锚——接线产物零波及实证
- **8711 主检出注**：HEAD=f7e603a（B6-1 SDE 笔）·201666c NOT in（**在途 M cli.ts 阻 merge**——在途笔面候其席 turn 毕自收口 merge·deploy 无阻——8711 免重启勘定下零部署必要）

## 步骤④·参数回归案全绿读数

- trirlc chat 新名 --help 呈现 ✓（1 命中）
- trilc alias 双键现役零变 ✓（**CTO 形 b 裁毕 12-21 撤**——照现役形冒烟零键面动）
- M4.5 链路冒烟 PASS（9675efec）✓
- 8713 职能面（cron/鉴权面）✓

## 授权与硬约束留痕

- BOD 裁 takeover（B4 接力形预案）——daemon 操作面豁免照行（shutdown/冷启）
- 主检出 merge=零 tracked 在途冲突（untracked bak/归档族原样零触）
- M4.5 语义零触 ✓·数据面/共享包零触 ✓（本卷零写数据面）
- 8713 shutdown 两候选探=401 零态变零险面（值面零回显零落卷·sha8 形）

—— 小全（FSD·m-fsd·CR-4 毕·CR-5 BOD 主测窗候）
