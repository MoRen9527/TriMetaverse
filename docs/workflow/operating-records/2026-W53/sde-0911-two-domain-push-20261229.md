# SDE 部署卷十四·0.9.11 两域推装（§1512 双区重复消除·sg-server 主腿形）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-0911-two-domain-push-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T13:19:25Z（date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 发版令重发（原令 20:51 出·我面断信未达——COS 转述+重发双锚·承接回执 D-15 形）+COS ③即执行授权
- **构件**: TriRLC bump `36e5630`（0.9.11·基=d3915ea sg-server 主腿）→ trirlc-0.9.11.tgz（md5 `481e07381d83207371c2ead48e30ac7f`·build 清零）·§1512 合一区重构+seen 全局单集

## 一·全域状态同步行（§1485 形）

TABLET thc CLI=0.9.11 ✓（type -a 单路径）；tcos thc CLI=0.9.11 ✓（fleet login 单路径 /opt/node22）；tcos server=b3865c17 终（零涉不变）；TriMLC 8713 零触 ✓

## 二·双区重复消除实锚

尾段 20 事件 uniq=每 msg_id 单现零重复（CEO 手测信 3636/195b/089a 各×1）+发信零误标 ✓（ceo/m-cos 逐位·0.9.10 五视觉面并验照守）

## 三·CEO 手测信实锚知会

尾段现 CEO 对 c-duty-cos 两信（04ca 你好 21:12/3636 在么 20:40·接位链在测）——c-duty-cos 席=DSH acp 被连待命（零应答实锚）——接位连接面=TCOS 侧 c-board 客户端连席形（五问在库候连·链通后应答随达）

## 四·断信勘正自领录

0.9.11 首勘「双仓零 commit」=origin 断腿假读数（GitHub 间歇滞留旧顶）——fetch 主腿=sg-server 照 CTO 判读修正自领·构件源 sg 真值形照守（D-30 适配）

## 五·使用依据

CTO 发版令重发（承接回执 D-15 零静默形）·COS 回执环弱点条款（回执到=链通）·§1485 消费面探针+域标注条款·§1498 全域状态同步行形
