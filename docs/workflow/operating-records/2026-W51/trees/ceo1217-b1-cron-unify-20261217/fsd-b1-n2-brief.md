# ceo1217-B1 n2 毕报·统一 cron API 契约形草案（FSD）

> 节点: n2 契约形草案 | 执行席: FSD（小全）| 窗界: 18 后窗（北京 2026-12-17 18:21 起跑·禁窗令解禁后合规）
> 定谳基: cos-b1-n2-verdict-20261217.md（1fad9748e·六条全采）| 交付锚: TriCompany `ceo1217-b1-cron-unify` 分支顶 **c99c04d**（基 dev 顶 d11661e）

## 一、实现方案

- 新增件（零改既有面）: `TriCompany/packages/agent-core/src/scheduler/unified-contract.ts`——契约正形件，导出统一形定义+双向翻译器，**不触碰既有 `types.ts` CronJob/CronSchedule 任何形**（雷钉⑥ 存量兼容）。
- 正形基=agent-core CronSchedule 三形判别联合（at/every/cron）升格为统一形；R 面本地形（TriRLC/TriMLC 双形 every/cron·字段名 expr/tz·ISO string）以 `RFaceSchedule` 镜像定义，翻译走显式函数。

## 二、代码变更（165 行新增·两文件）

| 定谳条 | 落码 |
|---|---|
| ① at 形 R 面不支持·显式错误回吐 | `unifiedScheduleToRFace(at)` → `{ok:false, code:'R_FACE_AT_UNSUPPORTED', detail}`（具名码常量导出·非静默非转形） |
| ② 字段名采 agent-core·R 面 adapter 纯字段映射 | `unifiedScheduleFromRFace`（expr→cron·tz→timezone）/`unifiedScheduleToRFace`（cron→expr·timezone→tz）双向 |
| ③ 时间形 ms 数字正形·双向翻译 | `isoToMs`（非法串抛 `iso_to_ms_invalid` 具名错）/`msToIso`（toISOString 正形） |
| ④ payload 信封+两可选槽 | `UnifiedPayload`（command/cwd/runAs/timeoutMs + roleId?/systemPrompt?）+`unifiedPayloadFromRFace/ToRFace`（缺省槽不产键·信封白名单外键不收编） |
| ⑤ 白名单各域自门 | 件头契约注：RLC=TRILC_CRON_COMMAND_ALLOWLIST·MLC 同键复用·MMC=TRIMC_…·RMC 活体无门=部署漂移挂账 P2 注明 |
| ⑥ 零触存量 store | 纯新增文件·`UNIFIED_CONTRACT_VERSION='1.0.0'` 版本锚导出 |

测试件: `src/scheduler/__tests__/unified-contract.test.ts`（UC-01..11）。

## 三、自测结果

- 新案 11/11 绿（`npx tsx --test` 实跑）
- 既有 scheduler 套回归 **80/80 全绿**（16 suites·含并发/every/cron 引擎既有案零扰动）
- `tsc --noEmit` RC=0 零错

## 四、技术债标记

- TZ 语义「以各域引擎现役为准」为契约面注明（防过度承诺）——MLC/RLC tz 处理如有分野在 n3/n4 勘定读数卷如实载。
- `RFaceSchedule` 为 R 面形镜像定义（非 import）——跨仓共享包超 B1 范围（定谳附加项·同构复制形），n3 两仓 adapter 各自落件时以本件为准对照。

## 五、使用依据

- 定谳卷: cos-b1-n2-verdict-20261217.md（六条全采）
- 正形基: agent-core types.ts（三形判别联合/CronJobCreate Omit 形·本会话勘读）
- 派工链: CEO 六条 11:16:53 → BOD 施工令 11:18:14 → COO G1 终裁 11:20 → 对表会定谳 14:42 → COO 18 后窗开令 18:16

next_agent: 本席连走 n3（TriRLC/TriMLC adapter 同构落码·各自仓 b1 分支）。
