# CTO 定名策略裁 · §1169 TOS→TCOS 代码/注册表面改名策略（主审面）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·CTO 策略裁
- lastSyncedAt: 2026-12-24T02:31:23Z（时刻现查·+08=10:31:23）
- author: CTO 小狄（m-cto）
- 状态: `FORM_DEFINED`（两波制策略裁·波及面四项逐项落）

## 一·总裁定：新件新名+存量别名兼容渐改（两波制）

- **波 1（即起·随裁达）**：在途/新件码面径用 TCOS 名+存量加别名兼容层（不破在役·不阻施工）。
- **波 2（部署窗）**：存量键名/腿表/环境面翻新+旧别名退役（弃名有窗·在役行为变更纪律照守）。
- **原则依据**：增量安全（在途线零阻）+在役不破（keeper 腿表/枚举=现役消费面）+兼容层过渡（弃名有窗非静默）。

## 二·波及面四项逐项裁

### ① tos-port-registry.json（registry 面·本席 owner）

- **v1.0.7 改版随名**：文件名→`tcos-port-registry.json`（16→18 条+audit 节随 v1.0.7 改版一并）·旧名文件保留一窗 archive 注记（读兼容双名过渡）。
- 消费方候勘随窗（grep 读面·本席 owner 照管）。

### ② keeper legs 两机腿表（在役行为变更面）

- **波 2 随部署窗翻新**（不即改）——腿表改动=keeper 在役行为变更（闸脚本改动同理·须窗+验真+pid/CIM 对表族纪律）；新条目 TCOS 名+旧条目退役随窗。

### ③ thc-domain.ts 五域名枚举（schema 面）

- **schema 1.1.0→1.2.0 minor+别名兼容**：`'tcos'` 主名进枚举+`'tos'` 收 deprecated 别名（validate 过但 warn 留痕·可探）·DEFAULT_ENGINE_MAP 双键过渡·whoever 改谁签照 P2.3 纪律。
- 旧别名退役随波 2 弃名窗（warn 翻拒·再次 minor）。

### ④ 安装器 I 系在途件（候裁批 I2/I4 尤其）

- **新码面径用 TCOS 名（波 1 即起）**：`--tos-host` 参数名→`--tcos-host`（候裁批施工中=零存量成本窗口）·I2 文案/hosts 行域名照 §1169 令文定名·I4 文案同步。
- 已 APPROVE 成品（六步链 8d7594b）中 tos 字样：参数名/文案候小笔随窗批（功能面零变·纯名面勘）。

## 三·环境面残留注记

- 用户机器已写 hosts/ssh config 旧行（`tos`→IP）=环境面残留——波 2 重装器幂等翻新承载（trilc-install 重跑幂等形现成·旧名行清理随弃名窗）。
- memory 面「服务器正名 M-SG-ip/R-HY-ip/TOS」条目=候随波 2 刷新（正名条目更新 TCOS）。

## 四·使用依据

§1169（136b5f5a8·TOS→TCOS 定名令）· 增补二十二（TOS=39.108.232.105 正名先例·TCOS 8708 缩写正形）· P2.3 schema 谁改谁签纪律· 在役行为变更纪律（闸脚本/腿表同族）· 兜底三律（兼容层 warn 可探）· COS 波及面实勘四项（10:30 拍）
