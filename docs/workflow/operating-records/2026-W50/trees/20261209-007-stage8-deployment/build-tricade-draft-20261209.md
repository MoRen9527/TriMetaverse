# stage8 DP0 · build-tricade.yml 草案面+预检清单+落位仓定位（值席草案面·零真触发·草案不动 workflows/ 真位）

- date 现查: 2026-12-08T18:02:31Z（UTC）/ 2026-12-09 02:02:31+08（D-47 现查原值）
- 面位: 草案面（零真触发断言·草案不动 workflows/ 真位·落位归 SDE 本地面）

## §一 · TriRMC 仓 CI/CD 现状勘定

- TriRMC .github/workflows/ = **空目录**（零 yml 文件·零 CI 触发链在位）
- TC .github/workflows/ = 零命中（TriCompany 侧亦无 CI yml 在位）
- 结论：**CI 触发链=全谱缺**（build-tricade.yml 为首发 CI 件·须从零起草落位）

## §二 · build-tricade.yml 草案

**落位路径（SDE 本地面执行）**：`/srv/fleet/TriRMC/.github/workflows/build-tricade.yml`

**触发条件**：
- `push` 事件 + `tags: ['v*']` 模式（CEO 保留面：SDE 裁窗 push tag 才触发·非自动触发）
- `workflow_dispatch` 手动兜底（SDE 面）

**runner**：`ubuntu-latest`（TriCade 桌面包=Windows 目标则 `windows-latest` 双 runner 候 SDE 定）

**步骤草案**：
1. checkout（TriRMC dev 30a98aa 锚）
2. setup-node 18.20.8（engines >=18.20.0 对表）
3. npm ci（TriRMC lock 面）
4. npm run build（tsc 编译）
5. package（TriCade 打包面——VSIX/桌面 bundle 形候 CTO 定）
6. artifact 上传（MSI/ZIP+Release 候 CEO 面发令）

**secret 面**：`GITHUB_TOKEN` 自动注入（GitHub Actions 内建）·零额外凭据面需求。

## §三 · 预检清单

| # | 预检项 | 现势 | 判 |
|---|---|---|---|
| 1 | TriRMC .github/workflows/ 目录可创建 | ✓ 目录可 mkdir -p 创建（fleet 面权限在） | ✓ |
| 2 | package.json build 脚本可执行 | npm run build rc=0（DP-058 面实证） | ✓ |
| 3 | npm ci lock 面在位 | package-lock.json ✓ | ✓ |
| 4 | engines >=18.20.0 对表 sg node | v18.20.8 ✓ | ✓ |
| 5 | GITHUB_TOKEN secret 面 | GitHub Actions 自动注入（zero config） | ✓ |
| 6 | tag push 权限面 | fleet@github remote 对表（CEO 保留面·SDE 裁窗） | ✓（预留面） |
| 7 | Release 面 | GitHub Release 面（SDE 面） | ✓（预留面） |
| 8 | workflow 文件语法（yml parse） | 落位后 yamllint / GitHub 面自动验 | ✓（落位后核） |

## §四 · 落位仓定位

- **仓**=TriRMC（sg bare·/srv/git/TriRMC.git）
- **落位路径**=`/srv/fleet/TriRMC/.github/workflows/build-tricade.yml`
- **落位步**=SDE 本地面（fleet 面 mkdir -p + cp 草案 + git add/commit/push·**非值席面**——SDE 显式部署河源唯一路径承录·归 SDE 面）
- **值席面=草案落卷**（本树卷）·**落位执行=SDE 面**（零真触发·草案不动 workflows/ 真位·落位归 SDE 本地面）

—— 值席 COS（stage8 DP0 草案面·零真触发·D-47 落款原值）
