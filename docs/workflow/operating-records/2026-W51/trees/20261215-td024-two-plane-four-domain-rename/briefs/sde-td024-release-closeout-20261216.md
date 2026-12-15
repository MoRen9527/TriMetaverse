# SDE release 收口卷 · TD-024 即刻窗（CEO 00:36:51 令·CTO 执行单·门③ PASS 后部署段毕）

- sourceOfTruth: 本卷（SDE 归口·TD-024 release 窗 2026-12-16 00:37-00:56+08 即刻执行正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令链: CEO 00:36:51「现在就 release」→ BOD 转令 → CTO 执行单（①②③序+门④⑤ STE 随窗）→ 窗内拦路呈裁 → CTO 裁 **(B) 手工续段**（00:48·A 案转挂账）

## §一、scripts 9 件（①毕 ✅·commit 93c1be0）

- **实改 1 件**：scripts/ops/liveness-probes.ps1——LP-02 daemonTargets 四名 trirlc/trimlc/trirmc/trimmc→**rlc/mlc/rmc/mmc**+LP-06 healthzOut 键查找（L177）/anchor（L182）/note（L198）同键族一致改，共 **7 处**；PS Parser parse OK+旧键 grep 归零双自检；state miss 计数器按 name 键=改名后计数重置（良性如实注）；本机 schtasks 与 TriRLC/TriMLC/TriMMC cron jobs 零 liveness 引用（运行位=本仓工作区即活体形）
- **边界留 10 件（照派工单 §三逐件定性）**：dp007-signoff-gate.sh+test 8cases+README（/var/log/trirmc=河源机位真实路径·改则断）｜r51-adopt 三件（systemctl trirmc=河源真实单元名）｜dispatch-journal-daily-report.mjs（DOMAIN_KEY_ALIASES 别名表正身·同 src/os 门①例外定性）｜board-bootstrap.mjs（一次性已消费·memberId=board 成员标识非域键）｜fix-notify-tests.py（一次性已消费修复器·硬编码 TriMMC 绝对路径+精确匹配块·改则破坏重放一致性）
- **已在 42bfa58 批内修毕 4 件**（现势 grep 零命中）：launch-seat.windows.ps1／seat-model-tier.ps1／triladder.ps1／tcos-probe.mjs
- **链路**：commit 93c1be0（parent=42bfa58 纯快进）→ dev ff+**sg-server+GitHub 双推双验齐**（ls-remote 双顶=93c1be0）

## §二、tcos.env 键迁移（②毕 ✅·MIGRATION-OK）

- 备份=tcos.env.bak-20261216-td024-keys（fleet 600·迁前全量）；env_file 符号链接 ~/.config/tri/tricompany.env→真 env（tri-deploy manifest env_file 字段漂移拦路解·单源不复制）
- **daemon 表 4→8 键**：新增 mmc←trimmc·rmc←trirmc·rlc←r-local·**mlc=新生成**（openssl 级 secrets.token_hex(32) 机内生成·零出机）；旧键 trirmc/trimmc/r-local/trirlc 双读窗保留（窗控=条目存在性·窗闭=下一 release 窗 SDE 清键）
- **caller 表 4→8 键**：新增 m-duty-cos/r-duty-cos/r-cos/m-cos 各新生成·旧键 dev/trimmc/trirlc/ceo 双读窗保留；值全异断言+JSON 重解析断言+600 权限保持
- **对位核（布尔面·CTO 采认归档）**：daemon trirlc==r-local=**True**（TriRLC 同源双键自洽）；==TCOS_TOKEN_RLC=False·==TCOS_TOKEN_MLC=False→**「实配 TriMLC 侧」不成立·env 无误配·TD-024 返修 trirlc→rlc 勘正与实配一致终局实锚**；daemon trimmc==TCOS_TOKEN_MMC=True（MMC 一致）
- **caller trirlc 腐蚀值·CTO 终裁（00:54+08 令）=留死键随窗清**：理由——trirlc=主控名键 D3 已裁退役方向·修为独立新 token=给退役键续命（bod 误用通=身份混淆面回归）；死键窗内行为安全（不匹配任何调用=401 自然拒）·**零动作即最优**；清理随下一 release 窗 env 清理窗闭动作同批（D3 双读窗窗闭项并单：清 dev/trimmc/trirlc+caller trirlc 死键同批）。原详读留档：值=dev token 前缀+粘附旧整行 `TCOS_CALLER_TOKENS={...}` 字面（append 腐蚀族形态）·修复→dev+trirlc 同值双键→新码多命中 401 歧义面伤 bod 调用

## §三、TOS release 部署（③毕 ✅·两拦路·CTO (B) 裁手工续段）

- **release**：REL_ID=**20261215T165040Z-93c1be0684c4**（sha=93c1be0·=gate tip 42bfa58+SDE① scripts 批·src/os dist 面与 42bfa58 零差·scripts 不入 dist）；bare fetch 11434a8→93c1be0（TOS /srv/git/TriCompany.git·tunnel key 通道）
- **三读数**：MainPID 148851→**152041** 换新 ✓·CWD=/proc 实读=新 release 路径 ✓·healthz HTTP 200+routes_loaded=true+auth caller/daemon 双 true ✓
- **三断言（CTO 指定）**：current→新 release+previous→**11434a8**（回滚基线保位·零断链）✓｜healthz 三键+**supervisor.last_sweep_at=2026-12-15T16:51:10.667Z 非空** ✓｜RELEASE.json sha==93c1be0 断言 ✓
- **拦路①（步 3.5）**：deps_extra_copy 源缺 `packages/agent-core/node_modules`（archive 只带 tracked+复用步只拷顶层 nm）→ set -e 中止·**切换未动零现役影响**；11434a8 RELEASE.json「agent-core nm copied」=前窗 FSD 手工补拷=脚本潜伏缺口实锚；CTO 裁 (B) 手工续段补拷自 current
- **拦路②（faces）**：manifest faces 注册 dist/os/* 系陈旧布局（真值=dist/src/os/*·与 ExecStart/现役进程实读/现役 release 三面一致）——build 实际已全成（root build=agent-core+tsc 双段 ✓）
- **拦路③（env 断言）**：tri-deploy pre_activate `. sourcing` 形对 tcos.env 方言必炸（TCOS_DAEMON_ROUTES 值含 `{url:` 未 shell 引号·systemd 无 shell 语义故服务侧正常）——改 grep 提取形续段
- **回滚姿态**：`ln -sfn releases/20261214T184953Z-11434a8 current.tmp && mv -T` + restart tcos——env 双读窗旧键仍通+journal append-only+读面别名=零断链 ✓

## §四、活体探针（④毕 ✅·PROBES-ALL-PASS）

- GET /v1/seats：**domains sorted=['mlc','mmc','rlc','rmc'] 四键硬断言 PASS**（门②活体面）
- dispatch 读面别名归一：/v1/dispatch/journal（x-tos-caller: dev 双头·200）tasks=21·target_domain 分布 **{rlc:11, rmc:7, mlc:3}·旧键残留 0**
- **:msg_id 单点**：fsd-b10-auth-r-cos-20261214-2012（落盘原域=r-local 旧行）→ 读面 **rlc** 归一 PASS
- journal 落盘原文零改写：155 行·sha256 前=后（5ae38662…）**hash 级零改写 PASS**
- 鉴权形态发现（如实录）：caller 鉴权=x-tos-caller+x-tos-caller-token 双头（server.ts L217-218）·非 Bearer——探针首探 401 为形错非 token 错（T 长度 64 ✓）
- 门④⑤（D3 新键鉴权实测+TriMLC 直通探针）=STE 随窗执行位·活体已就绪（新键在表·200 形探针通路已验）

## §五、河源/本机 env 对表（⑤毕 ✅·若涉=不涉）

- 河源 trirmc.service：TRIRMC_* 键族+EnvironmentFile=/srv/fleet/trimodel-data/api-token.env——**零 TCOS_* 键**；本机 TriRLC：**零 TCOS 键**——两 daemon 侧零 TCOS 键在配（DEM-035 候窗接线时按 D3 新域键形配 mmc/mlc/rmc/rlc 对位）·本窗零涉零改

## §六、值面纪律事故自报（诚实链）

- 00:44 TOS env 盘点掩码 sed **静默失配**（掩码兜底「值段全替」教训正中——正则单点匹配失败=整值漏掩）→ **4 daemon+3 caller token 值进本会话上下文**（本地 transcript·未外传）；处置=后续全部读数改机器侧布尔/hash 比对零值出管道+**token 轮换候窗项**（D-46 先例形：不立即·触发器+顺手窗）+本卷如实载

## §七、挂账并录（候窗不催）

1. **(A) 案挂账**（CTO 裁转）：tri-deploy.sh deps_extra_copy 源缺回退自 current 复用（镜像 11434a8 手工形机制正形化）——候下一自然窗补丁+测试+BOD/CEO 报备（闸脚本改动呈报纪律）
2. manifest 注册漂移两笔：faces dist/os/*→真值 dist/src/os/*；env_file ~/.config/tri/tricompany.env（已 symlink 过渡）→宜正名 /srv/fleet/tcos-env/tcos.env
3. env sourcing 方言缺口：tri-deploy pre_activate `. file` 形对 tcos.env 方言必炸（grep 提取形替代·挂账并录）
4. supervisor build.git_commit=unknown（11434a8 同形·既有面·RELEASE.json 在档可溯）
5. journal 读面 count=21（内存任务面）vs 落盘 155 行——读面口径如实观（行为=现役形·非本窗引入）
6. releases 目录 10 项 vs retain=5——prune 候窗（tri-deploy prune 动作现成）
7. token 轮换候窗（§六事故伴生）
8. tcos.service unit 主 WD=/srv/fleet/TriCompany 陈旧行（drop-in 覆盖为 /srv/deploy/tricompany/current 在役——unit 文件候窗清）

## 使用依据

- CTO 执行单（00:37+08）+CTO 拦路裁 (B)（00:48+08）+派工单 cto-td024-dispatch-20261215.md §三边界/§四分工
- STE 门卷 ste-td024-gate123-20261215.md（门①②③ PASS·tip 3377d26·SDE 窗就绪明示）+FSD 收口卷（§五.4 scripts=SDE 线）
- TOS 活体读数（本卷全程·值面零出机·fleet 形）+tri-deploy.sh/deploy-modules.json/deploy.log J8 正身
