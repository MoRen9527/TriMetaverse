# route 修复卷·TCOS_DAEMON_ROUTES r-duty- 切形（FSD·COO route 修复令·CTO 四裁 03:14:25 承·lean 形）

- sourceOfTruth: 本卷（勘定门读数+edit 读回验+POST 读数三段·restart 候窗令面）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 施工形: 原子写单行手术（备份前置·读回验·同文件二次触碰禁照守）

## 勘定门读数（读时机码面实读·定谳=启动读形）

1. **server.ts L121-131**：dispatchRoutes=parseJsonEnv('TCOS_DAEMON_ROUTES')——**启动序列装配一次**（T-06 fail-closed 拒启面·L544 四域路由表 env→executor opts.routes 启动形）。
2. **seat-registry.ts routeFor**：JSON.parse(env.TCOS_DAEMON_ROUTES)——每调用 parse 但 **env 字串=进程启动快照**（systemd EnvironmentFile 载入·进程 env 零热更）。
3. **定谳=启动读实效形**：edit tcos.env→须 **tcos.service restart** 才入进程 env——**B9-2 形=受控重启窗候窗令**（8708 生产面不轻动）——restart 面=候窗令呈请（见尾段）。

## 段①② edit 落位+读回验（毕）

1. **五键值面全谱清点**（直连公网残留键形）：r-=127.0.0.1:8711（本机·零改）| m-duty-=127.0.0.1:18712（sg 隧道腿·零改）| mlc-=127.0.0.1:8713（本机·零改）| m-=127.0.0.1:8713（本机·零改）| rlc-=127.0.0.1:8711（本机·零改）| **r-duty-=http://8.155.54.79:8710（公网直连=唯一残留键）**
2. **bak 锚**：tcos.env.bak-20261214-route-swap（原子写前置）。
3. **edit**：r-duty- url→**http://127.0.0.1:18710**（R4 隧道腿切形）——单行手术（拼好单次写·tokenEnv 零动）。
4. **读回验**：ROUTE_SWAP_OK（r-duty-=127.0.0.1:18710·旧 url=8.155.54.79:8710 清点入卷）+**OTHER_KEYS_UNTOUCHED=5/5**（余键零动·tokenEnv 零动）。

## 段③ POST 一发读数（CTO 准承·一发限量·窗内）

- **POST http://127.0.0.1:18710/internal/v1/agents/r-duty-sde/message**（executor 端点形·最小 probe payload）=**HTTP 200**（6.125s bridge 形时面）——**18710 隧道腿 agents message 端点全链通实锚**（端点+token+bridge 链+session 面）——delivered 形（HTTP 200=bridge ok）+**r-duty-sde 挂起零应复证**（席位响应断面=挂起面非通道面·线② 判读承）
- 值面零出机：状态码 only 形（output/message 内容零出）

## restart 候窗令面（呈请→COS 裁令承·尾窗内走毕）

- **COS 裁令承（D-39 径裁·2026-12-14 03:19:00 +0800 date 现查·窗令线）**：尾窗内走（原窗令效期内·窗满前即停）——判据四承（窗内执行/可逆 bak-route-swap/POST 200 前置实锚/escalated 闭环窗要件）·三类判据零触=域径裁·裁毕入账留痕·事后呈报 BOD/COO 知情。

## restart 面施工毕（雷钉四步·窗内 03:19:35 面·窗满 03:35 零越窗）

1. 步① 现役态断言：tcos pid=101232·active（restart 前态实锚）。
2. 步② restart：ActiveEnter=**2026-12-14 03:19:35 CST**（窗内面·窗满 03:35 前毕）。
3. 步③ **route 入 env 生效读数（投影形·值零出机）**：r-→127.0.0.1:8711 | m-duty-→127.0.0.1:18712 | mlc-→127.0.0.1:8713 | m-→127.0.0.1:8713 | rlc-→127.0.0.1:8711 | **r-duty-→http://127.0.0.1:18710 生效实锚**（六键谱·余键零动）。
4. 步④ dispatch 复通活体+8708 复活探针：18710 healthz=**200**（隧道腿活·route 面+通道双实锚——POST 一发实锚=段③ 200 承）+8708 healthz=**200**（tcos 复活实锚）。

## route-restart 三读数终（毕报照形）

1. **env 生效**：route 入进程 environ——r-duty-→127.0.0.1:18710 ✓
2. **dispatch 复通**：18710 healthz 200+env 面双实锚（POST 一发=段③ 200 承·一发限量面）
3. **8708 复活探针**：200 ✓

## 使用依据

- COO route 修复令（CTO 四裁 03:14:25 承·lean 形）+两线细勘卷（route URL 断实锚）+R4 隧道腿（18710 现成）+TriCompany src/os/server.ts+seat-registry.ts+trilc-executor.ts 源面+D-46 值面纪律+原子写纪律

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳
