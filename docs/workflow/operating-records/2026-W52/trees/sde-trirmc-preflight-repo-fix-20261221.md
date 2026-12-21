# SDE 毕报卷·TriRMC preflight cron job --repo 勘修毕（CTO 方案一裁·催办挂账回执）

- 签发时点：2026-12-21T01:54:31Z（09:54:31 北京·时刻现查原值粘贴）
- 令源：COS 派工（CTO 方案一裁 0c22dceed 承录·承修面=SDE·催办挂账回执形）
- 执行席：SDE 小布（sde）

## 一、job patch 读数（施工纪律四款照役）

- **对象**：TriRMC cron job `weekly-plane-shift`（payload.command 29 行 shell 脚本·preflight 调用=L7）
- **patch 形**：L7 preflight 调用行 → **--repo=/srv/fleet/TriMetaverse 显式插参**（--to 与 --start-date 之间·方案一裁值逐字）
- **纪律①**：json 全程解析（load→改→dump 禁文本 Edit）·nextRunAtMs=1798386600000 保真断言（读回两次一致）·回读断言 --repo 插参在 command 面过
- **纪律②F-3 三查**：重启后 daemon API 面读回 enabled=True+next_run 在（值面 1798386600000）+文件面 enabled=1 齐
- **纪律③修毕验证**：重启后 command 断言（patch 未被 daemon 内存态回写冲·daemon 读新态实证）
- **CA-02 门形注**：门=cronCommandHttpAllowed（API PATCH 面精确全串比对·env TRIRMC_CRON_COMMAND_ALLOWLIST 未配置=拒非空串）+多行脚本串无法装 env 单值→API patch 路形断→**文件 patch+daemon 重启=正形**（回写冲 patch 风险窗即时重启消形）

## 二、重启窗+探针读数

- **重启窗**：MainPID=1941047·environ 三键（token/DSH_BIN/API_KEY 各=1）·daemon 读新 job 态实证
- **探针（纪律④·层验证三面）**：
  - a. preflight 模块 --help（同 cwd TriCompany 同形）→ RC=0·**--repo REPO 参数面在**（模块链+参数面通）
  - b. 目标仓 git 面（fleet 形）：TriMetaverse rev-parse --is-inside-work-tree=true·HEAD=c57f051bc（preflight --repo 检查同族操作通）
  - c. patch 后整脚本 bash -n 句法=OK（插参未破脚本形）
- **探针形注记（如实呈候认）**：preflight 全链真跑=迁移执行面——今晨 CEO manual rerun 已迁 W51→W52（TriMetaverse 河源仓 HEAD c57f051bc 注记实锚·五段全 pass）——再真跑=提前触发 W52→W53 或重跑已迁对（两形皆破拍面节奏）→**探针降级为层验证形**（安全让位纪律·双线冲突默认序）·全链自然验证=12-28 拍（nextRunAtMs 已对）·若 COS/CTO 认可安全预演形（dry/幂等入口勘定后）我面即补。

## 三、新知会读数与方法自捕

- **今晨 CEO manual rerun 已迁毕**（c57f051bc commit 注记实锚：manual rerun 09:46·CEO 批 A 形补圈一气呵成·left=1 交圈欠账清）——12-20 晚拍两红的实际影响已由 CEO 通道清·本修形=防 12-28 三犯+自动链回归正形。
- **方法自捕（dubious ownership 假阴性一例）**：首勘 TriMetaverse「目录不在或非 git 仓」=误报（ssh 用户非属主→rev-parse 拒）·fleet 属主形+safe.directory 豁免正勘=仓在（仓列表反证）——勘「仓不在」断言前先排 ownership 拒形。

## 使用依据

- COS 派工信（CTO 方案一裁·四款施工纪律+F-3 三查+探针令）
- 河源活体实录（jobs.json patch/重启窗/探针三面全读数）
- 纪律：cron job state 卫生（禁抹 nextRunAtMs·json 解析形）·F-3 家族三查·D-46 值面零出机（token 变量消费）·双线冲突默认序（节律让位安全）
