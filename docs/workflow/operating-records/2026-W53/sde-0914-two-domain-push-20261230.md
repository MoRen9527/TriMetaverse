# SDE 部署卷十三·0.9.14 两域双 bump 推装（两件并窗 ACCEPTED·正序统一+已读态）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-0914-two-domain-push-20261230.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-30T02:26:44Z（date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 发版令（0.9.14 两件并窗 ACCEPTED·三轴·TriRLC 全量 955=950/5 独立复跑·ASC/三值实锚）
- **构件**: TriRLC bump `e6b9bb4`（0.9.13→0.9.14·落 e0df300 上）→ trirlc-0.9.14.tgz（md5 `29f0ac2af5fda3962ad8ddcd303c0b91`）·TriCompany `18584af`（0.9.14 件二 server 面·commit 标注线形照守）

## 一·全域状态同步行（§1485 域标注条款形）

| 域面 | 终态 |
|---|---|
| TABLET thc CLI | **0.9.14** ✓（login/cmd type 单路径） |
| tcos thc CLI | **0.9.14** ✓（fleet login type -a 单路径 /opt/node22） |
| tcos server | **18584af**（0.9.14 件二 read-cursor 端点+members 投影扩位·restart 后 healthz 200） |
| TriRLC 河源 | **e6b9bb4**（daemon 双 unit 461270/461269·10:26:01 restart·连接成 session=4f820dce·env 不动照守） |
| TriMLC 8713 | 零触 ✓ |

## 二·执行读数（0.9.13 形 1:1 照守）

- TriRLC：fetch merge e0df300（零冲突）→bump e6b9bb4→build 绿→tgz 412KB→双域 npm install -g→判据⑤双域探针绿。
- 河源：fetch merge（4baf6a0→e6b9bb4 7 files 128+/28-）→build REAL_EXIT=2（TS2307 环境差已知面·**council-acp 面 grep=0 零涉** ✓）→daemon 双 unit SIGTERM 重启（env 不动）→连接成 session=4f820dce。
- TCOS：fetch merge（7d00b66→18584af 3 files 81+/2-）→build→restart→healthz 200。

## 三·CEO 复测锚（候手测位）

正序流+已读态同屏验证（CPO 并窗互为验收形）——双域构件在役候 CEO 手测。

## 四·影子拍并行面读数（随毕报 CTO 认位）

- **TCOS 8708 healthz 读数成**：ok=true routes_loaded=true auth caller/daemon 双 true·uptime_s=40015·supervisor sweep 01:53:34Z 面——tcos 段读数位=活 ✓。
- **tcos→河源 8710=零 body+RC=0**（curl -s -m 5 面·TRIRMC_HOST=127.0.0.1 绑面零外监听实锚）——**TriRMC+jobs.json 读数位=河源本地面**定。
- **落点位勘定面（候 CTO 认）**：两段双脚本形——河源段（TriRMC 8710+jobs.json 门检面·河源本地读本地写卷）+tcos 段（TCOS 8708 healthz·tcos 本地读本地写卷）·各机 crond 直挂各写各卷·零跨机依赖·卷位=/srv/fleet/backups/shadow-patrol/ 日卷形（两机同形）·D-30 先源后部=源侧铸 TriMetaverse scripts/ops-local/ 双脚本→部署挂载→验收三判据。

## 五·使用依据

CTO 发版令（0.9.14 两件并窗 ACCEPTED）·TriRLC e0df300/e6b9bb4+TriCompany 18584af·sde-0913 卷（形基线）·CTO 影子拍技术定谳信（五要点）+两段双脚本面采信。
