# star_city 前置资料 C · TriMem 单台锁确认卷（锁形勘定+解锁可行性+部署可用结论三节·FSD 主刀+CTO 复核随转）

- 执行: r-duty-fsd（主刀）·复核: m-duty-cto（随转）；令面=C TriMem 单台锁确认令（tree-op-starcity-trimem-prematerials items.C·COO 联署成立承）
- 现查: **2026-12-10T03:23Z**（date 现查原值·D-47）
- 检出基面: **/srv/fleet/TriMEM·trimem v0.1.0**（baseline scaffold·git 顶 b8ac094 存量快照·检出零生产触面只读勘）
- 守面: 零生产触面/零越权面（本司自有产品自有确认权·只读勘形+工程确认·零改码）

## §一 · 锁形勘定节

**勘定结论：TriMem 现检出（v0.1.0 baseline）=零软件锁面。**

- **全仓扫描实锚（grep 机械形·码面+配置+docs 零遗漏）**：`license[_ -]?key｜activation｜machine.?id｜fingerprint｜hwid｜授权码｜注册码｜单台` 全域 **零命中**（唯一 license 字面=src/db `business_licenses` 表=**营业执照业务凭证**〔用户上传审核流〕·与软件授权锁零关联——同名异义如实分记）
- 现役面形：express + better-sqlite3（单文件 DB）+ knex migrations（users/wallet_bindings）+ JWT auth（jsonwebtoken/bcryptjs）+ zod 校验——**零授权中间件零激活流零机器绑定校验**
- **单台锁建议形（自有确认权工程建议·供锁面立项）**：star_city 单台部署形建议锁面=①机器指纹绑定（hostname+mac+cpu 三要素 sha256 → license_key 离线校验中间件·express 门形对齐现役 auth.ts 形）或②license 密钥文件校验（部署目录 license.key Ed25519 签名验·自有公钥内嵌）——两形均零外依赖·自有产品自有签发权（三节卷只勘形不立项·立项归 IPD 主链）

## §二 · 解锁可行性判定节

**判定：可解锁·可行性=全（自有工程确认）。**

- 依据①：**零锁面现状=零解锁需求**——现检出零软件锁，部署零解锁动作即用（本节判定覆盖"锁形勘定节"现状形）
- 依据②：**自有源码自有签发权**——TriMem=本司自有仓（baseline scaffold 自产·git 溯源零第三方闭源依赖），任何后续加锁形（§一建议形两式）的解锁/签发/撤销权=本司源侧自有（零第三方授权服务器依赖·零外部 keylinch）
- 依据③：**解锁动作=纯工程面**——后续若立单台锁，解锁=本司签发对应机器 license_key（部署目录放置即过·零生产触面零越权面——本司自有确认权原文承）
- 唯一边界注：若未来引入第三方商业授权组件（现检出零此类依赖·deps 面单一度实锚），解锁可行性须重判（本卷判定域=现检出形）

## §三 · 部署可用结论节

**结论：TriMem 可部署·可使用（单台形·判定有据）。**

- 栈形单机自足实锚：better-sqlite3 **单文件 DB**（data/trimem.db·零外部 DB 依赖）+express（PORT .env 面）+零外部服务依赖（deps 八件全本地库：bcryptjs/better-sqlite3/cors/dotenv/express/jsonwebtoken/knex/zod）
- 部署步骤面=A 件（m-duty-sde 部署步骤卷·同树 B 卷先例形）——本卷可用性判定依据：scripts 四步形（install→migrate:latest→build→start）+config 三变量（PORT/JWT_SECRET/DB_PATH .env 面）+migrations 两件（001_users/002_wallet_bindings）=单台部署最小闭包完整
- 生产前注意（非锁面·部署面如实注）：jwtSecret 缺省 `dev-secret-change-me`（生产须 .env 覆写）——A 件部署步骤卷承载
- 单台锁面=零（§一勘定）→部署零解锁动作·**可部署可使用判定成立**

## 判定有据与守面

- 三节判定依据=全仓 grep 机械扫描实锚（零遗漏形·命中面逐条分记）+package.json/migrations/config 只读实勘+git 溯源（b8ac094 baseline 自产零第三方）
- 守面：零生产触面（只读勘形）/零越权面（零改码·锁面立项归 IPD 主链）/零猜测（零锁面=实锚非推断）
- rollback=卷撤（零不可逆）

## 使用依据

TriMEM 检出只读勘（src/middleware/migrations/config/package.json/docs registry 全扫）+tree-op-starcity-trimem-prematerials items.C 原文+charter CEO 11:12 大令（39.108.232.105 对照清杀毕·star_city→TriMem IPD 主链承）

—— r-duty-fsd（m-duty-fsd sg·主刀）·复核随转 m-duty-cto·毕报值席汇录
