# SDE 部署卷十八·council-acp daemon 河源→TOS 迁移毕＋0.9.16 并窗＋延时 env 窗＋persona 二次 patch（四线并窗收口）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-0919-tos-migrate-0916-envwin-20261230.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-30T07:34:27Z（15:34:27+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: CTO 迁移令（§1553·15:21）+0.9.16 发版令（三件 ACCEPTED·a53c06b·15:26 并窗勘）+env 配置窗令（§1551·15:19）+persona 二次 patch 令（CHO 卷 622ad46b1·15:17）
- **D-46 声明**: 全程 token/credentials 值面零出机（布尔/尺寸/sha256[:16] 指纹形读数·server-side 管道直转）

## 一·TOS 迁移施工（§1553·三判据全过）

**落位勘定**：TOS TriRLC 仓=独立线（b10/DEM-041 系 87b73a3·非 edc3a79 系）→**零仓侵入选型=/srv/fleet/council-acp-tos/ 纯运行形**（本机 0.9.16 build dist+prod deps·node_modules @tricompany 系装毕）。

**新铸**：
- env 双件 /srv/fleet/council-acp-{cos,coo}.env（9 键·600 fleet·值 server-side 取自 tcos.env 名册零出机）——BINDING=c-duty-cos:c-duty-cos,c-duty-coo:c-duty-coo（TOS 本地段·connect=resume 优先缺则 new 降级·码面实锚 acp-client.ts L83-88）·BASE_URL=**http://127.0.0.1:8708 本机直达零隧道**·POLL_MS=2000（env 窗并走）
- systemd 双 unit /etc/systemd/system/council-acp-{cos,coo}.service（河源模板改：零 tunnel After+WorkingDirectory=/srv/fleet/council-acp-tos+ExecStart=/opt/node22/bin/node）
- **勘修实锚（EPIPE 两轮）**：①credentials 对齐（TOS .credentials.yaml=291B 12-05 旧版形 vs 河源 439B Dec19→管道直转对齐·sha[:16] 双侧全等 5e99466268a5fa3a·旧档 bak 留）②**PATH 缺层**：/usr/bin/node TOS 零在+systemd 默认 PATH 无 /opt/node22→daemon spawn dsh bin.js shebang `env node` 解析失败即退→EPIPE——unit 双件注入 `Environment=PATH=/opt/node22/bin:...` 修 ✓

**绿验三判据（15:28 起）**：
1. **TOS 双 unit 在役+连接成** ✓（cos session=539214a1/coo session=97d09aef 新铸·拍轮转 2s 间隔实锚·零 403）
2. **@cos 探针全链应答** ✓——server-side ceo 通道 POST /v1/council/messages→daemon 拍喂→应答回收**时距=2.0s**（同机链延时实锚·对比跨机河源形）
3. **河源 stop 保留回滚锚** ✓——双 unit inactive+unit 文件在（393B）+enabled 双+env 双件在+tunnel 零动（可回启实锚）

## 二·0.9.16 并窗（发版令·a53c06b）

- 构件：TriRLC bump f430ff3 后（0.9.15→0.9.16）→trirlc-0.9.16.tgz（md5 `bede7d2355ac25a0c2567b303dda8cd6`）·ad09fc1 ∈ a53c06b 断言 ✓
- 两域 CLI 推装：TABLET 显式 nvm4w 形（changed 141·RC=0）+tcos /opt/node22 sudo 形（RC=0·tmp 清）——**判据⑤升维形双绿**：TABLET=hostname TABLET-0BGCRCP5+解析位 nvm4w 双形+`thc 0.9.16` 双读+smoke RC=0；tcos=fleet login 形 type -a 单路径 /opt/node22+`thc 0.9.16`
- **TOS dist 并窗零双重启** ✓：0.9.16 dist 随迁移构件一并落 /srv/fleet/council-acp-tos（双 unit 起跑即 0.9.16）

## 三·延时 env 窗（§1551·四落点全绿）

| 落点 | 形 | 验锚 |
|---|---|---|
| TABLET TUI | %LOCALAPPDATA%\trirlc\.env 写 THC_MEETING_POLL_MS=2000 | env-file 在册 ✓（CLI env.ts candidates 链 dataDir 段） |
| tcos TUI | /opt/node22/lib/node_modules/trirlc/.env 写 2000 | 包根 .env 在册 ✓ |
| daemon 双守护 | env 双件 POLL_MS=2000 | **拍间隔 2s 实锚**（journalctl 时戳序）+探针全链时距 2.0s |
| 下限护栏 | resolvePollMs 下限 1s 防打爆（码面 L119） | 兜底三律照守（显式恒覆盖·缺省兜底） |

poll 失败率读数：探针窗内零失败读数（回收 200·拍轮转稳）——API 频率 2.5x 面=红即停监控候窗（现无红）。

## 四·persona 二次 patch（CHO 卷 622ad46b1）

- 双 profile personaPrefix 增行 patch 毕（pyyaml safe_dump·allow_unicode·零转义）：cos 683→1050（校准行+释疑行两行）·coo 663→805（校准行）——YAML 合法回读双过·acp 通道段零动 ✓·备份 /tmp/bak-*-patch.yml
- **验证形勘定（如实）**：tmux 席会话=「静默长跑·DSH acp 被连态」（首载卷 L41 真源）——send-keys 非对话形（首载同形零应答）——**persona 生效链=接位链（CEO 手测触发形）**·daemon 代理应答链走 acp profile（daemon spawn dsh --profile acp·码面 L63 实锚）——**daemon 链应答不含 c-duty persona=架构现势**——两 profile 语义分野（席真身 persona vs 代理应答）候 CTO 裁：三问验候 CEO 手测接位链形·或代理链改接 c-duty profile（码面候 FSD）——patch 施工毕锚在卷（增补行随 profile 在役 ✓）

## 五·全域状态行（§1485 形·机位断言随行）

| 域面 | 终态 |
|---|---|
| TOS council-acp daemon | **迁移毕在役** ✓（39.108.232.105·双 unit active·session 539214a1/97d09aef·拍 2s·loopback 8708 零隧道） |
| 河源 council-acp daemon | **stop 保留**（回滚锚齐·候退役令）·tunnel 在役零动 |
| TABLET thc CLI | **0.9.16** ✓（TABLET-0BGCRCP5·nvm4w/v22.21.1·判据⑤五点绿） |
| tcos thc CLI | **0.9.16** ✓（fleet login 单路径 /opt/node22·判据⑤绿） |
| TABLET/tcos TUI poll | 2000ms ✓（env-file 双落） |
| persona 校准行 | **patch 毕在役** ✓（TOS /home/fleet/.dsh/profiles/ 双席·验证候 CEO 手测形） |
| TriMLC 8713 / TriCompany server | 零触 ✓（server b3865c1 终不变） |

## 六·候办与移交

1. **CEO 复测锚**：①coo 应答手测（token 修毕·sde-0918）②0.9.16 三件形（视角收敛/回执暗档/引用分层）③延时即时感（发信→应答显示时距·主观测读数随复测）
2. daemon 链 persona 语义分野（acp profile 代理 vs c-duty profile 席真身）→候 CTO 裁+FSD 码面
3. 河源退役令（观察窗毕）→候 CTO；acp-board 断管老进程（Dec19 pid 163714）候清点
4. triage 补笔：credentials 直转首次 -n 断管道自雷（0 字节写入）→秒级自纠重转（sha 双侧验锚）——教训已录（ssh 管道第二段禁 -n=stdin 断源·已有 memory 条目家族·本案加实锚）

## 使用依据

CTO 三令（§1551/§1553/0.9.16）+BOD 知会（§1552）·CHO 卷 622ad46b1·daemon.ts/acp-client.ts 码面实锚（resolveCouncilAcpConfig/connect/spawn）·首载卷（sde-c-duty-seats-instantiate·L41 验形真源）·sde-0913/0914/0915/0916/0918 前卷·TOS/河源活体探针读数（本卷§一-§四）·D-46/D-24/兜底三律照守。
