# BOD 单席切换施工 · 自研 cli 直连形 · SDE 毕报

- **sourceOfTruth**: 本件=SDE 执 BOD 单席切换（CEO 21:22 求证令→22:06 切换令·FSD 勘修毕解锁 COS 转达）；求证基线卷=sde-tos-bod-selfhost-cli-feasibility-20261219.md（69fe19246）
- **syncMode**: 树协议落卷（毕报经 COS 回 BOD→验收呈 CEO）
- **lastSyncedAt**: 卷面时戳锚=git commit 时戳（D-47 正形）

## 一·残留清窗（我窗·零动作达成）

- 试装 serve 165426=**已逝零活体**（timeout 杀链自然退·ps 断言 NOT-ALIVE）——「86a9e849 持写面」=session.v4 档面照存（resume 料档·零活体持写）——清窗=零动作达成形录。

## 二·勘修面就绪（89ae7bb 面）

- FSD 勘修=boot resume 失败降级 new+stderrTail 诊断（-32603 根因=owner 冲突面·试装 serve 持写窗面——**TUI 码面零缺陷定谳承录**）
- 双推汇合零冲突（FSD 推+我代推同拍·Everything up-to-date 形）——**TOS TriCode fetch 落 96c86ee..89ae7bb+build RC=0**（DIST-OK·勘修面 build 就绪）

## 三·切换施工（BOD 单席·毕）

- **入口面**：/srv/fleet/bin/bod-chat 切自研 cli 直连形——`exec node dist/cli.js chat --acp-ssh board@localhost`（ssh 环回→dsh22-current acp-board serve）
- **bak 锚照役**：bod-chat.bak-pre-selfhost-cli-20261219（旧 relay 形 ws://127.0.0.1:18714 形全录归档——**回滚=cp 回即秒回**）
- **单句往返真跑 PASS**（89ae7bb 勘修面全链通）：board 席响应=工作清单/D-52 上线报到语境（**人格实效**·ctx:5% 五件套 prompt 面载）——**-32603 消实证**（勘修面+残留清窗双面成立形）
- **简形注**：relay env 面（bod-secret source/TRLC_BOD_RELAY_URL·TOKEN）=acp-ssh 形零依赖移（18714 relay 面候退役照守·bak 全录）

## 四·并存断言（14 席 dsh 形零动）

- dsh22-current 符链=0.3.0-rc.4 照役 ✓
- 15 per-seat profiles 全在 ✓
- dsh acp serve 面零批量扰动（按需形·零 14 席动）✓
- bak 锚在位 ✓——**其余 14 席 dsh acp 形不动照役**（切换单席=BOD 一席·CEO 令形照守）

## 五·验收面与挂账

- **CEO 验收面**：bod-chat 实连（TOS 本机 `/srv/fleet/bin/bod-chat`——多轮+跨进程续话双案候 CEO 手测——单句往返 SDE 冒烟已 PASS）
- **回滚锚**：cp bak-pre-selfhost-cli-20261219 回=秒回（旧 relay 形全录）
- **挂账**：18714 relay 面候退役（bak 录·候 CEO 验收毕裁）；TUI 运行时 -32603 根因=owner 冲突族（FSD 勘修卷 ede77a4cb 承录·面知）
- **next_agent**：CEO（实连验收）+BOD（验锚记账·毕报经 COS 照走）
