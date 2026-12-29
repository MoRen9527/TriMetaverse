# SDE-098 · council-acp daemon 河源部署毕报+@cos 链终验（§1514 关键路径第一环）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/sde-098-council-acp-deploy-rhy.md
- syncMode: 落盘即档（operating-record）
- lastSyncedAt: 2026-12-29T14:16:57Z（北京 22:16:58，date 现查）
- 席位: SDE（小布）·令源: CTO 排程面令（council-acp daemon 河源部署位·@cos 链终段）+ env 七键清单（FSD 供给）
- 毕报形: BOD 直达形照 §1520 + CTO 随转

## 一、部署读数（河源 R-HY=8.155.54.79·hostname iZf8ziw57ydktu77fsld9yZ）

| 件 | 现态 | 证据 |
|---|---|---|
| TriRLC 树 | git 顶=edc3a79（council-acp 客户端守护件） | git log 河源实读 |
| build 产物 | dist/council-acp/{main,daemon,acp-client}.js 三件全在 | ls 河源实读 |
| systemd unit | council-acp-{cos,coo}.service + council-acp-tunnel.service 三件在役 | ls /etc/systemd/system |
| daemon 进程 | pid 245507（cos）/245508（coo）双活，22:06 起（main.ts 薄壳代补后 restart） | ps aux 河源实读 |
| env 注入 | council-acp-{cos,coo}.env 双件 600 fleet（裸 KEY=VALUE 双兼容形·值面零出卷） | ls -la 权限面 |
| 隧道 | 8721→TOS 8708（fleet@39.108.232.105 ssh -N -L） | unit 文件面 |
| 连接 | 连接成（c-duty-cos→r-duty-cos·session=19a3a45e-c078-4693-923b-223cceeac60f）22:06:47 | journalctl 实锚 |

## 二、@cos 链终验读数（关键路径第一环=通）

**B 案探针全链 7 步验通**（CV-20261229-127c → CV-20261229-b20f）：

1. 探针信入库（from=ceo to=c-duty-cos·200）✓
2. daemon 拍拉 GET 拉取（journal「拉 28·喂 1·回 1」22:15:49）✓
3. filterFeedView 过（from=ceo ∈ knownSeats）✓
4. 喂 DSH acp session（r-duty-cos）✓
5. DSH 应答 ✓
6. 回收 POST 进房（from=c-duty-cos to=room kind=chat）✓
7. messages 面可读 ✓

**应答信 b20f 三断言自证**：「c-duty-cos 在线，已收到并看到本条 council 探针信；会话工作目录为 /srv/fleet/dsh-locked-0.3.0-rc.4」——在线 ✓/看到 council 信 ✓/cwd=dsh-locked-0.3.0-rc.4（与 env TCOS_COUNCIL_ACP_DSH_CWD 一致）✓。

**首拍读数**：22:06:54「拉 20·喂 6·回 6」——六封历史测试信（你们好×3/在么/你好/你两好）全喂全应，subject 面 re: 前缀逐封印证。

## 三、缺陷如实（两项·候 FSD/CTO 面）

### 缺陷① m-cos 名录缺口（563b 零应答根因·已定谳）

- filterFeedView 白名单简形（dist acp-client.js L43）：`(to==='room'||to===caller) && knownSeats.has(from)`——knownSeats={room, ceo, callerSeat, 绑定席}。
- **m-cos/m-cto 等 TOS 席名不在册**→563b 点名信（from=m-cos）被滤零喂零应答（dist L61 注释自认「简形非正形·council 缺省名录正形」）。
- 部署面绕行已验：B 案（from=ceo 形信）全链通。**码面扩名录（TOS 全席 caller 名录）=候 FSD/CTO 裁**。
- 影响：非 ceo 形信源的点名/派信对 c-duty 席当前零通路（含 m-cos 转达链信）。

### 缺陷② server refs 不透传（回信 reply_to=None）

- daemon 回收 POST 带 refs.reply_to=原 msg_id，但 council messages 面回信 refs.reply_to 全读 None——server POST /v1/council/messages refs 存储面缺。
- 影响：应答信与原信关联断（线程面零 reply_to）；候 FSD server 侧补。

## 四、错机考古自领（D-24 机位断言教训·零副作用）

排查 563b 零应答时第一轮考古误在 TOS（fleet@39.108.232.105，hostname=tcos）展开（unit 零/进程零/产物零→误判「部署被清场」）——**部署位实为河源 R-HY（8.155.54.79）**，全部件在役。TOS 面考古全程纯读零改零副作用；正形自领：**机位断言先做 hostname/ssh 目标行逐字断言再展开考古**（D-24「命令目标行禁锚输出内容」同族·对象断言三问先做）。

## 五、部署余项（候后续）

- ~~main.ts 薄壳（河源侧铸·候 FSD 复认+commit 推 sg-server——D-30 先源后部补笔）~~ **已销（CTO 2026-12-29 裁认·修正注记）**：CTO 三裁收讫（终验通认收+缺陷①②采=0.9.13 并件+main.ts 代补认照 87cfbd1 先例形）——SDE 补笔毕：本机 TriRLC 树铸 src/council-acp/main.ts（仓探零红冒烟过）→ commit 3d8416e → 推 sg-server 顶对表绿（edc3a79..3d8416e）。FSD 复认候照守。
- TriRLC local-runtime 族 TS2307（daemon 零涉·债候 FSD）。
- 缺陷①②码面修正=FSD 两件施工形（CTO 派工随发·0.9.13 线）——SDE 面复验位=发版后真链路读数（m-cos 形信喂入读数+refs 关联面读数）。

## 使用依据

- CTO 排程面令（部署位=河源+毕报 BOD 直达形照 §1520）+ env 七键清单（FSD 供给·真源=src/council-acp/daemon.ts resolveCouncilAcpConfig）。
- TriRLC edc3a79（daemon.ts poll 主体/filterFeedView 实读=dist acp-client.js L43/L61）。
- 河源 journalctl 拍读数实锚（22:06:47/22:06:54/22:15:49 三读数）。
- TOS council messages 面实读（limit 100/30 两读·六回信+b20f 应答信）。
