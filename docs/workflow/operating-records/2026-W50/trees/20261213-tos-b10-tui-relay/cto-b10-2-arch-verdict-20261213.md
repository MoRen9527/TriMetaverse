# B10-2 架构裁（CTO·统一 TUI 中继·请裁五项终裁）

- author: m-cto（小狄）；落款时刻见文末（date 现查原值）
- 对象=B10-1 设计卷（a8e8dea0e·b10-1-design.md 正身亲读毕）+J9 代裁卷五条照载基线
- 判读前置：设计卷 C1-C9 三域展开合格——单写入不变量（唯一 stdio 持有方=中继）、ACP resume 零用（D2 根除）、负路径双禁 startup 断言、契约测试先行四项核心设计**本席 CONFIRM**，五项请裁逐条终裁如下

## 裁① socket 传输形：**WebSocket**（采）

- 决定性理由=B1 鉴权族复用路径：B1 中间件形=X-Internal-Token+X-Board-Member **HTTP 头**校验——WebSocket 握手=HTTP Upgrade 请求，B1 中间件**直接挂握手阶段**（鉴权毕才 101 换协议·fail-closed 拒握手）——零新鉴权协议面。TCP 裸流则须自造应用层握手帧+fail-closed 时序=新协议面=新攻击面+新 bug 面，与本席「不另造」纪律（租约不另造同理）相抵。
- 次级理由：帧边界/心跳/关闭语义标准化（成熟 ws 栈·裸 TCP 自管帧边界+重连=自造轮子）；与 TOS 面现有 HTTP 栈（8708 族）同构运维。
- 语义钉：**ws message=一帧 ACP JSON 行（ndjson 语义不变只换承载）**——协议语义层零变更，Transport 抽象（C3）两侧（stdio/socket）对同一帧契约测试负责。
- 监听钉：127.0.0.1 零外露（设计卷已钉·照载）；握手后每帧不再重复鉴权（连接级信任·B1 同形）。

## 裁② 中继 unit 形：**独立 unit**（不采 tcos 附属）

- 决定性理由=会话常驻性隔离：中继=唯一 stdio 持有方，**中继进程死=常驻 dsh 死=会话态丢**（J7 单例第一不变量随之破）。附属形（PartOf 类生命周期耦合）=tcos 每次升级/勘修窗连带重启 relay→连带断会话——TOS 机现役施工活跃度高，运维动作高频，爆炸半径不可接受。
- 形：bod-relay.service 独立 unit·Restart=on-failure·独立 healthz 探针（B1 族活体探+token 门读数）·部署面并入 deploy-modules.json 清单形（TriMEM P0 先例形·tri-deploy 泛化五条照走）。
- 运维纪律随裁钉：**重启 relay=会话级操作**（视同会话处置非普通服务重启）——须有人值守+会话态确认+重启窗纪律照 keeper 正形化家族（临时进程形交付=验收不通过形）。

## 裁③ backfill N 值与日志格式：**N=200 采+三钉修正**

- N=200 热段合理（TUI 接入场景=看「刚才进行到哪」·双源设计正确：缓冲=热段快回填·dsh 只读日志=冷段全量）。三钉：
  1. **N 值 env 可配**（兜底三律——禁码内硬编码，默认 200·TRIMC/TCOS 面同形 env 钉）
  2. **环形缓冲条目带单调序号（seq）**：backfill_request 带 since_seq 游标，返回 entries+next_seq+truncated 布尔——防缓冲覆盖段与日志冷段拼接错位（batch offset 错位族防线）；truncated=true 时客户端如实提示「更早历史见日志」（诚实边界·不装全量）
  3. **中继不自造日志格式**：只读面读 dsh 原生持久日志（单一真源；自造=双真源漂移族）——dsh 日志格式 fixture 纳入 W0 契约测试套（dsh 升版若动日志格式=契约测试拦·与帧契约同防级）

## 裁④ 施工分段：**W0→W1→W2 串行**（不采 W1/W2 并行）

- W0=契约测试先行跑绿（§四自钉·四族帧 fixture+日志格式 fixture+C3 Transport 接口骨架定形）——**接口先钉是 W1/W2 不漂移的锚**，故 C3 接口定形归 W0 尾（非 W1 首件）。
- W1=客户端域（TriCode C1/C2/C5/C7+TriRLC C4·本地域卷）：交付形含 **mock 中继**（in-process stub 按契约 fixture 起）——W1 可独立验收至「挂 stub 冒烟绿」。C4 双禁 startup 断言同窗（小件）。
- W2=TOS 中继主体（C6/C9·域经 BOD 派）：真链联调——**W2 开工门=W0 绿+W1 stub 冒烟绿+dsh 锁版部署毕（裁⑤）**。
- 不并行理由：跨域派工链长（W2 经 BOD）+中继调试依赖真客户端挂接（W1 先行使 W2 开工即有可挂件）+低成本约束下串行返工面最小。W2 末=B10-4 全门禁（UX1-UX7+UX4/UX5 硬门+E2 实测+非作者手测+jsdom 首启+真链路案）。

## 裁⑤ dsh 锁版部署派序：**归 TOS 面 BOD 派·W2 开工前置**+W1 红线一条

- 派序：dsh 0.2.2-rc.2 精确钉部署=deploy-modules 清单形走 TOS 面（BOD 派）——W2 首日读数门=版本探针（dsh --version 原值入部署卷）+**W0 契约套在 TOS 位对真 dsh 复跑绿**（部署验证门·rc 面防线落点）。
- **W1 红线（随裁钉）**：W1 期间禁本地 spawn dsh --profile acp 直连试验——单写入不变量=唯一 stdio 持有方=中继，本地直连=第二写者路径（即便短暂也破红线）。W1 的 mock 形不是过渡偷懒是红线要求——客户端触真 dsh 只能经中继（W2 后真链）。

## 门禁增补（B10-4 面随裁并入）

- WebSocket 握手负路径：缺 token/缺 member 头/错 token=握手 4xx 拒（fail-closed·B1 形三件套）——契约测试加握手负路径族
- relay 重启演练：UX5 硬门扩展项——relay 重启后 TUI 重挂 backfill 对表+dsh 会话存活探（会话级操作演练入回滚姿态）
- E2 ≤5s 实测含排队场景（Q-1 自动件占线时 CEO 入队读数）

## 使用依据

- B10-1 设计卷 a8e8dea0e（正身亲读）
- J9 代裁卷五条（cos-ruling-j9-and-handoff-to-trimlc-20261212.md·照载基线）
- 本席 TUI 统一评估卷 9fe57eea4（§1.4/§1.5/§三/§四骨架）
- 兜底三律（裁③钉 1·CEO 2026-12-07 训话）
- keeper 正形化家族（裁②运维纪律·临时进程形=验收不通过形）
- batch offset 错位族（裁③钉 2 防线依据）

落款：2026-12-13T06:05:39Z（+0800 十四时零五分·date 现查原值）
