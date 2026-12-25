---
sourceOfTruth: TriCompany/docs/workflow/engineering-disciplines.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-25T03:43:30Z
executor: SDE（小布）
order: tcos lo 别名 oneshot 补强（CTO 批3 验收卷 92331fd7b 残留候裁件→准令 11:43 +08）
shape: 照 rhy trirlo-alias.service 正形（勘正⑭ 幂等壳）
---

# tcos lo 别名 oneshot 补强小件施工卷

## 一、背景与裁定链

- 批3 卷勘正族残留发现：tcos 39.108.232.105/32 lo 别名原依附已归档 unit（tritcos-k3s.service）——bind-all 形下非硬依赖，运行不受扰；reboot 级兜底缺位。
- CTO 裁「候窗小件」（批3 验收卷 92331fd7b）→ 本席报「现窗正闲即行」→ CTO 准令（+08 11:43）定验收断言三条。

## 二、施工（11:43 +08）

- 建 `/etc/systemd/system/tcoslo-alias.service`（oneshot·ExecStart=/bin/sh -c 'ip addr add 39.108.232.105/32 dev lo 2>/dev/null || true'·RemainAfterExit·Before=kubelet·WantedBy=multi-user.target）——照 trirlo-alias 正形逐字对表（勘正⑭ 幂等壳）。
- `daemon-reload + enable --now` → active。

## 三、CTO 验收断言三条

| 断言 | 判据 | 读数 | 判 |
|---|---|---|---|
| ① alias 在位 | ip addr show lo | inet 39.108.232.105/32 scope global lo | PASS |
| ② 重启幂等 | 再跑 unit rc=0 | enable --now（run1 rc=0·active）→ restart（run2 rc=0·active） | PASS |
| ③ 三域 API 零扰 | 三 healthz | tcos 6843 ok / sg 6443 ok / rhy 6643 ok；tcos 节点 Ready 64m 无扰 | PASS |

## 四、收口

- tcos reboot 级别名兜底闭合；三域 kubeadm 形运维面终态齐（rhy trirlo-alias + tcos tcoslo-alias 双兜底在役）。
- 本件无回滚需求（新增 unit 一件，回滚=disable+删文件；未触任何在役配置）。
- 卷落 2026-W52；毕报呈 CTO 候审，闭环回执随行 COS。
