# remote 统一化快照（CTO 版本治理裁示执行·SDE·2026-12-07）

- sourceOfTruth: 本卷（operating-records/2026-W50/remote-unify-snapshot-20261207.md）
- syncMode: write-time
- 令源: CTO 版本治理裁示（PM 转述 2026-12-07）——①sg-server URL 统一 IP 形（fetch+push）②origin 改单腿=只留 GitHub·sg 推仅显式 push sg-server ②四仓统一（TC/TMV/TriRMC/TriModel）
- 真源注: version-governance 卷 §八 远端表=唯一真源（TC 0f666f6 入册·执行时已照表行）——本条早段「现无远端表段」注系执行前态记录（入册前勘明），入册后已对表执行
- 落款: 2026-12-07T08:26:24Z（现查原值）

## 一、三面四仓改前现读全表（缺一假核过）

### dev 面（本机 D:/Code/ai）

| 仓 | origin | sg-server |
|---|---|---|
| TriCompany | GitHub(fetch+push)+双 pushurl: ssh://fleet@47.245.122.61/...（push） | ssh://fleet@sg-ecs-server/...（hostname 形·两缺） |
| TriMetaverse | GitHub(fetch+push)+双 pushurl: ssh://fleet@47.245.122.61/...（push） | ssh://fleet@47.245.122.61/...（IP 形 ✓） |
| TriRMC | GitHub(fetch+push)+双 pushurl: ssh://fleet@47.245.122.61/...（push） | ssh://fleet@47.245.122.61/...（IP 形 ✓） |

### sg 面（47.245·服务端本体）

| 仓 | origin | 其他 |
|---|---|---|
| TC/TMV/TriRMC/TriModel | /srv/git/repo.git（本地路径·服务端本体正形） | github=GitHub（TC/TMV 有） |

### 河源面（R-HY·8.155.54.79）

| 仓 | origin | 其他 |
|---|---|---|
| TriCompany/TriMetaverse | ssh://fleet@47.245.122.61/...（IP 形 ✓） | github=GitHub |
| TriRMC/TriModel | ssh://fleet@47.245.122.61/...（IP 形 ✓） | —（无 github remote） |

## 二、改形面裁定（对象断言·SDE 判注）

裁示改形适用面=dev 三仓（origin 双 pushurl→单腿 GitHub 的改造对象）：
- dev 面 TC：两缺（sg-server hostname→IP 形·origin 删 sg pushurl）
- dev 面 TMV/TriRMC：一缺（origin 删 sg pushurl·sg-server 已 IP）
- 河源面：origin=sg IP 形=现役正形不改（河源工作对 sg bare fetch/push 为主源·裁示 origin 只留 GitHub 按面语义不适用河源——若 CTO 判需改另令）
- sg 面：origin=本地 bare 路径=服务端本体不改（改=自断服务端源）
- 河源/sg 面现读已全列（缺一假核面交付）

## 三、回滚锚（改前形复原命令）

```bash
# dev TC
git remote set-url --add --push origin ssh://fleet@47.245.122.61/srv/git/TriCompany.git
git remote set-url sg-server ssh://fleet@sg-ecs-server/srv/git/TriCompany.git
git remote set-url --push sg-server ssh://fleet@sg-ecs-server/srv/git/TriCompany.git
# dev TMV
git remote set-url --add --push origin ssh://fleet@47.245.122.61/srv/git/TriMetaverse.git
# dev TriRMC
git remote set-url --add --push origin ssh://fleet@47.245.122.61/srv/git/TriRMC.git
```

## 四、改后验证形

git ls-remote ssh&#58;//fleet@47.245.122.61/srv/git/REPO.git dev 真值对顶（四仓逐验）。

## 五、改后终验读数（2026-12-07T08:28:06Z 现查·全过）

### dev 三仓（两式+ls-remote）

| 仓 | origin（--all） | sg-server（--all） | ls-remote sg-server refs/heads/dev |
|---|---|---|---|
| TriCompany | 1 URL: https://github.com/MoRen9527/TriCompany.git | ssh://fleet@47.245.122.61/srv/git/TriCompany.git | 3c8e80b212272bec8bdbbb3589fbb4c0e09f2341 |
| TriMetaverse | 1 URL: https://github.com/MoRen9527/TriMetaverse.git | ssh://fleet@47.245.122.61/srv/git/TriMetaverse.git | f0478d571b1bf16195b85c8e6e8d66f04d8166cf |
| TriRMC | 1 URL: https://github.com/MoRen9527/TriRMC.git | ssh://fleet@47.245.122.61/srv/git/TriRMC.git | b5cf84e25de5bceab21c20d40e3564a8c3aad016 |

### TriModel 建仓（本机 D:/Code/ai/TriModel·init+remote+fetch）

- git init ✓→origin=GitHub 单腿 ✓→sg-server=IP 形 ✓→fetch 成功（dev/main/p3sg-deploy 三支在）
- ls-remote sg-server refs/heads/dev=59bb96e0ee4bd7846acc438e3ebb53ab3edb247f（**与今晨 A 件 59bb96e 对表一致** ✓）
- 工作树未 checkout（保现有 README.md/dist 旧物不冲突）——工作树对齐候 CTO/用户面确认另办

## 六、执行自领（操作机理一笔）

首操作 git remote set-url --delete --push 未命中真位——**IP 腿实际在 url 多值面（非 pushurl 面）**且 TriRMC 出现 url 复制（误操作痕迹）。修正=git config --unset-all remote.origin.pushurl + --replace-all remote.origin.url（config 级单值化）——终态两式读数据此验过（上表）。**教训：多值 URL remote 的删除面须先 read config 原始段定 url/pushurl 归属，禁凭 remote -v 显示层推定**。

—— 小布（SDE·m-sde）·改后终验 2026-12-07T08:28:06Z 现查
