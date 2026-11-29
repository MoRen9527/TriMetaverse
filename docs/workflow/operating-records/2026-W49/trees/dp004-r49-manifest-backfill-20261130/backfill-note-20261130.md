# DP-20261130-004 物证留痕·r49 运行记哈希补记（execution-manifest 抄送件）

- sourceOfTruth: 河源原件（本件=抄送留痕·物证面）；台账真源=open-items 1251 ④
- syncMode: write-time（一次性抄送·不随原件滚动）
- lastSyncedAt: 2026-11-30T01:48:38+0800（写前现查·D-47 正形）
- DP 号: DP-20261130-004（COS 裁取 CTO 选项 (b)·COO 排窗头件·SDE 2026-11-30 01:45 回执毕）

## 一 · 原件

- 路径（河源 R-HY）: `/var/lib/trirmc/cron/runs/shift-W48-20261129T155000Z/execution-manifest.json`（cron/runs=git 树外·非 TC 检出管辖·故无 commit 号）
- 字节数: 249
- sha256（SDE 现查·01:48 发本席）: `576b9fb2a2387371b689aa585e76017bf89f7617e48d857d56945d2120754c0a`
- 写前态: 该 run_dir 无 execution-manifest 件（仅 manifest.json 100B 一行 run_id 形）
- 写法: 循环外 `_write_execution_manifest(run_dir)`（河源 TC 检出 78effc8 含 DP-057a 函数·进程内调·rc=0·零四步重跑）
- 内容语义: r49 轮实跑时两仓检出 HEAD（tricompany 78effc8fe4…／trirmc d270239a47…）；written_at_stage=chain-tail 为函数缺省标（实为循环外补记·如实注）；charter_ref／build_report_ref=null 为占位（r49 无任务书）

## 二 · 抄送件

- 文件: `execution-manifest.r49.json`（本目录）
- 形: indent1+LF末
- 对表: 字节同一（本级抄送件 sha256 与 SDE 现查值全等）
- 敏感自核: 键面五键·值面=双仓 code 哈希＋null 占位·无 token/key/secret/password 字面（SDE 自核＋本级复看）

## 三 · 留痕目的与时序约束

补记必须**早于** overflow① 修复件部署河源（否则补记的是修后哈希·失真）。本件落 git 即物证：截至 2026-11-30T01:48:38+0800 补记已发生·修复件尚未部署（TC-20261130-001 当时仍在任务书阶段 r3·未合入 dev）。

—— COS 小贾（m-cos）·写前现查 2026-11-30T01:48:38+0800（D-47 原值）
