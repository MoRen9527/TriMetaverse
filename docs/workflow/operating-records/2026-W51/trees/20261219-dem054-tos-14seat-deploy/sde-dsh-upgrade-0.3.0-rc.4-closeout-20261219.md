# 两机 dsh 升级 0.3.0-rc.4 · SDE 施工毕报（TOS+河源 R-HY）

- **sourceOfTruth**: 本件=SDE 执两机 dsh 升级施工记录（CEO 13:24:51 口谕·COS 分诊·CTO 双项定谳=目标 0.3.0-rc.4+河源 CLI 引擎首装形·开工令 13:27:50）
- **syncMode**: 树协议落卷（毕报经 COS 转 BOD+CEO 双达）
- **lastSyncedAt**: 卷面时戳锚=git commit 时戳（D-47 正形）

## 一·升级读数两机

| 面 | TOS（TCOS 机） | 河源（R-HY） |
|---|---|---|
| 形 | locked 并置升级（0.2.2-rc.2→0.3.0-rc.4） | **首装**（原零引擎·CTO 定谳 CLI 首装形） |
| 安装 | /srv/fleet/dsh-locked-0.3.0-rc.4/（npm install·fleet 属主·腾讯镜像·389 包） | 同目录形（sudo -u fleet npm·72 funding 注） |
| wrapper+符链 | dsh22 wrapper（node22）+ **/srv/fleet/dsh22-current → 新目录**（符链名义位首建） | 同形（/usr/bin/node 22.23.2）+dsh22-current 符链 |
| 消费面切换 | manager v3+acp-chat DSH22 常量→dsh22-current（TC b8cabb0） | 消费面=首建（dsh22-current 名义·T4b/后续窗接） |
| 回归探针 | **15/15 全绿**（guardian 14/14+board probe·05:32:37Z·0.3.0-rc.4 引擎） | acp profile 握手 PASS+headless 形真跑（env 通道·「收到」） |
| canary 深探（硬门②） | **PASS**（acp-chat·deployment-engineer·响应=小布正名+职责+回滚三确认+readiness 归 CTO 全命中） | board 面=后续窗（首装面探针=acp+headless 双形） |

**CTO 硬门判定**：①canary 会话级深探≥1 席=TOS PASS（五件套语义全命中·0.3.0-rc.4 下人格实效）②全席握手 15/15=TOS PASS——**升级毕·全绿**；红=符链切回秒回（回滚锚未触发·零回滚面）。

## 二·勘定实锚三条（升级面如实注）

1. **0.3.0 headless 形 credentials 通道演进**（两机对照实验实锚）：acp profile 形 credentials 服务原生读 refs ✓（两机 acp 面 LLM 全通）；headless 形=MISSING_CREDENTIAL 两机同报（TOS 对照实验排除河源独有）——**官方 env 导出通道验证 PASS**（DEEPSEEK_API_KEY env 形·机器内管道值零出机·河源 headless 回「收到」真跑）——headless 常驻接入面=launcher env 形候 T4b 窗注。
2. **sudo 语境两坑**（env 遗传族）：-H 缺失→EACCES /root/.env；root cwd 继承→git root 爬 /root EACCES——正形=`sudo -u fleet -H env HOME=/home/fleet`+`cd /srv/fleet`（河源消费面 launcher 铸形照此形·T4b 窗）。
3. **profile 加载兼容**：15 per-seat profiles（cordis.patch.yml 叠层形）在 0.3.0-rc.4 全数加载零 schema 崩（v2 patch 正形跨 minor 兼容实证·patch 叠层机制=引擎稳定面）。

## 三·护栏对照

- **回滚锚**：两机 locked 并置形（旧 0.2.2-rc.2 目录原样保留+符链切指·回滚=ln -sfn 切回秒回·零卸载面）——预案照役未触发。
- **T4a 骨架 gated 不动**：systemd 单元 disabled 照旧·spawn 面 v3 已退役零触——升级不触解封面 ✓。
- **fleet 属主**：两机 npm 均 sudo -u fleet 形（CTO 裁照守）；符链/wrapper fleet 属主（河源符链 root 建指 fleet 文件=读取面·next 窗 chown fleet 归一注）。
- **值零出机**：credentials 键名结构面对表（grep 键形零值面）；env 通道验证=机器内管道（refs→env 闭环零出机）。
- **TriRMC 仓组件即停条款**：施工中零发现引擎面组件（条款未触发）。

## 四·锚与挂账

- **锚**：TC b8cabb0（消费面符链切换+acp-chat 入库）；本卷随 commit。
- **挂账**：①headless 形 env-launcher 面=T4b 窗（0.3.0 credentials 演进随行）②河源符链 fleet chown 归一（next 触碰窗顺手）③T-A 拟名 tmv-deepseek-v4-flash 候批 2（CTO 验收裁承录）④全席深探循环化=T4b 窗（TOS canary 单席已铁证·循环形候）。
- **next_agent**：CTO（0.3.0 headless credentials 演进注对表）+T4b 窗（launcher 面）+COO/COS 台账收口。
