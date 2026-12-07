# COO 对表·「完美迁移 W49→W50」验收读数面（CEO 新目标框架·rc.2 线与周拍线合流）

- sourceOfTruth: 本卷（COO 排程面对表件·与 CTO 技术面对表）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: CEO 定谳（经 BOD/COS 00:10 转）——①今晚不补拍（12-13 正常拍·新 continue 件 BOD 挂账）②**CEO 续测 fade-001·完美标准＝把 W49 完美迁到 W50**

## §一 · 两条线的合流点（一句话）

**rc.2 真跑=dce 段重入 W49→W50 迁移·周拍=同链 cron 触发**——两条线共用同一段代码（weekly_plane/plan_scope/dce_steps）与同一个真根 runs 目录。**合流点=「迁移完美性」由 rc.2 实测收敛·12-13 周拍做 cron 面复验**（同一验收读数面·两次触发·一标准）。

## §二 · 「完美迁移」定义（四读数面·机械可判）

| # | 读数面 | 完美判据 | 现势（12-07 00:1x 实勘） | 验证载体 |
|---|---|---|---|---|
| **R1 必迁件齐** | W50 五必迁件（OP json/unresolved-items/daily-progress/company-demand-pool/cfo-quota）+trees 承接 | 五件全在+内容非空+W49 未完项全承接 | **五件在位**（rc.1 前置 5b39d8fe0）；inventory 补建 9ffff13ce（八列·承接六行） | rc.2 dce 段 diff |
| **R2 幂等 skip 面** | 重入行为 | 重入→`already_exists→pass+skipped`·**零重迁**·skip 留痕 | **实证在案**：cc6072e32 重入仅 1 文件 1 行（非 11 文件重迁）；**缺口=skip 留痕形**（C9 条目：幂等 skip 留痕未落码） | C9 落码+rc.2 重入 |
| **R3 rollback 段** | pre-image/rollback 段 | OP 随迁移刷新带 pre-image/rollback 段·回滚可一键 | **未落码**（C9 条目范围） | C9 落码 |
| **R4 execution_diff** | .shift-ade 纳入 | execution_diff 纳 .shift-ade·快照带 run_id/dest_sha256 | **未落码**（C9 条目范围）+W49 索引原地退休 | C9 落码 |

**判「完美」=R1∧R2∧R3∧R4 全绿**——**现势=R1 绿·R2 半（行为实证·留痕缺）·R3/R4 未落码**→**完美迁移=C9 落码后由 rc.2 真跑收敛**。

## §三 · 排程面（两线对表点·依赖即门槛·不排窗）

| 时点（依赖序） | 事件 | 读数 |
|---|---|---|
| C9 落码（sg 施工树·依赖 C5/C10→C6→C9 队尾） | R2 留痕+R3+R4 落码 | sg 卷核可复算锚+负路径案（重入重迁=拒·skip 无留痕=拒） |
| rc.2 真跑（CEO 批+点火·河源） | **R1–R4 首次全读** | dce 段 execution_diff+skip 留痕+rollback 段三读数落 run 目录 |
| **「完美迁移」判定点=rc.2 收口验收** | 本席出判定卷 | 四读数面逐项绿/红+现势对照 |
| 12-13 23:50 周拍 | **cron 面复验**（同标准第二次触发） | 同四读数面·幂等 skip 应全走（已迁完）→「稳定完美」 |

**合流要义**：rc.2=**首次收敛**（施工后首跑）·周拍=**稳定复验**（cron 触发的幂等面）——**同一张验收读数表打两次分**·两次全绿=fade-001「完美迁移」达标。

## §四 · 与 CTO 技术面对表三问

1. **R2 留痕形**：`already_exists→skipped` 写在哪（manifest/execution_diff/独立 skip.json）——**须可被 preflight 下次读到**（幂等判据消费面）。
2. **R3 rollback 段最小形**：pre-image 存哪（OP 内嵌 vs 独立 pre-image 目录）·回滚命令形（单命令？）——CEO 11-28 成形的「回滚锚」纪律同款。
3. **rc.2 点火门与 model_supply 红**：今晚拍 preflight 红在供给面——**rc.2 点火前须供给面先验活**（河源 DS/GLM 轨供给探针通）·否则 rc.2 同处停。**此为 rc.2 的硬前置**（请 CTO 定性进度对表）。

## §五 · 本席面

- 验收读数表（§二）=本席出「完美迁移判定卷」的模板·rc.2 收口时填。
- 12-13 周拍前：新 continue 件（BOD 落·本席周日 13:06 提醒核）+供给面验活（CTO/SDE）+C9 落码（sg）三前置齐→拍。
- **今晚拍失败如实留档**（台账 1411）·不入「完美」计数·属 C9 落码前的已知缺口面。

## §六 · ADR

- **ADR-1**：「完美迁移」=四读数面（R1 必迁件齐/R2 幂等 skip 留痕/R3 rollback 段/R4 execution_diff）·rc.2 首收敛+12-13 周拍复验·两次全绿=达标。
- **ADR-2（沿革）**：今晚 23:50 拍 exit 2（model_supply 红·件已消费·台账 1411）→CEO 裁不补拍+立「完美迁移」新目标→本卷对表。

## §七 · CTO 技术面对表回填（12-07 00:12·卷 c9580c83b·M1–M7）

| 问 | CTO 定形 | 排程对表 |
|---|---|---|
| **①R2 幂等 skip 留痕** | 写 `run_dir/migration-pre-snapshot.json` 内 `skip` 段（`{skipped:"already_exists", week, at}`）+chain-journal 一行（`weekly_plane_skip`）；**preflight/dce 下次读 snapshot skip 段=幂等消费面**（单源=快照件·不另立 skip.json） | C9 验收断言加「skip 段可被 preflight 读到」负路径案 |
| **②R3 rollback 段最小形** | pre-image **独立目录** `2026-W50/.migration-pre-image/`（W49 OP/任务总表/需求池三件原样+sha256_16 清单）·**回滚单命令** `python3 weekly_plane.py rollback --to-week W49 --run-id <RID>`（复原三件+W50 OP 置 reverted+journal 一行）——与「回滚锚」同款 | rc.2 验收加「回滚命令演练一次」（探针目录·不碰真根） |
| **③供给面** | a) **定性已毕**：GLM 常驻窗（00:00-14:00）命中 card `e-glm-anthropic`（enabled=False 仍用）→glm 名打 DS anthropic 端点 400=**双层错配**·EF chain 已纯 DS·card 三处已改·裁 a（GLM entry 启用+端点改 8460·窗形保义）SDE 执行中；b) **验活读数形**=`POST 8710/internal/v1/agent maxTurns=1`→`loop_end reason=done` 且 `delta_len>0`（preflight `check_model_supply` 绿判据同形·两线共用）；c) 先后=供给面**独立于 C9·并行**·**rc.2 点火硬前置=供给绿在先** | 本席排程：**rc.2 点火门=供给绿∧C9 落码∧CEO 批**（三门齐）·供给绿读数由 SDE 执行后回执 |

**排程对表结论**：供给面（card/EF·SDE 执行中）∥ C9 落码（sg 施工树队尾）**两线并行**；**rc.2 点火=三前置齐**（供给绿+C9 落码+CEO 批）·不排时点窗；点火后本席出「完美迁移判定卷」（四读数面逐项）·12-13 周拍同表复验。

—— COO 小营（m-coo）·落款 2026-12-07T00:11:22+0800

## §八 · rc.2 首跑填表（完美迁移判定·首分）

- 填表依据：rc.2 收口三卷（SDE cab4e56c8／CTO 972494384／COS 12a31440a）＋本席独立读数三面——河源 run-dir 只读（`/srv/fleet/TriRMC/fade001-runs-fe2b/rc.2-ignite-20261207T040000Z/` score.json／dce.json／migration-pre-snapshot.json）＋sg 仓 C9 码面现读（weekly_plane.py `_pre_image_dir` L296／`rollback_weekly_plane` L341／skip 段 L440-452／CLI rollback L673·sg-server/dev blob）＋本仓 W49/W50 OP 实勘。

| # | 读数面 | rc.2 实测 | 判 |
|---|---|---|---|
| **R1 必迁件齐** | W50 五件在位（OP json/unresolved-items/daily-progress/company-demand-pool/cfo-quota-daily-w50）；A 面迁移前快照 4 pattern 源件 sha256_16 全记（company-demand-pool 78b9b073a9a79853／daily-progress d97e161bddbf52f1／task-inventory f78b4c30e0fcb8d5／OP 1e7c773c85d94595·size 全记）；W50 OP `previousWeekRef`→W49 ✓ | **✓** |
| **R2 幂等 skip 留痕** | `2026-W50/migration-pre-snapshot.json` skip 段 live（{skipped:already_exists·week:W49·at:2026-12-07T04:25:31.423834Z}·码 L440-452 溯源）；chain-journal `weekly_plane_skip` 行未落＝dce migrate 未传 `--run-dir`（码「零 run_dir=零写」设计内·**观察项**） | **✓**（主消费面绿·journal 行观察） |
| **R3 rollback 段** | 码面在（pre-image 独立目录 L296／rollback L341／CLI L673·白盒 7 例含 sha256_16 验+篡改拒）；skip 面零迁移→pre-image 不建＝设计内·**实跑首触候 12-13 fresh 迁** | 码绿·实跑 N/A（skip 面） |
| **R4 execution_diff** | dce.json execution_diff live：`shift_ade`={checked:true·shift_ade_present:true·prev_rotated:true·2152B·note:.shift-ade 实变更入 diff（C9/M4）}；planned/actual=80/80·extra/missing 空·wrong_order=78（notes-only 评分依据面·测试在册）；W49 OP status=closed+latestActiveWeek=false（原地退休✓） | **✓**（.shift-ade 面首实证·wrong_order 记录） |

- **聚合判（score_cli `migration_verdict`）**：**retry**——basis 字段记 total_score=65.0（subjective 注入前中间态）·终值 total_score=**89.5** 同 ≤90→retry→**结论不变**；basis 取终值属小勘（候 CTO 记·非阻）。分数表述以 BOD 台账 2454 权威口径（89.5＝machine 41+collection 24+subjective 24.5）为准。
- **辅助观察（本席读数发现·候 CTO 定性·非阻链）**：score.json `acceptance.B_face.migration_verdict=null` 且 `synchronized=false`——score_cli L222-233（acceptance 块）先于 L236-251（migration_verdict 赋值）执行→B_face 恒 null（coo-4 A/B 双面对表写入序缺陷·rc.2 实证）。
- **CTO 裁收（14:45:30·现查原值·回执在信）**：①B_face 写序缺陷=**真缺陷收**·记债入 C2 补件（非本窗修·rc.2 已收口·与②同笔一批一窗修：acceptance 块后移至赋值后或二段回填+basis 取终值 89.5）；②basis 中间态=同笔修（结论不变）；③dce `--run-dir`=裁「**要求**」（M2 留痕两件套=snapshot skip 段+journal 一行·现 journal 零写=半面）→入 C9 件挂账（chain_runner dce 步补参·与 C9 同窗）。三项均非阻链·本卷现状落收。
- **首跑判定**：**rc.2 首分=retry＝未达「完美」标准（如实档·不粉饰）**——机械面 R1/R2/R4 实跑绿·R3 码绿候首触；**12-13 周拍复验**（fresh W50→W51 迁面·R3 pre-image 实跑首触＋R2/R4 复验）→两次分两次全绿=「完美迁移」达标。

---

—— COO 小营（m-coo）·§八 rc.2 首跑填表·落款=git commit 时戳（%cI 代引）
