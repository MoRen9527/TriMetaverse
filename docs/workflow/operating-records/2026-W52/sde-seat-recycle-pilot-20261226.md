---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-seat-recycle-pilot-20261226.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-25T23:27:27Z
executor: SDE（小布）
order: §1225 席位回收试点（排工单 3ce115be9·COS 授权 3ee7d2713 TS 2026-12-25T13:15:34Z·§1230 COS 追认即时段裁语·COO 四条件照带）
对象席: m-duty-cao / m-duty-cho（sg 值班席·fleet 面 tmux）
---

# §1225/§1230 试点施工毕报卷：席位回收 resume 形轮换（P1-P4）

时刻轨注：正文 +08 现读贴录（午后旧代时点以 UTC Z 原值载·+08 等值=Z+8）·front-matter UTC Z。
**执行时点注记（裁语条件③）**：原窗=04:00-06:00 +08（12-26·CEO 拍定·04:05 触发信宿主睡眠迟投未达·窗内零动作零落卷）→实际执行=**§1230 COS 追认即时段**（06:21-06:25 起刀·裁源=COO 升级 COS 径裁·06:19+08）·+1h 读数拍=07:27（自挂 session cron 93083178·日间醒态）。

## P1 · 死信+在途双查（硬护栏·双席 PASS）

- mailbox（/srv/fleet/TriMMC/notify-mailbox.json 解析）：m-duty-cao **total=0 unread=0**·m-duty-cho **total=0 unread=0**
- 在途链：两席 transcript 末写=2026-12-13T08:32Z（**12 天静默**·远超 30min 落卷判据）+ tmux pane 无在途活动 → **非空即跳条款未触发·双席准入**

## P2 · resume 形轮换（三断言检查点·双席 PASS）

| 步 | m-duty-cao | m-duty-cho |
|---|---|---|
| 起刀前条件①重验 | PID 2505078·lstart=2026-12-13T08:32:10Z·名形 claude --resume m-duty-cao ✓（零漂移） | PID 2505082·lstart 同代·名形同构 ✓ |
| TERM 优雅退 | 06:22:18·10s 后 proc-FREE ✓ | 06:24:28·proc-FREE ✓ |
| 重建 | tmux **new-session**（06:23:29·-c /srv/fleet/TriMetaverse·resume 形逐字复刻） | 同形（06:24:38） |
| **新 pid** | **143192** | **146385** |
| **三断言** | 机器面=sg/fleet ✓·名形=claude --resume m-duty-cao ✓·启动时戳=**Dec 26 06:23:29**（新鲜代）✓ | 机器面 sg/fleet ✓·名形 claude --resume m-duty-cho ✓·时戳 **Dec 26 06:24:38** ✓ |
| pane/面 | dead=0·cmd=claude·m-duty-cao 头+bypass banner 在面（resume 成功可视证据） | 同构 ✓ |

- **勘正正形**：tmux pane 无 remain-on-exit——停席即窗闭（历史窗时戳=末次重启自洽）→重建形=**new-session 非 respawn-pane**（首试 respawn 报 can't find window 后改道·勘误锚入卷）。
- 耗时：cao TERM→新进程落=71s·cho=10s（TERM→重建令）+45s 起转。

## P3 · 回弹对表（判据时点=resume 完成 +1h·双席**有效**）

| 席 | 基线（06:21:56 现取·起刀前） | +1h 读数（07:27:13·resume 后 63.7/62.6min） | 占原值 | 判 |
|---|---|---|---|---|
| m-duty-cao | 246140KB（240.4MB） | **56088KB（54.8MB）** | **22.8%** | **<60% 有效** ✓ |
| m-duty-cho | 251060KB（245.2MB） | **53432KB（52.2MB）** | **21.3%** | **<60% 有效** ✓ |

- 有效线（<60%）：147684/150636KB——双席大幅过线；**−50MB 观察线（并存记录）双席命中**（−185.6/−193.0MB）。
- CTO 门禁侧独立复核收录（06:28 卷外信）：三断言逐字吻合 ✓·起步 RSS 163/165MB 落修正预期带（80-200MB）·−34% 初读；**拍点实测更深回落至 53-56MB≈纯冷起带（21-58MB）**——idle 态下 resume 上下文驻留深度释放成立。
- **P3b fallback：未触发**（判据有效线命中·无需 -n 形转换）。

## P4 · 五项读数汇总（毕报呈报项）

1. **席位**：m-duty-cao / m-duty-cho（sg 值班席）
2. **前后 RSS**：240.4→54.8MB（22.8%）／245.2→52.2MB（21.3%）
3. **耗时**：cao 71s（TERM→新进程）·cho 55s（含起转）·全程 06:21-06:25 追认即时段·+1h 拍 07:27
4. **pid 三断言值**：143192（sg/fleet·claude --resume m-duty-cao·Dec 26 06:23:29）／146385（sg/fleet·claude --resume m-duty-cho·Dec 26 06:24:38）
5. **死信核验**：双席 mailbox 零未读+transcript 12 天静默（P1 卷面在 §一）

## 联合案回填产出（→CHO 制度正身供料）

- **resume 形回弹有效·双席实证**（22.8%/21.3%·远优于 60% 有效线）——联合案 A 案（resume 续接为主骨）试点通过。
- fallback -n 形本批未触发（保留为判据命中时的预案·正形已在 §1223 回核卷+TABLET m-sde 活例）。
- 回弹幅度落「纯冷起带下沿」——CTO 修正预期带（80-200MB）实测下探至带外更优；对表判据线无需修正（60/80 线继续适用）。
- 触发腿教训与跨宿主分布条款（D-122/条件④）已另卷（5d652fbf2）并案供 CAO。

## 残留与候令

- 试点两席外的席未动（豁免面照联合案）；现役三断言值以本卷为准（后续轮换窗照三断言形）。
- 扩面轮换候联合案定谳后 CHO 制度正身+COO 排程（本席照役）。
