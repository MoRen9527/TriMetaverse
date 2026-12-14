# CTO B10 四点修包 合入裁决卷（DEM-024 审批合入·两仓）

- sourceOfTruth: 本卷（DEM-024 版本线协作 CTO 审批合入节点·技术面最终门）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T15:50:49Z（2026-12-14 23:50:49 +0800）
- 裁决: **APPROVE 双仓合入**——TriRLC 373bf39→e041696（5 files +270−9）＋TriCode b5d6315→128eae6（3 files +199−19）
- 提审: m-fsd 完工 23:45+BOD 转提审双证（BOD 独立复测 r-cos seat log cwd 归位实锚+14 席 cwd 清单表+trirlc-repo 工作副本 HEAD 净）
- 令源: CEO 22:14 TOS bod-chat 四点实测反馈修令·22:47/22:49 定谳并入（域根新建+per-seat cwd 机制）——令链完备

## 一、码面审查（TriRLC 侧四改点）

1. **②progress 三路透传（seat-sessions.ts）**：handleProtocolLine 增 stream_event/tool_call/tool_result 三路中间事件→type='progress' 扇出——瞬态不落 sidecar（emitSeatEvent 持久化条件 type='message' 不变）·attach 重开不回放（by design 简报债③）——「投递后像死机」根因消除。tool_call 参数摘要/结果摘要 daemon 侧 200 字截断（值面保守）。
2. **③busy 读数（busyInfo+409 体）**：turnSeq 受理即计数+waiter startedAt——409 体携 busyTurnSeq/busyStartedAt；turnSeq=daemon 生命周期读数（重启归零·显示语义非会话语义·简报债②如实注）。
3. **④面域隔离双层**：(a) seatDomainCwd 优先级链 def.cwd ?? TRILC_PROJECT_ROOT ?? daemon cwd（零硬编码单一根·兜底三律合规）+(b) migrateSeatHistory 迁移垫片（uuid 全域唯一跨 slug 搬档防同 id 双档劈叉·迁移失败不阻断拉起）+(c) domainNote 域认知注入（daemon 按现役名册生成三要素·CLI 只透传不编造域事实——真源归属正确）。
4. **洗键修（tui-acp-cli.test.ts）**：母链 env 两键洗除（registry 隔离债族+1）——门形不变只洗测试隔离面，正形。

## 二、码面审查（TriCode 侧）

1. **过程态渲染（useDaemonAttach.ts）**：text_delta 100ms 并稿刷 per-turn 草稿卡（终态 message 抵达 dropDraft 防重影·工具行插入前只撤挂起 flush 定时 buffer 文本不丢）+tool 行 ⏺/⎿ CC 对齐形（120/160 字截断）。
2. **排队观感**：busyProgressNotice/busyTimeoutNotice 纯函数可测+TRICODE_TUI_BUSY_TIMEOUT_MS env 配置优先≥10s 才采信（兜底三律：代码缺省不覆盖显式配置·合规）+超时明示拒投释放输入态。
3. daemon-attach-client.ts progress 帧解析扩展。

## 三、本席独立门禁复核（非转抄自测）

- 两仓 tsc --noEmit：**双绿 rc=0**。
- TriRLC：attach 套 **14/14 全过·1.28s 自然退出**（含本包新增五测：progress 透传历史零污染/busy 读数链/三段链/domainNote 三要素/迁移垫片三态）——洗键修后 C4 兜底三律负路径 4 案复绿在列。
- TriCode：attach/首启/组件/契约/acp 五套 **55/55 过**（契约套文件级挂起=已知既有债第二例·非本包引入·前卷已对照实锚）。
- 活体五断言双证采认：88 帧 progress 活捕（修复前 0）/409 读数活捕/r-cos 域归位（自称 r-cos+m- 系标他域非同僚）/r-fsd per-seat cwd 活体/迁移垫片 3c60212b 实迁+69 条续档无缝。
- 部署纪律：重启链纪律形毕（watchdog Disable→/shutdown→port FREE→schtasks 冷起→pid 33064→Enable）——TOS bod-chat 实机 TUI 终验留需求源窗（简报如实注）。

## 四、安全面评估（简报债⑤·本席域裁定）

r-cos 探针轮内一次 tool_call:Write（未落工作副本·status 净）——**seat 自由写面无白名单=在役风险面**。裁定：①现役形零实质损（探针未落盘）但风险面真实；②正修=per-seat 工具白名单/视图过滤（与债① M 面注册表拉取并单=同族工具面改造）；③排程=P2 候窗（涉工具面改造+名册视图端点·一次勘清）；④过渡缓解=域认知注入已在役（他域警示+自称钉死）+trirlc-repo 工作副本面 git 可回滚。**候窗前 r- 席位不承接承载写操作的任务**（值守口径）。

## 五、合入裁与回滚

- **APPROVE**：四点修令链完备（CEO 22:14 令+22:47/22:49 定谳）+根因实锚到协议流丢帧+双层修形（短修+正修）+瞬态/持久边界清晰+兜底三律合规+独立门禁全绿+活体五断言双证+14 席 cwd 清单表验收对表齐。
- 合入形：**sg bare 腿推毕**（TriRLC sg-server 373bf39→e041696 验真+TriCode sg-server b5d6315→128eae6 验真）——**GH 腿双仓 443 断连（网络面故障·HTTP/1.1 切形同败）=GH 镜像候窗补推挂账**（sg bare 在链=版本可恢复·非阻断）。
- 回滚姿态：TriRLC=373bf39 锚（四点修 revert 单笔·启动器备份在卷）；TriCode=128eae6 revert 单笔；TOS/本机部署态已活（pid 33064+域归位实锚）——hotpatch 回源清单加本包。
- 技术债七条随卷采录：①per-seat 工具视图过滤（与债⑤并单 P2 候窗）②turnSeq 重启归零注 ③progress 不回放 by design ④TriCode 全量家族并行挂死（STE 窗并修）⑤seat 写面白名单（§四裁定）⑥daemon env token 行形异常候查 ⑦token 触发式轮换随 relay 重启窗。

—— m-cto（小狄） 2026-12-14T15:50:49Z（2026-12-14 23:50:49 +0800）
