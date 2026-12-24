# SDE 施工卷 · §1192 S0 复检 2 探针重跑（云 SG 生效后·全绿 90/90 语义）——S0 全绿·S1 开布门过

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-k8s-s0-recheck2-probes-20261225.md
- syncMode: S0 复检 2 探针实测卷（云 SG 三台全配毕后重跑·全绿判定）
- lastSyncedAt: 2026-12-24T18:04:39Z（时刻现查·+08=2026-12-25 02:04:39）
- author: SDE 小布（m-sde bcc6d8）
- 令源: COS §1201 补转达（云 SG 三台全配毕·sg-t4n57getqq0lhylferyw 30 组合生效·BOD 68b2a61c5）→ 重跑 S0 复检 2 探针（3 对×2 向×15 端口·期望 rc=0）→ S0 全绿 → S1 开布（同区先行序·裁 477cc16a8 + e08bd6bea）
- 状态: `S0_RECHECK2_GREEN`（探针 90/90 语义全过·S1 TriMMC 3-master 开布门过）

## 一 · 探针方法（与 90 条云 SG 规则清单语义等价）

- 每目标机临时拉起 12 TCP（6443/6643/6843·2379/2579/2779·2380/2580/2780·10250/10450/10650）+3 UDP（8472/8672/8872）监听（python3 多端口监听器·timeout 500s 自清理），三机同法。
- 源侧：TCP=`/dev/tcp` 连接断言（rc=0=连通到监听套接字）；UDP=带源标签 payload 经 `/dev/udp` 发送，目标侧 hits 档按源 IP+标签收稿（UDP 发送侧 rc 无判定义·以目标收稿为实证）。
- 判定口径：每目标机从**其余两源**各探 12 TCP + 3 UDP = 30 组合/机 × 3 机 = **90 组合**（与 COS 转达「90 条清单以每台 2 条规则语义等价落地」逐条对应）。
- 测前快照：sg 无 k3s/etcd 残留（pgrep 零）·三机探针端口无现役占用（监听拉起即证）。

## 二 · 读数（2026-12-25 02:03–02:04 +08）

| 目标机 | TCP（12 口 × 2 源） | UDP（3 口 × 2 源收稿） |
| --- | --- | --- |
| sg（47.245.122.61） | 24/24 rc=0·hits 双源（39.108.232.105 + 8.155.54.79）各 1 次 | tos→sg 3/3·rhy→sg 3/3（标签收稿） |
| TOS（39.108.232.105） | 24/24 rc=0·hits 双源（47.245.122.61 + 8.155.54.79）各 1 次 | sg→tos 3/3·rhy→tos 3/3（标签收稿） |
| r-hy（8.155.54.79） | 24/24 rc=0·hits 双源（47.245.122.61 + 39.108.232.105）各 1 次 | sg→rhy 3/3·tos→rhy 3/3（标签收稿） |

- **TCP 方向 rc=0 汇总**：sg→TOS 12/12·sg→rhy 12/12·TOS→sg 12/12·TOS→rhy 12/12·rhy→sg 12/12·rhy→TOS 12/12 = **72/72**。
- **UDP 收稿汇总**：18/18（每目标从两源各 3 口全部收稿·源标签+源 IP 双对表）。
- 对照：昨日 19:47 同形探针全 rc=11 timeout（云 SG 未配）→ 今全通 = **云 SG 生效实证**。
- 过程注（如实）：首轮收稿校验脚本曾误把「本机自标签」列入期望（sg/rhy 轮误报 udp_bad=3）——自查修正为「两外源」口径后复核全过（TOS 轮即按两外源口径首过）；读数以修正口径为准。
- 探针监听器已清（三机 ss 复核 tcp/udp/py 零残留）。

## 三 · S0 终判与 S1 开布门

- **S0 复检 2 全绿 → S0 全绿**（复检 1 legacy k3s 退场 ✓·复检 3 firewalld rich rules ✓ [昨日卷]·复检 4 沙箱 [昨日卷·etcd 调参 500/5000 可用·port shift 不可行已裁改形]）。
- **S1 开布前置门（现查 02:04）**：sg MemAvailable **2533MB ≥ 1.7GB 门 ✓**·TOS avail 6474MB·r-hy avail 6490MB·三机 22 ssh 管理通道通。
- **S1 TriMMC 3-master 开布**（同区先行序·裁 477cc16a8 + e08bd6bea 照行）：① TOS `--cluster-init`（node-ip/external-ip=39.108.232.105·flannel external-ip·vxlan 8472·etcd-arg 500/5000·--disable traefik,servicelb,metrics-server·API 6443/etcd 2379/2380/kubelet 10250）→ ② r-hy join（8.155.54.79）→ ③ sg join（47.245.122.61）。验收门照 COO 排程 §十三（member list 3·leader 稳定 ≥10min·kill-1 存活·sg 资源门·切换四门）。
- 技术债注记（不阻 S1）：9345（supervisor 口）不在 90 条清单——server-to-server agent LB 上游含 9345，跨机闭时各机本地 LB 仍含本机上游可用；如 S1 验收遇 supervisor 面异常再呈裁补规则。

## 四 · 使用依据

- COS §1201 补转达（云 SG 全配毕·68b2a61c5）· COO 排程 §十三（6ae54c089）· CTO 裁 477cc16a8 / e08bd6bea / 0eb8926d7
- SDE S0 三预检卷 cbf3d0010 · 复检卷 0d911f27b（90 条清单 §四）· 外部 etcd 沙箱卷 a554205df
- 实测：本卷 §一/§二（三机 python 探针监听器 + /dev/tcp + /dev/udp 全量读数·监听器已清场）
