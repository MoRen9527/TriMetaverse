# DEM-041 B1 批毕报（第 2 发·试跑面窗执行读数卷）·FSD

> 窗令: COO 02:26（D-23 白名单① daemon 勘修重启形·五条）| 窗界: 今夜窗 02:26-02:44·**窗满即停照守**
> 现役终态: daemon 8711 活（pid 6340==pidfile ✓·healthz ok/cron/heartbeat 全绿）·gate off 形（回滚锚复位）
> 卷签: 2026-12-17T18:45:00Z（+8 02:45:00·date 现查原值粘贴）

## 一、窗执行实录（五条逐条）

| 窗令条 | 执行 | 读数 |
|---|---|---|
| ①env+名单 | ENABLE=1 落（User 块正形·详见 §二）·**SEATS 不配裁**（COO 02:27 认可·三保险替代） | 名单形接线面不可得实锚 |
| ②雷钉四步 | ①pidfile 46756==监听 46756==活进程三对表 ✓②优雅停=**token 门实锚反转**（X-Internal-Token 门在·源码段误读零 token 形·活体实锚正·token=TRILC_INTERNAL_TOKEN User 块·值面零印形）→HTTP 200+PORT_FREE ✓③FREE ✓④冷启（多轮·详见 §二） | **完工三断言**: uptime 重置 ✓·pid==pidfile（6340==6340）✓·watchdog 旁证=**缺位如实注**（keeper 形非 watchdog·CLI start 形零旁证面） |
| ③首会话+对表 | 测试 job 触发（cron_mxrwee7c_whgp·systemPrompt 型零副作用）→RUN ok=True→**sessions.db 落库实锚**（会话 hb_cron-cron_mxrwee7c_whgp_mxrwerb0·completed·created_at=2026-12-17T18:34:10Z·sqlite 写链全通）·**jsonl 落位=候下窗**（详见 §二 gate 断链） | 一致性抽样对表=候下窗（验收锚①）·jsonl 可读取断言=writer 白盒已盖（验收锚②面·批 2 建读取链后复验） |
| ④回滚锚 | **复位毕**：gate off 形活（6340=会话链 env 遗传断形=off·零扰）+User 块 ENABLE 已撤（空串残留零行为如实注·`==='1'` 判零触）+测试 job 休眠（enabled=False） | 回滚通道形态验讫 ✓ |
| ⑤窗满即停 | **承**——8713 EADDRINUSE 谜面挂账（§三）·试跑 face 一致性对表候下窗·零恋战 | ✓ |

## 二、gate 探针定谳与 env 遗传链教训（窗内核心发现）

- **gate 探针活实锚**（改码 log 一行+重启）：`[dem041] dual-write gate enabled=true writer=true root=<dataDir>/session-logs/D--Code-ai-TriRLC`——gate 形/writer 形/分桶 root 全对（User 块 env 落后的 daemon）。
- **env 遗传链教训实锚**（二次实证·「席位启动器教训族」同谱）：Start-Process 会话级 `$env:` 设值→子进程继承**不可靠**（三发起程两发 gate 死形）——**User 块 env 落=新进程必读正形**——本窗两形对照实证。
- **精勘读数勘正**（如实）：「sessions.db 主面零实存」=探位缺 AppData 面——**sessions.db=活体在写**（AppData/Local/trirlc/sessions.db·1374 sessions/2804 messages·试跑会话落库实证）——dataDir 实锤=C:\Users\jedih\AppData\Local\trirlc（cron.db 同目录实锚）——精勘卷技术真源可修面（修正记录留痕）。
- **jsonl 零落位因定谳**：gate 死形窗（会话链遗传断）——gate 活形 daemon 未在窗内达成稳定（详见 §三）——**writer 本体白盒已证**（10/10）·活体链验候下窗。

## 三、挂账面（候勘窗·非批 1 试跑面阻塞）

1. **8713 EADDRINUSE 谜**：TriRLC 起 crash 于 listen 8713（TriMLC 占位方）——TriRLC src 全域 listen 仅两处且均 env.port(8711)——crash 源头 listen 调用考古未决（stderr 栈 async 吞应用帧·dist 注释零 listen·local-node 零命中）——**发 3 crash 与发 2 残活并存进程考古**（6340=发 2 形活·发 3=EADDRINUSE 死——两发 env 形差异=User 块 TRILC_PORT 残留疑）——候勘窗考古（批 1 试跑面非阻塞：8713 面=mc/local 链路非会话双写面）。
2. **试跑 face 一致性对表**（验收锚①剩余）：gate on 稳定 daemon 重启链+首会话→jsonl 落位→sqlite↔jsonl 抽样逐字段对表——候下窗（本窗三发起程进程考古未决面下重启链风险升·窗满即停承）。
3. watchdog 旁证面缺位（keeper 形考古随 §三.1 勘窗）。
4. **time-gate hook 误判面如实录**：裸时刻串（无 Z 后缀）被 hook 当本地钟解析判未来——本卷起全卷时点带 UTC 标注形（Z 后缀·根因修形）——hook 解析形勘正候 CAO/闸域（非本席闸改权）。

## 四、批 1 走线态

- 码面段毕（aa1ceb6·第 1 发）+试跑面窗执行毕（本卷第 2 发·部分达成如实载）——**验收锚①一致性对表+活体链验候下窗**（批 1 整批毕候）·批 2 施工门=批 1 验收锚全绿（照任务书依赖序·候下窗试跑毕）。
- **现役面零伤终验**：daemon 活/cron/heartbeat 全绿+测试 job 休眠+gate off 缺省——回滚通道形态验讫。

## 使用依据

- 窗令 COO 02:26（五条）+认可回 02:27·雷钉纪律（TriRLC daemon 重启）·token 门活体实锚·cron sessionStore 桥形（timer L278 agent-runner 复用·桥全覆实锚）
