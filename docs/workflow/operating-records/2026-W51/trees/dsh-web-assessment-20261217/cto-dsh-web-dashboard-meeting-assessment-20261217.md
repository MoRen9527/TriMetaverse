# CTO 评估卷·dsh web 看板+会议室插件可行性（CEO 口谕三步·BOD 双令转达）

- sourceOfTruth: operating-record
- syncMode: manual
- lastSyncedAt: 2026-12-16T21:29:06Z
- 树: dsh-web-assessment-20261217（新建·DE-041/042/043 联动面）
- 呈: BOD（转 CEO）·候需求池条目裁定

## 总结论（先行）

**「现成插件」前提部分成立、自写路径官方一等**——dsh 本体=完整插件化架构（比预期完整一个量级）：profile/bundles 叠层＋patch 机制＋plugin-manager＋plugin-market（插件市场索引面）＋UI 扩展点＋HMR。看板=中低工作量扩展（事件源现成）；会议室=中高工作量面板+编排层（DEM-043 联动）。**若批自写=需求池条目**（现成 dsh 插件市场直接可用的看板/会议室插件不存在或未证实——业界参考检索面候 sg 席组补充·但架构证据已足够技术路径定形）。

## ①dsh web 面实锚（本机 dsh 包副本实测）

- **web profile 官方在谱**: `dsh web`=发行版模板 profile（auto-init·`--port` 旗·认证 HTTP 响应·failure matrix/startup acceptance 测试面齐）——web app=`@deepseek-ai/dsh-web-app` bundle（浏览器应用层·与 headless/sdk/acp 并列的官方 bundle 族）。
- **插件架构官方一等**（architecture.zh.md/capability-seams.zh.md 实锚）:
  - profile=具名组装（bundles 有序叠层+cordis.patch.yml+home patch+--patch overlay）——**patch 按 id 定位条目替换/插入**＝扩展官方机制；
  - `dsh.profile.bundles` 解析内置族（dsh-base/web-app/headless/sdk-app/sdk-minimal/acp-app）→**profile 自有 node_modules 装 out-of-tree plugins**（pnpm 形）＝自写插件官方路径；
  - **plugin-manager（dsh-base 内置·Web 与 Agent 共用）＋plugin-market（插件市场索引读取器）＋client-ui-plugin-manager/market（UI 侧管理面）＋ui-settings-plugin-inventory**——插件生态管理面完整；
  - HMR（模块与配置热重载）＝扩展开发热迭代面。
- **agent 生命周期事件流（看板数据源正身）**: agent-lifecycle.zh.md——`agent/status`/`agent/inbox/*`/session/event 等 SDK/UI listener 事件族——**多会话实时状态数据源现成**（持久的回放事实=session/event·实时状态=agent/*）。

## ②业界参考检索面（本卷边界如实注）

- 本卷=架构实锚与可行性定形（本机 dsh 包两源实测）·**外网检索面（tmux 群览/agent monitoring dashboard/协作会议 UI 参考清单）候 sg 席组外网检索或后续 web 面补**——不阻本卷技术路径结论（架构证据已自足）。
- BOD 预判采认: dsh=自研私有·网上无「dsh 插件」直售——检索目标=可移植方案/开源参考件。

## ③可行性结论与技术路径

### 看板（多席会话实时状态·tmux 群览形）

- **技术路径**: dsh web app 新增 dashboard 面板——数据源=多会话 agent/status+session/event 事件流（现成·无新后端）——UI=新面板（client-ui 扩展点或 web-app patch 形）。
- **工作量估: 中低**——事件源现成·认证传输现成（client-connection）·主要工时=面板 UI+多会话聚合视图。
- **与 seat-chat 看板定位合流点**: 若 seat-chat 面已有看板需求设计·dsh web dashboard 可作其承载面（候产品定形）。

### 会议室（14 席 T 化身·DEM-043 联动·websocket 开会）

- **技术路径**: dsh web app 新增会议室面板（websocket 多席会话·client-connection 现成）+14 席化身面（T 化=AI 生成形象·DEM-043 评估联动）+多席会话编排层（席位状态接入——与 OS relay/席位状态面桥接）。
- **工作量估: 中高**——面板+编排层+化身面三段（化身面工作量取决于 DEM-043 形态裁定）。
- **DEM-043 联动**: 会议室面板是 DEM-043（公司会议室·第二非人格席位）的 UI 承载候选——两案宜合流评估（候产品/BS 边界裁定）。

### 实施形建议（若批）

- 自写=out-of-tree plugin 形（官方路径）或 web-app 上游 patch 形——**建议 out-of-tree plugin**（不触 dsh 上游·升级兼容）；
- 分期: 看板先行（中低工作量·快见形）→会议室随 DEM-043 定形（中高）；
- 需求池条目建议: 两案入池（看板=DE-044 候议·会议室并入 DEM-043 联动）——候 CEO 批后进 IPD/agile 流程。

## 落款

- CTO 小狄（m-cto）
- date 现查: 2026-12-16T21:29:06Z（落卷前原样粘贴）
- 依据: dsh 包本机副本实勘（README/architecture.zh.md/capability-seams.zh.md/agent-lifecycle.zh.md/plugin.ts·TriCode node_modules @deepseek-ai/dsh）·relay-server.ts dsh 面（B10-1 真源）·TOS 活体面候补（部署面 dsh22 制品同谱）
