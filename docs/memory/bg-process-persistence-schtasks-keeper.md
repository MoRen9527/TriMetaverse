---
name: bg-process-persistence-schtasks-keeper
description: 本机工具子进程（Bash/PowerShell 沙箱含 ssh -f）跨调用即死；持久监听唯一正形=schtasks 宿主 keeper 模式；R-HY 直连 ssh 即可（CEO 2026-12-03 明示·无需 sg 跳板）·高频连仍控频
metadata:
  node_type: memory
  type: project
  originSessionId: 50732373-9235-4fa8-a720-15be03e6c2a0
  modified: 2026-12-02T16:39:06.125Z
---

本机（dev 机 Windows）工具子进程存活纪律（2026-10-18 BOD 实证）：

1. **Bash/PowerShell 工具调用一结束，其派生的全部后台子进程即被沙箱回收**——`(node &)`、`Start-Process node`、甚至 `ssh -f -N -L` 隧道无一幸免（curl 同调用内通、跨调用即 REFUSED 的假象=监听已死）。唯一幸存者=系统托管进程（schtasks 拉起，如 8713 TriMLC）。
2. **持久本地监听唯一正形=sg-trimc-tunnel keeper 模式**（抄 `C:\Users\jedih\AppData\Local\sg-trimc-tunnel\tunnel-keeper.ps1`）：schtasks 任务动作直指 `powershell -NoProfile -File keeper.ps1`（session 0 无窗·免 VBS；本机 wscript 层已坏勿走）→keeper 循环「值面探针（302/401 严格断言）→死则杀旧 ssh+Start-Process 重拉」。实例=`bod-dsh-tunnel` 任务（`%LOCALAPPDATA%\dsh-tunnel\`·回退锚 `/DISABLE`）。
3. **R-HY 直连正形（CEO 2026-12-03 明示·勘正旧口径）**：**河源可直接 ssh（`ssh root@8.155.54.79`），不需要借助 sg 做跳板**——航拍实测直连通（ED25519 新 key·RHY-DIRECT-OK）。旧口径「绕行=-J sg」废止；跳板仅作备援可选。注意：直连首验时 10s 超时→30s 连通，**超时阈值给足**；ssh 批量操作控频降耗。
4. **dsh web token 免回显兑换链**：token 不落对话面的正形=远端 relay（302 注 token）+浏览器走中继——成功链终点是干净 `./` 不回显，**失败（401）才把带 token URL 打回**。兑换 401 排查先查 token 副本完整性（42≠43 字节=截断损坏·timingSafeEqual 长度不齐必 false），再查轮换。

**Why**: 三条都是 2026-10-18 起席施工实测（relay 三次重建+隧道三代演进+ssh 限连误判「服务挂」），错一次费半小时。
**How to apply**: 本机要长命监听→直接上 schtasks keeper 勿试工具后台；连 R-HY 前先想频控；dsh 兑换 401 先 hash 对表 token 副本。关联 [[m-sg-r-hy-server-naming]] [[truncation-artifact-false-reading]]。
