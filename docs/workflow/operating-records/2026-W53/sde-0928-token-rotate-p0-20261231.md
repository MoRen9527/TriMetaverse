# SDE 卷 0928 · THC_TOS_TOKEN P0 轮换（CEO 11:52 直令·泄露止损）

- 时刻源：date 现查 2026-12-31T03:53-03:57Z 窗（本地 11:53-11:57+08）
- 机位：TABLET-0BGCRCP5（施工席）→ TCOS c-sz-1（hostname=tcos 实锚·正名令 ssh 别名照役）
- 令源：BOD 转 CEO 直令 P0（值面已进两处 transcript §1593/§1628——轮换止损）+P1 键名正名候窗令

## 消费对象清点（轮换前勘·token-rotation 三折照役）

| 位 | 值面（sha8 形） |
|---|---|
| TABLET HKCU `THC_TOS_TOKEN` | f6035f60（len=64）=**名册 ceo 键同值**（TABLET thc→8708 调用身份=ceo） |
| TABLET env-file | 零 THC_TOS_TOKEN（键真位=HKCU env） |
| TCOS 名册 `TCOS_CALLER_TOKENS` ceo 键 | f6035f60（轮换对象） |
| TCOS daemon env（council-acp-{cos,coo}.env） | ee4103dc/fd043e1c（=c-duty 各席自键·**零涉 ceo 键·零 daemon restart 需**） |

## 轮换链（值零出机零 transcript·D-46 照守）

1. TCOS 机内 `openssl rand -hex 32` 生成新值（/tmp 600 权限档）
2. 名册 ceo 键原位换新（python 原位·键数 10 全谱保）
3. tcos.service restart（读新名册）
4. 值传 TABLET：**ssh stdout→PowerShell stdin 管道形**（`ssh c-sz-1 'cat 档' | powershell SetEnvironmentVariable`——值面走进程管道零 transcript）
5. TCOS /tmp 新值档清毕（轮换面零残留）

## 验收读数（全绿）

| 锚 | 读数 |
|---|---|
| 名册新值 sha8 | ef168cf7（旧 f6035f60 零在=作废） |
| 新值直调（TCOS 侧 ceo 身份） | **200** ✓ |
| TABLET HKCU 新窗读 sha8 | ef168cf7（对表 ✓·值零回显） |
| TABLET 真调用（HKCU 值→8708） | **http 200** ✓（鉴权链通） |
| 旧值两处 transcript（§1593/§1628） | 随轮换**即刻作废** ✓ |

## 施工坑实录（两项）

1. **名册写回形态炸**：python 写回裸 JSON（零引号包裹）→systemd EnvironmentFile 空格截断→`TCOS_CALLER_TOKENS_PARSE_FAILED` 起窗炸（tcos failed 2 分钟窗）——**修形=单引号包裹形（照原档形）**+reset-failed+restart 绿——教训：env 档 KEY=JSON 形写回须保原档引号包裹形态（systemd EnvironmentFile 值面空格=分隔符）
2. **PowerShell $ 变量 bash 双引号先展开**（嵌套坑二犯）——外单内双引号形勘正（.ps1 文件形为终解）

## P1 候窗注记（不阻 P0·随令）

- 键名正名 THC_TOS_TOKEN→THC_TCOS_TOKEN·THC_TOS_BASE_URL→THC_TCOS_BASE_URL——涉码面读取点（thc CLI/daemon env 读）+TABLET HKCU+TCOS 侧档——候 0.9.24 窗并载或 0.9.25 随批（与 CTO 对表）
- 本席存量卷 TOS→TCOS 勘正随窗自领（正名收口令 §1624 延伸）

## 追笔·P1 裁定挂账（CTO 对表回·2026-12-31T03:55Z）

- **P1 键名正名裁=并 0.9.24 窗**（CTO 裁·§1617 线加件）：纯机械改名（码面 grep 替换+HKCU+TCOS 档·与三修 daemon 逻辑面零交叉）——独立 commit 随窗（与三修 feat 分离·零混施工）
- 执行段：码面读取点改动=FSD 顺带或 SDE·候 FSD 毕报窗定——**本席候窗态**（0.9.24 窗到时：码面勘读取点→独立 commit→HKCU 新名 setx→TCOS 档同步→restart 窗）
- env 档写回保原形态教训：CTO 记取确认（systemd 解析炸实锚·名册/env 档写回引号包裹形态=硬规矩）
