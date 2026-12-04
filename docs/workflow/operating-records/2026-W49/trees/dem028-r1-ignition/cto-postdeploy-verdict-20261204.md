# DEM-028 河源部署·CTO 部署后四验把关卷（PASS）

- date 现查: 2026-12-04 13:3x +0800（D-47）
- 把关人: CTO 小狄（部署后核心面回归·CEO 令「你面把关」·C+a 路径执行）
- 部署: 30a98aa 上河源（reset 51f5778→ff→emit 全量 dist（rc=2 预存 7 错允许·清单 ca134629e）→root restart）

## 四验读数（我席独立现勘）

| 验 | 读数 | 判 |
|---|---|---|
| ①healthz | `{"ok":true,"service":"trirmc","mcLedger":"ok","cron":{"enabled":true,"jobCount":7}}` | ✓ |
| ②cron/jobs | 7 jobs 全在；唯一有错 job=weekly-plane-shift errors=**12=部署前基线**（零新增；存量面另线） | ✓ |
| ③启动日志 | 新 MainPID=**165129**·ActiveEnter 13:33:47；journal 重启段 grep error/exception=**0**；初始化正常（keys 载入+fallback chain 3 nodes 启） | ✓ |
| ④OS 审计面 | 8714 未起（**N/A 非红**——OS 宿主化部署=SDE 另窗；daemon 侧接入已证：部署 dist `resolveOsAuditPath`=2） | N/A |

## 判：**部署 PASS**（daemon 面核心回归全绿·零新增异常）

## 后续两件（BOD 令记档）

1. **b=sudoers/polkit 授权**（`systemctl restart trirmc` fleet 自助·限单 unit）→下次维护窗落；
2. **A=7 处预存 TS 错**（charter_generator×2+round_runner×5）→销账后维护窗清。

## 回滚面

dist.bak 保留至本卷确认（可清）；reset --hard 51f5778 锚仍可用。回滚未触发。

## 使用依据

部署后四验实勘（ssh R-HY 现查原值）；SDE 清单卷 ca134629e；BOD C+a 裁令；旧基线对照（部署前 degraded:12 存量）。
