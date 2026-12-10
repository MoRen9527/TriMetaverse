# N4a 逐锚读数卷（adapter 施工+CA-02 门升格+at 存量盘点·FSD 施工·值席汇录）

- 执行: r-duty-fsd；令面=N4a adapter 施工窗开令（红线②双签闭承·CAO cosign 采认件并入）+CU/CA 契约（TCOS-CONTRACT-CRON-UNIFIED-V1/CRON-ALLOWLIST-V1）
- 交付锚（三仓）: **TriMMC f99826b**（推 sg ✓）·**TriRMC c49a90f**（推 sg ✓）·**TC f45ef14**（推 sg ✓·ls-remote 对表 f45ef14ac132 ✓）
- 现查: 2026-12-10T00:0xZ（D-47）

## ① cron-unified adapter 施工件（TC f45ef14）

- src/os/cron-adapter.ts：createCronOrder（CU-01 schedule 三形并集校验 at/every/cron→CU-02 四域路由 M 直通/R 翻译注入端口→域 POST /internal/v1/cron/jobs→**CA-03 403 原样回传**零豁免零改写）
- 入口面=POST /internal/v1/cron/orders（CU-01 统一下单·server.ts 挂线一行位=handler 导出在·随部署窗接线）
- 白盒 5/5：三形校验（坏 kind 具名）/M 直通 payload 原样/R 翻译注入实证+缺省译则候 feed payload 面载（d5c72f3c8 候）/403 原样回传/域未注册 400+不可达 502+零 job 400 具名

## ② CA-02 门升格施工（双仓·CA-01 正形镜像）

- TriMMC f99826b：src/cron/allowlist-gate.ts（**TRIMC_CRON_COMMAND_ALLOWLIST** 逗号分隔精确等值 trim·空集 fail-closed 最保守·command 缺省 job 零涉）+routes.ts POST/PATCH 双入口挂线（403 command_not_allowed·门先于 validate）
- TriRMC c49a90f：同构镜像（**TRIRMC_CRON_COMMAND_ALLOWLIST**·CU-02 对表会候定名注载）
- 白盒：双仓各 3/3（精确等值/trim 容忍/前缀扩展拒/大小写敏感拒/空集 fail-closed/缺省零涉/routes 双入口结构断言）
- **DEM-004 核对表行（CAO 增补条采认件·N4a ②）**：停工/复工锚 job 命令（DEM-004 排窗 daemon 化时点形）**须预入 TRIMC_CRON_COMMAND_ALLOWLIST 集合**——daemon 化与 CA-02 门升格两窗联动面（防新 job 门拒）·排窗时点命令值=候 DEM-004 排窗（零猜测·值=部署面 env 载体）
- **seed 面**：现役 job 集合初值=活体读 GET jobs 提取（8712 token 门=值席/ops 面·D-46 零密值·本席零碰）——gate=env 载体（部署面 EnvironmentFile 载集合）

## ③ 排程义务两件随卷

1. **at 形存量盘点读数（先行）**：/bin/at 在役（at -V 实锚）·**atq=0（存量零）**——at 形存量零=零迁移面·CU-03 窗条件**不提升**（照记：at 存量存在则提升·现读数=不存在→不触发）
2. **CU-03 窗条件挂**：domainStrategy 扩展位 v1.0 预留不填实（契约 CU-03 原文照守）——at 盘点读数卷随报（本卷§③）

## 红线与护栏

- **CA-05 裁留席**：白名单集合内容/变更时机=各域 owner 裁留席（本席只门形施工·集合面零代裁）
- **CA-03 红线**：OS 零绕门权（adapter 403 原样回传·白盒负路径实证）
- **CU-07**：域执行引擎/存储引擎零收编（adapter=下单协议面归一）
- rc.2 在役零变更：N4a 触面=TriMMC/TriRMC cron routes 增补门+TC adapter（B 档验收锚联动·窗开令 sanctioned 面·fade-001 链面零触）

## 使用依据

cron-unified/cron-allowlist 契约（TCOS-CONTRACT 形）+CA-01 正形（TriRLC app.ts cronCommandHttpAllowed 只读实勘·零改）+CAO cosign 卷（cao-n4a-cosign-20261210）+三仓 diff+白盒读数原样+atq 实勘

—— r-duty-fsd（m-duty-fsd sg）·毕报值席汇录
