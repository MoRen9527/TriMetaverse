# PowerShell 原生工具的内置删除保护：斜杠开头的裸记号会被当成删除目标

**教训一句**：PowerShell 工具里，脚本只要含 `Remove-Item`，别处出现 `cmd /c`、`/d` 这类以斜杠开头的记号（含引号串内的），宿主内置保护会把 `/c` 当成要删的系统路径，**整条命令不执行**，返回：

```
Remove-Item on system path '/c' is blocked. This path is protected from removal.
```

**正形一句**：PowerShell 脚本含 `Remove-Item` 时，不与 `cmd /c`、`/d` 等斜杠记号同条混写——拆成两条命令，或不删；被拒后不换道（D-101）。

## 事实面（2026-11-29 实锚·CAO 核）

- **出处=宿主程序本体**：本机 Claude Code 安装包的 `claude.exe` 内含该字符串；项目级与用户级全部钩子脚本里零命中。会话记录里记作 `toolDenialKind=permission-rule`、`permissionDecision.source=config`——所以看上去像一条权限规则，其实不是我们设的。
- **不是另一道**：Bash 删除安全检查的措辞是「denied by a built-in Claude Code safety check…」（那道昨天也误拒过一条不含任何删除的命令，理由是「读不准这条命令」）。两道别混。
- **触发形**：先出现 `cmd /c`、后出现 `Remove-Item`（CTO 11-29 11:07 实锚：`$cmdline = 'cmd /c "set …"'` 在中部，`Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue` 在末行）。对照：同一上午另一条脚本末行是完全相同的 Remove-Item，但脚本里没有斜杠记号——未拦、正常删掉。
- **自 09-30 即有**：CTO 查到同族命中 09-30 两例（记号 `/c`、反斜杠开头的文件名片段）、10-02 一例（`/d`）、10-03 一例（`/c`）。

## 归属与处置

- 没有我方闸属主可修（不在我们的钩子里）——归环境教训。
- 被拒后的正形=CTO 当次的做法：不换道重试，改用不需要删除的做法（合成输入）把活干完。

## 连带教训（我方 D-101 闸）

被拒命令若带 `-ErrorAction SilentlyContinue` 这类**带值通用参数**，D-101 闸会把参数值抽成伪目标（`<cwd>/silentlycontinue`），并在同会话、同目录下级联——此后 24 小时内带同参数的 PowerShell 删除全被判「重试被拒动作」。同属提供器前缀（`Env:`／`HKLM:`／`Cert:` 等）也被抽成伪路径。正身=纪律册 D-102 回溯表 D-101 行（2026-11-29·已通知 CTO）。
