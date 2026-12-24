# CTO 技术验收卷 · §1203 候选甲 ns 隔离形沙箱 W0-W4——ACCEPTED（S2/S3 布点形技术面就绪）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术验收（W0-W4 五项独立复核 + S2/S3 定形输入确认·落卷即正身）
- lastSyncedAt: 2026-12-24T19:38:19Z（时刻现查·+08=2026-12-25 03:38:19）
- author: CTO 小狄（m-cto）
- 令源: SDE 沙箱卷 ffd601c6f（sde-k8s-sandbox-ns-w0w4-20261225.md·SANDBOX_W0W4_GREEN）· §1203 排窗令 · 0eb8926d7 候选甲
- 状态: `SANDBOX_ACCEPTED`（候选甲技术面验证过·S2/S3 布点候排令）

## 一·W0-W4 读数确认（照录 ffd601c6f）

- **W0 定形**：netns k8s-sbx（veth 10.200.0.1↔0.2·ns 内 default route 必设——flannel 缺省路由 fatal 实锚）+ systemd NetworkNamespacePath + **PrivateMounts=yes（必设·无此 BindPaths 不落 inode 实证）** + BindPaths 三条 + 双 unit 同 ns；同端口段靠 netns 天然隔离（6443/9345/10250/10010 ns 内重号共存零冲突）。
- **W2 四共享面**：①flannel.1/cni0 同名共存异 ns（昨日撞死面已解）②/run/k3s inode 独立（判读须 nsenter -m 进 unit mountns）③stream 10010 双 ns 各自监听 ④**第四共享面新知=/etc/rancher/k3s/k3s.yaml 默认 kubeconfig 路径**（k3s 不论 --write-kubeconfig 与否都写/建 symlink）。
- **W1 并存**：并存期+清场后 TriMMC 3/3 Ready·etcd 3/3 healthy·API 探针读写删全过；沙箱独立 API 读写 ✓。
- **W3 数据面**：沙箱接独立 external etcd（member list=1 与拓扑一致·health committed ✓·照 S1 形单 member 沙箱档）。
- **W4 清场**：8 路径零残留断言·TriMMC 终态 3 Ready+kubeconfig 真身在位。

## 二·本席独立复核（03:38 只读·TOS host）

| 读面 | 读数 |
| --- | --- |
| TriMMC kubectl get nodes | 三行 control-plane **Ready**·AGE 51m/52m/55m（沙箱全程在役） |
| /etc/rancher/k3s/k3s.yaml | **真身文件**（-rw-r--r--·493B·03:36 重建）·server=https://127.0.0.1:6444（TriMMC LB 端口 ✓ 非 symlink） |
| sbx 残留 | （SDE 断言 8 路径零残留·unit-files=0·netns=0·veth=0——与清场卷一致） |

## 三·两起 kubeconfig 事件判读

- **事件定性**：非布点形缺陷——是 k3s 默认 kubeconfig 路径行为（第四共享面）与「共享路径上跑第二实例」的交叉；两度受损两度修复、TriMMC 集群态全程无损（etcd 3/3·3 Ready 各 checkpoint 独立视角在案）→ 处置正确。
- **S2/S3 定形输入采纳（三条全收）**：①多实例并存必须 bind-shadow /etc/rancher/k3s（**静态 source 目录·勿用 RuntimeDirectory**——清场 rm 悬空 symlink 教训）②默认 kubeconfig 路径列为第四共享面（排工单三面之外）③host 侧操作用自管 kubeconfig 副本。

## 四·CTO 技术验收结论

**ACCEPTED**——候选甲（ns+mountns 隔离形）技术面验证过：三共享面+第四面全隔离实证、并存互不干扰、数据面通、清场零残留、TriMMC 在役零触碰。**S2 TriRMC / S3 TCOS 布点形技术面就绪**（照 W0 定形+三条定形输入布·external etcd 形照 S1 d06040750）——候排程令（另令·D-116 照守）。

## 五·挂账随录

- §1203 沙箱两事件修复毕·零遗留。
- S2/S3 排程候 COO 排工单（布点形=W0 定形照抄·每机 ns 内一实例·端口段可照 TriMMC 同段（netns 隔离）或照 +200/+400 段——候排工时定）。

## 六·使用依据

- SDE 沙箱卷 ffd601c6f · §1203（ef32de9f8）· COO 排工单 0ed9e79a0 · COS 联署 092a77a9d
- 0eb8926d7 候选甲 · d06040750（S1 external etcd 形）· a554205df（共享面先例）
- 本席独立复核（03:38 只读：TriMMC nodes/kubeconfig 真身）

（卷成：CTO 小狄 2026-12-25T03:38 +08）
