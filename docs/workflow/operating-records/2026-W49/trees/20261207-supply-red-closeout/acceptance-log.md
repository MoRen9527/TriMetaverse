# 供给红两修面终窗验收卷（SDE·2026-12-07）

- sourceOfTruth: 本件（operating-records/2026-W49/trees/20261207-supply-red-closeout/acceptance-log.md）
- syncMode: write-time
- 收口判: C7c 正式 PASS（CTO 终判 2026-12-07T09:41:57+0800·D-47 原值）——供给红跨夜整案闭（12-06 23:59 首报→12-07 09:42 收口）
- 前置⑨: 8710 供给探针绿·GREEN（点火门三前置之一达成·余 C9 落码候+CEO 批候）

## 一、部署计划

- 目标: 河源 3333（trimodel·A 件 TriModel registry DS 名族 primary→deepseek-anthropic）+ 8710（trirmc·B 件 agent-core FALLBACK_MAP 补键）
- 版本锚: TriModel 240438f→**59bb96e**（ff-only）· TriCompany（agent-core）现检 **3a10989f**
- 回滚方案: git 面 ff-only 零破坏（240438f 可逆）+ 双 unit restart 前 MainPID 锚在案 + restart 失败即 journalctl 诊断呈 CTO；A 件 token 覆写未留 bak（旧值=401 错值无回滚价值·权威面 B 件未动）
- 自检清单: rebuild 五断言（pwd/tsc/mtime/primary 计数/旧面残留）+ restart 后进程 env 值面探针 + 四判据终验

## 二、执行序五步（每步自检）

| 步 | 内容 | 自检读数 | 判 |
|---|---|---|---|
| ① | TriModel ff 240438f→59bb96e | FF-SAFE·ff-only·client.ts 13 行=A 件修面 | ✓ |
| ② | TriModel rebuild（npm run build=tsc+copy-ui） | pwd 断言==/srv/fleet/TriModel·BUILD-OK·mtime dist>src（+23s）·primary 'deepseek-anthropic' 计 5（dist=src 对照）·deepseek-official primary/fallback 0/0·DS 裸 primary 空 | ✓ |
| ②' | agent-core rebuild（TC 仓·3a10989f 在检） | dist/loop.js 09:37:46 新·L47 'deepseek-flash':'deepseek-v4-pro' 白盒在 | ✓ |
| ③ | restart trimodel | MainPID 461748→470056·active·健康端点=/health（非 /healthz·勘正）=200 | ✓ |
| ④ | restart trirmc | MainPID 461668→470218·active·healthz ok:true·**进程 env TRIMODEL_API_TOKEN sha8=174bb298=A 件生效进程内铁证** | ✓ |
| ⑤ | 供给探针（check_model_supply 同构·零 override POST 8710·maxTurns=1） | model=deepseek-flash·loop_end=done·delta_len=2>0·byModel 单条零降档=depth0 等效·glm 名零出现·真 token 48（prompt36/comp12） | ✓ |

## 三、四判据终验

| 判据 | 读数 | 判 |
|---|---|---|
| Ⅰ 401 绝迹 | restart 后 pull_denied=0（对照 restart 前今晨窗口 6 次） | ✓ |
| Ⅱ pull 活源 | `[trirmc:keys] pulled fresh config (2 providers)`·refresh timer 900s | ✓ |
| Ⅲ sha8 双等值 | printf 裸值形 10b08be1×2/ae1dc981×2·管道形 174bb298×2/e70b51cd×2——两法下 A/B 双对全绿 | ✓ |
| Ⅳ 探针 | 补验（check_model_supply 原函数 import 直调）: `{"ok":true,"state":"supply-green","model":"deepseek-flash","delta_len":2}` | ✓ |

## 四、401 token 对表件（同窗闭）

- 分诊（CTO）: `[trirmc:keys] pull_denied 401`=8710→3333 card pull token 被拒（非 GLM key 族）
- 根因定性: A 件（trimodel-data/api-token.env）=今晨 00:03 守护化施工抄错面（8776d1dc 从未生效）·B 件（TriModel/.env）=11-16 稳态真值——mtime 铁证（A=00:03:36·B=11-16）
- 机理: 3333 unit 双 EnvironmentFile 先载 A 后载 B·systemd 同键后载覆盖→3333 校验 B 值
- 同族第二处: TRIMODEL_ADMIN_TOKEN 双漂（A=f9d1d129 vs B=e70b51cd）——并修
- 修形: A 件两行 server-side 值搬运对齐 B（零回显）+头注释防再漂·3333 零动·8710 restart 同窗生效
- 键名勘正: .env 无 ADMIN_TOKEN 行·真键名=TRIMODEL_ADMIN_TOKEN

## 五、取段法注（判据Ⅲ对表正形）

- 差异根式: 管道形（grep|cut|tr|sha256sum）=值段**含尾\n**（grep 保留行尾换行进 sha）；printf 形（printf %s 值|sha256sum）=值段**裸（无尾\n）**
- 对照: 我管道形 174bb298/e70b51cd ↔ CTO printf 形 10b08be1/ae1dc981——逐字复现吻合
- 排除记录: 引号/CR/整行三假说实证排除（三形对照全同·整行形=7877372d/e132eb29 双等）
- **对表正形=printf 裸值形**（尾\n=管道行为非值本身·跨宿主一致·CTO 定·验收单注记）
- 等值结论两法下皆成立（同文件同值段）

## 六、报备三件

1. B 件 3a10989f NOT-ANCESTOR 于 origin/dev——候推面开·归 FSD（CTO 催办在途）
2. TC 仓工作区 staged 老件 dist.bak-pre-rebuild-1004-0927/（10-04 暂存垃圾）——本窗未动·挂账候清
3. healthz cron degraded:true·consecutiveFailures:13=设计内常驻假红（已知形态·零动作）

## 七、GLM 面鉴权实锚注（CTO 审面注·2026-12-07 10:23 record）

GLM 面（8460 bigmodel 代理轨）鉴权实锚=**upstream.key 池**（/opt/bigmodel-h1-proxy/upstream.key·proxy.mjs 每请求读+重写 x-api-key/authorization）——**非 TriModel provider key**：3333 侧经 8460 代理被 key 重写（TriModel 侧 GLM_API_KEY 不被消费·空/任值皆可通代理）；8710 侧 agent-core 直连 provider 消费 GLM_API_KEY（不经代理）。防后人误诊 401 族：GLM 面 401 时先勘 upstream.key 池值（sha8=cdf631a8@2026-12-07）与 bigmodel 控制台态，勿误诊 provider key。

## 八、CTO 终判（留痕）

「C7c 收口正式 PASS·三件全闭·供给红整案收口」——技术面五层全闭（8460 假说→EF chain→card 三源→client.ts fallback 硬编码→registry DS 名族 primary 面+模块缓存+双 EF 漂移）·教训三件（模块缓存=重启窗完工判据进程内验证/构建跑错树/双 EF 同键后载覆盖=双源漂移）随窗后沉淀学习腿·D 系候选。
