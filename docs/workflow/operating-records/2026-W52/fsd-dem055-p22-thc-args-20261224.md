# FSD 分件毕报 · DEM-055 批 1 P2.2 thc 判定矩阵（argv 语法层）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T17:38:00Z（时刻现查·+08=2026-12-24 01:38）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 2026-12-23T18:10:41Z·v3 逐条对上/施工自捉两笔好评/分锚③全过——P2.1 bin+P2.3 域配置接续照工单）

## 一、落码（TriRLC `8c9eabb`·2 files +268）

- **新 `src/cli/thc-args.ts`**：argv 语法层正形——
  - 二模式互斥：域模式（五域名枚举 tos/trimmc/trimlc/trirmc/trirlc·**域自动带 daemon 恒真**·总编排缺省 tos=开余关·额外旗=拒）+ 命名会话模式（-n <seat> 起手·四旗解析）
  - 四旗语义照 v3 §一/§2.3：-p（headless 懒拉起）/--daemon（守候属性独占）/无 -n 不是常驻/无 --daemon 不是守候
  - -c 四值枚举 fail-closed（thc/claude-code/dsh/dsh-acp·未知值 usage 拒）·`-c dsh-acp` 强制 `--profile`（v3 §2.6）·引擎附加旗透传 engineExtraArgs（THC 不解释）
  - `THC_USAGE` help 即真源（二模式+四旗+五域名+CEO 四例）
  - `--version`/`--help` 元旗正形
- 工单施工中勘修自捉：seat 名误入引擎附加旗（值位 i=1 双计——旗扫改 i=2 起）+dsh-acp 枚举测试缺 --profile 断言（测试形修正）。

## 二、自测读数

- 判定矩阵新测 **16/16**（分锚③三例测化全过：`thc tos` 域直启 daemon 恒真+编排开 / `thc -n r-cos` 席拉起缺省常驻形 / `thc -n x --daemon` 守候形；CEO 四例全形正解；非法组合/未知域名/未知 -c 值 usage 拒全过）
- check RC=0 · dist 重建（dist/cli/thc-args.js 在）

## 三、技术债务标记

- P2.1 thc bin 安装（package bin→cli-thc.js 入口+Windows .cmd shim）接续；P2.3 域配置单一来源（thc-domain.ts+schema 版本字段+谁改谁签照 CTO 补充 b）随接续落。

## 四、使用依据

v3 卷 §2.2/§2.3/§2.6 照抄 · §1133 定形（B3 四值维持）· 分锚③三例测化（任务书 §四）
