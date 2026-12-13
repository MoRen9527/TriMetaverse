# M-5 设计补节·两层租约状态机+CEO 抢笔规则（B10-3 工序单线 26·FSD 补节随 W0-1 同窗）

- tree: 20261213-tos-b10-tui-relay（§二线 26 原文落位·CTO 裁④承）
- date: 2026-12-13（W0-1 同窗·落卷时点见尾戳）
- owner: FSD（小全）

## §一 · 两层租约不混用（分界铁律）

| 层 | 面 | 归属 | 面形态 |
|---|---|---|---|
| **L2 写主** | 谁是常驻会话的**唯一写入进程** | **J7 面**（单写笔租约·同套 epoch 不另造——B10-1 §二 2.4 照载） | 进程级写权（dsh stdio 持有方） |
| **L1 输入** | 谁可以向当前属主**提交输入**（prompt/权限应答/打断） | **B10 面**（中继两级队列·L0 租约持有者/L1 自动件） | 消息级提交权（中继排程面） |

- **不混用铁律**：L2 变更（属主交接）必走 J7 epoch 面（acquire/renew/release）——L1 变更（输入优先级/打断）只在 B10 中继队列面——**L1 面操作永不触发 L2 面变更**（反之亦然）——两层 API/状态/journal 各自独立面（混用=属主模型破面）。

## §二 · L1 输入租约状态机（B10 面·四态）

```
free ──acquire(租约请求·board 成员鉴权面)──▶ held
held ──relinquish(持有者显式释放/TUI 退出)──▶ relinquishing
relinquishing ──确认(在途件排空/排程面)──▶ free
held ──transfer(CEO 抢笔·见 §三)──▶ transferred ──确认──▶ held(新持有者)
```

- **四态**：`free`（零持有者——权限请求 fail-closed 拒绝照 D4）/`held`（唯一持有者可发 prompt/答权限）/`relinquishing`（释放过渡——在途件排空窗·零新输入受理）/`transferred`（抢笔过渡——旧持有者件按 §三处置）。
- **epoch 面**：每次状态迁移 epoch+1（J7 epoch 同套）——消息面带 epoch 对表（旧 epoch 件=拒/重排照队列面）。

## §三 · CEO 抢笔规则（线 26「CEO 抢笔规则」落位）

- **抢笔定义**：CEO（租约外）对 held 态属主发起输入——**不等待 relinquish 流程**——中继面直接 `transfer`（held→transferred→held(CEO)）。
- **在途件处置**：transferred 时点在途自动件（L1）——**不静默丢弃**：①正在跑的自动件=不自动打断（B10-1 §二 2.2 照守）·CEO 显式打断才 cancel+同 msg_id 重入队 ②队列待跑件=保持原序（CEO 新输入插队面照两级队列 L0 面）。
- **回执面**：抢笔=入队即回执（E2 ≤5s 照 J7④）——旧持有者面=transfer 通知（TUI 只读跟随态切换面）。
- **journal 面**：transfer 全程逐条留痕（epoch/state/actor/在途件面）。

## §四 · 对表面

- B10-1 设计卷 §二 2.2 两级队列/§二 2.4 租约接线（同 epoch 面）
- 工序单 §二线 26（M-5 两层不混用+CEO 抢笔规则入补节——本卷即落位）
- v1.1 D-5 输入仲裁（CEO>人工>任务>催办——B10 中继队列面承）
