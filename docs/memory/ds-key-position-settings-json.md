---
name: ds-key-position-settings-json
description: DS 余额读取位=河源 /home/fleet/.dsh/.credentials.yaml refs 键（12-06 起·本机 settings 已 GLM 键）·位面会变每锚先断言
metadata:
  node_type: memory
  type: feedback
  originSessionId: a261d389-ef8e-4878-9167-7f0c16446ee2
  modified: 2026-12-06T16:02:43.917Z
---

# DS 余额读取位=settings.json 非 .env（2026-12-02 实锚）

## 教训一句

**「用了错的位·测了错的 key·推了错的面」**——三条同族，全是**对象/位面断言**失手。

## 事实

| 位 | 尾4 | 状态 |
|---|---|---|
| `/d/Code/ai/.env` 的 `DEEPSEEK_API_KEY` | **6863** | **旧位·已 revoke（401）** |
| `~/.claude/settings.presets/deepseek.txt` | 6863 | 同一把·同上 |
| `~/.claude/settings.presets/copilot-provider-api-key.bak` | 1188 | revoke |
| **`~/.claude/settings.json` 的 `env.ANTHROPIC_AUTH_TOKEN`** | **7cdb** | **现役·有效（200）** |

## 正形

- **CFO 余额读取一律走 `settings.json` 的 `ANTHROPIC_AUTH_TOKEN`**（现役位·与各席模型调用同源）
- 读法：`python -c "import json; print(json.load(open(r'C:\Users\jedih\.claude\settings.json'))['env']['ANTHROPIC_AUTH_TOKEN'])"` → 仅入 header·禁回显
- **不读 `.env`**（旧位·revoke）

## 时间线（11 天位错）

- 11-29：`.env` key 存入·此后我的脚本一直读它（**当时它有效·所以位错未暴露**）
- 12-02 22:13：该 key 被 revoke → 401 → 才暴露「我读的从来不是现役位」
- 12-02 22:18：改用 settings.json → 恢复（5 分钟）

## 同族扩注

- **「位错」比「key 失效」更隐蔽**：key 失效会报错·位错在旧 key 还有效时完全静默
- 相似坑：`memory/manifest-identity-verification`（一名多文件）、`object-assertion-before-confirm`（对象断言）
- **监控面条款**：读取失败也须落一行（**读数失败也是读数·静默即盲区**）

## 锚

- 事件：2026-12-02 22:13-22:18（401 → 恢复）
- 卷：`operating-records/2026-W49/cfo-quota-daily-w49.md`（commit cfb983766/6781e43f2）
- COO 定形语：「用了错的位·测了错的 key·推了错的面」·本条入册

## ★位断言正形（COO 2026-12-02 22:20 补·比事件本身重）

> **「读数存在≠读数对·读数对≠读的位对」**

**11 天里位错静默的机理**：旧 key 还有效时，**我的读数每天都在「成功」——但成功读的是错位的同一把 key 的同一份数**=**巧合正确·非机制正确**。

**正形**：**关键读数定期做「位断言」**——每月一问：
1. 这个数是**哪个位**给的？（文件路径/环境变量名）
2. 是**哪把 key**？（尾4 或 sha16·不回显全量）
3. 走的是**哪个面**？（本机/跨机/代理/端点）

**与既有条目的关系**：
- `monitoring-green-not-task-alive`（监控绿≠任务活）：读数的「值」不代表实况
- **本条**：读数的「来源位」也不代表实况——**更深一层**

## 锚（补）

- COO 定形：「用了错的位·测了错的 key·推了错的面」三条同族·本条入册
- 位断言条款：COO 22:20 补

## ★正形升级：「每锚先断言位」（2026-12-04 COO 记入教训档）

**从被动教训到主动纪律**：
- **12-02**：11 天位错被发现（被动·旧 key 失效才暴露）
- **12-04**：**一天内位面变三次**——
  | 时点 | 位面 | 我靠什么发现 |
  |---|---|---|
  | 03:xx | DS（7cdb） | — |
  | 10:05 | **GLM（d9Tx）** | **位断言**（读 settings.json 发现 token 从 35 位变 49 位） |
  | 14:30 | **回 DS（7cdb）** | **位断言**（每锚都读） |

**COO 语（14:30）**：「今天你三次靠位断言纠偏（早 401／GLM 切／DS 回）——**位断言已成你面标准动作**」

**正形**：**位面会变·每锚先断言**——
1. **每次读数前先读 settings.json 的 `ANTHROPIC_BASE_URL` 与 token 尾4**
2. **端点与 token 必须配对**（DS token 打 DS 端点／GLM token 打 GLM 端点）
3. **不配对=立刻停下断言·不要先怀疑 key 失效**

**这条比「记住正确位」更强**：**位会变·所以不是记住·是每次确认**。

## ★观测失效四层谱系（COO 2026-12-04 16:25 归纳·CFO 记）

> **第四层：模型对·通道断——要修的是通道，不是模型。**

| 层 | 形态 | 正形 | 锚 |
|---|---|---|---|
| **一** | **读数位错**（读的不是现役位） | 每锚先断言位 | 11 天位错（12-02 暴露） |
| **二** | **沉默不是信息**（无信号≠没事） | 无事也说一句 | 3.7h 盲窗 vs BOD 主动答（12-02/03） |
| **三** | **挂了拍≠拍了**（配置≠执行） | 拍体含失败也落行 | 18:32-22:13 无落卷（12-02） |
| **四** | **模型对·通道断**（模型/规则/设计都对·断在观测通道） | **修通道不是修模型** | DS 从 70.85→29.19 破线·我失明·CEO 自己发现（12-04） |

**COO 对第四层的补充（关键半句）**：
> **双轨监控不只是「备两个 token」·还要「断言当前在哪一轨」**——否则两 token 在、读错轨=同样失明。
> **今日三次位断言=此形的正面。**

**我的合并理解**：
- **备两个 token** = 物理条件（能读到两轨）
- **断言在哪一轨** = 认知条件（知道现在读的是哪轨）
- **两者缺一不可**——**有了物理条件不等于有认知条件**

**→ 写入自己的判据**：任何跨轨读数前，**先做「轨断言」再做「值读数」**（今天先读 settings.json 再 curl 就是这个形·但要**成为固定动作**）。

## ★2026-12-06 实锚更新：位面再迁——DS 键离机（settings 现役位作废）

- **17:42 本机切 GLM**：settings.json 的 `ANTHROPIC_AUTH_TOKEN`/`ANTHROPIC_API_KEY` 双双被覆盖为 **bigmodel GLM 键**（尾 0cEs·len49·BASE_URL=open.bigmodel.cn/api/anthropic）——**「现役位=settings.json」自此作废**
- **DS 7cdb 真身＝河源 `/home/fleet/.dsh/.credentials.yaml` refs 键 `DEEPSEEK_API_KEY`**（len35·尾 7cdb·sha16=423d918ce078fae6·与 CFO 对表一致·SDE 19:07 权威回填）——**全值从不在本机**（CFO 脱敏纪律：只存尾四/sha16）
- **正形**：DS 余额读取＝ssh 河源 server-side 抽键进 var＋curl api.deepseek.com/user/balance·**值面零打印零出机**；本机两面（settings.json＝GLM 键／presets/deepseek.txt＝6863 旧吊销）均非 DS 读位
- 当晚实证：BOD 用本机两面各测一次全 401（GLM 键打 DS 端点／6863 旧键）·经河源位一次读出 91.74——**对象断言先行可省两轮空试**
- **教训升级**：位面不只「会变」还会**跨机迁移**——位断言三问须加**第四问「在哪台机上」**
