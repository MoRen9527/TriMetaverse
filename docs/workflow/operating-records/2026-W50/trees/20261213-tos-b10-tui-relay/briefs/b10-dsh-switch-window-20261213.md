# B10 · dsh 缺陷修复切换窗收口卷（gateway 切锁版位·CTO 裁 ac8c9c693 采 b 形）

- sourceOfTruth: 本卷（COS 转 CTO 裁 16:44+08·SDE 施工读数正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: COS 派（b 形=gateway 切锁版位引用·三钉照守+随批两件：healthz 实测形随手修+旧位退役时点钉）
- 施工窗: 08:39:29Z 收令（HUD 原值）—08:42:06Z 收口（date 现查·node-status 锚同）

## §三钉执行读数

### 钉① 接形先勘（gateway dsh 形全谱）

- `gateway.mjs` L12 `const DSH='/srv/fleet/dsh-sg/dsh22'`（单点常量）·L13 `CWD='/srv/fleet'`·L11 `SESSION_ID=env BOD_SESSION_ID`
- 双路引用：askDsh（execFileP·JSON）+streamDsh（spawn·SSE）——同 DSH 常量
- **实用形=`--profile headless`**（dshArgs L58：`['--profile','headless','--approval-policy','never','--session-id',<id>,(—json),msg]`）——非 acp（关键定性面·翻案材料根）
- key 链=dshEnv() 展开 process.env（systemd EnvironmentFile=/srv/fleet/bod/bod-secret.env 载 DEEPSEEK_API_KEY len=35 实测活）
- 风险级=低（8709此刻无 bod-chat 在用进程·restart 秒级断·单点常量一行改+备份回滚锚）

### 钉② 8709 日志实锚先行（推定→实证）

- journalctl -u tcos-bod --since 2026-12-11 全窗：**零错误实录**（dsh_exit/ERR_MODULE/startup failed/empty_dsh/timedOut 零命中）
- 实证复现：旧位 headless spawn（EF key 注入）=**通**（model listing 成功+回复 OK）——**gateway turn 面未破·推定翻案**
- 破面收窄=**仅 acp profile 链**（部署件实锚 acp required plugin import ERR_MODULE——headless 链 lazy/不 required 同包）
- 翻案定性：CTO 裁 b 形治理由头（残缺位=治理雷·锁版位单一真源）独立于 turn 破面成立——窗照动·本卷如实两层录

### 钉③ 窗纪律

- 有人值守窗：本席在值 ✅
- CEO 知会：经 BOD 转呈（COS 面随回执）
- 测试会话 id 验证零触现役：独立测试会话（session-49817beb…·/srv/fleet cwd 记）——现役 SESSION_ID（gateway env）零触 ✅

## §切换施工读数

| 步 | 动作 | 读数 | 自检 |
|---|---|---|---|
| 1 | 备份 | `/srv/fleet/bod/gateway.mjs.bak-dsh-switch-20261213`（回滚锚·cp 回+restart 即回滚） | ✅ |
| 2 | L12 切换 | DSH=`'/srv/fleet/dsh-locked-0.2.2-rc.2/dsh22'`（替换计数 1） | ✅ |
| 3 | L131 实测形随手修 | `dshVersion: DSH_VERSION`（启动 execFile `dsh22 --version` 实测填充·timeout 15s·catch 落 unknown）——硬编码假阳除 | ✅ |
| 4 | 语法验证 | node --check SYNTAX-OK（三处替换 1+1+1） | ✅ |
| 5 | 重启+三读数 | sudo -n systemctl restart tcos-bod → **active**＋8709 listener **新 pid 61162**＋healthz `dshVersion:"0.2.2-rc.2"`（**实测读数·非标称**）+sessionReady:true | ✅ |
| 6 | 8709 全链 turn 验证（测试会话 id） | 独立会话 session-49817beb（cd /srv/fleet 建·cwd 归属校验过）→ bod/stream POST（X-BOD-Token server-side 抽零出机）→ **text:"switch-77"（暗号续接回复）+final completed+done ok:true elapsed 3.3s** | ✅ |

- 插曲实录：首轮测试会话建于 /home/fleet cwd→adopt 拒（`was recorded in "/home/fleet", not "/srv/fleet"` cwd 归属校验）——cd 同位重建即通（dsh session-cwd 绑定行为面实录）。

## §收口

- 最终状态：**b 形切换完毕·全链验证绿**（gateway=锁版位 dsh22 单一真源·healthz 实测形在役）
- 旧位退役时点钉（CTO 裁载候窗）：`/srv/fleet/dsh-sg/` **本窗未动**（退役时点候后续窗钉——现无引用（gateway 已切）·保留只作回滚冗余位）
- 残面：测试会话两枚（5b2829bf/49817beb·~/.dsh/sessions 数据面小件）候清；裸跑 turn×3+8709 turn×1 成本微
- 回滚方案：cp 备份回+restart=瞬时（备份在·锁版位独立无状态）

## §使用依据

- COS 转 CTO 裁 ac8c9c693（b 形三钉+随批两件）
- 部署卷 briefs/b10-dsh-tos-deploy-20261213.md（锁版位/identity/勘正注联动）
- gateway.mjs 现读（L11-13/L51-66/L125-135）·tcos-bod journal 全窗搜·实测 turn 读数（本卷表）
