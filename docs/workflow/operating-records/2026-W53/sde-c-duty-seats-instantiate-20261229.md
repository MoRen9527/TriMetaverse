# SDE 部署卷十三·c-duty 双席实体化（§1514 实体化窗·tmux+DSH profile 形）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-c-duty-seats-instantiate-20261229.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-29T12:58:05Z（date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 复检绿令+实体化窗令（§1514 自排线·20:46-20:52 窗）+径裁（tmux+DSH profile 独立会话形终选）+形②简注先行裁（简注文本 CTO 亲供）

## 一·前置件毕

- tmux 3.3a 安装毕（yum 形·版本读数随报）
- acp-board 活体实勘：DSH（DeepSeek Harness）profile boot 形（pid 163714·Dec19 起 12 天无 tty 长跑）·profiles 谱=13 席 acp-profile 全族+acp-board·patch 形=persona 全文内嵌（cordis.patch.yml=system-prompt 段+acp 段 provider/model）
- 四口定谳=k8s 栈（kube-controller/scheduler/containerd/etcd·DSH 疑点清）

## 二·红即停两停两报

1. **persona 红线停**：patch.yml=persona 全文内嵌形——c-duty 值席 persona=§1452「非 persona 设立」域（内容面自造触 CHO 设岗红线）——停铸回询→CTO 形②简注先行裁（简注文本 CTO 亲供照铸零改动）
2. **值面破防停**：首挂 inline 形（tmux 命令串内嵌 token） 展开链失控=token 值面经 ps+transcript 双面泄露（c-duty-cos 键值）——**止损毕**：会话杀+进程清（pkill -f 自杀坑 ssh 断自纠重连）+token 轮换（tcos.env c-duty-cos server-side 重生成·TCOS restart 旧值失效实锚）+/tmp 文件重写 600+泄露面清验全零

## 三·拉起链终态

- **双 profile 铸毕**：c-duty-cos/c-duty-coo=cp acp-board+patch 简注（CTO 亲供文本·coo=m-coo 镜像）+provider/model 照抄+YAML 合法验
- **双席 tmux 在役**：c-duty-cos（20:56:53）+c-duty-coo（20:57:26）·boot 器+app 栈活·DSH acp stdio 待连形（零网口=ACP 被连态照 acp-board 同形）
- **token env-file 正形**（600·/tmp/c-duty-{cos,coo}.env+launch 脚本形）——**exec|tee 语法病 SIGPIPE 死实锚自纠**（launch 修正=重定向形）
- persona 全文=CHO 线补全挂账（随 COS 集转·简注先行零阻通道）

## 四·候验与扰面

- @cos 应答第一环=CEO 会议室手测触发形（双席在役待连·TCOS 连接面触发·链通读数随达）
- 扰面：probe/room 测试信族候归档窗（四 smoke 件+名册三 probe+room 三复测信）
- 知会链：CFO 键发面（轮换知情 cf9e3ae6）·BOD 呈报（名册扩 b7a638d3 照守在案）

## 五·使用依据

CTO 实体化窗令+径裁（tmux+DSH 终选）+形②裁（简注文本亲供）·FSD T1 卷（systemd 形·DSH 树位）·D-46 值面纪律（破防止损实录）·D-03 重启教训形（SIGTERM/env 复原/pid 对表——sg TriMMC 形迁移）

## 六·persona 全文载入附段（CHO 3fb31e550·载入锚 21:0x 窗）

- 取卷=TMV dev 顶 3fb31e550（cho-cduty-persona-fulltext-20261229.md）——§一 cos 683 字/§二 coo 663 字（剥围栏零残·[身份] 头实锚）
- patch 迭代=pyyaml safe_dump 形（allow_unicode·零转义·通道面/provider/model/seat 三键零动照令）——两 profile personaPrefix=全文替换·YAML 合法验双过
- tmux 重启两会话（21:02:04/21:02:06·token env 不动·boot 栈活 2 进程·静默长跑照 acp-board 同）
- 三问信在库（CV-20261229-c248·三断言 CHO 验证问）·135s 双读零应答=候 TCOS 接位链（DSH acp 被连态·CEO 手测触发形）
- 载入锚=本附段 commit（CHO 验转线随录）·三答断言=手测链通后补录位

## 九·连接面三勘定谳附段（§1498 族二犯勘·红即停候裁）

- 勘点①：c-board 客户端=零实体（TCOS 侧零 acp 客户端进程/服务——触发条件不适用）
- 勘点②：acp stdio=断头管道（fd0/1 pipe 2124213/14 对端零持有者实锚·Dec19 launcher 死——fd12/13 自环 pipe 零外连·零 socket fd——acp-board 12 天=断管孤转态）
- 勘点③：席侧收信零路径（probe 试连=无客户端可发）——连接面重建=涉 TCOS server/client 改造域=红即停候裁
- 裁面三形候选：①客户端重建（FSD 工程面）②承载形换（notify 轮询形·席侧改造）③TABLET 会议室面连席形（跨机 acp 通道）——候 CTO 判·双席 tmux 在役保留（persona 全文不动）
