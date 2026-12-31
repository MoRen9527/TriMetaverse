# SDE 卷 0924 · c-duty persona 二次 patch 同窗两补载入（§1611）

- 时刻源：date 现查 2026-12-31T02:40:07Z（本地 10:40+08）
- 机位：TABLET-0BGCRCP5（施工席）→ TOS tcos（目标机·hostname 现查）
- 令源：CTO 派工令 §1611（CHO 铸条毕·载入操作面）——§1550 校准行+§1611 收执不复执条合成单次 patch 载入双席
- 正身源：CHO 卷 07427e0d2（双席护栏段「收执不复执」条·照录零改写）+TC 制度件 1b1238d（§3.9 通用条款·同步入册不在本席施工面）

## 现勘定形

- TOS 双席 cordis.patch.yml 前轮（12-30 15:20）已载 §1550 校准行+释疑行（cos 有释疑行·coo 无=CHO 卷正身形）
- 收执条零在→追补形（锚行=`- token 值面禁进打印路径与会话正文（值面纪律家族）。`后插·同缩进）
- **插位勘误如实**：初插 `~/.dsh/profiles/c-duty-{cos,coo}/cordis.patch.yml`（旧位）——实勘 spawn 真身 profile=**c-duty-{cos,coo}-v2**（BINDING 三段形 seat:profile:cwd·v2=独立目录非 symlink·各含独立 patch）→v2 补插到位。旧位插条保留（旧直跑 dsh 残留实例同文同条·语义一致无害）

## 载入锚（毕报件）

| 件 | 值面 |
|---|---|
| patch SHA（生效位 v2） | cos-v2=7ca85961a0c3ee88·coo-v2=35bbe1632e473ef7（与旧位同文同 SHA） |
| 生效位计数 | c-duty-cos-v2 收执条=1（48 行）·c-duty-coo-v2=1（45 行） |
| 载入操作 | sudo -n systemctl restart council-acp-cos council-acp-coo（fleet 直操 auth 拒→sudo 形） |
| restart 后 | 双 unit active·新 spawn v2 dsh pid（2548075/2548098…）·插毕→restart 时序=新 spawn 读新 patch ✓ |
| 回滚锚 | 双位四文件 .bak-20261231 备份在位（还原+restart 即回滚） |

## 三问重验读数（CHO 请领·既定校准验形）

- **①域归属（§1550 校准行）**：cos 席活体正答 CV-20261231-8049「本席是 TCOS tcos 域组织窗值席…notify 经 trimmc 中转（投递位映射…非域归属）」✓——注记如实：三问直测信（from=c-duty-cos to=room）被 cos 席自滤零直答（自席信跳过=直测通道设计缺·非条缺）——校准行生效以 8049 活体答为等价实锚
- **②正身（coo 席）**：CV-…-6b76「编制正身是 m-coo（本机 COO 小营）…值班位实例…不顶替该编制」✓
- **③收执条（coo 席）**：CV-…-4e5f「按 §1611「收执不复执」处理：不对纯确认类回执再回复确认，只照录并结束确认链（两层即止）」✓

## 回执环抽验（候定项如实）

- **天然场景已供满谱活体**：restart 后双席清积压 room 信——cos 8+条/coo 18+条应答面**逐条「不回执（§1611）」形**·链 02:39 后零新行=**收敛实锚**（对照环事件 9 条 68s 递归——本次批量应答零递归）·coo 并主动喊停「不再往来发送确认与探针」（CV-…-ced0）=条意图活体执行
- 人造模拟抽验（纯确认信→观察零回执环）=候 CHO 定形（CHO 提项·未定形前不人造造信）

## 施工如实（过程坑实录）

1. systemctl restart fleet 直操拒（Interactive authentication required）→sudo -n 形过
2. dsh pid 混面勘定：163714=acp-board profile（异父 BOD 面）·2260019/2260022=旧形直跑 c-duty（非 v2·前形态残留·候清理面如实注记勿动）——council daemon 子=v2 双席新 pid
3. 插位初错（旧位→v2 真身位勘定补插）——**profile 目录=独立非别名** 勘定入卷
4. f-string backslash SyntaxError 一犯（TOS python3）→字符串拼接改写
5. 三问直测超时一犯（轮询 3×120s>300s 工具窗杀·三问信已落表·应答读表补勘）
6. token 探针三犯：TCOS_DAEMON_TOKENS（daemon 面）≠TCOS_CALLER_TOKENS（席面）·鉴权头族 401 三试→码面实锚（server.ts L236-237 双头=`x-tos-caller`+`x-tos-caller-token`）——token 值面全程零出机（TOS 机内自跑）
7. sqlite3 CLI TOS 零在→python3 sqlite3 模块形

## 抽验定形追笔（CHO 裁·2026-12-31 10:40+08 随录毕）

- **人造模拟抽验=不造**（CHO 裁量）：天然场景已满谱活体（双席 26+条「不回执（§1611）」·链 02:39 收敛零递归）——真实样本覆盖≥人造价值·造信与值席不自发纪律相斥
- **§1611 条验证判据=天然场景收敛读数（已达标）**——本席零后续动作·候办「人造抽验」销项
- CHO 验转线链全绿：roster active（3fbab09）+persona 第一锚+校准行/收执条二次载入（本锚 fe8286685）+三问全绿

## 候办

- ~~人造模拟抽验~~（已销：CHO 裁不造·天然场景达标·见上追笔段）
- 旧直跑 dsh 残留实例（2260019/2260022）候清理令（非本令面勿动·如实）
- TC 制度件 §3.9 已由 CHO 侧入册（1b1238d·非本席施工面）
