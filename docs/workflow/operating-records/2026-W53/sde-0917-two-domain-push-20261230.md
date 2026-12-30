# SDE 部署卷十六·0.9.15 两域推装毕（markdown 三形+dim 翻转+信卡头行去·CEO 复测锚候手测）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-0917-two-domain-push-20261230.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-30T06:35:31Z（14:35:31+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 发版令（0.9.15 三件 ACCEPTED·三轴·全量 957=952/5 独立复跑·14:33 收令·承接回执 msg 75a35145）
- **构件**: TriRLC bump `f430ff3`（0.9.14→0.9.15·落 ad09fc1 三件上·merge-base 断言 ad09fc1 ∈ dev ✓）→ trirlc-0.9.15.tgz（md5 `e2ea63fd4d0731097100eec2a4072268`·413387B·build 绿零红）

## 一·全域状态同步行（§1485 形·机位断言随行·判据⑤升维形）

| 域面 | 终态 |
|---|---|
| TABLET thc CLI | **0.9.15** ✓（本机 TABLET-0BGCRCP5·nvm4w/v22.21.1·解析位 C:\nvm4w\nodejs\thc 双形+该位 --version 双读绿+smoke RC=0） |
| tcos thc CLI | **0.9.15** ✓（TOS 39.108.232.105·fleet@39.108.232.105 login 形 type -a 单路径 /opt/node22/bin/thc+该位 --version=0.9.15） |
| tcos server | b3865c1 终不变（零触 ✓·令文照守） |
| TriRLC 河源 daemon | 零触 ✓（三件=TUI CLI 面·daemon 形不在两域） |
| TriMLC 8713 | 零触 ✓ |

## 二·执行读数（0.9.14 形 1:1 照守）

- fetch sg-server 取 ad09fc1（FSD 三件：markdown 接入+dim 层级翻转+信卡头行去形）→ ff 断言（dev ⊇ ad09fc1·merge-base is-ancestor 绿）→ bump f430ff3（package.json+lock 3 行）→ build 绿（tsc 零红）→ pack 413KB → 双域 npm install -g。
- **TABLET 腿**：显式 nvm4w npm（sde-0915 正形）→ changed 141 packages·RC=0。
- **tcos 腿**：scp /tmp 中转 → sudo env PATH=/opt/node22/bin 形（§1539 同形）→ RC=0·/tmp 包残即清 ✓。

## 三·判据⑤探针读数（升维形·hostname/ssh 目标行先行）

- **TABLET**：hostname=TABLET-0BGCRCP5 → where.exe/type -a 解析位=nvm4w 唯一 → 解析位 `thc --version`=0.9.15 → 显式二进制直读=0.9.15 → `thc --help` smoke RC=0 → 槽内 package.json=0.9.15（五点全绿）。
- **tcos**：ssh 目标行 fleet@39.108.232.105 逐字 → shim symlink 14:35 新（thc→../lib/node_modules/trirlc/dist/cli/cli-thc.js）→ **fleet login 形**（bash -lc·§1539 判据形）type -a=单路径 /opt/node22/bin/thc+`thc --version`=0.9.15 → 包版本=0.9.15（login 形全绿）。
- 探针语境注记：tcos 显式直调 `/opt/node22/bin/thc --version` 报 env node 无——非 login 语境 PATH 差（探针语境非部署缺陷）·login 形为判据正形如实注记。

## 四·CEO 复测锚（候手测位·令文原文照录）

三件形上机同屏：①markdown 三形渲染 ②正文亮/元信息暗（dim 层级翻转）③身份 > 消息正文形（信卡头行去）——双域构件在役候手测。

## 五·候办

- TriRLC dev push 双腿（f430ff3 推 origin 双 pushurl+sg-server·双验 ls-remote）随本卷 commit 链。
- 影子拍 15:00 自然拍补读数（sde-0916 卷候办·顺窗补）。

## 使用依据

CTO 发版令（三件 ACCEPTED·14:33）·TriRLC ad09fc1/f430ff3·trirlc-0.9.15.tgz md5 现验·sde-0915 卷（判据⑤升维正形+nvm4w 显式形）·sde-0914 卷（执行形基线）·§1539 tcos 形。
