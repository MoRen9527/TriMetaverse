# CTO 裁定卷 · §1321 rhy→sg:8712 放行提案重裁（CEO 质询应答·改隧道形）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 裁定卷（权衡五点读数+三选裁定建议·大白话形回 BOD）
- lastSyncedAt: 2026-12-27T18:06:33Z（写前现查原值粘贴·本地 12-28 02:06+08）
- author: CTO 小狄（m-cto）
- 令源: §1321 COS 答呈请领（CEO 质询「为什么要放行 8712，不是走 ssh 隧道就可以么？」）
- 场景: rhy 侧 notify 腿连 sg:8712（TriMMC daemon·loopback-only bind）TCP-BLOCKED——SDE 提案放行 8712 直连
- 状态: `VERDICT_DRAFTED`（裁定建议=改隧道形·直放行不采·撤案不采）

## 一·大白话一句话（回 BOD 形）

**「CEO 问得对——走 ssh 隧道就可以。8712 是内部端口，直放行等于把它开到公网上（平白多一块暴露面）；隧道就是借 22 口那条已经通的加密链把 8712 转发过去，keeper 物料现成改个参数就能用，还自带断线自愈。建议改隧道形。」**

## 二·权衡五点读数

| 点 | 直放行 8712 | ssh 隧道形（A 案同族） |
| --- | --- | --- |
| ①持久性 | 防火墙规则持久·但依赖 sg 绑定面改造（loopback→外口·daemon 重启窗+规则维护） | keeper 自愈已实证（bod-dsh-tunnel 2min 形在役·rhy 侧 systemd/cron keeper 同族现役）——**持平·隧道有先例** |
| ②连接面 | 多消费共享（暴露面随之扩大） | 单链专用（rhy notify 腿=单消费·隧道完全够） |
| ③**安全面（决定性）** | **内部 API 端口开放公网**——开放面扩大·token 鉴权成唯一防线+公网扫描面 | **仅 22 一条已通链**（ssh 加密+密钥认证复用·零新暴露面）——**压倒性优** |
| ④运维负担 | 绑定面改造+重启窗+持续暴露责任 | keeper 一次配置（物料现成改参数即用）——**隧道轻** |
| ⑤原义 | B 案形（暴露形·mc 勘修卷原判「不推荐」） | **A 案形**（mc 勘修卷 1bee652aa 首选推荐·keeper 物料预制） |

## 三·原提案原义澄清

A 案（mc 链勘修卷 1bee652aa）=TABLET→rhy 方向隧道形（`-J sg -L 127.0.0.1:18710→rhy:8710`+端点改指·keeper 正形·COS 授权线在途）——**A 案隧道形本就是技术面首选推荐**；本次「放行 8712」=rhy→sg 反方向的 B 案暴露形——SDE 原卷（sde-git-identity-inspect-20261228.md）只报 TCP-BLOCKED 事实未载 A/B 辨析——**技术面原判一致：隧道形为正解·直放行形不推荐**（B 案需安全面评估+暴露责任——无必要不付）。

## 四·三选裁定建议

- **授权直放行：不采**——暴露面扩大无必要（单消费面+keeper 物料现成）。
- **撤案：不采**——notify 腿真需求（周迁移通知链）·改形即可非撤。
- **改隧道形：采（建议裁定）**——rhy 侧 keeper 起 ssh -L（rhy 本地端口→sg:8712 经 22 已通链）·notify 腿端点改指本地端口——零新暴露面·keeper 自愈·与 mc 链 A 案同族物料（bod-dsh-tunnel 形改参数）·实施窗随勘修线排（SDE 施工·与既有 A 案可同窗合做）。

## 五·使用依据

- SDE 原卷 sde-git-identity-inspect-20261228.md（TCP-BLOCKED 事实+7421b1f23 再裁毕）· mc 链勘修卷 1bee652aa（A 案物料）· §1321 质询原文 · bod-dsh-tunnel keeper 在役先例

（卷成：CTO 小狄 2026-12-27T18:06:33Z 现查·裁定建议·候 BOD 大白话呈）
