# SDE 施工卷 v2 · transcript 归档四域化+COS 收口通知前置（CEO 2026-12-16 22:08 口谕·BOD 扩谱令·SDE 运维窗）

- sourceOfTruth: 本卷（v1 卷=sme-transcript-archive-build-20261216.md 接续·v2 扩谱正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 施工窗: 2026-12-16 22:12-22:2x+08

## §一、四域矩阵定形

| 域 | 宿主/形态 | 归档形 | 通知两段式 | 首读数 |
|---|---|---|---|---|
| trimlc | 本机 CC 宿主 ~/.claude/projects | jsonl move → <席>/inbox/transcripts/**trimlc**/ | ✅ notice→24h→archive+veto | 候 0（晨轮已清·legacy 18 件迁移入域） |
| trirlc | 本机 8711 自研 face **.trirlc-v2/v2.db**（SQLite 状态库·seat 15/tickets/effect） | **在线快照**（python backup API）v2-snap-YYYYMMDD.db·retain 7 | 豁免（非破坏零截断） | snap 1 件 72KB ✓ |
| trimmc | sg /home/fleet/.claude/projects（5 项目 46 jsonl 实勘·席组主库） | ssh tar 流取回→本地正名匹配→move+远端 rm | ✅ | **候档 40 件 notice 毕**（明窗到期归档） |
| trirmc | 河源同构（1 jsonl 实勘·-J sg 绕行照守） | 同上 | ✅ | 候档 1 件 notice 毕 |

- 域标识=transcripts/<域名>/ 子域形（gitignore 规则 `*/inbox/transcripts/` 全深覆盖零改动）；legacy 18 件已迁移入各席 trimlc/（root 全零验收·分布 2/6/1/2/3/1/3 对表）
- sg root 名下 1 jsonl 不在域谱（fleet 域为席组正身·root 件候勘）——如实注

## §二、两段式 COS 收口通知（CEO「归档前先让席位通知 COS 收口」承形）

- **状态机**：pending-archive.jsonl（_archive-logs 域·gitignored）行=notice/veto/archived/stale——run N 写 notice 行（通知面）→run N+1 对 noticed≥24h 且无 veto 者执行归档→veto 行=永久跳过
- **COS 巡检联动契约**：COS 巡检读 `TriCompany-host-assets/knowledge/employees/_archive-logs/pending-archive.jsonl` → 对每 notice 行 SendMessage 通知对应席「transcript 将归档·请收口」→ 席收口或需拦截时 COS 追加 `{action:"veto", domain, file}` 行（拉黑该件）——契约面已备·COS 席侧接线候 COS 排工（非本席域）
- 阈值形：`ARCHIVE_NOTICE_HOURS`（默认 24h·env 可覆）；mtime 8h 活体阈值照守（活席永不过窗）

## §三、首 run 读数（22:15 LIVE）

- legacy 迁移 18 件→trimlc/ ✓（全 slug root=0 验收）
- trirlc 快照 v2-snap-20261216.db ✓（72KB·retain 7 起）
- trimmc notice 40 行+trirmc notice 1 行落 pending ✓（明窗 24h 后归档·sg 体量首档窗如实观）
- trimlc 候 0（晨轮清仓后零新增）
- run-summary-v2 心跳行在卷（四域分列）
- **如实录 bug 一笔**：trirlc 变量遮蔽（dst=Connection 遮路径→快照日志行 TypeError）——快照本体崩前已建成（backup API 完成于日志行前）·已修（conn 独名）·明窗快照正常走日志行

## §四、纪律守面

- 值面 D-46 全链：远端 transcript 字节只走 ssh 加密通道落 gitignored 域；本地/远端枚举只出名/量/龄零内容；dry-run 全程零写（notice 写入 live 门控修）
- 河源通道：-J sg 绕行照守·每日单连接低频（防阿里云限 IP）
- 远端删守卫：tar 取回+本地落位毕才 rm 远端；rm 失败=整批记 failed 防双份漂移
- 域隔离：单域异常不阻他域（per-domain try/except+domain-error 日志行）

## §五、挂账并录（候窗不催）

1. 远端首档=明窗（两段通知期 24h·trimmc 40+trirmc 1 到期归档）——本窗只 notice 属机制正形
2. sg root 1 jsonl 域谱外（候勘归属）
3. trirlc 快照日志行缺位一笔（首快照·file 在档可溯·明窗起全）
4. COS 席侧巡检接线（读 pending+通知+ veto 写入）候 COS 排工——契约面本卷 §二已定
5. resume 依赖链=CTO 实勘中（BOD 挂账转 CTO·本席知悉不越域）

## §七·补丁 2026-12-17：活体 resume id 白名单闸（D-39 径裁·急·05:18 CTO 实勘急报触发）

- **缘起**：归档↔CC resume 复活链冲突暴露——13 席现役复活=外部启动器+`--resume <id>` 直形；4 席档（CMM/CPO/CSO/SDE）被归档移走=下次复活必断（CTO 正回移修复）——「闲置档被归→复活断」形态：resume 活体进程 idle>8h 时 transcript mtime 不动→阈值闸失明
- **闸形**：归档动作前抓活体席进程 `--resume`/`-r <id>` 清单（Get-CimInstance Win32_Process 命令行解析）——**命中白名单的 jsonl 一律不归（无论 mtime 多老）**；8h mtime 阈值照旧叠加
- **纵深双抓**：枚举期第一道+pre-move 二次抓取（枚举/归档间隙复活防漏）；获取失败=空集降级（阈值闸独守）+告警行如实录
- **先验**：活体 --resume 进程 21 个在谱（05:19 现查）
- **如实录自伤一笔**：白名单 skip 行首版未 live 门控→dry-run 写入 6 行（名/量面零值面·观察行准确）——已修门控·零写纪律复验 6 稳定 ✓
- **挂账**：远端域（trimmc/trirmc）resume-scan 候扩 iter-3（本补丁=本机 13 席事故面·远端席位复活形候勘）；CTO 回移 4 席档=CTO 线（本席不代劳·档案回归后白名单闸护后）

## §使用依据

- BOD 扩谱令（CEO 22:08 口谕两点）+v1 卷（d5d8a608f）+TriCompany 脚本 v2（本卷同窗 commit）
- 实勘：sg fleet .claude（46 jsonl）/河源 fleet（1 jsonl）/TriRLC .trirlc-v2/v2.db（只读表谱）
