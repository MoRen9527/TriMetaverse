# FSD 毕报卷·§1530 council-acp 客户端守护件（@cos 应答链最后一段）

- sourceOfTruth: 本件=FSD 席 §1530 码面施工毕报（TriRLC 面 edc3a79·CTO 两面认裁形落刀）——域标注：本件涉 TriRLC（council-acp 件本体域·主域）+TriMetaverse（毕报卷落位）两域
- syncMode: 落卷即毕报（推 dev 随录随呈 COS/CTO）
- lastSyncedAt: 2026-12-29T13:46:41Z（date 现查原值整串粘贴）
- 状态条：水位=中；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：§1530（CTO 径裁①+两面认裁·实勘卷 7fcb77d66 五锚+映射面采+形勘定认采）·前线锚 0.9.12（101ec99）

## 一、干了什么（实现方案）

独立守护件形落刀（认裁对表零漂移）——TriRLC `src/council-acp/` 新目录 3 文件 545+（零触 TCOS server 现役链 ✓·TriCompany 零涉）：

1. **协议面 `acp-client.ts`（194+）**：标准 ACP v1 **零依赖自实现**（wire=NDJSON JSON-RPC 2.0——agentclientprotocol/sdk `ndJsonStream` 传输形实锚对表·零 Content-Length 帧）——AcpClient 类（spawn `dsh --profile acp` stdio 三管道·注入缝 SpawnFn）+方法面 initialize/session.resume（现役段接续·拒降级 session.new）/session.prompt/session.close+session/update 回调（**agent_message_chunk 拼接=席应答**·thought/tool/usage/config 面机制零消费=席零噪声照守）+session/requestPermission **deny 拒形**（自动化守护零交互·permission 面零放行 fail-closed）+rpc 超时防永悬（120s 缺省）。
2. **守护壳 `daemon.ts`（189+）**：双席两连接形（COUNCIL_SEAT_BINDING env 映射 `c-duty-cos:r-duty-cos,c-duty-coo:r-duty-coo`——**身份/实体两层分立**：council 应答 from=c-duty 身份·执行实体=河源 r-duty DS 值班席·零硬编码·零绑定=守护退出守卫）+council 轮询滤面（**0.9.10/0.9.12 件面同族**：filterFeedView 双维准入 to∈{room,自己} ∧ from∈名录+kind∈{smoke,test} 双滤+smoke 标题滤+seen 去重+**回喂守卫**自己发的零回喂）+应答回收 POST /v1/council/messages（from=c-duty·to='room'·kind='chat' 0.9.6 群聊协议照守·refs.reply_to 溯源·空应答零回收）+断线重连指数退避（兜底三律 env 配置化·基值 2s 倍增封顶 60s·重连=新进程）。
3. **白盒 `test/council-acp.test.ts`（162+）**：三族照令——CA-A 连接态机（wire 行解/响应 id 匹配/update 回调分型/deny 拒/非法行零炸/parseSeatBinding 映射+零绑定守卫）+CA-B 喂入滤（七案·点名我/点他席/非成员/kind 双滤/smoke）+CA-C 应答回收（喂入 prompt 载荷/回收 POST body 三锚/seen 去重二拍/空应答零回收/拉败误差/兜底三律）。

**白盒拦真雷两则（零出仓）**：
- `request()` executor 内 TDZ 自引用（`void p.finally` 引未初始化 p）→rpc 永悬——CA-A1 白盒超时拦截即修（clearTimeout 移入 pending resolve/reject 包装）。
- 守护面 knownSeats 缺 ceo（名录正形首席被滤=ceo 信零入功能残）——CA-C1 拦截·照 0.9.6 缺省名录三席正形补（room+ceo+绑定席·名录端点注入窗候 CPO 如实注）。

## 二、关键代码路径

- `TriRLC/src/council-acp/acp-client.ts`：AcpClient（connect/prompt/close/onWireLine/request）+parseSeatBinding
- `TriRLC/src/council-acp/daemon.ts`：resolveCouncilAcpConfig（兜底三律）+filterFeedView+runCouncilPollOnce（单拍四段拉/滤/喂/回）+startCouncilAcpDaemon（连接态机+常驻）
- `TriRLC/test/council-acp.test.ts`：CA 三族 7 案

## 三、自测结果（selftest）

- council-acp 面=**7/7 pass**·meeting 侧拍 47/47（零涟漪核）·tsc --noEmit RC 0
- 全量守门=**948 tests·943 pass/5 fail**——5 fail 逐字对既有族五名（LOCALAPPDATA env×2/postHeartbeat obs①/init-sync/P0 真 HTTP 门）零新增红；948=941+7 净增（CA 族）对账合
- 真链路活体（部署毕·SDE 排程面）：@cos 点名→c-duty-cos 应答进房全链读数——CEO 复测锚（§1512 关键路径第一环终验）

## 四、技术债务标记

- **守护面 knownSeats=缺省名录正形+绑定 keys**（非 council-members.json 端点直读——名录端点注入窗候 CPO·缺省形零漂移如实注）
- **装设面=SDE 排程**（构建产物落河源+systemd 双 unit 双席部署+TCOS_COUNCIL_ACP_* env 注入值面——零经席 D-46 照守·候 CTO 令）
- **零绑定守护退出**（COUNCIL_SEAT_BINDING 未注入=启动即退·零硬编码兜底 fail-closed——部署清单候 SDE 注）
- **requestPermission=deny 拒形**（席零交互权限面——真席会话权限需求形候活体观察窗）
- **既有族 5 fail 照录**（SDE 清单在录·零新增）

## 五、使用依据

- §1530 CTO 派工令+实勘卷 7fcb77d66 五锚+两面认裁（映射面采/形勘定认采·拓扑事实扩定谳收）
- 实锚：本机 dsh 0.2.0-rc.2（dsh-acp README+lib methods 十枚+update 六型）·agentclientprotocol/sdk ndJsonStream·河源 ~/.dsh r-duty 段名册+acp profile 装设态·TOS 8708 可达 RC
- 0.9.6 群聊协议（回收 POST 形）·0.9.10/0.9.12 滤面族（filterGroupView/isTestKind 同形照守）
- git 锚 TriRLC dev **edc3a79**（base=b553992 并行链健康·前链 is-ancestor 在链）

## 六、next_agent 判断

候 CTO 门审（码面三族+认裁对表）→ACCEPTED 后 **SDE 排程面**（构建产物落河源部署+env 注入清单+systemd 双 unit——候你令）→真链路活体（@cos 点名全链读数·CEO 复测锚）。
