# DP-012 P1 第四件·dshAgent egress 代理 env 注入（FSD 小全·读数卷）

- sourceOfTruth: 本件（trees/dp012-r51-ignition-20261130/dp012-dsh-egress-proxy-env-fsd.md）
- syncMode: write-time
- lastSyncedAt: 2026-11-30T15:06:45Z（写前现查·本地 2026-11-30T23:06:45+0800）
- 令源: BOD 2026-11-30T23:05:14+0800 派件（P1 第四件·CTO 复核）·代理基建=/home/fleet/dsh-egress-proxy.js 河源已建成四读数
- 席: FSD 小全（m-fsd）

## 实现（一处·build_agent.ts dshAgent 分支）

```ts
const dshEnv: NodeJS.ProcessEnv = {
  ...spec.env,
  HTTP_PROXY: 'http://127.0.0.1:8899',
  HTTPS_PROXY: 'http://127.0.0.1:8899',
  NO_PROXY: '',   // 置空=不豁免任何域（模型域也走代理受白名单约束）
};
spawnSync(bin, ['--profile', profile, '--json', '-'], { ..., env: dshEnv });
```

边界守：只动 dshAgent env 构造面·claudeAgent 分支零改·守卫零改（git diff 实证 1 文件 11+/1-）。

## 读数

| 项 | 读数 |
|---|---|
| 白盒 | 85/85 全绿（rollback_wiring 7+round_runner 78）·claude 缺省形零变化 ✓ |
| diff 面 | build_agent.ts 仅 dshAgent 分支（1 文件 11+/1-）✓ |
| commit | TriRMC **7701c50**（dp009 本地·候 CTO 复核） |

## 代理事实（BOD 报·承录非我实测）

- 代理=/home/fleet/dsh-egress-proxy.js·127.0.0.1:8899·CONNECT-only
- 白名单=api.deepseek.com/open.bigmodel.cn/registry.npmjs.org/pypi.org/files.pythonhosted.org
- 审计=/home/fleet/dsh-egress-audit.log

## 未验面（如实）

- 代理**真链路**（dsh 经 8899 出网）未验——本机无 dsh/无此代理位·河源 M1-3 影子真跑时自然验（BOD 述终验口径）
- NO_PROXY 空值在 dsh 内下游 HTTP 栈的行为未逐层验（空=零豁免为惯例·dsh 侧栈候真跑观测）
