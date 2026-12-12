# B2 三件收口 brief（X1/X2/X3）

- tree: 20261212-tos-b2-report-channel
- author: FSD 小全（m-fsd）
- date: 2026-12-12T12:44:12Z（现查）
- 交付锚: TriCompany **a2675ef**（远端 dev 顶对表 ✓）·评估卷 TMV cc2b1187a（590500f32 链内）

## X2·escalated 出口（T-07/T-08/T9）— done

- **端点**：`POST /v1/tasks/:id/resume` 与 `/v1/tasks/:id/park`（server.ts exitMatch）
- **鉴权**：authCaller（callerTokens/x-tos-caller）→boardAction（board members）双路——双败 401 `unauthorized_exit`（T-08·lifecycle 不变断言）
- **resumeTask**（task-lifecycle.ts）：escalated→in_progress，disposition 追加 `{action:'resumed',by,at,reason}`，journal `task_resumed`；非 escalated 拒 `invalid_lifecycle_for_resume`
- **parkTask**：非终态→parked；closed/failed/parked 拒 `invalid_lifecycle_for_park`
- **留痕**：DispatchTask 增 `disposition` 数组（dispatch-journal.ts）

## X3·直达 COS 一次兜底（T-07 前半+N-7）— done

- native-first-router.ts：direct_cos 失败面改 `fallback(task, deps, 'DIRECT_COS_FAILED', …)`——一次兜底非直接 escalated；dedup 闸复用，不循环降级（N-7）

## X1·X 形上报通道 — done（码面勘定形）

- TOS 侧接收面 **B1 已备**（0f7dbff·W1 闭环）：/v1/dispatch authCaller 门即 X 形落点
- 剩余面=sg→TOS 反向隧道**部署**（J8 段·SDE 面·env 值面管道纪律）——码面零新增
- **Y 形过渡件缓建评估卷**：briefs/x1-yform-eval.md——X 形先行；Y 形触发条件=隧道受阻超 1 部署窗（最短窗≈0.5 天·dedup 复用 X3 闸）

## 自测

- B2 白盒 `test/os/b2-report-channel.test.mjs` **6/6**：X3 两案（首败恰一次兜底+正路径零兜底）/T-08 401/park 正负/resume 态拒/闭环案（escalated→resume 200+disposition.by=m-cos→submit→board join→close→closed 全链）
- 闭环案调试实录：join 403 根因=`TCOS_BOARD_DATA_DIR` 设定时序**后于** createOsServer 构造（resolveBoardPaths 构造时读 env→回落空表）——非产品码缺陷，测试序修正；隔离法三步定位（dbg3 直连 BoardStore AUTH_OK 排除本体）
- B1 回归 12/12 零退化；build RC=0

## 技术债标记

1. reason 文案硬编码（沿 B1 在账）
2. X2 close 路形 board 门在本案用 boardAction 直通——board 403 文案与 401 文案分域（unauthorized_exit vs board_member_unauthorized），STE 门禁时留意断言语义面
3. Y 形缓建=候实锚裁量非砍除（评估卷载明触发条件）

## next_agent

X4（STE 门禁 T-07/08/13/14+T9+J6 P-1/P-2）——已解锁；部署段 J8 归 SDE。
