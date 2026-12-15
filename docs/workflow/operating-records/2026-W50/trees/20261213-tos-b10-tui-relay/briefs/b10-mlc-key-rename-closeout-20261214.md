# TriMLC 消费键正名收口简报

- sourceOfTruth: 本简报（CEO 2026-12-14 键名正名令的 FSD 施工与验证记录）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T12:42:00Z（2026-12-14 20:42:00 +0800）
- 状态: PASS（纯键名重构·值不变·行为不变）
- 代码锚: TriCompany dev `2f3ca40`（未推送）

## 一、改笔

- `src/os/seat-registry.ts` 的 m-local fallback 改为 `TCOS_TOKEN_MLC`；TriCompany 工程文档同步正名。
- TOS 现役 `tcos.env`：token 键及 m-/mlc- 两路由的 tokenEnv 共 3 个 occurrence 原子替换；token 值哈希修前修后均为 `89fa0b84ca6a…`，逐键比对一致。
- TOS source/dist 各 1 处做同字面精确 hotpatch，未整文件覆盖，避免带入其他版本差。
- 回滚锚：`tcos.env.bak`；source/dist 各留 `.bak-pre-mlc-rename-20261214`。备份是历史回滚物，不计入现役引用面。
- TriMetaverse 文档与记忆镜像内旧键引用同步正名；不改 caller 名 `dev`（本令只处理 token 键）。

## 二、进程生效与断言

- tcos.service：pid **146451→146712**，active。
- 文件面：现役 env 旧键=0，新键=3；m-/mlc- 路由均为新键。
- 进程面：`/proc/146712/environ` 旧键=0，新键值与文件完全一致，两路由引用均为新键。
- m-local `/internal/v1/staffing/roster`=**200**。
- tcos `/v1/seats/summary`=**200**；m-local=`enabled:true/status:ok/agent_count:15/online_count:15`，与改名前保持。
- 现役 TOS env、unit、source、dist 旧键全零；TriCompany 与 TriMetaverse 工作区旧键全零（临时探针脚本已清除）。

## 三、自测

- TriCompany `npm run build` 绿。
- B1 鉴权回归 **20/20**。
- seat-registry 显式 `TCOS_COMPANY_ROOT` 后 **2/2**；未注入时的首案 ENOENT 是本机测试默认 `/srv/fleet` 路径债，非本改引入。
- 提审包：branch=`dev`／tip=`2f3ca40`／base=`bc92179`／diffstat=**2 files, 2 insertions(+), 2 deletions(-)**／selftest=上文／journal=本简报；未直推 dev。
