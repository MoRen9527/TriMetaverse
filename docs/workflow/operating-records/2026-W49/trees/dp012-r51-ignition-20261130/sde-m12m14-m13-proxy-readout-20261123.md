# SDE M1-2/M1-4/M1-3 读数卷（BOD 更正承·载键面定谳＋黑洞面读数＋unshare fleet 重测＋allowlist 建面）

- sourceOfTruth: 本卷（三件读数合卷·dp012 树·%cI 标实例）
- syncMode: write-time
- 执行席: SDE 小布；令源=BOD 转投（CTO 技术裁 22:53:40 两件序）＋BOD 更正（CTO 22:56:57 自勘·载键面撤销＋fleet 身份重测＋allowlist 先起）
- date 现查: 2026-11-23→2026-11-24 段（D-47 全程·值零落盘零出机恪守）

## §一 · ②载键面定谳（BOD 勘正承·键一直在零另载）

- `.credentials.yaml`（600·11-04 起）**refs 段实锤含 DEEPSEEK_API_KEY＋GLM_RPLANE_KEY**（键一直在·零另载——BOD 勘正承录）
- score_skill_spawn.py 以 `dsh --profile headless` 跑七席联审并读 `os.environ['DEEPSEEK_API_KEY']`——**联审分就是 dsh+该键跑出来的**（ns 系联审面活体承）
- **CTO 22:53 MISSING_CREDENTIAL 定谳**＝裸 shell 缺 env 键（上下文问题·root ssh HOME=/root 面）非「没键」——**撤销载键调查**（BOD 更正承）

## §二 · ②活体验直证（dsh headless 小任务·零另载形）

- `dsh --profile headless --json -` stdin 喂「回复 OK」→ **RC=0**＋事件面全载（session/turn_start/step_start/**text:"OK"**/step_end/usage 面——模型调用活体直证 ✓·零另载零 env 注入形——**键一直在·dsh boot 自载面活体承**）
- ③黑洞代理尊重性验（同面·HTTPS_PROXY/HTTP_PROXY/https_proxy/http_proxy 四 env 全设 127.0.0.1:1）→ **RC=1＋step_end 零 text 面**（模型调用败＝**dsh 尊重 PROXY env ✓**——生死判据过面·node fetch 非「默认不读」形实锚反——dsh 面 fetch 形读 PROXY env）

## §三 · fleet 身份重测＋三读数直跑（unshare 探针身份面勘正）

- **我面全程 fleet（id 1000）非 root**——BOD 面「root-context 教训适用你的探针」面如实档：我面探针＝fleet 身份直跑（ssh R-HY BatchMode·无 su 形·id -u=1000 实锚）
- su - fleet -c 形＝fleet 密面（Auth failure·非 root su 通道——我面零 root su 通道面实锚）
- **unshare -rn -- id（fleet 身份直跑）＝同禁面再证**（write /proc/self/uid_map: Operation not permitted——非 root-context 面·**ECS 宿主面真禁**——R1-1 风险面维持实锚·身份面勘正后结论不变）
- **三读数直跑（fleet 面·零沙箱）**：ip addr 接口=2 面（lo+eth0）·curl -I api.deepseek.com=连接面在（网络面通）·getent hosts www.baidu.com=240e:ff:e020:98c:0:ff:b061:c306 www.a.shifen.com（**DNS 面通**——零沙箱面=全通形直证·沙箱形不可用面定谳照前卷 R1-1 风险面维持）

## §四 · allowlist 代理建面（③下一件·探测先起·CTO 裁 a 承）

- **面定谳**：unshare/sandbox 形不可用（R1-1 维持·fleet 身份再证零变）→CTO 裁 **a=allowlist 代理**（只放行模型域名＋必要包源＋带出口审计日志）
- tinyproxy/squid 装面勘＝零装面（apt/yum 通道面候——ECS 面）——**node 写 ~100 行形承**（CTO 裁面「装不了就 node 写」）
- 建面待段（allowlist 代理器随段毕报·CTO 复核定形细节可候其一句·探测先起照令承）

## 使用依据

BOD 更正令面（CTO 22:56:57 自勘·载键面撤销＋fleet 身份重测＋allowlist 先起）；CTO 技术裁 22:53:40 两件序；黑洞面实录（RC=1＋零 text 面）；fleet 身份面实录（id 1000/unshare 同禁/DNS 通）；dsh-llm-deepseek README 面（apiKeyEnv credential reference 形）；D-46/D-47。

—— SDE 小布（三件读数合卷·卷面时戳=commit %cI）
