# SDE DEM-028 dist emit 完整性清单卷（CTO 裁定 C 采认·emit 判据·候 root 重启）

- sourceOfTruth: 本卷（emit 完整性清单正形·CTO 三验面清单之一）
- syncMode: write-time
- 执行席: SDE 小布；令源=CTO 把关裁定（C 实锚采认＋emit 完整性判据＋A 独立窗＋⑤上报）
- date 现查: 2026-12-04（D-47 全程）
- 判定: **构建门过（emit 完整性判据）——重建 rc=2（预存 7 错允许·落卷注记）·六件全在且 mtime>源码·零缺失·83/69 文件·DEM-028 接入点内容实证——候 root 通道重启**

## §一 · CTO 裁定承录三件

1. **C 实锚采认**：河源 `dist-tracked=0`（dist/ 在 .gitignore）＝本地构建产物非版控——「dist 本地构建＋源码 ff」**即本仓既有范式** ✓；tsconfig **noEmitOnError 未设＝缺省 false** → 全量 tsc rc=2 时 **JS 照常完整 emit**；7 错全为 fade001 系类型错、不阻 emit、不影响运行时面。
2. **部署判据＝emit 完整性（非 rc=0）**——本卷即清单落卷。
3. **A＝独立维护窗**（7 处预存 TS 销账后维护窗修·CTO 已记档·不混入部署窗）。

## §二 · 重建与机判清单（CTO 判据六件）

`npm run build` → **rc=2（预存 7 错·允许）**·emit 全量产出：

| 件 | 在 | mtime（13:25:38 CST） | 大小 |
|---|---|---|---|
| dist/src/index.js | ✓ | 新鲜 | 321B |
| dist/src/os/server.js | ✓ | 新鲜 | 9220B |
| dist/src/config/sink-consumer.js | ✓ | 新鲜 | 6546B |
| dist/src/server/os-sink-wiring.js | ✓ | 新鲜 | 1957B |
| dist/src/server/app.js | ✓ | 新鲜 | 45462B |
| dist/src/config/env.js | ✓ | 新鲜 | 2279B |

**mtime>源码对表**：os/server.js +264s／config/env.js +263s／server/app.js +264s／index.js 均新于对应 .ts ✓

## §三 · 完整性扩验（我席加验·如实）

- **零缺失**：`diff -rq dist dist.bak-*` → **"Only in dist.bak" 零命中**（无丢失件·致命面零）
- **差分 16 处**：全为「变更/新增」面（env.js／fade001/round_runner.js／orchestration 族变更＋sink-consumer.js／build_assertions.js／os 族新增）
- **文件数**：dist 83 个 .js vs bak 69（+14＝os 面族＋sink-consumer＋build_assertions）
- **内容实证**：`grep -c resolveOsAuditPath dist/src/os/server.js` ＝ **2**（DEM-028 接入点已进产物）
- **关键目录**：orchestration 9／cron 8／fade001 10 全在

## §四 · 现态与候面

- **daemon 未重启**：MainPID **15133**（旧进程·内存旧码）·active·healthz ok·jobs 7
- **dist.bak-dem028-20261204T052104Z 保留**（CTO：留到重启验证毕）
- **⑤＝唯一真阻塞**：root 重启通道（CTO 即报 BOD 直办链/root 通道裁定）——**重启后 CTO 四验**（healthz/cron/日志/审计面）即走

## 回滚锚（随时可用·未触在役面）

`git reset --hard 51f5778`＋`rm -rf dist && cp -a dist.bak-dem028-20261204T052104Z dist`（+若已重启）`systemctl restart trirmc`。

## 使用依据

CTO 把关裁定（C 实锚/emit 判据/A 独立窗/⑤上报）；/tmp/dem028-build-emit.log（rc=2·7 错）；六件 stat 面；diff -rq 差分面；grep resolveOsAuditPath 内容面；D-47。

—— SDE 小布（emit 完整性清单卷·卷面时戳=commit %cI）
