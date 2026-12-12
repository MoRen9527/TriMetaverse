# G1 ghost 修复收口 brief

- tree: 20261212-ghost-a-fix
- author: FSD 小全（m-fsd）
- date: 2026-12-12T13:44:31Z（现查原值）
- 交付锚: TriCompany **276592c**（push+ls-remote 验真 ✓·276592c2356=远端顶对表）

## 实现形（校验拒+首投注册面随配·成对交付）

- **校验拒**（native-first-router.ts）：`routeDispatch` 增 `seatDirectory` 注入缝——has 未命中→`refresh()` 单次重查→仍无=显式拒 `SEAT_NOT_FOUND:<seat>`（journal 零落痕·TC-F1c 前置拒先例族）；校验时点=inferTargetDomain 后、journal.create 前（重复投递幂等不受影响——duplicate 检在 create 内·前置拒零落痕故 ghost 重复投递同样拒）。
- **首投注册面随配**（同缝成对·COO 联署核可）：refresh-then-recheck **单次**——registry 同步时滞窗内新席首投经一次刷新放行不误拒；不循环（刷新一次仍无=真席缺）。
- **生产工厂**（seat-registry.ts `createSeatDirectory(root?)`）：desired handle 全集（buildDesiredRegistry 确定性投影·配置存在即合法席——live 在线态不影响路由合法性，新席未拉起也该能首投）∪COS_HANDLE 四域联络面（静态恒在）；rebuild 失败保旧集（desired 瞬时坏文件不拖垮派发·「坏 board 文件不拖垮」同族精神）。
- **接线**：OsServerOptions 增 `seatDirectory` 缝（不注入=兼容形零变）→dispatch 端点透传→main-guard 生产构造 `createSeatDirectory()` 注入（生产路径闭环）。

## 兼容形注记（复证驱动件 e7311d7 对照）

- STE 复证件旧案①（无注入形 delivered_native 复现）**零改照绿**——校验为注入形，无注入兼容路径零变；修后语义=注入 directory 的路径拒 ghost。STE G2 独立验应走注入形（复证件对照+注入形新案两面对表）。
- 技术债如实标记：无注入兼容路径=旧缺陷残存（调用方未注入即零防护）——生产 main-guard 已注入闭环；`routeDispatch` 直调方（非 server 路径）如 duty 值席自组 deps 需自行注入。

## 自测

- **G1 白盒 `test/os/g1-ghost-seat-guard.test.mjs` 6/6**：①ghost 显式拒+journal 零落痕 ②新席首投 refresh 恰一次放行+已知席零 refresh ③合法席 r-cos 对照零 refresh 直通 ④兼容形零变（ghost 照走·复证件向后兼容） ⑤生产工厂形（COS 四联络面恒过·ghost/野席恒拒·refresh 后仍拒·员工席 desired 全集） ⑥端点面（注入→400 SEAT_NOT_FOUND·journal 零增）
- **os 全族快照 58/59**：余 1=M1（seat-registry·/srv/fleet POSIX 路径环境形既有 fail·B2/B3 基线在案非本笔）——快照不退化 ✓；build RC=0
- 调试实录：案②两处断言初值错位（已知席应零 refresh=0·新席首投后=1）自捕自修

## 技术债务标记

1. 无注入兼容路径零防护（上注·生产已闭环）——候选后续批把 seatDirectory 变缺省构造（须先解测试环境 roster 根依赖）
2. createSeatDirectory refresh=全量重建（读盘投影·无网络依赖）——大规模席表下重建成本候观察（现役 13 席量级零虞）
3. r-local 域 desired enabled=false——handle 在集（配置存在即合法）但路由面 UNROUTED 域守卫照旧（两层守卫独立·不改）

## next_agent

G2 STE 门禁（deps G1 已毕·已解锁）；部署随批（J8 复用·真跑验收·探针件 parked 至验收毕销）；window1-lite（SDE 面·并行在途）。
