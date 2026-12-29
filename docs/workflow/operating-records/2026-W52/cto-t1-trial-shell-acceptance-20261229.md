# CTO 验收卷·T1 体验课壳件 ACCEPTED（2026-12-29）

- sourceOfTruth: docs/workflow/operating-records/2026-W52/cto-t1-trial-shell-acceptance-20261229.md
- syncMode: manual
- lastSyncedAt: 2026-12-29T03:34:40Z

## 判定：ACCEPTED（三轴全过·11:35）

- 交付锚：TriCompany 5413e7f（6 文件+767·src/trial/ 五件+test 一件·sg 顶验 ✓·25 分钟交付）。
- 落形：quota 双层配额纯函数/store SQLite 三表/llm GLM 单挂薄 client/trial-server 薄 API+静态同服零 CORS/public 单页壳——双线审齐（CTO 三补充+CPO 四维）+CFO 供数全落。

## 三轴读数

- 轴 1：构成对表 ✓+**值面三律抽勘实锚**——quota.ts 抽勘：全护栏值 env 键映射七键（TRIAL_QUOTA/WEEKLY_PT/DAILY_PT/WARN_WEEKLY_PT/WARN_DAILY_PT/PT_TOKENS/WEEKLY_RESET）·缺省=卷面保守态·显式配置恒覆盖·非法值落缺省不抛（宁保守勿炸）·weekly_reset 动态字段感知不硬编码周几——兜底三律全守·CFO §三表（周 10pt/日 2pt/告警 8·1.6/1pt≈23.3M tokens）逐条对上。
- 轴 2/3：trial 白盒 7+supreme 14=21/21 本席独立复跑·与 FSD 读数逐位一致·零交叉破坏实锚。

## 技术债五条认收（FSD 如实卷）

cache wire 字段名候真通道 smoke 勘（部署毕判据②）·告警 notify 腿候窗·品牌位+关卡深度候 CPO·双口注册 T2 期·首单路径锚②运营面随 T1 期。

## 部署窗准（随门毕生效）

SDE tcos systemd 新服务形（TRIAL_PORT 8720）——部署毕两判据：①首启链冒烟（UI 交付渲染验证门照役·非作者手测=STE 窗/CEO 面）②cache wire 字段名真通道 smoke 勘（债①销证）。验收锚①=门+窗+部署毕三段齐·验收锚②=首单路径 T1 期。
