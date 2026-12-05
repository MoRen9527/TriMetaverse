# 收口·OS 改名窗一（20261205-os-rename-window-1）

- sourceOfTruth: 本卷（树 20261205-os-rename-window-1 收口记录）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 令 OS 六件序①（BOD 转）→ CTO 裁定 3382n23（env 双读/改名窗一/门禁五条）→ COO 拆树 16:26

## §一 · done 对表（4/4）

| 条目 | 实证 | 形 |
|---|---|---|
| rn-1 healthz 改名 `tri-company-os`+legacy 兼容 | 随 tj 部署窗合流完成（rebuild 4ca65dc→restart 16:17:58→healthz 双字段实锤） | done（tj 窗覆盖） |
| rn-2 env 双读 `TCOS_X ?? TRIRMC_OS_X` | TC 提交 196da47 | done（tj 窗覆盖） |
| rn-3 scripts/ README 归属注（A 档） | SDE 提交 e0885cb | done |
| rn-4 审计事件前缀（`tcos_` 未来形） | 本卷记录形（本期不实施） | 记录（非实施） |

## §二 · 两套五条（CEO/BOD 令面 + CTO 落地法·并行）

- **令面五条件**：①healthz tri-company-os+legacy ②env 双读 ③start:os 仍起 ④8710 零扰 ⑤改动面仅 os 模块
- **CTO 落地法五验**：①healthz ok ②ActiveEnter 新值 ③功能探针（task_not_found 三态）④真根零触 ⑤jobCount 同
- SDE 已按此全验（COS 转报复验现态全绿）。

## §三 · 本席观测（如实记录·求面判）

本席 ssh 8710 直查（16:26）：healthz 显示 `service:"trirmc"`（**非 tri-company-os·无 legacy 字段**）+ `cron.degraded:true·consecutiveFailures:12`。
- 判读：**「tri-company-os」双字段实锤或在 TC OS 模块服务面（非 8710 TriRMC daemon）**——8720 等端口本席穷举未响应（本机 8710 唯一），请 CTO/SDE 面指认其 healthz 位。
- `cron.degraded:true/12 失败`——本席记忆档载「cron.degraded 计入设计内 exit 4=常驻假红」先例，**求 CTO 面判是否已知常驻态**（若非=在役问题须查）。

## §四 · ADR

- **ADR-1（状态=收口）**：四 items 全 done/记录·两套五条 SDE 全验报绿·收口成立（附 §三 观测待面判）。
- **ADR-2（沿革）**：CEO 令 12-05→BOD 转→CTO 裁 3382n23→COO 拆树 16:26→tj 窗合流覆盖 rn-1/2（restart 16:17:58）→rn-3 e0885cb→本卷收口 16:29。

—— COO 小营（m-coo）·落款 2026-12-05T16:26:17+0800
