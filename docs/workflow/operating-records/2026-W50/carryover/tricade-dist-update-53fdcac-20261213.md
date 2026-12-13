# TriCade dist 更新材料卷（53fdcac·trirlc chat 新名版）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/carryover/tricade-dist-update-53fdcac-20261213.md
> syncMode: source-only
> lastSyncedAt: 2026-12-13T03:08:41Z（备制时点现查原值）
> author: FSD 小全（m-fsd·CEO 11:06 直令·SDE 卡情改派承）
> 令源: CEO 2026-12-13 11:06 直令 @cos 转派·材料卷直呈 BOD 形

## §一 · 非 admin 段（席面已毕·读数实录）

| 步 | 动作 | 读数 |
|---|---|---|
| 1 | 主检出现势勘 | TriRLC 主检出 f7e603a·**M cli.ts/seat-sessions 在途笔在**（checkout 撞面）+**f7e603a 与 53fdcac divergent**（01a38ad 线 vs 9de5169→B6-1 线两线分叉）——**检出形=worktree 等效**（主检出零触·dist 产出同 commit 等价·如实注偏离 CEO 令字面「主检出 pull/检出」） |
| 2 | worktree 检出 53fdcac + build | `git worktree add 53fdcac`→junction node_modules→**tsc 零错** | ✅ |
| 3 | dist 产出验证 | dist/cli.js `trirlc chat`=**6**·`\btrilc\b` 残=**1（legacy trilc.pid 档名注释**·排除形有意保留·零缺陷注）·`node dist/cli.js --help` → **Usage: trirlc <command> [options]** 实锚 | ✅ |
| 4 | dist 暂存位 | **`D:\Code\ai\trirlc-dist-53fdcac-staging\dist\`**（1.4M·worktree 清后持久·admin 拷贝源） | ✅ |

**构建身份**：commit=TriRLC **53fdcac**（CR-3 A 段退回补齐·sg 腿对表 ✓）·build 时戳=2026-12-13（本窗）·node 版本=本机 npm build 环境。

## §二 · admin 段（CEO 亲手跑·命令串全文·PowerShell **以管理员身份运行**）

> 前提：①系统 node 在 PATH（验证命令面用）②席面暂存位在位：`D:\Code\ai\trirlc-dist-53fdcac-staging\dist\cli.js`

```powershell
# ═══ 步 1 · 备份旧 dist（TriCade 安装位）═══
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
Copy-Item 'C:\Program Files\TriCade\trilc\dist' "C:\Program Files\TriCade\trilc\dist.bak.$stamp" -Recurse
# 验证点 1：备份到位（期望 True）
Test-Path "C:\Program Files\TriCade\trilc\dist.bak.$stamp\cli.js"

# ═══ 步 2 · 拷贝新 dist（席面构建产出 → TriCade 安装位）═══
Copy-Item 'D:\Code\ai\trirlc-dist-53fdcac-staging\dist\*' 'C:\Program Files\TriCade\trilc\dist\' -Recurse -Force
# 验证点 2：新旧 cli.js 哈希对表（期望 True）
(Get-FileHash 'C:\Program Files\TriCade\trilc\dist\cli.js').Hash -eq (Get-FileHash 'D:\Code\ai\trirlc-dist-53fdcac-staging\dist\cli.js').Hash

# ═══ 步 3 · TriCade 位验证（trirlc 新名实锚）═══
node 'C:\Program Files\TriCade\trilc\dist\cli.js' --help | Select-String 'Usage: trirlc'
# 期望输出：Usage: trirlc <command> [options]

node 'C:\Program Files\TriCade\trilc\dist\cli.js' --help | Select-String '\btrilc\b'
# 期望输出：空（trilc 全谱零残留）

# ═══ 回滚（如需·一行）═══
# Copy-Item "C:\Program Files\TriCade\trilc\dist.bak.$stamp\*" 'C:\Program Files\TriCade\trilc\dist\' -Recurse -Force
```

## §三 · 边界面注

- **TriCade 安装位勘定**：`C:\Program Files\TriCade\trilc\dist\`（bin 入口=dist\cli.js·旧备份先例 trilc.bak-20260813 同族命名形照）
- **8711/8713 daemon 零涉**：本卷=TriCade 安装位 CLI dist 面——两 daemon（8711/8713）在役进程零触（8713=CR-4 已部 5727671+CR-1 merge 版·8711=免重启勘定 CLI-only）
- **dist 残 1 注**：legacy trilc.pid 档名注释（排除形有意保留·非用户可见面）
- **主检出 merge 面**：f7e603a 线与 53fdcac 线 merge=候其在途笔收口后（部署无阻——TriCade 面独立）
