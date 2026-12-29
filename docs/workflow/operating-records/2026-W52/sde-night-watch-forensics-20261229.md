# SDE 值守取证卷·RHY 周迁移夜窗+R2 v4 首拍（迟投事后取证形）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W52/sde-night-watch-forensics-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T01:46:33Z（date 现查·09:46+08）
- **执行席**: m-sde（小布）
- **形态判定**: **迟投/事后取证**（宿主夜眠 22:36→09:46 合并投递实锚·COO 空窗恢复五组补传请同窗合并执行）——23:45/23:50 时点原读不可回溯段=现读+时点如实注记；可回溯工件（run dir/cron log）=真时点取证

## 一·RHY 周迁移线（值守令①②③④）

### 1. 关键时间线重构（本卷首勘）

- **周日=12-27**（迁移真窗 23:40 pre-gate→23:50 主迁移）·**12-28=周一**（值守排班窗=排班错位空窗——见 3）
- 迁移 job cron=`50 23 * * 0` Asia/Shanghai（jobs.json 实读）——12-28 晚（周一）**无调度窗**
- **git_identity 修复首跑锚=01-03 23:50**（下次自然窗·非 12-28 晚）——值守令文③锚语「修复后首跑」实指 01-03 窗

### 2. 真窗取证（12-27 23:50·shift-W52 run 工件包）

- **执行了**（非缺拍）：preflight 绿（model_supply 绿 glm-5.3-flash）→ qualify **exit=2**（manifest `qualify_exit:2`）
- **败因定谳**：qualify.json `git_identity: {ok:false, has_name:false, has_email:false, reason: user.name/email 未配（迁移 commit 段必败前兆）}`——**=12-28 排查卷修复对象·时间线自洽**（12-27 跑时修复未做）
- trap 告警腿工作正常：`[shift_notify_fail] chain-fail alert sent (dual-address blocking)`——lastError 文案=trap 行为非败因（取证包厘清）
- **修复活体实证**（本卷现读）：`git config user.name=MoRen / user.email=81227665+MoRen9527@users.noreply.github.com` 在场 ✓
- **16 连败谱**：consecutiveErrors=16·runCount=74——12-06/12-13/12-20/12-27 每周 run dir 全在（W49-W52）——16 周连败自 9 月上旬；W51/W50 manifest grep 零中（形异待深勘·非本窗阻塞）——谱全同因性候 01-03 窗前补勘（worktree 面候办）

### 3. 12-28 晚值守窗=排班错位空窗（零损失）

- 12-28（周一）23:45-23:55 段 log：零迁移 job 活动（仅 orchestrate-tick 15:52Z 正常 tick+patrol 每 5 分）
- §2072 值守排班（23:45/23:50）与 job cron（周日窗）错位——**宿主眠未投递=未守空窗·零损失**（合并投递实锚互证）
- **复燃终态：无复燃**（12-28 晚零迁移活动）——值守线闭环录账+**转挂 01-03 23:50 修复后首跑验证窗**（qualify_exit 应 0·consecErr 应归零）

### 4. 现态读数（09:4x 补读·时点注记）

- TriRMC healthz：ok:true·mcLedger ok·cron enabled·jobCount=7·**degraded:true consecutiveFailures=16**——degraded 归因=weekly-plane-shift 16 连败（全链已勘·非新患）
- 门检三 job enabled=True ✓（lg099-pre-gate f56c3fab/post-gate 5d347538/dem009 c8b5bee5）——预探门检判据绿
- lg099-pre-gate last=12-27 23:40 **ok**·post-gate last=12-27 00:10 **ok**（门检线全绿）·dem009 last=12-28 01:00 error code 9=**如实检出 weekly-plane-shift error 上告**（dem009 工作正常·its error=报警语义非自身故障）

## 二·R2 v4 首拍线（12-29 04:10）

- journal 实读：**rotated=0**——14 席全 skip：m-duty-cos(exempt)+13 席 `fresh:23h`（12-28 04:1x 轮换→12-29 04:10 age 23h5x<24h 阈）
- **v4 行为读数**：fresh guard 正常触发 skip ✓·RSS 队列序本拍未消费（rotated=0 无序可读·真轮换看 12-30 拍）·-n fallback 未触发 ✓——**rotated=0 非 bug=守卫正确**（首拍后 24h 未满）
- 三断言：新 pid/lstart 断言本拍无对象（零轮换·如实注记）；**14 席存活断言 ✓**（ps 直探 14 进程 `--resume m-duty-*` 形·lstart=Dec28 与 fresh:23h 互证）
- **探面错位自纠如实**：tmux 面全零（席承载=裸 claude 进程非 tmux session）——存活断言正形=ps 计数（探面错位家族又一例·候窗沉淀）
- **无屠杀复发** ✓（14/14 活）——红即报双线=不触发（全绿）

## 三·COS 清理令执行受阻（§1440③·400 实锚候裁）

- 四件 closed 归档执行：**全部 400 state_transition_invalid:pending→closed（合法面=[ruling_done]）**——状态机线性迁移表 fail-closed 拒
- **「合法迁移表内」前提与实表不符**（CTO 预核时认定合法·实表 pending 只可达 ruling_done）——**链断回询**：不链式伪造过程痕（ruling_done/executing/reported 假过程失真）·不 DB 直写越面（留痕纪律）
- 候裁两选项：①迁移表勘正加 pending→closed 直跳（CTO/CPO 面）②链式走满授权（16 调用·中间步留痕失真自知）——四件现状 pending 零动·候令即执行

## 四·候办与挂账

- **01-03 23:50 修复后首跑验证窗**（值守线主挂账·qualify 归零锚）+窗前 16 连败谱全同因补勘
- §2072 排班错位勘正知会（值守窗=周日·排班面周一日历对表候 COS 线勘）
- council 四件清理=**第三形裁毕（CTO 09:54）**：pending 零动（「未裁决」=测试数据诚实语义·零危害）——0.9.x 随发两小件（GET kind 过滤参数+thc meeting 视图默认滤 kind=smoke）候令
- R2 真轮换验证=12-30 04:10 拍（rotated≥2 预期·队列序消费读数）

## 五·件 C 首拍定谳+修复实锚（22:33→09:55）

- 22:33 首拍 LastTaskResult=2 **零产出**：真因=旧 Action `Execute=python`（相对名）任务语境 PATH 解析失败（CreateProcess ERROR_FILE_NOT_FOUND=2·System32 脏落点排除实探 no-dirty-dir ✓）
- **修复**（09:5x 落）：Action 改绝对路径 `C:\Python312\python.exe` + `-I` + **WorkingDirectory=D:\Code\ai\TriMetaverse**（out 相对路径正位保障）
- **复跑验证实锚**（09:55 手动触发）：工件正位产出 `W53/ledger-recon/20261229-0955-diff.md` ✓ + LastTaskResult=2=**设计信号码**（`sys.exit(2 if diffs else 0)`·有差异非故障）——差异 2 组=段号 dup[1395,2026]+hash 无效 224 笔——**→COS 分诊**（接口②·diff 工件为原料）
- 教训如实：本席 09:53 首次手动验「MANUAL_RC=0」=**管道吞码假读**（`| tail` 的码非脚本码）——同坑族三犯实锚（recon 复跑自纠）

## 六·TS7006 债清单（fresh-install 语境·候 FSD 转录）

- **精确=10 处全 src/server/app.ts**（npx tsc --noEmit·probe-thc-build-147921a worktree fresh install 语境·主仓旧 lock 语境零错=依赖漂移定性互证）：L411/412/413/415/431/434/521/629（Parameter 'it' ×8）+L3027（'eventType'+'data' 双参）——与 FSD 已修 3 处（2c649e5）合计 13 ✓ 对上
- 语境注：修复形=标注参数类型（it: unknown / eventType: string 等·不盲修照守候 FSD）

## 七·§1444 补拍窗谱（12:16 窗内·30min 窗·2026-12-29）

| 段 | 读数 |
|---|---|
| ①预探双读 | TriRMC healthz ok=True（degraded=true consecutiveFailures=16=已知归因照录）；门检三 job enabled=True ✓（lg099-pre/post-gate+dem009） |
| ②qualify 预演 | **verdict=pass·exit_code=0** ✓——git_identity {ok:true, has_name:true, has_email:true}=**修复生效活体验证达成**（12-27 同检查拒→今绿）；identity/alert_credentials/disk_free(20G)/run_dir 全 ok；临时 run dir /tmp/qualify-pretest 零污染正式 runs/——**01-03 真窗锚提前验绿**（真窗主链面=preflight/plan/dce 候真窗·qualify 门检面已绿如实注） |
| ③复燃判据 | weekly-plane-shift consecErr=16·lastStatus=error（12-27 后零新跑=状态未变）——**非复燃** ✓；门检三 job enabled ✓ |
| 参数面勘误如实 | 首跑预演误带 preflight 参数（--from-week 系非 qualify 形）=argparse exit 2——正形=qualify 只收 --run-dir（照迁移 job 命令 qualify 段 1:1）——重跑即绿 |
| 晨读对照 | 09:4x 晨读同源（§一/二）——双时点一致零漂移 ✓ |

**补拍谱三段齐绿**——值守线闭环补全·毕报双腿随达 COO 复核签认。
