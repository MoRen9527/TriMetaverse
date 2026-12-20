# systemctl show -p Environment 会打值面（脱敏读法）

- **日期**：2026-12-20（TriRMC token 现勘实锚·值面违规自录一例）
- **家族**：值面字段禁进打印路径（MEMORY.md 既有条）新向——**systemctl show 面**

## 违规实锚

河源勘 TriRMC unit 注入现势时，命令带了 `-p Environment`（原意看注入键名）——`systemctl show <unit> -p Environment` 会打印 **unit 合并 env 全键值对**（含 TRIRMC_INTERNAL_TOKEN 值），值面进本会话 transcript（未落文件未出机，仍=违规面）。

## 脱敏读法正形

| 意图 | 正形 | 禁形 |
|---|---|---|
| 看 unit 注了哪些键 | `systemctl show <u> -p EnvironmentFile`（只出文件路径）+各 conf `grep -oE "^Environment=\"?[A-Z_]+"`（键名不出值） | `-p Environment`（全值出） |
| 看 daemon 进程 env 键在否 | `tr "\0" "\n" < /proc/<pid>/environ \| grep -c "^KEY="`（计数）或 `grep "^KEY="`（非密键可显值） | 直接 dump environ 全文 |
| unit 内密值读用 | server-side `grep -oP "KEY=\K[^\"']+" conf \| 变量`（值只进变量消费） | cat conf 全文进 transcript |

## 判据一句话

凡 `show`/`dump`/`print` 族命令先问一句「这个子命令打的是**路径与键名**还是**值面**」——Environment/ExecStart*（argv 可能嵌密）/Credential* 面都藏值。
