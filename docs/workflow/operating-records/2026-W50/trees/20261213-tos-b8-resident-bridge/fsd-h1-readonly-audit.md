# P0 只读核卷·H-1 常驻席自愈后投递黑洞（五席逐一·只读形零改码零重启零 kill 照守）

- **tree**: 20261213-tos-b8-resident-bridge（CTO 值席补核 H-1·核面段 2026-12-13T14:09-14:13+08·落卷时点 14:13（尾戳回填））
- **operator**: FSD（小全·m-fsd）
- **判定**: **H-1 机理 CONFIRMED（码面两半全实锚）·现役黑洞悬置席=m-cso 一席·挂件清单=零**

## ① · 码面机理实锚（CONFIRMED·TriMLC 4ced109 形 git show 对照）

1. **自愈不重建 dispatcher**：`checkAndRevive` 席死→`start()`→`procs.set` 覆盖新 proc——`dispatchers.get(seat)` **零动**（不重建/不换绑）。
2. **dispatch 复用旧绑定**：`dispatch()` 面 `dispatchers.get` 存在即复用（绑创建时 proc 的 StreamHandle 闭包=旧 `proc.child.stdin`）——自愈后新投递照回 202（accept 受理面）但 stream.write=**旧死流**。
3. **death-in-flight 释放面**：proc 死→current turn waiter 240s→interrupt 写**旧死流**（真 dsh 收不到）→result 零到→resolve 零调→**current 恒占=席级全堵**（后续件全挂队列）——机理面 CONFIRMED（运行面零实例·见 ④）。

## ② · 五席逐一读数（journal 17 行零坏行+keeper log+live 册+进程活性四源对表）

| 席 | dispatcher 绑定 proc | 现役 proc | 绑定态 | 判 |
|---|---|---|---|---|
| m-rdt | —（pyw 旧 keeper·零 dispatcher 面） | 7288 | 零涉 | ✓ 无险 |
| m-cso | **23996（13:21 LINK-OK 首投递建·13:24:14 已 exit）** | **19164**（两轮 revive·23996→3256→19164） | **绑死流** | **✗ H-1 黑洞悬置席** |
| m-cmo | 21692（13:18:49 spawn·恒活） | 21692（同） | 同 proc | ✓ |
| m-cho | 15308（同上） | 15308 | 同 proc | ✓ |
| m-cfo | 11564（同上） | 11564 | 同 proc | ✓ |

- 谱勘定：cmo/cho/cfo=**第一代 keeper spawn 进程恒活**（13:18:49 至今零死零自愈——dispatcher 同 proc 零黑洞）；cso=**唯一自愈过席**（两轮 revive）=**H-1 高发席预测命中**（令面自愈席疑高发 ✓）。
- 附勘：cso 现役两 result（NEWLINK-OK/LINK-OK）=**全在 23996 存活窗内投递**（自愈前）——自愈后零投递=黑洞未触发但**悬置**（下一发必黑洞+席级堵）。

## ③ · 队列挂件面+202 对照

- journal 事件谱：cso 2/2/2·cmo 1/1/1·cho 1/1/1·cfo 2/2/1→**挂件清单=零**（初读 1 件 m-cfo `mlc-r-…-z7ivbw` accepted/sent 零终态——14:10:38 result 到终态消——**慢答 3 分钟级**（cfo 值席 busy 处置双件并发收口·答面=值席自然语——LINK 面非黑洞·投递写进+result 回全通）。
- **202 vs stdin 对照**：journal sent 行=keeper stdin 写面成功（写调度面）——**sent≠新 proc 收**（H-1 面：写调度=绑旧死流时 sent 行照记·零黑洞席=write 直达现役 ✓）——cso 悬置面=下一发 202+sent 照记但**真 dsh 零收**（黑洞判据面载明）。
- death-in-flight：零运行实例（四席 proc 全活）——机理面 CONFIRMED 候修形（②）。

## ④ · 修形候选（候 CTO 裁·本席零改码照守）

| 候选 | 形 | 权衡 |
|---|---|---|
| 甲·checkAndRevive 后删 dispatcher | revive 时 `dispatchers.delete(seat)`——下次 dispatch 重建绑新 proc | 最小面（一行）——重建=队列保持（dispatcher 队列内存态丢=在途件面——revive 时 current 件面须 carry-over） |
| 乙·StreamHandle 活查形 | write 前查 `procs.get(seat)` 现值直写（dispatcher 无态化） | 彻底（零绑定漂移）——面大（dispatcher 改构造形） |
| 丙·pid 对表守卫 | dispatch 时 dispatcher.boundPid vs 现役 pid 不符→重建 | 折中——boundPid 面加字段 |

**候 CTO 裁形**（甲最小/乙彻底/丙折中——卷面如实列·本席不擅修）；**cso 悬置面=候裁后修+修毕一发 probe 验证**（黑洞消断言）——候窗面照守（daemon/keeper 改码候重启窗合排·keeper=独立宿主重启零扰常驻）。

—— 小全（FSD·m-fsd·只读核）·落卷时点=2026-12-13T14:12:32+0800（date 现查原值）
