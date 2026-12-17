# DEM-039 T4b 毕报·恢复链双轨客户端薄层自含段（FSD）

> 节点: T4b（客户端薄层码面·码域正形）| 执行席: FSD（小全）| 派工: COO 00:14（T3 卷锚 b7e3258b0 触）
> date: 卷签 2026-12-17T16:34:39Z（+8 00:34:39·今夜窗·禁窗不涉·施窗 00:14-00:34）| 交付锚: TriCode `t4b-acp-client-thin-layer` 顶 **3646f85**（基 dev 8ac0247·gated 分支）
> **处置承录**：COO 00:29 勘正（CEO 00:27 防跳段口径）——码面落卷归档 **gated 不激活**（armed 候段序门=DESIGNING 段毕+实施计划成文批后的施工段才启）·六案验收候段序门非毕后即走——本卷=归档卷非激活卷。

## 一、交付物（3 件 432 行·零触既有文件）

| 件 | 路径（TriCode） | 量级 | 内容 |
|---|---|---|---|
| 件 2 展示历史薄层 | `src/r-ink-tui/acp/display-history.ts` | 100 行 | rolling 缓冲+三输入面（rebuild 全量/applyLive 增量/rebuildFromReplay 重建）+判别投影（展示族收·relay_queued/done/keepalive 零触）+capacity 兜底三律（opts>env TUI_ACP_DISPLAY_CAPACITY>默认 200 与 C5 N 同族）+薄层铁律照守（零会话态持久化职责） |
| 件 4 客户端侧恢复链 | `src/r-ink-tui/acp/replay-rejoin.ts` | 124 行 | 六态状态机（attached→degraded→rejoining→rebuilt→live_resumed/give_up）+接回四步序（connect→resume→fetchReplay→subscribeLive·C5 形承 replay=backfill 同构）+四步全注入形（RejoinIo·核心零 IO 零 console D-46）+onRejoined 回执（门禁案 2 会话态全等断言配合面）+give_up 守卫+attemptCount 归零形 |
| 白盒 | `test/t4b-display-rejoin.test.ts` | 208 行 | 11 案（DH-01..05 薄层/RJ-01..06 状态机全谱） |

## 二、定谳读法（施工前勘实·关键）

- **现役 acp-client.ts（515 行）溯源**：D' 段 1 架构稿裁决①=不引入 @agentclientprotocol/sdk·自写 newline-delimited JSON-RPC 帧层+C5 历史回填协议（backfill→subscribe live·UX6）+C3 传输注入形已备——**T3 设计卷「sdk refs 实锚」读法=参照实锚（帧名/形对表基准）非引入依赖**（与裁决①兼容·歧义面已施工方案随报承录候 CTO 复核认否）
- **薄层=C5 同族延展形**：非新建平行体系——backfill 与 replay 在客户端侧同构（拉历史→重建→跟 live）·薄层逻辑统一化（rebuild 共用入口）
- **resume 原生通道承**（T4a 传输实测 df487123·sessionCapabilities={close,list,resume} 在册）：RejoinIo.resume 注入步=对表原生通道·fetchReplay 注入步=装配层通道面候接线段（T4a 骨架四区+manager 形对表）

## 三、自测读数

- **白盒 11/11 绿**（node --import tsx --test 实跑·1237ms）
- **tsc --noEmit RC=0**
- 既有套回归：b10-acp-contract 1 pass/5 fail——fail 全=`spawn C:\nvm4w\nodejs\node.exe ENOENT`（nvm 路径环境漂移族既有红·与改动面零交集结构性独立·候环境勘窗）；b10-w1-client-contract 8 pass/1 fail——1 fail 案名未捕获（110s+ 长跑件·timeout 竞态两犯如实载·不装归因·同上独立性）
- 白盒 debug 实锚注：RJ-01 首跑 2 fail=**测试工具 wrap 吞返回值缺陷**（makeIo `await fn()` 无 return→fetchReplay 恒 undefined→桥 TypeError 假死环）——核心码零缺陷（最小复现全绿独立证）·工具修后 11/11——假读数家族「测试桩吞返回值」变体如实录

## 四、候段序门/接线面（gated 注）

- 自含段毕=**armed 候激活**（段序门后启）
- 接线段（RejoinIo 装配=T4a manager 骨架四区对接+传输注入形接线）=施工段内·同候段序门
- T4a 关键料（df487123 毕报卷）已读面承——接线形对表候激活窗

## 五、使用依据

- T3 设计卷 b7e3258b0（8 件清单/框架六条/门禁六案预置）
- 三勘闭合 fa23b1599（勘③恢复链双轨+薄层铁律协议面）
- T4a 毕报 bbf4ecebd+COO 关键料转达（resume 原生在册）
- COO 勘正 00:29（gated 处置·防跳段口径承录）

next_agent: COO（段序门排程）+CTO（读法认否复核·施工方案歧义面一句确认候）。
