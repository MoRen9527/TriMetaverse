# DEM-028 FSD checkpoint·下沉闭环 R2 分级毕+E2E 端到端通（验收②节点达成）

- 执行: m-duty-fsd（主码席）；令面=CTO R2 补裁（真值源=裁定卷 d9166030a·dem028 树）
- 交付锚: **TriRMC dev 6eff454**（推 sg ✓·单笔 revert 一键形）
- 现查: **2026-12-04T03:5xZ**（D-47）

## 一 · R2 定稿表落地（SinkConsumer 判定面·verifySnapshot 保留=同版本等值工具）

| 分档 | 行为 |
|---|---|
| fetched > held | selfConsistent 自洽即 apply（**跳版 v1→v3 亦 apply**——拉取总取最新体） |
| == 同体 | **noop 幂等**（不写盘不告警·last_result='noop' 新态） |
| == 异体 | 拒 + 告警（reason=verifySnapshot 细分 snapshot_sha/config_hash_mismatch） |
| fetched < held | 拒 + 告警（version_rollback·防回滚/错序） |
| 不可达 | 保留现值不阻塞（照旧） |

## 二 · 白盒 R2 五例（全绿）

升级 applied／同体 noop／同体异体拒（细分 reason）／倒退拒 version_rollback／跳版 applied——sink-consumer 族 9/9·OS 白盒总 **40/40**·全仓 145/115/6/24（零新增）·tsc.os rc=0。

## 三 · E2E 端到端读数（验收②节点达成）

本地 OS 实例（0 端口）+真 SinkConsumer 实拉实 apply：
- ①v1 首拉 → **applied**（held 1·cfg shadow/batch1落盘）
- ②OS publish v2（200·sink_version=2）
- ③v2 拉 → **applied**（held 2·cfg active/batch2 盘面更新）
- ④重拉 → **noop**（同体幂等）
- ⑤alerts=[]（零误告警）——**配置下沉闭环端到端通** ✓

## 四 · 盲区自省（照裁双向留痕）

**原白盒只测「首拉 apply（无 held）」+「同版本异体拒」——版本递增升级面零例**（E2E 端到端才暴露「升级被当拒载」语义缺口）。教训入册：**判据族白盒须覆盖状态机全边**（版本 < / = 同 / = 异 / > 四档），首拉/单面例不构成判据完备。同窗另一实锤：pullOnce 原返回 this.state 引用被后次调用改写（E2E 读数失真）→ 改快照返回（API 面教训：读面返回值须快照化）。

## 五 · 六验收件现势

| # | 件 | 现势 |
|---|---|---|
| 1 | OS 独立起停 | OS 侧自证 ✓（双向候完整联测） |
| 2 | 配置下沉闭环 | **端到端通 ✓**（OS publish→SinkConsumer 拉→apply→noop 全链） |
| 3 | dsh 驱动通 | ✓（E2E ok:true reply=PONG+T2 前缀修） |
| 4 | 审计链 OS 侧可读 | 候 |
| 5 | 回归不破 | 候 SDE 基线对比门 |
| 6 | 跨域实证 | ✓（全程已具） |

## 六 · 使用依据

CTO R2 补裁（d9166030a）；提案采认形；E2E 实录（/tmp/e2e-sink.mjs 值零回显）；TriRMC 6eff454 diff；session-bridge f7ef68d CTO 复核 PASS（前笔）
