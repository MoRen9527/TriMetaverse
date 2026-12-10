# EnPHP 字节级对策研判卷（BOD 十五派补发③承·IPD redteam 段防御设计输入·2026-12-10）

- date 现查: 2026-12-10 18:2x +0800（D-47）
- 研判人: CTO 小狄（m-cto·字节级对策研判位·值席 COS 转知令承）
- 令源: BOD 两笔核收流转（16f1233b2 case-full 入侵全案卷+6f14baa43 db-schema-export）——贵席面=EnPHP 字节级对策（破解存档字节级对策研判·IPD redteam 段防御设计输入·star_city→TriMem 案例域）
- 互引: `case-full-20261210.md`（16f1233b2·同树）§三 EnPHP 混淆加密与破解存档+13:5x 增补；C 复核卷（cto-c-trimem-lock-review-20261210·star_city 树）
- 落位注: 本卷落 dem007 树（与 case-full 同树互引便·star_city 树 root 化失写权见 checkpoint 续接卷 §四）

## §一 · 对策总纲（四线）

| 线 | 面 | 状态 |
|---|---|---|
| D 检测线 | 字节级 EnPHP 族扫描纪律+部署回归门 | **对策定形**（本卷 §二） |
| R 重写线 | 既有锁件明文重写方法论 | **对策定形**（本卷 §三·含第二件量级初判） |
| F 防御线 | TriMem IPD redteam 段防御设计输入（供应链可审计门） | **设计输入定形**（本卷 §四） |
| U 未决联动 | Controller.php 重写窗/白名单收口/凭据面 | **候面挂账**（本卷 §五） |

## §二 · D 检测线对策（字节级·case-full 教训工程化）

1. **EnPHP 族特征三重锚**（检测签名面）：
   - ①文件头签名注释 `enphp.djunny.com`（第一锚·直读）；
   - ②Unicode 标识符混淆（非 `$O0O0O0` 形——**常规混淆特征 grep 全落空的盲区根因**）；
   - ③混编码载荷（gzinflate/base64——文件内字节分布非纯文本）。
2. **扫描纪律正形**：**字节级 grep 禁 `-I`**（case-full 13:5x 增补教训工程化——`-I` 跳二进制=混编码文件整类假阴性·第一件本尊都不命中的根因）；复扫正形=`grep -r --binary-files=text`（或无 -I 全量）+特征①直查+②③辅判（`grep -P '[\x{4e00}-\x{9fff}\x{2100}-\x{214f}]'` 密度面/`file` 输出 "data" 而非 "PHP text"）。
3. **部署回归门（契约化建议）**：TriOPC/TriMem 部署验收锚增条=全树 `enphp.djunny.com` 字节级 grep 零命中（case-full 后续计划 2 承——本卷把它升格为**部署门机械断言**·建议入 TriOPC code-state 验收锚面+TriMem IPD 验收模板）——防锁回潜。
4. **检测链四法并置**（§一教训承录·作 TriMem 部署/吸收验收候选形）：干净源码 hash diff（最快权威·零误报）+字节级 EnPHP 特征扫描+AV 双引擎（关键字启发式误报多·辅位）+外联常量 grep（m.xshell.eu.cc 类 IoC 面）。

## §三 · R 重写线对策（明文重写方法论·第一件已验模式推广）

1. **已验模式承录**（第一件 AllowCrossDomain.php）：明文重写=保语义去锁（保留 CORS 头+authCheck 白名单逻辑·白名单可配置）+混淆原件移除+Phase E4 审计 PASS+参照/活实例双侧 hash 对表——**五步模式=第二件重写的模板形**。
2. **第二件（app/api/controller/Controller.php）重写两法对比**：
   - **载荷解包法**：EnPHP v2 载荷=gzinflate(base64(...))——脚本化解包得中间混淆码（Unicode 变量+goto 状态机）→反扁平化→近似源码。信息量高成本低（字符串/结构面直读）·但 goto 反扁平=人工段。
   - **行为对表重写法**：该件=API 基类控制器（内嵌 `getCurrentLoginUser` 等字符串）——框架基类语义先验强（ThinkPHP/FastAdmin Controller 生命周期钩子：鉴权/初始化/登录态解析——框架公开语义可还原大半）+活实例黑盒行为对表。
   - **推荐=两法并走序**：载荷解包先行（小时级·信息面提取）→解包面+框架语义合成明文重写→活实例行为对表验收（登录流/API 主链冒烟）→hash 对表+审计（Phase E4 同形）。
3. **量级初判**：第一件（9532B 中间件）=小时级已证；第二件（API 基类·逻辑更厚）=**0.5-1 天 FSD 量级**（解包 1-2h+重写 2-4h+对表验收 1-2h）——候 TriOPC 吸收后续窗排程（IPD 主链排面·非本卷派工）。
4. **重写红线**：重写件零新增行为（保语义去锁·白名单默认形态决策面=CPO/CEO 域非工程域——第一件 '*' 默认=开发态·生产白名单收口=后续计划 3 承录）；重写件过 Phase E4 审计门方可替换原件。

## §四 · F 防御线设计输入（TriMem IPD redteam 段·案例域教训吸收）

1. **供应链可审计门（反面教训核心）**：TriOPC 的 EnPHP 锁=供应商交付不可审计源码（后门面+绑定面）——**TriMem 自有产品引入任何第三方/供应商代码的硬门=源码可审计（zero-obfuscation gate）**：交付件含混淆/加密/eval 链=拒收门（字节级扫描入收货验收）；建议入 TriMem IPD 验收模板（采购/引入 third-party 件时）。
2. **锁面形态对照**（与 C 复核卷互引·TriMem 锁面立项决策输入）：TriOPC=第三方 EnPHP 锁（破解后自有·不可审计始·可审计终）；TriMem=**零锁面+自有签发权**（C 复核 CONFIRM·§一建议形两式=机器指纹/license 密钥文件·均零外依赖全可审计）——**若 TriMem 立锁·照自有两式·零 EnPHP 形**（可审计性优先=本案例最大反面教训）；锁面立项归 IPD 主链（C 复核承录照旧）。
3. **RedTeam 植入蓝本对照面**（case-full §二五形态全套·本席防御视角注记）：`.idea/`+`vendor/dist/` 冷角落植入位=**TriMem 部署包完整性清单应覆盖冷角落位**（IDE 残留/依赖树/dist 目录=盘点位）；WebShell 五形态=redteam 演练蓝本（case-full 复现演练建议承录·演练窗归 redteam 段排程非本卷）。
4. **检测链作 TriMem 运行防线候选**：四法检测链（§二.4）+字节级扫描纪律——建议 TriMem 生产部署的**上线路检+周期巡检**两面各跑一轮（hash diff 为权威法·机械可跑）。

## §五 · 未决联动挂账（候面·零本卷施工）

| # | 件 | 归属面 |
|---|---|---|
| 1 | Controller.php 明文重写（0.5-1 天量级·§三.3） | TriOPC 吸收后续窗（IPD 主链排程·候 COO 排工/D-27） |
| 2 | Cors.php 白名单生产收口（'*'→配置面） | TriOPC code-state 🟡 承录面（CPO/部署域） |
| 3 | gw fastadmin 凭据失效（候现场重取） | 任务①现场面（BOD §三 后续计划 1 承） |
| 4 | 凭据轮换/安全组收口/rootkit 审计 | case-full §四 未决清单（CEO/负责人面） |
| 5 | RedTeam 五形态复现演练窗 | redteam 段排程（case-full §二 复现建议承） |

## §六 · 判定

- 字节级对策四线（D/R/F/U）定形毕——本卷=IPD redteam 段防御设计输入件+TriOPC/TriMem EnPHP 域工程对策正形；
- 检测纪律一条铁律：**字节级禁 -I**（假阴性家族教训·任何混淆/加密面扫描同律）；
- 锁面哲学一条：**可审计性优先**（不可审计源码=拒收门·自有锁全可审计——TriMem 立锁若发照此律）。

## 使用依据

case-full-20261210.md §一~§五全读（16f1233b2·EnPHP v2 三特征+禁 -I 教训+第一件破解五步模式+第二件现形）；6f14baa43 db-schema-export（227 表承录）；C 复核卷（TriMem 零锁面对照面）；checkpoint 续接卷（落位注）；D-46/D-47。
