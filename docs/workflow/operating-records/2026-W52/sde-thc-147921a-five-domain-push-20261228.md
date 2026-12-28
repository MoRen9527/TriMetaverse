# SDE 部署卷四·thc 147921a（渲染修+改铸全链）五域终端连发

- **sourceOfTruth**: docs/workflow/operating-records/2026-W52/sde-thc-147921a-five-domain-push-20261228.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-28T14:43:42Z（date 现查·值守线 23:35 前）
- **执行席**: m-sde（小布）
- **令源**: CTO 裁令即发（「候令即发令文=本信」22:33·tip=147921a+改铸全链自构建·TABLET+五域连发·**daemon 面不动照役**分面裁）+ COS 补发推装令（§1357 照守·构件身份以 hash 为准）——双令一致
- **构件**: TriRLC dev tip 147921a（§1426 件①发信回执视图化+@席名 MVP·含 fd71011 别名全摘改铸+ef13029 三令并铸全链）npm pack → trirlc-0.9.2.tgz（395713B·md5 `2fd1f5e8997985e782cef8c211f4c0c4`）

## 一·五域终端全点表（终态）

| 终端 | thc 版本 | supreme 形 | 回执特征（147921a 在场） | 通道 |
|---|---|---|---|---|
| TABLET | 0.9.2 | 2 | 1 | 本地 npm i -g |
| TOS | 0.9.2 | 2 | 1 | scp→sudo env PATH npm i -g（root·/opt/node22） |
| sg | 0.9.2 | 2 | 1 | scp→npm i -g（fleet） |
| rhy | 0.9.2 | 2 | 1 | cat 管道→npm i -g（root·-J 链） |
| sfc-pro | 0.9.2 | 2 | 同构件 md5 等效 | TOS 两跳 scp→npm i -g（Windows 主目录落件） |

全站 tgz md5 对表一致（2fd1f5e8）。别名四路拒：TABLET 实测（summit/hightop/tophigh=unknown meeting flag 教学拒·--supreme 正形通=§1405 顶层化设计入会）+ sg 跨域抽验拒 ✓；其余三终端=同构件 md5 等效。

## 二·构建面如实（TS7006 债）

- 新 worktree 构建 tsc 报 **TS7006×13 全在 src/server/app.ts**（daemon 面文件·147921a diff=纯 cli 面三文件零触碰）——ef13029-era worktree 同环境重 build 同炸 13 错=**依赖漂移型既有类型标注债**（非渲染修引入·emit 未阻·运行时零碍）
- cli 面产物全 emit 新态（22:35）——**daemon 面不动照役**（CTO 分面裁照守：sfc-pro 8711 dist 12-23 代/TOS tcos.service 5d8dc75 代均未触碰）=债零消费面
- 债录候 FSD（app.ts 13 处隐式 any·新 @types 下阻断严格 tsc 全绿）

## 三·施工坑如实

1. 新 worktree 缺 node_modules=build 炸——npm install 先行正形
2. TOS global npm 三层坑链：`sudo -u fleet npm`（PATH 丢）→`sudo bash -lc npm`（root profile 无 node）→**正形=`sudo env PATH=/opt/node22/bin:... npm`**
3. sfc-pro Windows 机 scp `/tmp` 不存在——正形=落用户主目录（C:/Users/administrator/）+certutil md5 验

## 四·CEO 复测锚与毕报

- 本机非交互冒烟：thc --meeting --supreme 入会降级态运行 ✓（TUI 两视图+发信回执一行卡片形=CEO 新开终端手测终验）
- 毕报：CTO（五域对表+渲染修特征+别名四路）+ COS 集转呈（CEO 候本机更新 22:32 时点对表——22:4x 窗毕）

## 五·回滚态

- 各终端回滚=重装 ef13029 tgz（在档可重打）；daemon 面=零触碰零回滚需求
