# FSD 0.9.21 两件毕报（fsd-1606-twoway·§1606 CEO 催问采·即发形）

- 时刻面：2026-12-31 上午窗（UTC+8）·令源=CTO 窗令（两件施工·bump 0.9.20→0.9.21 随窗·推装 TABLET 位候令）

## 一、实现方案（两件照令）

### 件① TUI 状态行模式指示（三态可视·CEO 自判态直解）

- **connectionLabel 纯函数**（TriRLC thc-meeting-tui.ts export·白盒直测形）：ws 在役=`〔ws〕`·断线重试中=`〔ws 断线重试 N·poll 兜底〕`·poll 兜底=`〔poll Ns〕`（间隔值可视·零硬编码随 pollMs 实值）
- 首绘状态行扩形（「〔消息流〕poll 5s·/list 刷新」→「〔消息流〕〔态标注〕·/list 刷新」）——pollFlowState 族邻接·现有提示行区复用照令
- **态转换系统行**（零逐拍刷屏·态变才打）：握手成=`〔连接〕ws 在役（直连级即时感·poll 兜底并存照役）`·断线=`〔连接〕ws 断线——重试 N（poll 兜底照役·指数退避）`（灰标+rl.prompt() 照 0.9.13 件三形·原「〔ws〕订阅通道开」行升级）
- tuiWsState/tuiWsRetryCount 态变量（首绘消费·ws 段写入·初值 off=首绘 poll 兜底标注真态）

### 件② 缺省语义翻转（呈现层行为零数据语义变化）

- **resolveTuiWsUrl 纯函数**（env 显式恒覆盖三律照守）：零配(undefined)=缺省 `ws://127.0.0.1:8708` 主链（握手失败/断线→poll 兜底指数退避 L337 照守——降级路径完备零功能损失·技术面已勘 §1604 毕报）·显式空串=强制 poll（关 ws 面·单调）·显式 URL=恒覆盖
- ws 段消费面翻（`process.env.?? ''`→resolveTuiWsUrl 正形）+L114 降级文案随翻（缺省主链指引词面）
- CPO 体验会签轻面并行（异议窗=施工窗内·毕报随达候异议——零异议即定形）

## 二、门禁读数（两件合）

1. **状态行三态断言 ✓**：TT-Xb（connected/reconnecting+计数/off 三态渲染形全谱+间隔值实值+三态互斥全覆盖）
2. **缺省翻转四断言 ✓**：TT-Xa（零配→缺省主链/显式空串=强制 poll/显式 URL 恒覆盖/带路径 URL 照守）
3. **poll 链零回归 ✓**：TUI 族 **35/35**（TT-D1 pollMessages 在面绿·TT-W1 随翻改铸·TT-W2b 随翻同步——旧零配词面退役+旧「ws 二期候窗」摘守恒在）·全量 **976 面 971/5**（既有族五名恒态零新增·净增 TT-X 两案）·tsc RC 0
4. **既有失败逐族归因**：TriRLC 五名恒态同源（env 回退/postHeartbeat/init-sync/project-registry/P0 通道端到端——候令态在录族零新增）

## 三、五要素包（DEM-024）

| 要素 | TriRLC（单域） |
|---|---|
| 分支 | dev |
| tip | e4db7f1（bump commit·origin GitHub+47.245 pushurl+sg-server **三腿全成验真**——断连窗解封读数） |
| base | 403250f（§1597） |
| diffstat | feat 2 文件+64/-14+bump 1 文件+1/-1 |
| selftest | 976 面 971/5（既有五名恒态零新增） |
| journal | 本卷 fsd-1606-twoway |

- **bump 域判读**：TriRLC 单域 0.9.20→0.9.21（现势勘定=0.9.20 已在座并行线铸面·本窗单步跳变零空窗——毕报如实注）·随窗铸照令（feat+bump 独立 commit 照 6682ae4 先例形）
- **推装 TABLET 位**=SDE 面候令（0.9.21 dist 构件=e4db7f1）

## 四、技术债务标记

- **态转换行噪声面**：断连抖动高频场景=每断/每连各一行（态变才打零逐拍——但抖动频繁时行多）——候 CEO 复测读数（抖动节流候选窗）
- **wsState 初值 connecting 归重试族**：首绘至握手成窗口=「poll 兜底」标注（真态如实——首绘态转换行补示在役）
- CPO 会签异议窗=施工窗内（本卷随达·零异议即定形候 CTO 记档）

## 五、候令面

- CTO 门审（0.9.21 两件+门禁读数如上）·SDE 推装 TABLET 位随令·CEO 复测双锚（状态行三态直解+缺省翻转延迟感观）+收口随窗毕报
