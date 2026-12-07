# C7b checkpoint · TriModel router 3333 守护化（SDE·2026-12-07）

- sourceOfTruth: 本卷（W50 树 sde-c7b-checkpoint-20261207.md）
- syncMode: write-time
- 令源: COO 派工令三 C7b（dispatch-order-c2-c5-c7b-20261207.md·owner=m-sde·与前置⑨供给绿同窗）
- 节点状态: **done**（验收面全过·GLM 空值另案呈报候令）

## 一、验收面读数（四项全过）

| 验收项 | 读数 | 判 |
|---|---|---|
| Restart+StartLimit 120/5 显式段 | Restart=always·RestartSec=3s·**StartLimitIntervalUSec=2min·StartLimitBurst=5**（新落 drop-in `trimodel.service.d/c7b-startlimit.conf`·[Unit] 段·trirmc 同构） | ✓（勘出缺项已补——落前=默认 10s/5 熔断永不触形态） |
| EnvironmentFile 载入 | 双 EF 在（api-token.env+.env）·TRIMODEL_API_TOKEN 值在·TRIMODEL_PORT=3333·DEEPSEEK_API_KEY 值在 | ✓（GLM 空值见下呈报） |
| cwd 照原 | WorkingDirectory=/srv/fleet/TriModel·/proc/<pid>/cwd 同·3333 LISTEN pid=474220 | ✓ |
| router 3333 常驻 | active/running·MainPID 470056→**474220**（C7b restart 后）·WantedBy=multi-user.target 开机自启 | ✓ |

## 二、施工序（回滚锚在链）

1. 勘现状: unit 已在役（前置⑨窗内已 unit 化+restart 过）——缺 StartLimit 显式段（默认 10s/5=熔断永不触形态·教训条点名）+GLM 空值假阳性实锚
2. 落 drop-in `c7b-startlimit.conf`（[Unit] StartLimitIntervalSec=120·StartLimitBurst=5·防 crash loop 无限烧）
3. daemon-reload→restart trimodel（锚: 470056→474220·active）
4. verify: StartLimit 2min/5 生效+3333 LISTEN+/health=200+供给探针复打
5. **供给绿复验**: check_model_supply 原函数（trirmc 470218 environ 正形）→`{"ok":true,"state":"supply-green","model":"deepseek-flash","delta_len":2}`——restart 后零伤

## 三、回滚形（在册）

```bash
systemctl disable --now trimodel   # 禁 unit
# 回原起法（9-29 前形·cwd+env 手注）:
cd /srv/fleet/TriModel && set -a && source /srv/fleet/trimodel-data/api-token.env && \
  source /srv/fleet/TriModel/.env && NODE_ENV=production node dist/src/server.js
```
drop-in 回滚: 删 `c7b-startlimit.conf`→daemon-reload（unit 主体+其余 drop-in 不动）。

## 四、GLM_API_KEY 空值实锚（另案呈报·候令）

- **实锚**: .env L GLM_API_KEY=空值行（line_len=12·val_len=0·mtime=2026-11-16 未变）——**值面自 11-16 起即空**
- **假阳性定性**: 今晨「GLM key env=1」读数=键存在性抽验（空值键也算「在」）——非值面验证（键存在性抽验≠值面验证·教训条同名再实锚）
- **影响面**: 主供给面零伤（DS primary·DEEPSEEK_API_KEY 值在·前置⑨绿以 DS 实证）——**GLM recovery tier3（glm-5.3-flash）面 key 裸奔**（触发即空 key 败）
- **GLM key 持有位全景**: 3333=.env 空值行·8710=无·A 件=无——唯一已知真值位=`/home/fleet/.dsh/.credentials.yaml` refs **GLM_RPLANE_KEY**（dsh 轨面 key）
- **候令面**: 值面搬运（GLM_RPLANE_KEY→GLM_API_KEY）涉凭据键对核（dsh 轨 key 与 TriModel GLM provider 是否同一凭据对·未核）——**呈报候 CTO 定·不先斩后奏**

## 四'、GLM 面搬运毕（CTO 裁 10:23·键对判=成立）

- **键对三对表**（CTO server-side 勘·printf 裸值 sha8）：GLM_RPLANE_KEY=9db51d3a≠**upstream.key=cdf631a8**=card ANTHROPIC_AUTH_TOKEN——**裁=搬 upstream.key**（8460 代理池真值·非 RPLANE）
- **搬运毕**：.env GLM_API_KEY=upstream.key 现值（sha8=cdf631a8 复核）·A 件（8710 EF）同源补 GLM_API_KEY+GLM_ANTHROPIC_BASE_URL=8460 两行
- **base_url 双 EF 漂移第二例（勘正）**：.env 11-16 旧值（bigmodel 直连）压 drop-in 8460——**systemd 语义实证=EnvironmentFile 载入压过 Environment= 设定（指令序无关·drop-in 重排无效已试）**——正修=.env 该行单源化 8460+drop-in 瘦身（只留 EF 引用+序注防三例）
- **8710 侧补键**：GLM 名探针首打 error 根因=agent-core 直连 provider（不经 3333/8460）·A 件无 GLM 行——补两行+restart trirmc 修毕
- **GLM 面终验（CTO 四读数全过）**：env=1 非零（双侧）·loop_end=done·delta_len=2·loop_model=glm-5.3-flash byModel 单条零降档·base_url=8460 双侧一致——proxy.log 10:27:56Z 200=8710→8460→bigmodel 逐跳实证·DS 面复验 supply 绿零伤
- **审面注（CTO 令·record）**：GLM 面鉴权实锚=upstream.key 池（8460 代理重写层·proxy.mjs 每请求读 /opt/bigmodel-h1-proxy/upstream.key 重写 x-api-key/authorization）——**3333 侧经 8460 被 key 重写（TriModel 侧 key 不被消费）·8710 侧直连 provider 消费该 key**——两层语义并记·防后人误诊 401 族
- **现役锚**: 3333=476329·8710=476593（GLM 面窗 restart 3333×3+8710×1）·8460=bigmodel-h1-proxy.service pid 913（**监听 \*:8460 广播面·候勘收窄**·安全注记）
- 回滚形: .env 两键回删+A 件 GLM 两行回删+restart 双 unit（回滚锚=GLM 空值原态· supply 面 DS primary 不受影响）

## 五、同病报告（trirmc 对照）

trirmc（8710·守护化第一员）StartLimit 显式段**在**（[Unit] 120/5·show=2min/5）——同病不存在·trimodel 单缺已补。

—— 小布（SDE·m-sde）·卷面时戳锚=git commit 时戳
