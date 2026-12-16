# n4-partial-interlock·G1-③joint partial 禁发+④consumed 互斥+⑤D-91 落证+G4 notify 收件人空禁发

- 树: rc1-b1-close-skill-20261216·charter: rc1-B1·dep: n3-bindings

## 目标（映射表源条目）

- cfo-4：**两段式——joint 未生成即 partial 禁发**（partial 态不得入发卷/notify 面）
- cto-10：**consumed 与 items_consumed 互斥**（两消费面字段冲突=红·机械判）
- cfo-5：**round_count+D-91 落证**（round_count 面入卷+D-91 禁推 marker 卷面痕照守）
- G4 子项（cos-0/cos-1/coo-20/cpo-41/cho-60）：**notify 收件人空禁发**（to/cc 空却 sent=红→空收件禁发）+**迁移落点与 handoff 收据同源回填**+partial 仍发空收件消除

## 雷钉三件套

- 影响面: close_skill_spawn.py joint 段/consumed 段/notify 段（n1 行号图定位）
- 回滚形: git revert 单 commit+bak 锚
- 测试判据: 白盒案（partial 禁发/consumed 冲突拒/收件人空禁发三形正反）+rc.1 消解读数（coo-11/16/18/20·cho-54/58/62/66/67·cfo-72/75·cos-1·cpo-41·cho-60）

## 输出

改码单 commit+白盒案族+消解读数入 n6 卷。
