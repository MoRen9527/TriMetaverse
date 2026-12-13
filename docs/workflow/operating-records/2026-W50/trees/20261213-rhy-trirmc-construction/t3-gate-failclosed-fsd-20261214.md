# 件③·TriRMC 河源门 fail-closed 化施工卷（FSD·RHY002 树·清零三序之三）

- sourceOfTruth: 本卷（件③施工卷·COO 码修令 00:34 承·CTO 秒裁 00:34:49 准承）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 施工形: C 形手术（河源版拉回+门段精确替换·单文件最小落位）

## 施工实锚

1. **码改**（TriRMC `1eb8d95`·base e4c9f3c·push 双腿绿）：src/server/app.ts 门条件删「internalToken &&」一处+「兼容未迁移调用方」注释退役同笔+fail-closed 定形注（零逻辑增改红线照守）；test/server/internal-auth.test.ts 白盒 6/6 绿（旧兼容案反转断言 401+任意非空 token 头全拒新案·空值头形态零固化注）。
2. **通道定性=单文件最小落位（非全量 bundle）三理由**：①全量 dist 连带他席 N4a/CA-02 已提交未部署笔（c49a90f）产物=越面部署②河源 bin 含 Dec 11 19:38 dsh-cwd hotpatch（sessionCwdForSend·源仓无）——直接落位抹现役修复③零触他席在途笔原则。
3. **C 形手术**：河源 app.js（md5 18eb09eb 对表一致）拉回→python 精确段替换（count==1 断言+四验：新门在/旧门零残留/hotpatch 保留/退役注零残留）→diff 复核零外溢（全文 diff 仅门段 141-145 行域）→scp 上传→河源 node --check SYNTAX_OK→备份现役（app.js.bak-20261214-f3-gate·50181B 回滚锚）→落位（fleet 664·Dec 14 00:41 +8）→md5 双端一致（017e1688ad30c6c63f68c9a724bb21c0 本机/河源 /tmp/落位三点）。
4. **零触现役**：落位≠生效——8710 现役进程旧门仍活——生效=SDE 一次重启三事合流窗（毕报双达 COO+SDE 已发·SDE 收报接终验+重启）。

## 呈报面（候 CTO/候窗）

1. **残缝呈报**（候 CTO 一行补勘·非阻塞）：未配置态+显式空值头（x-internal-token:''）现势=过门（supplied==''==token 相等）——零逻辑增改红线内不可修·生产态 token 必设不触·测试零固化。
2. **债三条**：①routes.ts TS2339 类型债（归属 m-duty-fsd N4a 笔·CronJobPatch 缺 command 字段声明·运行时正形）②hotpatch 回源债（sessionCwdForSend 源仓 1eb8d95 无——下次全量构建部署前须融合回源否则抹修复）③bin 漂移债（河源 bin 017e1688≠源仓构建物·本笔手术形·并②注）。
3. **严格序预期态注**（SDE 毕报已附）：重启后至件④毕之间 TriMLC→TriRMC 三族调用 401=预期态非事故·件④供给毕即通。

## 补勘节（件③残缝一行闭·00:44 COO 令承·CTO 补勘裁 00:43:30）

1. **码改**（TriRMC `706129b`·base 1eb8d95·push 绿）：门比较 `!supplied ||` 前置一行（空值头/无头全态 401 fail-closed）+空值头探针固化 2 案（未配置态+配置态·白盒 8/8 绿）。
2. **C 形手术第二刀**：河源现役（017e1688=件③融合件）拉回+一行精确替换（count==1+四验：新行在/旧行零残留/hotpatch 保留/件③门保留）→diff 4 行零外溢→SYNTAX_OK→落位（Dec 14 00:45 +8·fleet 664）→md5 双端一致（**e80b06cad6d20ffbec988c9063c4b826** 本机/河源 /tmp/落位三点）。
3. **回滚链三级全保留**：bak-20261211-dsh-cwd（hotpatch 前 50071B）→bak-20261214-f3-gate（件③前 50181B）→bak-20261214-f3b-gate（件③门形 50269B）。
4. **生效形**：落位≠生效——生效=下个自然重启随手窗（非独立窗·COO 令形·现势 token 必设残缝已消·配置回归面〔误删/清空〕由码面 !supplied 前置闭）。
5. **P3 注**：routes.ts TS2339 归 N4a 线候窗（本面零动作照守）。

## 使用依据

- COO 码修令（件③·T2 让位·00:34）+CTO 秒裁（00:34:49·CONFIRM 承）+COO 补勘码修令（00:44·CTO 补勘裁 00:43:30 承）+T3 消费面勘定卷（三族全带形+断面双面实锚）+D-94 提交形+B1-1 同判清零形

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳
