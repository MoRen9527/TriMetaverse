# CTO 定形卷 · O2 fade001 r52/rc.3 三件（ignitionGate 生效闸+意见书成束+rc.3 输入接线）

- 令源: BOD 批令+定形派工（CEO 2026-12-15 22:10 批·三件定形后 FSD 施工·STE 验照链）
- 定形前实勘（本席·2026-12-15 深夜窗）: ①ignitionGate 码面=TriRMC src/fade001/ipd_bridge.ts L39-57·R3 三条件纯函数门（base≠head+closeout_ready+ceo_approved·三拒形具名 ignition_refused_no_change_evidence）·**全 src 零调用点+round_runner 本体不存在=备而未接实锚**；②rc.1 卷=河源 /srv/fleet/TriRMC/fade001-runs-fe2b/rc.1-ignite-20261206T095359Z/·joint-review.json 224KB·**new_discoveries=75 条实锚**+inherited_pending=24（另族）+collection 三席件（A/F/H）+ceo-ruling.json+close-acceptance.json+manifest.json 全套链件在卷；③TMV 本机壳=W50/charter-staging/rc.1-ignite-20261206T095359Z/（现仅 cost-preauth.json）
- 落卷时刻: 2026-12-15T16:36:12Z / 00:36:12+0800（date 现查原值）

## 件① ignitionGate 接成生效闸（FSD 码面施工）

- **接线位**：fade001 点火链 preflight 段（rc1 线卷 preflight.json 件实证 preflight 段形存在）——点火入口路径勘定后，preflight 步插入 ignitionGate 调用；拒形时点火链中止+run journal 落 ignition_refused 事件（具名码照守·事件含 detail）。
- **IgnitionEvidence 四字段取数形（定死）**：
  1. base_commit/head_commit=run manifest.json 对应字段（fe2b 卷 manifest.json 在·字段名施工时勘定对表）或 git rev-parse（轮次起点 vs 当前 head）——以 manifest 优先（确定性）·缺失回落 rev-parse 并如实注；
  2. closeout_ready=同 run 卷 close-acceptance.json 存在且其状态字段=ready（字段名勘定对表）；
  3. ceo_approved=同 run 卷 ceo-ruling.json 存在且批形字段=approved（字段名勘定对表）。
- **约束**：禁改十段链正身（ipd_bridge.ts 头注 fe2-3 约束照守·ignitionGate 本体零改——只接线）；薄壳 env/文件注入形照 ipd_bridge.ts 头注自述（纯函数核心+调用方薄壳）。
- **测试**：白盒（三拒形各一+放行形）+preflight 接线集成案（证据齐放行/缺任一拒+journal 事件断言）。

## 件② rc.1 七席 75 条成束进化意见书（FSD 文面施工）

- **源**：河源 fe2b 线 rc.1 卷 joint-review.json → new_discoveries[75]（**75 条正束对象**）；inherited_pending[24]=另族不入正束·束尾附注如实（参考面）。
- **束形 schema（定死）**：TMV docs/workflow/operating-records/2026-W50/charter-staging/rc.1-ignite-20261206T095359Z/ 下双形落位——
  1. evolution-opinions-rc1.json：{schema_version, run_id, source:{host:'R-HY', path, sha256}, opinions_total:75, seats:[…], opinions:[{id:'R<N>-<席>-<序>', seat, text, refs…}（条目原样投影禁改写禁裁剪）], inherited_pending_note:'24 条另族参考面不入正束'}；
  2. evolution-opinions-rc1.md：人读形（头部锚段+席别分节·逐条原样）。
- **防漂移锚**：束头 source.sha256=河源 joint-review.json 字节级 sha256（成束脚本计算写入）；collection 三席件（collection-A/F/H.json）路径入 source 段旁注。
- **操作面**：FSD 写成束脚本（node·只读源卷→投影产出双形）——脚本可在河源跑（产物 scp 回）或本机拉只读副本跑（75 条=意见文本非敏感值面可拉）；产物落 TMV 本机壳目录+commit TMV（W50 目录属历史平面·成束产物为新增件不触历史改写）。

## 件③ rc.3 输入接线形（定形·随件①②落码就绪）

- **feed 形**：rc.3 点火时正式输入=件②意见书——接线=rc.3 点火 charter/manifest 的 input 段引用 evolution-opinions-rc1.json 路径+其 sha256；preflight/ignitionGate 链读取 feed 校验锚（sha256 对表·漂移=拒·具名码 ignition_refused_input_anchor_mismatch）。
- **rc.2 意见面**：rc.2-ignite 两席意见不入正式输入（BOD 令如实注参考面）——feed 段 rc2_ref_note 注记·不进 input 对象。

## 排程与边界

- **排程（BOD 轻询已报）**：定形卷即日（12-16 上午窗前）；码面施工=P2 release 后第 1 窗（12-16 白天窗 FSD 接续·凌晨窗=SDE TD-024 release 避让）→STE 验→活体随 release 后窗。
- **边界（CEO 保留面·禁越）**：施工只到「闸生效+意见书成束+输入接线就绪」三件就绪态；**rc.3 点火候 CEO 通知**（12-07 令「rc.3 等我通知」在效）——禁手动跑 fade001 loop/点火（CEO 保留面·席位勿代办）；本卷零触在役 cron/配置。
- 验收门：①ignitionGate 接线后白盒+集成案绿·点火链拒形/放行行为实测（测试形·非真点火）②束文件双形落位+sha256 锚对表+75 条逐条数断言③feed 校验案绿（锚匹配放行/漂移拒）④TriRMC 全回归绿。毕报回 BOD（抄 COS）。

—— CTO 小狄（m-cto·O2 定形卷·CEO 2026-12-15 22:10 批执行）
