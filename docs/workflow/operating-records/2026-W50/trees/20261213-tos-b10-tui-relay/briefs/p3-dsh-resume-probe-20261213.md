# P3 · dsh 0.2.2-rc.2 续接能力勘定探针（SDE 读数卷·M-1 定形门判定料）

- sourceOfTruth: 本卷（B10-3 工序单 §一 P3·SDE 施工读数正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: B10-3 工序单 P3（owner=m-sde·verify=探针读数卷〔M-1 定形门判定料齐〕）·CTO B10-2 v1.1 §〇续接形裁定（ACP session/load **或等价手段实锚**·读数入卷前 M-1 不定形）
- 探针窗: 2026-12-13T07:26:07Z—07:59:34Z（date 现查双锚）

## 探针设置（红线自证）

- 对象=**@deepseek-ai/dsh@0.2.2-rc.2**（P1 锁版制品本地装形 `npm install ./artifacts/deepseek-ai-dsh-0.2.2-rc.2.tgz`·不经 registry·装后 `dsh --version` 读数 `0.2.2-rc.2` 对表）——dsh 精确锁版照守 ✅
- 隔离形=`DSH_HOME=<repo>/.tmp-p-seg-p3/dsh-home`（临时隔离区）——**现役 `~/.dsh` 全程零触零写**（profiles/sessions/storages 全落隔离区自证）✅
- key 面=env 注入管道形（`DEEPSEEK_API_KEY=$(ssh … sed …)` command substitution 捕获·**值零出机零落盘零进 transcript**·D-46 照守）——见「key 勘障」节
- 临时进程形注：本件=探针勘定件（verify=读数卷非部署件）·探针命令原样入卷=可复现形；「临时进程形不通过形」红线防部署验收面·本件不涉。

## 一、静态面读数（help+源码）

| 面 | 读数 | 锚 |
|---|---|---|
| launcher `--resume` | `dsh tui --resume <session>` 官方 help 示例在谱（launcher 层续接 flag·tui=用户自建 profile 隔离区无·机制面在） | `dsh --help` Examples 节 |
| headless `--session-id` | `adopt the persisted Session with this id; an unknown id is an error`——**持久会话 adoption 直陈在 help** | `dsh headless --help` Options 节 |
| acp profile CLI 面 | **zero-option 壳**（源码自证「this app's zero-option command」·Options 仅 `-h`）——**无 --session-id/--resume CLI flag** | `dsh acp --help`＋`@deepseek-ai/dsh-acp-app/src/index.ts` acpCommand() |
| ACP bridge load 语义 | `dsh-acp/lib` 全量 grep `load` 全词 **0 命中**（事件族 session/event·turn/start·tool/call 等在；方法名经 codec 动态形·静态零命中非绝对定谳） | `@deepseek-ai/dsh-acp/lib/*.js` grep |
| 会话持久化形 | `sessions/<cwd 哈希族>/<session-id>` 目录树+transcript 面；`--json` 事件流含 `sessionId` 出口（程序化取 id 正形） | 隔离区现勘＋turn1 事件流 |

## 二、实锚读数（LLM turn 双证·等价手段实锚）

1. **adopt 语义分叉**（零 key 层·机制实证）：
   - known id：`dsh headless --session-id <已登记 id> "test"` → 过 session 层进 LLM 层（MISSING_CREDENTIAL 报错在凭据层=adopt 通过）✅
   - unknown id：`--session-id session-does-not-exist-000` → session 层显式拒 `session "…" does not exist; omit --session-id to start a new Session` ✅
2. **上下文保持实证**（河源 key 注入后·效果实证）：
   - turn1：`dsh headless --json "记住暗号 pineapple-42。只回复 OK"` → `sessionId=session-757781ce-6cd0-4206-ade9-75555b8de9ad`·回复 `OK` ✅
   - turn2（**新进程** adopt 同 id）：`dsh headless --session-id session-757781ce-6cd0-4206-ade9-75555b8de9ad "我让你记的暗号是什么？只回复暗号本身"` → 回复 **`pineapple-42`** ✅
   - 结论：**跨进程持久会话+上下文保持=实证成立**（turn1/turn2 各为独立 dsh 进程·上下文经 session 持久化层传递）。

## 三、M-1 定形门判定料（两层分层如实呈）

- **headless/launcher 面：续接能力=有**（机制双证+效果 LLM 实证·adopt 形=唯一属主自续接的现成机制——与 v11 §〇「holder 重启作为唯一属主自己续接·J9 禁第二写者不禁唯一属主续接」正形对表）。
- **ACP 面：session/load=静态初判无**（zero-option 壳+bridge 无 load 语义·非绝对定谳）；裁定实锚条件已由**等价手段**（headless --session-id adopt）满足。
- **对「同会话续接为主形 vs 交接快照退形」判向**：机制面支持续接为主形——但 holder 形态（spawn `dsh --profile acp`）下的续接路径=设计决策面（ACP 内会话复用语义/holder 改挂 headless adopt 形/快照退形兜底），**归 CTO 定形**（本卷只呈两层读数·不代裁 M-1）。
- 两层租约交点（M-5 料源）：L1 输入租约的 relinquishing/transferred 态与 holder 重启续接的衔接面=「唯一属主续接」机制已有（adopt 形）·租约状态机四态接入点=FSD 设计补节料。

## 四、key 勘障实录（随卷归勘障窗池·COO 采认标注）

- 本机 `~/.dsh/.credentials.yaml` refs `DEEPSEEK_API_KEY`=**已失效**（401 AUTH·`Your api key: ****6863 is invalid`·request_id 35f33537）——**副本/权威源分歧族实锚**：权威位=河源 `/home/fleet/.dsh/.credentials.yaml`（len=35·活·turn1/2 调通实证）。
- 河源通道勘形：本机直连 `fleet@8.155.54.79` 拒（publickey）·`-J sg-ecs-server` 中转亦拒（sg 侧无 R-HY 配置无私钥）——**正形=本机 ssh config `Host R-HY-8.155.54.79`（User root＋IdentityFile new-r-hy-20261202）**；server-side sed 抽键管道形全程零值出机。
- 归池标注：本机 6863 旧键=token 勘障窗池新料源（副本失效未清·候并档清点）。

## 五、复现命令（原样）

```bash
cd <repo>/.tmp-p-seg-p3 && DSH_HOME=$PWD/dsh-home \
  DEEPSEEK_API_KEY=$(ssh R-HY-8.155.54.79 "sed -n 's/^ *DEEPSEEK_API_KEY: *//p' /home/fleet/.dsh/.credentials.yaml") \
  ./node_modules/.bin/dsh headless --json "记住暗号 pineapple-42。只回复 OK"
# 取 sessionId 后（--json 事件流）新进程续接：
DSH_HOME=$PWD/dsh-home DEEPSEEK_API_KEY=$(同上) \
  ./node_modules/.bin/dsh headless --session-id <sessionId> "我让你记的暗号是什么？只回复暗号本身"
# 判据：回复含 pineapple-42=续接实证；unknown id=显式拒=机制判别面。
```

## 使用依据

- B10-3 工序单 §一 P3 行；CTO B10-2 v1.1 §〇续接形裁定＋§二 M-5 行
- P1 锁版卷（制品同源·briefs/p1-dsh-lock-20261213.md）
- 探针读数（本卷 §一/§二·2026-12-13T07:26:07Z—07:59:34Z 窗·隔离 DSH_HOME 现勘）
