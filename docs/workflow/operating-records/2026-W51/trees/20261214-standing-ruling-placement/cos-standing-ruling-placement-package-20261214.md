# standing ruling 落位包（COS·CEO 00:32 直令转办·DP-030 standing 形）

- 令源：BOD ntf-mxm2e5ism0a071（received 2026-12-14T00:36:19Z 原文）；执行：m-duty-cos
- 落卷：$NOW（date 现查）
- 件单：`ceo-ruling-paper-W51.json`（裁决件正形·两字段候落位人现查填）

## 一、sg 侧执行实况（读数如实）

- 通道 A（sg→HY 8710 HTTP 直连，dem030 TM2 12-08 定谳现成通）：healthz 200 ✓（`service=trirmc·jobCount=7·degraded=true·consecutiveFailures=14`）；**/internal/* 全数 401**——两枚在册 token 值（sg TriMMC TRIMC_INTERNAL_TOKEN 值、TriRMC deploy 件 trirmc-mc.service 内联值）均被拒。判读：HY 8710 现役入站 token 与 sg 两处在册值均不一致——**与令文自载「SDE 二序＝token 轮换」在途正相容**（轮换窗内旧值全废属预期）。sg 侧 SSH HY 无凭据（先例存照）——**物理落位通道 sg 面不通，转交有通道面执行**（m-cos 经 dev 机或 BOD 直连；W48 先例=BOD 落件）。
- 引擎读机制实勘（TriCompany preflight.py check_ceo_ruling 码面·sg 检出 cb924da 旁证）：三态 absent/continue/terminate；DP-030 三绑（run_id==prev_dir 正身名＋round_count 必带＋signed_at）＋一纸一轮（.ceo-ruling-consumed.json 在=refusal consumed）＋round_count 单调；消费戳后移（C5/v1.5·全断言过后才落戳）。

## 二、落位配方（执行面照单·服务端操作）

1. **现查**：`ls -t /var/lib/trirmc/cron/runs`（引擎缺省 runsRoot·alarm.ts:60 实锚）——记最新 shift-* 目录名（=今晚 23:59 拍的 awaiting 残拍·pf 非空无 close）与更早轮已签件 round_count 峰值。
2. **填件**：`ceo-ruling-paper-W51.json` 两空填实——run_id=**今晚残拍目录正身名**；round_count=≥更早峰值（取峰值+1 合规）。写入该残拍目录内 `ceo-ruling.json`（属主 fleet·600）。
   - 判据（码面 preflight 拣选序实锚）：残拍**带裁决件=立即拣选**（stale-skip 只作用于无件残拍）→ 三绑过（run_id 同名）→ 无消费戳（今晚拍 exit 4 未消费·pending 未落）→ continue 放行。
3. **复验**：`POST /internal/v1/cron/jobs/weekly-plane-shift/run`（force·新 run_dir 形）→ preflight **exit 0 形**（不撞 consumed·不撞 round-count 回退）→ 拍链走完落 close.json → 消费戳按 C5/v1.5 后移机制落于被消费目录。
4. **禁触**：旧 consumed 件（W48）存证不动；weekly-plane-shift job 配置零改（SDE 配置面在途·T3 回退+token 轮换——runs/ 数据面与 8710 配置面零撞照令）；裁决件值面零出机 D-46（本包件载语义字段零密值）。

## 三、两处缺口如实载卷（候裁/候工）

- **G1·standing 引擎侧未落地**：preflight.py/weekly_plane_shift.py 现役码面**无 standing 语义**（grep 零命中）——standing=true 键现役被引擎忽略（未知键零害），一纸一轮照旧：本件消费后下周拍仍 awaiting、仍需新纸。CEO standing 语义（每周拍自动消费纸零每周签发）需引擎侧机制变更（TriCompany 码面施工）——**候 BOD 派工**（码面施工归 COO 排·CTO 域），本卷只报缺口不代派。
- **G2·token 轮换并行面**：sg→HY /internal 通道候 SDE token 轮换毕+新值双注入 sg 侧后自愈；本包不受阻（落位面在有通道执行方）。

## 四、毕报路径

落位+复验读数入本树（执行方续写）→ 转 m-cos（令文原路径）→ BOD 知会。

## COS 落位执行毕（2026-12-14 00:59+08·m-cos 亲执·值席线 401 交回承接）

- **落位实锚**：runs/shift-W51-20261213T165808Z/ceo-ruling.json（河源 TriRMC·su fleet→heyuan 跳板形）——八字段读回验证一致（decision=continue/standing=true/run_scope=shift-W51 起常驻授权/signed_at=2026-12-14T00:32:00+0800/signer=CEO via BOD 直令落件/ruling_ref=CEO 00:32 直令 standing 形定谳全文/run_id=shift-W51-20261213T165808Z（落位人现查填毕）/round_count=15（W49 最大 14+1 单调 DP-030 T2a 照））
- **先例形对表**：W49-ignite-20261202T103718Z ruling（round_count=14·2026-12-02）——standing 字段=本件新增面（standing 形机制变更载卷·先例无此字段）
- **preflight 复验形**：候下窗实测（BOD 令②两形任一合法·落位毕+读回验毕=主验面·下窗迁移拍=preflight 实测场——不撞 consumed 预期=standing 常驻纸零消费依赖）
- **旧 consumed 件处置**：W48/W49 各轮 ceo-ruling 保留存证不动✓（零触）
- **落位通道注**：值席线 daemon 通道 401（token 轮换窗内）→交 m-cos ssh 通道面执行（su fleet→heyuan 跳板·零密值面）
