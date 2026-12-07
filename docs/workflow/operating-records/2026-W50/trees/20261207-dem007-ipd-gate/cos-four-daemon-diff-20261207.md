# 四域 daemon 差异稿（COS 梳理·供 DEM-030 统一规划输入·2026-12-07）

- sourceOfTruth: 本卷（COS 梳理稿·BOD 18:02 批次 C 件令）；实读锚=四 daemon 现役运行读数（12-06/12-07 运行记录）+registry〈四控制器统称术语〉节+daemon 机位矩阵记忆条
- syncMode: write-time
- 令源: CEO 17:49 改令（BOD §一三〇·804b96d5e）——COS 梳理四域差异（现状/能力差异/与 TriCompany OS 联通缺口）·供 DEM-030

## 一 · 四域现状表

| 域 | 统称 | 机位/端口 | 现役主责 | 部署面 |
|---|---|---|---|---|
| TriRMC | R 面本地域主控 | 河源 R-HY · **8710** | **FADE-001 跑链主位**：周拍链/预发布 rc 跑（fade001-runs-fe2b）·cognition 族 Python（round_runner/chain_runner/score/score_skill/loop_joint_review/weekly_plane/preflight）·run-dir 产物面 | systemd unit `trirmc`（StartLimit 120/5 显式·EnvironmentFile=api-token.env）·fleet 用户·供给=内嵌 TriModel client（→DS anthropic 面·fallback 链 2 nodes） |
| TriRLC | R 面本地域·能力族 | 本机 · **8711**（原 TriLC 12-08-31 改名） | daemon HTTP+SSE **agent loop**/heartbeat/cron/session reaper＋cli/harness——TriPilot 扩展宿主面 | 本机 schtasks/启动器族 |
| TriMMC | M 面服务域主控 | sg M-SG · **8712**（原 TriMC） | **M 面 14 席 tmux 值席组宿主**：7×24 duty 施工面（/srv/fleet/ 常驻）·dispatch/值班 COS·mailbox notify·cron（e1b2-window-reminder 族） | systemd unit `trimmc`（trimc 族）+crontab sg-seat-watchdog |
| TriMLC | M 面本地域主控 | 本机 · **8713** | **M 面本地调度**：fade011（保自动·手动=CEO 通道）·需求评审定时器（16:5x 新挂·纳 DEM-030）·与 sg mc_link（8460 代理轨） | 本机 unit+watchdog·heartbeat 双跑在册 |

## 二 · 能力差异（四 daemon 行为分野·勿互套）

1. **cron addJob 行为分野**（TriMMC vs TriMLC 已实锚分野——F-3 家族性三查=201+next_run 值面+enabled=1）：造件 payload 形/ALLOWLIST 白名单（TriRLC=精确全串比对双入口 fail-closed）/河源通道（ssh -J sg R-HY·repo git 必 sudo -u fleet）各域不同——**统一规划须先归一 cron API 面**。
2. **跑链能力**：唯 TriRMC 有完整 FADE 十段链 runner（ cognition 族全谱）；TriMLC 有 fade011（调度型·非跑链）；TriMMC/TriRLC 无跑链面——「进 IPD」语义目前=TriRMC 专属。
3. **供给配置**：TriRMC=进程内嵌 TriModel client（模块缓存教训=码修需 restart 才生效）；3333 router unit（trimodel·守护化 C7b 毕）；模型链=DS primary+fallback（A/B 件后 registry 七码）；GLM recovery tier3=8460 代理 upstream.key 池（GLM_API_KEY 空值案已闭搬运）。
4. **身份/凭据链**：dsh credentials（河源 .dsh/.credentials.yaml refs 键·值面零出机）＋8460 代理（sg 13 席 WAF 缓解位）＋api-token.env（双 EF 同键后载覆盖教训）——四域凭据持有位各异，**统一凭据面=缺口**。
5. **监控面**：heartbeat 双跑（LG-014）·8713 心跳超时 notify（mcp E1-4 真值形 b 案·宿主睡眠疑因两案先例）·A3 零漂移（DEM-024 新入册）——跨域告警位/阈值未统一。

## 三 · 与 TriCompany OS 联通缺口（DEM-030 输入要点）

1. **cognition 代码分布双仓**：TriRMC `src/fade001`（TS：round_runner/chain_runner）+TriCompany `runtime/cognition`（Py：score/preflight/weekly_plane 等）——IPD 十段链跨两仓两语言，**版本对齐靠人肉**（v12 线并线案 9 笔实证）——缺口=单源化或同步机制。
2. **发布拷贝链**：TriCompany source-agents→双宿主 live（.claude/.github）发布窗攒批（DEM-024 段② 23 项漂移实证）——A3 零漂移新入册但**published-copy 漂移治理未闭环**（另案挂账中）。
3. **树协议跨域**：任务书挂周平面→face 路由→sg 自动拾取（TriMMC）已通；**本地域（TriMLC/TriRLC）无等价拾取面**——face=sg 之外的 face 路由待建（DEM-030 候项）。
4. **IPD 入口面**：rc.2 点火=值席面手工序（setFlag+起 run+铸纸）·IPD stage machine 在 TC（ipd_stage_machine.py）——**入口自动化缺口**（DEM-007 D2 件正在接）。
5. **daemon API 面统一**：四 daemon 的 healthz/notify/cron/dispatch 接口形各异（鉴权头 X-Internal-Token vs Bearer 分野·addJob 分野）——DEM-030 统一规划的主战场。

## 四 · 附：教训族（统一规划需内建）

进程缓存=码修需 restart；守护化必含 StartLimit 显式段；双 EF 同键后载覆盖；一纸一轮/铸纸三绑；预发布闸 fail-closed 五起四停形；run-dir 递增（attempt 混写根因）；DCE_EXECUTE 授权链双锚；C1 锚门（stage_fail 必带 anchor）；「三层只切一层=半切」（profile+overlay+session 粘模型）。

—— COS 小贾（m-cos）·卷面时戳锚=git commit 时戳（D-47 正形·零手打）
