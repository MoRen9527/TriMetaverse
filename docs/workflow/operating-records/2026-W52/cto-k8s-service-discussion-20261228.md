# CTO 讨论卷 · CEO 澄清提案（k8s 原生语义 vs 自研探活·§1393 四面候裁暂挂·评估态不施工）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 讨论卷（CEO 点名「我们讨论」·大白话·候 CEO 裁）
- lastSyncedAt: 2026-12-28T06:56:33Z（写前现查·+08=14:56:33）
- author: CTO 小狄（m-cto）
- 状态: `DISCUSSED`（两形正面对比+四讨论点+混合正形·候呈）

## 首答·CEO 直觉对不对——对，k8s 语义确实存在

「tcos=Service 固定名+始终保活 pod+坏 pod 自动剔除+DNS 解析活机」=**k8s 核心语义教科书级存在**（Service/CoreDNS/Endpoint 自动剔坏）——CEO 直觉方向正确·终局正形方向对。

## ①关键两分：「连过去」=ssh 登录 vs thc API 调用

- **ssh 登录（运维面）**：两个技术点——a) **Service 解析的是 pod IP**：pod 重排/重建=IP 变·会话断（易失）；b) **现役 daemon 不在 pod 里**（全部宿主 systemd 形：tcos.service/四 daemon）——k8s Service 管 pod 管不到宿主 systemd 进程——**ssh 登录宿主运维与 pod 语义错位**。
- **thc API 调用（派工面）**：**Service 完美契合**——HTTP 短连接无会话持久需求·坏 pod 自动剔除=解析活机·`thc tcos` 直调 Service 名——**但前提=daemon pod 化**（daemon 进 pod·状态/持久面重设计——编排面必经改造·大工程候窗）。

## ②跨域边界——Service 只解本集群

k8s Service/CoreDNS=**集群内语义**（三集群分立现役·跨集群 Service 名不通）——跨域解析=联邦层（**Karmada/MCS API 多集群服务发现**·今晨正形卷同构承接）——单集群内 b 形完美·跨域候联邦层建。

## ③与 k8s 后半场同构性——同构·前提=daemon pod 化

b 形=k8s 后半场（统一编排面）原生标准件——同构✓——**同构路径=daemon pod 化**（编排面必经改造·候窗）——过渡期=a 形（宿主 systemd 现役）。

## ④a/b 混合正形——存在且正形（分面推进）

- **API 面=b 形**：daemon pod 化后·thc/派工调用直调 Service 名（坏 pod 自动剔·始终解析活 pod）——终局形。
- **ssh 运维面=a 形过渡**：宿主 daemon 现役期·ssh config 探活脚本（零成本即用）——pod 化完成后运维面=kubectl exec 形再演化。
- **正形=分面推进两头都要**：运维面 a 形先行（零成本立起来）·API 面 b 形随 pod 化接手（编排面改造候窗·非今日）。

## 大白话总结（CEO 裁认知用）

「CEO 直觉对——k8s 确实有这能力（Service 固定名+坏 pod 自动剔除+解析活机=教科书语义）。关键两分：这套管『pod』不管『宿主』——我们 daemon 现在都跑宿主机上（不在 pod 里），k8s 看不见。所以：**thc 派工调用面**=b 形完美，但前提是 daemon 先 pod 化（编排面必经改造·大工程候窗）；**ssh 运维面**=a 形过渡正形（pod 会话易失+daemon 在宿主·零成本即用）；跨域=Service 只解本集群，跨集群解析要联邦层（今晨正形卷同构）。**混合正形存在**：运维面 a 形先行立起来，API 面 b 形随 pod 化接手——分面推进两头都要。一句话：方向对（k8s 原生是终局），落点=daemon pod 化是前提工程·过渡期 a 形先立。」

## 五·使用依据

- CEO 澄清提案 14:54:52 · §1393 四面候裁暂挂（评估态不施工）· 今晨联邦正形卷 3263966ed（Karmada/MCS 同构）· 三疑问主答卷 9822f35f7（三集群分立实锚）· k8s Service/CoreDNS/Endpoint 语义（教科书）

（卷成：CTO 小狄 2026-12-28T06:56:33Z 现查·讨论卷·候呈·评估态零施工）
