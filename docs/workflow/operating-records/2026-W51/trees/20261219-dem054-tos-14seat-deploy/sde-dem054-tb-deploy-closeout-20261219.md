# DEM-054 T-B · TOS 14 席 dsh acp 部署生效 · SDE 施工毕报（机理勘正三实锚）

- **sourceOfTruth**: 本件=SDE 承 T-B 执行记录；T-A 铸形基=生成器 cf1aec1（CTO 复核 APPROVE 合入 dev 35f5533f7）+装配卷 554dcbc6f（cwd=/srv/fleet 统一起点定谳）；硬时限=12-20（周日）14:00（COO 11:00 勘正形·余量充足提前达）
- **syncMode**: 树协议落卷（毕报 BOD+CEO 双达+回 COS 台账+COO）
- **lastSyncedAt**: 卷面时戳锚=git commit 时戳（D-47 正形·arm 门=CEO minimal 批令 10:58:07 在链）

## 一·生效读数（主线硬指标）

| 环节 | 读数 |
|---|---|
| profiles 注册面 | **14/14 REGISTERED**（`--from-default-profile acp` 官方通道·shipped 模板 copy 形·13 席循环+canary 先行） |
| patch 人格面（v2 生成器） | **14/14 全写**（cordis.patch.yml 叠层·232KB 总量·五件套全文块标量内联·system-prompt personaPrefix+acp provider/model 双 entry·ALIAS 零 warn） |
| 生效探针（guardian-once） | **14/14 PASS · GUARDIAN-RC=0**（拉起-握手-退活性链·台账 last_probe 首席=2026-12-19T03:15:40Z·逐席原值录 TOS status 台账） |
| 生效第二证（bod 接入位） | 随 **T-C 段承载**（CEO 11:15:29 口谕 bod 殿后·明晨窗排——relay 面存在性注记件 _bod-relay-access.txt 在位） |

## 二·机理勘正三实锚（本卷最重要工程读数·T-A/T4a 缺口如实注）

1. **profile 引擎 schema 缺口**（v1→v2 改形）：dsh profile=entry list 形（`--dump-config` 实锚：id+name+config 叠层树）——v1 cordis.yml 映射树形（llm:/agents: systemPromptFile）引擎不识=canary 加载即崩实锚。v2 正形=cordis.patch.yml 叠层（cordis.yml 头注原话「Edit cordis.patch.yml, not this file」）：system-prompt entry config.personaPrefix=五件套全文块标量（dsh-system-prompt Config 实锚=零文件引用键·string 内联唯一通道）+acp entry provider/model 照现役真值。**agents 注册面勘正**：agent-loop.agents=会话驱动面（zod schema id/sessionId/provider/model·无人格键）——dsh 一 profile=一 serve=**单 agent 人格形**（恰契合 14 per-seat profiles 设计·人格=personaPrefix 全局挂 profile）。
2. **stdio serve 机理勘正**（v2→v3 改形）：acp serve 生命周期=「serve until the client disconnects」——**每客户端一进程按需形·无常驻进程模型**（无客户端=stdin EOF 即正常退·非崩零错零日志·canary 二次实锚）。v1/v2 spawn 面（Popen DEVNULL 常驻 pid 断言）=机理错配→**v3 退役 spawn·守护=探针面**（拉起-握手-退循环+台账）。会话持久=session.v4 档（dsh-session 插件·resume 跨进程接回=T4a sessionCapabilities 实锚呼应）——「一会话一进程」真义=进程按会话拉起·档随会话存。
3. **profile REPLACE 语义事故**：`--from-default-profile`=**replace**（shipped 模板覆盖重建·官方 help「recreate」语义）——canary 生成器产物被盖丢失实锚（cordis.yml 变空模板+agents/ 目录消失）。正形序=**bootstrap 先行（注册）→patch 后写入（人格）**·防覆盖铁律随 v2 生成器 docstring。

## 三·五护栏对照表

| 护栏 | 执行面 |
|---|---|
| 落位≠生效 | profiles 落位≠serve 常驻（机理上无常驻面）——生效=探针活性面（14/14 PASS）·bod 接入=客户会话形 T-C/T4b 窗 |
| 重启面+回滚锚 | 零 daemon 触零现役链侵入（无常驻进程面——回滚=rm profiles/acp-<seat>×14+池树即全卸净）；systemd 注记远期（拉起脚本族定谳双认） |
| 值零出机 | .credentials.yaml 在位值面零读（version/records/refs 键断言）——全程零凭据读写零跨机传值 |
| fleet 属主 | 池树 fleet·profiles fleet（fleet 位跑）——sg root 通道纪律照现行 |
| 机位断言活体现探 | TOS=dsh22 0.2.2-rc.2 locked 形实测（两 wrapper 同版）·20 仓全集·净场起点——装后探针面 14/14 全绿 |

## 三A·会话级深探（CEO 盯单件①·提前毕——原候 T4b 窗·协议帧手工形达成）

- **探针形**：ACP 三帧手工管道交互（initialize→session/new(mcpServers:[])→session/prompt）——零客户端码·T4a 探针同款手法；真 LLM 往返（DS API·小探针微消耗·值面零出）。
- **帧 schema 勘定**（随探迭代）：session/new params 必填 cwd+mcpServers（zod -32602 实锚）；session/update 流帧=sessionUpdate:agent_message_chunk+content.text 形。
- **生效铁证读数**（canary=acp-deployment-engineer·sid 6aebc2fa·stopReason=end_turn）：
  > 「我是小布（SeniorDeploymentEngineer / SDE），负责自动化部署、发布流水线与环境管理，以回滚可用、自检通过、全程可审计为准则执行部署并出收口报告，发布 readiness 裁决归 CTO。」
  ——五件套正名+职责原文语义全数命中=**patch personaPrefix 在会话内实效**（机理勘正②人格面生效闭环）。
- 深探三证：①协议链通（sid 真·end_turn）②LLM 往返真跑③persona 值面实锚——14 席面同构（canary 深探+13 席握手级探针·全席深探候窗循环化）。

## 三B·T-C bod 15th acp 接入段（CEO 盯单件②·勘正令即干毕——「窗」=deadline 非开工时点·D-39 令三照守）

- **施工序**（防覆盖序照守）：①bootstrap 注册 acp-board（--from-default-profile acp·11:4x REGISTERED）②patch 人格写入（board 五件套全文·7902 字节·照 v2 模板单席形）③双证（下）。
- **双证读数**：①会话级深探 PASS（sid 36122a6f·end_turn）——board 席对「定位自报」响应：**「我是虚拟董事会（会议/会议室机制），只做 CEO 与董事意见的集散、规范表述与流转……不做判断、不追真源、不持裁决面、不具备员工能力也不执行任务树」=五件套九条定位条款全数命中**；②握手级 probe PASS（registered+patch_face·2026-12-19T03:44:54Z·protocolVersion 1·manager 台账 RC=0）。
- **总面**：TOS per-seat profiles=**15**（14 席+board·roster 外单席形·manager guardian 循环照 roster 14·board=单发 probe 面）。
- **relay 客户端面分立不动**（T4b gated 解封窗照守·CEO 勘正令明示）——T-C 面=profile+接入位 probe 级毕。

## 四·锚与挂账

- **锚**：TriCompany e7d7fa8（manager per-seat 扩展）→ bb97ba2（**manager v3 探针/台账形**）·85f7d58（**生成器 v2 patch 叠层正形**）——dev 三 commit·D-94 全净。
- **dsh 版本面对表项**（如实注随卷）：TOS locked=0.2.2-rc.2 形为准照走；CTO 五谱①「dsh 0.3.0-rc.4+插件」语境差异=候 CTO 对表窗（不阻硬时限链·本卷已按 locked 形全链验证）。
- **T-A 拟名差异**（如实注）：T-A 拟 model=tmv-deepseek-v4-flash=引擎外语义——执行面照 dump-config 现役真值 deepseek-official/deepseek-v4-flash·T-A 面候对表精化。
- **生效深探候窗**：会话级 prompt 验证（personaPrefix 在会话内实效面）=需会话交互往返（T4b 客户端/relay 窗）——本卷探针面=握手级活性。
- **T-C 承接**（CEO 11:15:29 口谕）：bod 接入段殿后（15th per-seat profile+装配形照 T-A 复用+relay 面）——明晨窗排·时序照令 14 席毕后（**已毕**）·生效探针双证照走。
- **next_agent**：CTO（三机理勘正对表·dsh 版本面/T-A 拟名差异裁）+T4b（relay 客户端窗·会话级深探）+COO/COS（台账收口）。
