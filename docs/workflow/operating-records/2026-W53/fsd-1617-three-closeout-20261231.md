# FSD 0.9.22 三件毕报（fsd-1617-three·§1617 CEO 催问采·即发形）

- 时刻面：2026-12-31 午窗（UTC+8）·令源=CTO 窗令（两定形齐+技术初判可行·bump 0.9.21→0.9.22 随窗）

## 一、实现方案（三件照令）

### 件一 恢复提示文案统一（§1613 ②）

- ws 重连成功行改恢复语义形：`〔连接〕ws 已恢复（重试 N 次后·poll 兜底并存）`（旧「ws 在役」词面全摘——TT-W1 随改）——**poll 面恢复行照役不动**（pollFlowState「连接已恢复」行——两套语义统一「恢复」词面族）

### 件二 腿态分报四文案（§1613 ③·CPO 定形照录零自拟）

- **wsLegStateLine 纯函数**（四态映射全谱·白盒直测形）：ECONNREFUSED=`〔连接〕本地隧道断开（重试中·poll 兜底）`/其余（ECONNRESET·握手失败·心跳超时）=`〔连接〕ws 会话断开（重试中·poll 兜底）`/恢复两态对称=`〔连接〕本地隧道恢复（重试 N 次后·poll 兜底并存）`·`〔连接〕ws 已恢复（重试 N 次后·poll 兜底并存）`（件一词面）
- 接线：sock error 面 code 记忆（lastErrCode）→close 分报（prevWasRefused 腿态记忆→恢复对称消费）——**close 统一面零双行**（握手失败/心跳超时归会话断族·零特判·如实注）

### 件三 DEM-062 席位活动动态文案制（三面桥·零新增存储面）

- **daemon 挂点**（TriRLC acp-client.ts）：prompt 第三参 onActivity——session/update thought_chunk/tool_call 分派扩（原「机制零消费」面）——**相位转换节流内建**（prevPhase 记忆·相位变才 emit——thinking 逐 delta 零逐发=即焚面零打爆）
- **daemon 接线**（daemon.ts）：feedAndCollect prompt 挂 onActivity→emitActivity（deps.activityPost 注入缝/内建 POST /v1/council/activity fire-and-forget 即焚零阻）
- **server 事件型扩展**（TriCompany 185d271）：POST /v1/council/activity（requireCaller 鉴权同族+phase 二值校验 422+summary 80 限）→broadcastCouncil council_activity ws/SSE 双面——**零落库零审计零 journal**（「零新增存储面」照令·与 chunk 面 audit 差异=即焚正形如实注）
- **TUI 等待区简述行**（TriRLC thc-meeting-tui.ts）：council_activity 事件→activityLive Map 态→活行 \r 重绘单行（`· c-duty-cos 思考中…`/`· c-duty-cos 读文件`·灰标——activityLabel 纯函数）——**chunk 达=该席活动终清**（打字机流接管活行）·66s 生成期焦虑直治

## 二、门禁读数（三件合）

1. **文案统一断言 ✓**：TT-Yb 源级（「ws 在役」旧恢复词面全摘+pollFlowState 消费面在=poll 面照役不动+「恢复」族词面）+TT-W1 随改铸
2. **腿态分报四态断言 ✓**：TT-Ya（wsLegStateLine 全谱：down 隧道/会话·up 对称·retried 可视·零 code=close 统一面）
3. **activity 事件链断言 ✓**：CA-I1（daemon 缝透传+payload seat 面）+CA-I2（真 prompt 面**相位转换节流**——thought×2→单 emit·tool_call×2→单 emit）+WS-7（server 端点鉴权 401+422 invalid_phase+ws/SSE 双面广播收数端到端+**即焚零落库断言**）
4. **poll 链零回归+全量 ✓**：council-acp 族 **19/19**·TUI 族 **37/37**·ws 族 **7/7**——全量 TriRLC **980 面 975/5**（既有五名恒态零新增·净增四案）+TriCompany **253 面 251/2**（既有双名零新增·fade008 并行面复归绿·净增 WS-7）·双仓 tsc/build RC 0

## 三、五要素包（DEM-024）

| 要素 | TriRLC（件一②③·daemon/TUI） | TriCompany（件三 server 侧） |
|---|---|---|
| 分支 | dev | dev |
| tip | 784ca86（bump 随窗·sg-server 腿推成验真 ls-remote·GitHub 腿抖动窗续） | 185d271（sg-server 腿推成验真·GitHub 腿抖动同窗） |
| base | e4db7f1（0.9.21） | 6ddb51a 后链（§1581+§1597 三件 server 侧） |
| diffstat | 5 文件+162/-11+bump 1 文件 | 2 文件+95/-0 |
| selftest | 980 面 975/5（既有五名恒态） | 253 面 251/2（既有双名恒态） |
| journal | 本卷 fsd-1617-three | 本卷 fsd-1617-three |

## 四、技术债务标记

- **activity 相位转换节流=acp-client 内建形**（非 env 配置）——相位粒度简述（非逐字级）——逐字级活动流需求候 CPO/CEO 反馈窗
- **activity 与 chunk 活行互斥=chunk 优先形**（chunk delta 达=activity 清·activity 到=活行渲染被 chunk 流覆盖——零害如实注）
- **零审计差异如实注**：chunk 面 audit 在（0.9.19 形）·activity 面 audit 零（「零新增存储面」照令即焚正形）——治理面候 CTO 知会
- GitHub 腿抖动窗续（sg 主腿全验真——断连挂账照守）

## 五、候令面

- CTO 门审（0.9.22 三件+门禁读数如上）·推装 TABLET 位=窗令二段候毕报随令·CEO 复测锚（恢复文案统一+腿态四态分报+66s 生成期活动简述可视）
