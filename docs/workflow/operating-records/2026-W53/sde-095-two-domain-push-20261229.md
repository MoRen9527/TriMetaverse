# SDE 部署卷八·0.9.5 两域推装（判②过渡形滤扩·双轨裁第一轨）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-095-two-domain-push-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T08:43:01Z（16:43:01+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 发版令（0.9.5 小件 ACCEPTED·全量 922=917/5 独立复跑·判②过渡形即发）
- **构件**: TriRLC bump `520f707`（0.9.5）→ trirlc-0.9.5.tgz（md5 `3aaed3a6a9a6a475640dfad5652a56e3`·build 清零）·TriCompany `c624e749`

## 一·两域四面

TABLET CLI/TUI=0.9.5 ✓（渲染事件流形照役）；tcos server=c624e749（ff·BUILD_RC=0·active）；tcos CLI=0.9.5 ✓——TriMLC 8713 零触 ✓

## 二·判据②复验读数

- **大写 SMOKE 字面=0**（尾段 20 事件抽读）——【SMOKE TEST】标题字面滤达成·4608/ffe8 两件消面实锚 ✓
- **如实注（裁外残余）**：小写「smoke」语汇 3 件在面（b077/d7f9/b756「beta-leg smoke 真通道…」标题·信正文语汇非【SMOKE TEST】字面·裁形不覆盖）——候终形归档消面（迁移表勘正窗 closed 归档·smoke-deadseat 死信席族·COS §1440③ 对表件）
- 判据②照裁字面形=达成；CEO 复测锚=0.9.5 终态视觉面

## 三·双轨裁形对照（CTO 判②裁）

- 过渡形（本发=0.9.5）=标题字面滤（【SMOKE TEST】）——存量 kind 缺标注件立即消面唯一形
- 终形（候窗）=存量件 closed 归档（迁移表勘正四护栏窗+CFO 键发毕）——closed 滤承接·归档后标题扫描零命中自然退化·两形并存零冲突

## 四·使用依据

CTO 判②双轨裁（0.9.5 即发节拍 §1459）·CTO 发版令（小件 ACCEPTED·全量 922）·0.9.3/0.9.4 链形先例（bump→worktree 子包 build→pack→TABLET 冒烟→TOS 双面→毕报）

## 五·勘验修正附段（§1483·多实例命中差实锚）

- **BOD 双探矛盾根因**：fleet login PATH 首位=/home/fleet/.npm-global/bin（旧时代 npm prefix shim 残层·0.9.2 形）先于 /opt/node22/bin（0.9.5 位·root 形三连同位）——毕报验锚形=sudo env PATH=/opt/node22（施工语境 PATH 注入）≠CEO/BOD 使用路径（fleet login 语境）——**「构建绿≠运行时通」家族新变体认领**
- **修正**：.npm-global 残层 mv 退役（thc.bak-retired-092-20261229 形可回滚）→ fleet PATH 次位 /opt/node22/bin 命中——BOD 形复验=0.9.5 ✓
- **判据⑤复验（CTO 预写 login 语境双读探针）**：type -a=单路径（多实例清毕零并存）+version=0.9.5+supreme 形 2 ✓——login 语境命中绿断言达成
- **教训沉淀**（候窗）：推装毕验锚=消费面实际调用形探针（login 语境 type -a+版本双读）自此为标准形——施工语境 PATH 注入读数=如实标注「施工语境」非消费面
