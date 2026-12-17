# ceo1217-B1 n3 毕报·R 面 adapter×2（FSD）

> 节点: n3-rface-adapter | 执行席: FSD（小全）| 窗界: 18 后窗（码面落位·合规）
> 交付锚: TriRLC `b1-cron-unify` 顶 **3d6c307** ｜ TriMLC `b1-cron-unify` 顶 **f72b797**（各自基于 dev 顶 8db831c/dca3447）

## 一、实现方案

- 两仓各落 `src/cron/unified-adapter.ts`（同构复制形·跨仓共享包超 B1 范围照定谳附加项——两仓各落各维护，MLC 头注载复制源 RLC 3d6c307）。
- adapter=纯函数翻译层，**引擎零改**：roster 校验/白名单门/SQLite store/调度引擎零触（联通≠收编照守）。
- 入向 `unifiedJobToRFace`：统一形 job → R 面 CronJobCreate——at 形拒 `R_FACE_AT_UNSUPPORTED` 具名码（定谳①）/cron→expr+timezone→tz 字段名归一（定谳②）/UnifiedPayload 信封拆装 R 面顶层（定谳④）/command+systemPrompt 双携照 REQ-20260806-019 互斥语义 command 优先（不新增拒码·adapter 不造新策略）。
- 出向 `rFaceJobToUnified`：既有 job → 统一投影——空串 systemPrompt 归一不携/时间 ISO→ms 只读投影/非法 ISO 串 `iso_to_ms_invalid` 显式抛（不静默产 NaN 污染对表读数）。

## 二、代码变更（两仓各 269 行新增·零改既有文件）

| 仓 | 件 | 内容 |
|---|---|---|
| TriRLC | src/cron/unified-adapter.ts（108 行） | 契约镜像形+双向翻译器 |
| TriRLC | test/cron-unified-adapter.test.ts（161 行） | 白盒 10 案（UA-01..10） |
| TriMLC | 同构两件（同 269 行·域差三处：头注/detail 串/测试头注） | 同案族 |

## 三、自测结果

- TriRLC：新白盒 **10/10 绿**（翻译/at 拒/互斥/往返对称/过门/存量零写面）+现役 cron 套 **15/15**（addjob-nextrun+role-gating）+`tsc --noEmit` RC=0
- TriMLC：新白盒 **10/10 绿**（同案族·含真门 env 摆布案）+现役 cron 套 **39/39**（8 件全族）+`tsc --noEmit` RC=0
- 白名单门过门案（定谳⑤）：两仓均 **import 真门** `cronCommandHttpAllowed`（app.ts 导出面）env 摆布断言——未配置=空集 fail-closed 拒/精确等值命中=放行/前缀子串=拒/不携 command 不受门影响

## 四、技术债标记

- 同构复制形=短期形态：两仓 adapter 各落各维护，契约演进（v1.1+）时双仓同步成本存在——跨仓共享包归位候后续立项（定谳附加项已载）。
- MLC 白盒案真门 env 摆布用同键 `TRILC_CRON_COMMAND_ALLOWLIST`（n1 勘定 MLC 复用同键·非笔误）。

## 五、使用依据

- 契约基：agent-core unified-contract v1.0.0（TC c99c04d·n2 顶笔）
- 定谳卷：cos-b1-n2-verdict-20261217.md（六条）
- 勘实面：TriRLC/TriMLC src/cron/types.ts 全同构（唯头注差）/两仓门函数均 export/测试跑法同形 `node --import tsx --test`

next_agent: 本席连走 n4（M 面 MMC/RMC payload 信封形验证/补差·跨机落位候 COO 复核位加签形注随毕报）。
