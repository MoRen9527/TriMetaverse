# n5-recheck·G5 recheck 全量+排除 close 语义勘正

- 树: rc1-b1-close-skill-20261216·charter: rc1-B1·dep: n2-hash-full

## 目标（映射表源条目）

- cho-8：**tree-facts 全量 sha256+逐文件 manifest**（recheck 清单面扩全量）
- cfo-3：**单源证据索引+终稿复算**（recheck 复算对表单源索引）
- coo-6：**64hex+run_id·邻接**（哈希形校验 64hex+run_id 邻接断言）
- **排除 close 语义勘正**：现役 recheck 排除 close 的语义面勘正（rc.1「recheck 排除 close·仅查 2 件·size 13575≠14187」缺陷正解——close.json 本体入 recheck 清单·排除面收窄到正当排除项）

## 雷钉三件套

- 影响面: close_skill_spawn.py recheck 段（n1 行号图定位）
- 回滚形: git revert 单 commit+bak 锚
- 测试判据: 白盒 recheck 案（全量清单断言/64hex 形断言/close 入清单断言）+rc.1 消解读数（cos-5/coo-15/16·cao-26·cho-56/63·cpo-36/37·cfo-73·size 13575≠14187 失真消除）

## 输出

改码单 commit+白盒 recheck 案族+消解读数入 n6 卷。
