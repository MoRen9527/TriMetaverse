# tri-deploy.sh 定稿卷（B1-B5 六批部署实录沉淀·SDE 面·窗三 caller 改造部署面基座）

- **tree**: 20261213-tos-b5-supervision-ops（窗三对表协作项·COS 派工·BOD 排期考量）
- **date**: 2026-12-13（现查纪律·B5 部署段毕时点沉淀）
- **operator**: SDE（小布）
- **性质**: 六批部署实录→通用脚本定稿输入（J8 §五 tri-deploy.sh 通用脚本=挂账转本批落卷）——**本卷=定稿规格面（脚本体候窗三 caller 改造面一并落位）**

## §一 · 六批实录谱（2026-12-12/13·TOS 侧 /srv/deploy/tricompany/）

| 批 | release | 特有形 | 教训/定案 |
|---|---|---|---|
| B1 | 20261212T113909Z-e0e703d | 首部署·四轮构建迭代 | lock 跨仓污染形（弃 lock 用 install）/npm file: 相对解析位少一级（错位补 link） |
| B2 | 20261212T125911Z-67e43f3 | X1 隧道段+纯码 | node_modules 装位错位 link 补（TriCode 位） |
| B3 | 20261212T132607Z-56fb030 | board 规则面 | **实体化定案**（staging deps 面内 link 一律实体化——npm reify 清理盲区·B2/B3 两例并档）+数据分出复核缺口（家族第三例·缺省落点扫描候补正形） |
| ghost | 20261212T135552Z-6adb105 | G1 修复+deps 毕面复用 | **deps 毕面复用形**（在役 release node_modules 全 cp·零 install 零 reify 零错位）+**TriModel 顶实体化修**（B1-B3 三批 release 内 TriModel=staging 死链族勘修入位） |
| B4 | 20261212T174658Z-d3b18d2 | 双仓形 TC 侧 | 照 ghost 形全复用·deploy.log 5 档 |
| B5 | 20261212T224851Z-b72b833 | 监督运维+healthz 新三段 | 照族形·build.git_commit=unknown（archive 形零 git 元数据·身份锚=RELEASE.json sha） |

## §二 · J8 九步管线定稿形（六批收敛·步级规格）

1. **定版本禁浮动 ref**：主锚=push TOS bare 后 `git -C /srv/git/<Repo>.git log dev --oneline -1` 对表（显式 push→顶对表两段）——**TC 仓 remote 面**：`git push ssh://tos/srv/git/TriCompany.git dev:dev`（显式 URL· Tos bare 顶读数即部署锚）
2. **archive 导出**：`git -C /srv/git/TriCompany.git archive <SHA> | tar -x -C $STG/TriCompany`（staging=`/srv/deploy/staging/<YYYYMMDD>dT<HHMMSS>Z`·UTC 形）
3. **deps 面**（B5 终形）：
   - `cp -a $CUR/node_modules $STG/TriCompany/node_modules`（毕面复用·零 install）
   - `cp -a $CUR/node_modules/trimodel $STG/TriCompany/TriModel`（**TriModel 顶实体化**——死链族勘修正形）
   - `cp -a $CUR/packages/agent-core/node_modules $STG/TriCompany/packages/agent-core/node_modules`（git 零 track·archive 不含）
   - **deps 零变面判定**：diff 主锚 vs 前批 package.json/package-lock 零变→毕面复用；变→staging 内 install 形（弃 lock）
4. **构建**：`export PATH=/opt/node22/bin:$PATH`+`npm run build`（两段 agent-core+root tsc）→**face 断言链**（照批次面集逐件 ls——B5 面=server/task-supervisor/board-store/trilc-executor 四件起·逐批面集增）+`B<N>_BUILD_OK` 形显式断言
5. **RELEASE.json**：sha（全 12 位起）+gate ref+deps 面+**files 哈希**（face 集逐件 sha256）+build_identity 段（B5 起）+批次特有注——**语面歧义勘正先例**（B3 board_event_log 面=双名实锚单文件·RELEASE 键如实注=语面歧义非缺）
6. **封存**：`chmod -R u+w $STG`→`mv $STG $REL`→`chmod -R a-w $REL`——**序微调定案**（B1 序：a-w 后 mv denied 源删除被拦→u+w 回→mv→a-w·mv 途中非封存秒级窗·current 未指零消费）
7. **切换**：`ln -sfn $PREV previous`（previous←current 原值自联）+`ln -sfn $REL current.tmp && mv -T current.tmp current`（原子切）
8. **生效**：`sudo systemctl restart tcos`→sleep 3→**三读数**：MainPID 换新+CWD=/proc/<pid>/cwd 对表=新 release+healthz（auth.caller/daemon 双 true+uptime 重置+**批次新面段**照面读——B5 起 supervisor/board/build 三段）→**缺省落点扫描**（B3 教训正形：`ls $CUR/data` 预期 No such——release 内 data/ 零断言）
9. **记录**：deploy.log JSONL 追加（ts/release/action=deploy/prev_release/note）——**审计链连续形**（B1 起 6 档零断）

## §三 · 数据分出键族（B3 教训正形·部署后复核段）

- **EF 三键族断言**：TCOS_AUDIT_PATH+TCOS_DISPATCH_JOURNAL+TCOS_BOARD_DATA_DIR 三行 grep=1 逐键
- **board 数据位现势**：/var/lib/tri/tricompany/board/ 四件面（members 六成员版+tokens env+bak+event-log）
- **缺省落点扫描**：release 内 data/ 零（任一 store cwd 缺省路径命中部署位=FAIL）
- **纯码部署面**：零 env 变更批=键族保持复核（B3 照形）；env 变更批=变更键具名+值面管道形（D-46）

## §四 · env/凭据管道形（D-46 全程正形）

- **值面零出机**：token 类=本机档抽值→PowerShell/bash 变量→ssh stdin→TOS python server-side 读 stdin 改 EF（零命令行零 transcript 零落卷）——B4 takeover/FSD 同形互证
- **EF 单引号壳**：TCOS_CALLER_TOKENS/TCOS_DAEMON_TOKENS 类 JSON 键=`KEY='{...}'` 单引号包形（systemd literal）——python 读=`.strip(q+chr(13)+chr(10)+" ")` 单调用全字符集（双段 strip 顺序坑实锚）
- **生产探针法**：server-side python 读 env+HTTP POST→读 HTTP 码读数·值零打印——对表法=sha256(值)==预期哈希 布尔读数（B3 六成员形照）

## §五 · 回滚锚三层定稿形

1. **release 层**：previous←current 自联（原子切段自动）——`readlink previous` 对表+current 一键回切形 O(1)
2. **unit 层**：drop-in deploy-current.conf（WorkingDirectory=current）删+daemon-reload+restart=仓内直跑回退形
3. **代码层**：前批主锚 commit revert（本地仓）
- **TriRLC 侧（双仓批特有）**：dist-bak-pre-b4-<ts> 备份面+git revert 面（01a38ad worktree 收口后 git worktree remove+junction 断链先于 remove 防 PS 穿链接）

## §六 · 脚本体骨架（定稿签名·候窗三 caller 改造一并落位）

```
tri-deploy.sh <repo> <sha> [--faces f1,f2,...] [--env-change note]
# 步 2-9 照 §二规格·参数面=repo 名/sha/face 集/env 变更注
# 值面管道段独立子脚本 tri-deploy-env.py（stdin 形·D-46 面）
# deploy.log 路径=/srv/deploy/tricompany/.deploy/deploy.log（JSONL 追加）
```

—— 小布（SDE·m-sde·tri-deploy 定稿卷）·卷面时戳=commit 时戳（date 现查纪律）

## 定稿后教训增注（2026-12-13 11:24+08·BOD §三五五 请入·COS 承录笔）

- **教训①**：部署脚本=完整运行形（dist+依赖闭包一体）——TriCade 位更新初版漏依赖闭包·CEO admin 窗实跑抓出（三缺包 ERR·dist.bak.20261213-111256 实锚）——**部署面产物必须含运行时全量（拷贝形要 junction 内容形非链接形）**。
- **教训②**：依赖勘验以构建真源 package.json 为准——快修「三缺」勘验过度（claude-agent-sdk/sdk=TriCade 位旧遗留非依赖）——五包 v2 一步到位·**勘验对象错=过度修补族**（先对真源再定修补面）。

（挂账销锚：TriCade 位 trirlc 新名达成·验证点 B=Usage: trirlc 实锚·BOD §三五五 63737a34f·回滚线 dist.bak.20261213-111256 保留候窗清）
