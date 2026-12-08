# stage4 CODING 段 checkpoint·挂起卷（CEO 压窗令 14:00 停工窗·r-duty-fsd）

- 执行: r-duty-fsd；令面=007 stage4 开工令（BOD 直发）+CEO 压窗令（14:00 前·未完 checkpoint 挂起）
- 现查: 2026-12-08T03:0xZ（D-47）

## 毕面（推 sg/TMV 全落锚）

1. **验收判据机械锚工具族 v1.1**（TC dev **a394987**·推 sg ✓）：test set 七件五件工具化（判据1 抽检器 per-file 适用面集形/判据2 计数器+单调降判/判据3 例外面/判据4 R8 manifest 核对器/判据6 九节断言/判据7 覆盖断言·判据5 人工段注）——白盒 17/17 绿·负路径案拒因具名全谱
2. **候选 rules manifest**（树卷 rules-manifest-candidate-20261208.json）：由 **CAO 初稿 v0.1 §二**推导（零代定稿权·候定稿确认面·13 键含 legacy 计数面）
3. **R8 manifest scaffold**（树卷 r8-manifest-scaffold-20261208.json）：六路径底稿（sg 码面 2 条全检形+heyuan 在役 4 条 remote 注记·CPO 清单卷全量化承接）
4. **E2E smoke 三实卷过**（R1+R2 形·判据2 计数/判据6 初稿九节预检 ok/判据4 sg 码面 2 条 r8_intact）

## 真语义捕错承录（E2E 预检价值实证）

- 首版判据1=全件六面形——实卷 R3/R4/R5 **假 miss 三连**实证语义错（CAO 初稿面语义=条件适用：R2 快照卷/R3 周常设/R4 滚动件/R5 run 实例/R6 树目录）→**per-file 适用面集形**修正（faces 参·默认 R1·unknown_face 具名）——04eab03→rebase→**a394987** 随行一记（origin 三度前移 rebase 承录）

## 挂起面（候他席/下窗）

1. CAO 定稿卷落位→正身覆写候选 manifest→锚族 feed 即跑（零阻塞）
2. CPO 兼容清单卷全量化→R8 manifest 六路径 sha 补录（heyuan 侧值席窗）
3. 段门 4→5 双签（CPO/CTO 面）
4. 判据3 迁移器/watcher 实匹配回归=真跑面（候规则生效周）

## 使用依据

PRD-DEM007 v1.0.0 §三+CAO 初稿 v0.1 §二（权属正位推导源）+DESIGN 卷 §三+naming_rules_anchors a394987+白盒读数+TMV 树卷族
