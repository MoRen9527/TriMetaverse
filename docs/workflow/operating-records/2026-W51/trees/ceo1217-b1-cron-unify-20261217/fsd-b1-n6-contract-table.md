# ceo1217-B1 n6·四域 cron API contract 对表读数卷（FSD）

> 节点: n6-tests-report | date: 2026-12-17T10:35:31Z（+8 18:35:31·卷签时点现查回填·读数窗 18:2x-18:3x +8·18 后窗）| 契约基: unified-contract v1.0.0（TC c99c04d）

## 一、四域 addJob/query API 形终态对表

| 轴 | R 面 TriRLC（8711） | R 面 TriMLC（8713） | M 面 TriMMC（8712 sg） | M 面 TriRMC（8710 河源） | 契约 v1.0.0 判 |
|---|---|---|---|---|---|
| schedule 入向 | 双形（every/cron·expr/tz）+**adapter 归一**（cron/timezone 入→翻译） | 同 RLC（同构 adapter） | **三形正形**（at/every/cron·cron/timezone） | 同 MMC | ✓ 四域一致（at 形 R 面两域=R_FACE_AT_UNSUPPORTED 具名码显式拒·定谳①） |
| schedule 出向（query） | 投影统一形（expr→cron·tz→timezone） | 同 | 本形=统一形 | 同 | ✓ 字段名归一定谳②成立 |
| 时间形 | ISO string 存·**adapter ms 投影**（isoToMs） | 同 | ms 数字正形 | 同 | ✓ 定谳③（契约正形=ms·R 面 adapter 翻译） |
| payload | 顶层（systemPrompt/command/roleId）+**adapter 信封拆装** | 同 | 信封正形（command/cwd/runAs?/timeoutMs?） | 同 | ✓ 定谳④（信封正形+两可选槽 R 面消费·M 面不携不解析） |
| 白名单门 | TRILC 键 app.ts L254 导出面真门 | TRILC 同键复用 L307 | TRIMC 键 allowlist-gate.ts（CA-02 N4a） | **TRIRMC 键落位毕**（gate 件+routes 三点接线·5b2bed6） | ✓ 定谳⑤「各域自门·统一形携 command 过各域门」**四域门齐**（RMC 门行为生效候重启窗） |
| 存量兼容 | adapter 纯函数零写面（UA-10 断言） | 同 | 零差补零触 | 落位零扰（jobCount 7→7） | ✓ 定谳⑥+cron-job-state-hygiene 照守 |
| 引擎/策略层 | roster 校验+SQLite+调度引擎零改 | 同 | runAs+week-math+degraded 零改 | 同 | ✓ 联通≠收编照守 |

**API 形一致验收锚：成立**（统一形四域对表全绿·at 形 R 面显式拒形一致）。

## 二、联测终读数（全量）

| 仓 | 套 | 读数 | 归因 |
|---|---|---|---|
| TC packages/agent-core | scheduler 全量 | **80/80 pass·fail 0** | — |
| TriRLC | 全 cron 套（6 件） | **25/25 pass·fail 0**（15 现役+10 白盒） | — |
| TriMLC | 全 cron 套（9 件） | **49/49 pass·fail 0**（39 现役+10 白盒） | — |
| TriRMC 本机副本（附加·本线零码触） | test/cron 套（7 件） | 84 案 83 pass/**1 fail** | fail=app-cron.test.ts **ERR_MODULE_NOT_FOUND**（orchestration-kit dist/task-controller 缺件·**环境漂移族既有红**·与 O2 基线「agent-core 解析链断 27 cancelled」同谱候环境勘窗·非本线：本线 TriRMC 副本仓零 commit 零文件改） |

## 三、tsc 读数

| 仓 | 命令 | RC | 注 |
|---|---|---|---|
| TC packages/agent-core | tsc --noEmit | **0** | 本线新增两件零错 |
| TriRLC | npm run check | **0** | 零错 |
| TriMLC | npm run check | **0** | 零错 |
| TriRMC 本机副本 | —（未跑） | — | 基线既有红 routes.ts(128) TS2339（O2 笔已注·非本线域）——注：该行号与 RMC 门段 L128 **无关联**（副本谱既有红·防位置巧合混淆如实注） |

## 四、白盒案族索引（31 案全绿）

- UC-01..11（TC unified-contract.test.ts·契约形 11 案）→ fsd-b1-n2-brief.md
- UA-01..10 ×2（TriRLC/TriMLC cron-unified-adapter.test.ts·adapter 各 10 案·含真门 env 摆布过门案+存量零写面案）→ fsd-b1-n3-brief.md
- n4 落位三读数（md5 双端/生效探针/零扰断言）→ fsd-b1-n4-brief.md §三
