---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-o1-o4-ops-window-20261225.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-25T11:57:48Z
executor: SDE（小布）
order: §1219 运维窗 O1-O4（CEO 令 72cad416c·COS 授权 e595bbd73 TS 2026-12-25T11:51:47Z·COO 排工 12843a453）
---

# §1219 运维窗 O1-O4 施工毕报卷

时刻轨注：正文 +08；front-matter UTC Z 现读。

## O1 · addon 升级通道沉淀（演练实锚 PASS）

- 常设文档：**docs/execution/kubeadm-fleet-ops.md** §1（通道形态谱 A/B/C+铁律五条+镜像清单表+addon 升级操作序+探针契约）。
- **演练实锚**（+08 19:53–19:55·形态 A 全链实钻 sg→tcos·pause:3.10.2 328704B）：
  - sg `ctr -n k8s.io images export` → md5 `03ded1bb62c9dbc256ee91a059d60e66`
  - tcos `curl http://47.245.122.61:6843` 取件 → md5 逐字一致
  - tcos `ctr -n k8s.io images import` unpack 成功 → digest `sha256:f548e0e8e3dc1...` 双侧一致
- 演练附产（残服清账）：sg 6843 遗留监听发现=**批1 遗留 http.server**（pid 2449240·非本窗起）——借道毕后已杀·端口归零断言过·两侧演练工件已清。批1 卷「sg:6843 收官清点」至此实闭环。
- 勘误锚：演练首试误用 `k3s ctr`（sg 上 k3s daemon 已批2 撤除→挂死超时）——正形=standalone `ctr -n k8s.io`（存储池分立铁律已在手册 §1.1·批2 实锚复核）。

## O2 · 三域监控探针（活体验证 PASS·COS 契约面已备）

- 脚本落位：**scripts/k8s-fleet-health-probe.sh**（TABLET 本机 bash·每域 ssh 探·输出每域一行 JSON·三行/拍）。
- 字段契约：`domain/ts(UTC Z)/healthz/node_ready/pods_running/pods_total/mem_avail_mb/probe_rc`；失败语义=单域隔离。
- **活体首拍读数**（UTC 11:56:39Z/+08 19:56）：
  ```json
  {"domain":"tcos","ts":"2026-12-25T11:56:39Z","healthz":"ok","node_ready":true,"pods_running":8,"pods_total":8,"mem_avail_mb":5786,"probe_rc":0}
  {"domain":"sg","ts":"2026-12-25T11:56:39Z","healthz":"ok","node_ready":true,"pods_running":8,"pods_total":8,"mem_avail_mb":1940,"probe_rc":0}
  {"domain":"rhy","ts":"2026-12-25T11:56:39Z","healthz":"ok","node_ready":true,"pods_running":8,"pods_total":8,"mem_avail_mb":5995,"probe_rc":0}
  ```
  三域 8/8 全绿对称；sg 水位 1940MB≥1650（门② 持续绿）。
- 消费面接入：脚本路径+契约已呈 COS（巡检拍逐拍调取·一拍三行）——COS 巡检排程面自接。

## O3 · tcos lo 别名 oneshot（已毕件确认+鲜读数）

- 0ee613024（CTO PASS·三断言全录）在卷；本窗补鲜读数（+08 19:56:54）：
  - `systemctl is-enabled tcoslo-alias.service` → **enabled**
  - `systemctl is-active` → **active**
  - `ip addr show lo` → inet 39.108.232.105/32 scope global lo **在位**
- 判读：O3 验收锚（oneshot unit enabled+断言读数）满足，无需重装。

## O4 · 勘正族沉淀（落卷毕·候 CTO 审）

- 十四项总账落常设手册 **docs/execution/kubeadm-fleet-ops.md** §2（每项=家族/症状/处置/适用域·实证锚括注批卷）。
- 手册另含舰队现势速查表（端口族/CIDR/宿主形态/kubeconfig canonical/回滚归档位/别名兜底位）。
- 候审面：O1 文档节+O4 总账节同卷候 CTO 审。

## 收口

- 四项全毕：O1 演练实锚 PASS+残服清账 / O2 脚本+活体拍绿+契约呈 COS / O3 鲜读数满足 / O4 落卷候审。
- ⑤ 3-master HA 未触（维持挂账候资源窗）。
- 毕报双腿：COO（本卷指针+四项状态）+ COS（O2 契约+闭环）；O1/O4 文档节候 CTO 审。
