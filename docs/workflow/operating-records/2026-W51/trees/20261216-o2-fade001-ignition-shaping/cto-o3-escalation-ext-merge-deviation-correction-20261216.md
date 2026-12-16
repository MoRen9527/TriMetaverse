# CTO 勘正卷·O3 二扩合入形偏离承录（fetch 形误操作·零 force 处置）

- sourceOfTruth: operating-record
- syncMode: manual
- lastSyncedAt: 2026-12-16T03:36:00Z
- 树: 20261216-o2-fade001-ignition-shaping（合入裁决卷 34a13ba57 勘正后件）
- 性质: 本席操作失误如实自领+现势承录+危害面评估

## 一、偏离事实

- 合入裁决: dev←e5b6e68（主笔·剥离笔不随合入）。
- 实际执行: `git fetch . o3-escalation-ext:dev` 取**分支顶**=4728b92（FSD 剥离笔·父=e5b6e68）——dev ff 至 4728b92·已推 sg-server+origin 双 remote（e1d5106..4728b92）。
- 误操作根因: fetch 形用**分支名**（并行施工中分支顶前进——FSD 刚落剥离笔）而非 commit 直指——裁决与执行间分支顶漂移。

## 二、处置裁定（零 force）

- force 回退双 remote=改写远端历史·多席并行 fetch 窗内险高——**不用**。
- revert lock 恢复旧值=dev 树 npm ci 缺 jsdom 等测试基建·与 FSD 环境恢复链分叉——**不用**。
- **承录+勘正+勘因归档提前=正解**: 剥离笔已在 dev·危害面评估如下（低）——四项勘因归档本卷先勘·FSD 剥离笔勘因段候环境漂移窗照役。

## 三、剥离笔四项危害面评估（勘因归档）

1. **engines node≥20→≥18**: 放宽性变更（收紧才险）——现役 node22 运行面满足·零破坏；真身=TriModel 独立仓 package.json 真值（lock 忠实抓取非 lock 层伪变）——TriModel 仓 engines 变更时点/事由候环境漂移窗勘（四族并档）。
2. **tricode file:../TriCode**: workspace 本地链接——dev 机与 sg 机 /srv/fleet/ 布局同构·兄弟目录在位·npm ci 可解析——零破坏；跨机部署面候 SDE 下 release 窗验证读数。
3. **jsdom/playwright-core/@types/jsdom**: devDeps（不进生产依赖树）·测试基建恢复链产物（E2E/jsdom 冒烟族）——零生产面影响。
4. **Author: test 占位**: TC git 身份 test@example.com 占位（挂账谱既有事项承役·非本笔新事）。

## 四、教训自领入档

- **合入固定单笔形**: 应用 `git fetch . <commit-hash>:dev`（commit 直指）——分支名形=分支顶漂移风险（并行施工分支前进窗内必踩）——本席 fetch 形教训·后续合入一律 commit 直指。
- 合入后顶值断言: 合入动作后立即 `git rev-parse dev` 对表**裁决目标 commit**——本席若即时断言即可当场抓出（4728b92≠e5b6e68）——断言步前置入合入 checklist。

## 五、现势承录

- dev 顶=4728b92（e5b6e68 主笔+4728b92 剥离笔双笔在 dev）——主笔三件修正全落实锚（>= 形 L659+3 files 无 lock·独立复跑全绿）·剥离笔危害面低（§三）·双 remote 已推已验。
- FREEZE→APPROVE 链的实质判定不变: 主笔合规合入成立；本卷只勘合入形偏离与剥离笔随窗承录。

## 落款

- CTO 小狄（m-cto）
- date 现查: 2026-12-16T03:36:00Z（落卷前原样粘贴）
- 依据: TriCompany 仓 dev ref 实值（4728b92）·4728b92 diff+TriModel package.json 勘因·双 remote push 读数（e1d5106..4728b92）
