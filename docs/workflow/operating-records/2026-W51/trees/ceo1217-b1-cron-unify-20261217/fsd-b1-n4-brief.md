# ceo1217-B1 n4 毕报·M 面 adapter×2 验证/补差（FSD）

> 节点: n4-mface-adapter | 执行席: FSD（小全）| 窗界: 18 后窗（码面/落位·合规）
> **加签注**：COO 复核位加签=准（落款 2026-12-17T10:27:36Z +8=18:27:36·1560 承录形·18 后窗开✓）——**五护栏条件式全承照守**（见 §四逐条对表）
> 交付锚: TriRMC 河源活体仓 `dp1-gh-merge` 顶 **5b2bed6**（差补落位 commit·fleet 属主）｜ MMC=验证成立零差补（无 commit）

## 一、验证读数（活体现探·ssh 只读·机位断言先行）

| 域 | 机位断言 | 三形 schedule | payload 信封 | 白名单门 | 现役态 |
|---|---|---|---|---|---|
| **MMC sg 8712** | ✓（healthz service=trimc） | ✓ agent-core 三形 | ✓（command/cwd/runAs?/timeoutMs?） | ✓ allowlist-gate.ts 在位（TRIMC 键·grep 计数 2） | ok=true·jobCount=17·degraded=false(cf=1) |
| **RMC 河源 8710** | ✓（healthz service=trirmc·storePath=JSON store 实锚复验） | ✓ 同 MMC 族 | ✓ | **活体零 gate 件**（差补点·见 §二） | ok=true·jobCount=7·degraded=true(cf=14·设计内形照守·n1 读数一致) |

**MMC 验证成立**（agent-core 形升格=统一形成立·零差补）；**M 面 payload 无 roleId/systemPrompt 槽=定谳④「M 面不携不解析」现状合法**零差补。唯一实质差补点=RMC 活体无门（n1 部署漂移实锚·挂账 P2 项本节点闭）。

## 二、RMC 差补施工（差量注入形·禁盲覆盖）

- 双端版本差勘定：河源活体顶 fe6acdf（dsh 修形谱·领先）≠本机副本顶 6969015（gate 接线谱）——routes.ts md5 双端分叉实锚→**整文件覆盖禁·差量注入形**。
- 落位三步：
  1. **gate 件整落**：本机副本 allowlist-gate.ts（md5 f6e534f37a3719d6d5ca0d587f693e60·TRIRMC_CRON_COMMAND_ALLOWLIST 自键精确等值 fail-closed）→scp -J sg 二跳→河源 /srv/fleet/TriRMC/src/cron/（fleet 属主 chown+644）
  2. **routes.ts 差量注入三点**（python 远端手术·锚唯一性断言 assert count==1 三锚全过才动笔）：import 行（L11 后）+POST addJob 门段（validate 前·对齐 CA-01 正形门先于 validate）+PATCH 门段（updateJob 前）——160→171 行（+11=import 1+双门段 10·数学合）
  3. **活体仓 git 留痕**：fleet 属主 git commit 限路径（禁批量 add——工作区 dist-bak 群不卷）=顶 5b2bed6
- 回滚锚：`routes.ts.bak-b1-n4-20261217T103032Z`（6184 字节·落位前备份）

## 三、三读数（加签附条件·如实载）

1. **落位 md5 双端**：gate 件 `f6e534f3…` 双端全等 ✓；routes.ts 注入后 `8dc1357c…`（171 行·门段三点 L12/L99/L128 在位探 ✓·与副本同位形）
2. **生效探针**：文件级门段三点在位 ✓——**落位≠生效雷钉照守**：daemon 未重启仍跑旧进程（门行为生效候重启窗令·重启面四步全护届时照守）
3. **现役零扰断言**：落位前后 healthz 对表 ok=True·jobCount 7→7·degraded=True(cf=14) 不变——daemon 零扰 ✓

## 四、五护栏逐条对表

| 护栏 | 执行 |
|---|---|
| ①落位≠生效 | ✓ 文件落位零触进程·生效候重启窗（毕报如实载「未生效态」） |
| ②重启面四步全护 | **未触重启**（本节点只落位）——四步条目录案备·候重启窗令届时照守 |
| ③值面零出机 | ✓ 读数只投影结构面/md5 hash 面·job payload 值面零出机 |
| ④fleet 属主纪律 | ✓ 全程 sudo -u fleet（mv/chown 归位·git add/commit 限路径·root 残留零） |
| ⑤机位断言先行 | ✓ sg 8712/河源 8710 healthz 先探后落·机位矩阵照 |

## 五、技术债标记

- 门行为生效候重启窗=落位与生效间存在窗口（零风险期：门未活=现行为照旧·非新门半生效态）——重启窗令面候 COO/值席排。
- RMC 门键=TRIRMC_CRON_COMMAND_ALLOWLIST 自键（副本 gate 件原形照落·非 TRIMC 复用）——白名单值面配置=重启窗后部署面事项（现值面零出机未勘）。
- MMC command-handler.ts.bak-obs-20261010 观察档在位（非本节点面·照录不处置）。

## 六、使用依据

- n1 勘定卷（M 面读数基）/定谳卷六条/COO 加签五护栏（10:27:36Z）/副本仓 gate 接线形（CA-02 N4a 正形）
- 纪律参照：M 面 duty 施工面惯例+root git 归还属主+并行窗批量 add 禁

next_agent: 本席连走 n6（联测+白盒+contract 对表读数卷+tsc 绿+B1 毕报）。
