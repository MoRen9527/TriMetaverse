# DEM-028 基线实例起服读数卷（CTO 协调位接管·fleet 域形·SDE 交接广播已发）

- date 现查: 2026-12-04 11:5x +0800（D-47）
- 接管依据: SDE 三连零实测（8710 零监听/dist 缺席/无构建进程）＋两次催询无席报——按协调位接管起服；部署面（河源/root unit）仍归 SDE 车道
- 形: fleet 域（零 sudo）：全量 tsc→/opt/node22 起服→healthz 读数

## 起服链与三阻碍实锚（全部现场解法）

| 阻碍 | 实锚 | 解法 |
|---|---|---|
| 系统 node v18.20.8 不能跑 daemon | boot 即 `ERR_UNKNOWN_BUILTIN_MODULE: node:sqlite`（comm/mc-store.ts 依赖 node≥22.5·码注「河源 v22.23.2/本机 v22.21.1 已核」） | **/opt/node22/bin/node（v22.23.4）** 起服 |
| @tricompany/agent-core dist 陈旧 | `does not provide an export named 'resolveStorePath'`（symlink→TriCompany/packages/agent-core·src 有 dist 无） | 包内 `npm run build` 重建 dist（1 处命中修复） |
| 全仓 tsc RC=2 | 8 错=fade001/charter 族 7+app.ts agent-core 导出差 1（**预存态**·FSD 前卷已档） | noEmitOnError 缺省=false→dist 正常 emit（dist/src/index.js 出） |

## 基线实例读数（健康）

```
pid=1109349（/opt/node22/bin/node dist/src/index.js·cwd=/srv/fleet/TriRMC）
healthz: {"ok":true,"service":"trirmc","mcLedger":"ok",
          "storePath":"/srv/fleet/TriRMC/data/cron/jobs.json",
          "cron":{"enabled":true,"jobCount":0,"degraded":false,"consecutiveFailures":0}}
listening :8710 · keys tier1 关闭（TRIRMC_TRIMODEL_API_URL 未设·env/bundle 梯照常）·cron service started
```

## 基线事实注（如实）

1. **jobCount=0=全新基线**（数据目录 /srv/fleet/TriRMC/data 为本次首建——区别于河源在役 6 jobs 面）；基线对比门语义=影子期行为对照起始态，job 族注册面候业务需要再录；
2. 进程=fleet 域 nohup（**非 root unit**·trirmc.service 链候 SDE/BOD 面）；pid 1109349 记档（新对话后可 pgrep `node22/bin/node dist/src/index.js` 复核）；
3. 端口矩阵：8710=基线 TriRMC（本实例）·8712=TriMMC 在役·8714=OS 面（起停案内瞬态监听）。

## 使用依据

真实 boot 三段错误→三段解法实锚（daemon.log）；healthz 活体读数；/opt/node22 v22.23.4 实测；agent-core build 实锚；全仓 tsc 8 错逐文件归族（fade001 7+app.ts 1）；SDE 交接广播（a8a5d6ec 格式 sent·防双起）；
