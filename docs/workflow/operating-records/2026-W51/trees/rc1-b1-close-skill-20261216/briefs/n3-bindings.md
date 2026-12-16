# n3-bindings·G1-②三绑入卷+时点倒挂+false-pass 阻断+cho-2 digest0

- 树: rc1-b1-close-skill-20261216·charter: rc1-B1·dep: n2-hash-full

## 目标（映射表源条目）

- cho-10：三绑（three_bindings）与 **false-pass 阻断**（三绑缺/false 态不得 pass 放行）
- cao-6：**三绑入卷**（close.json 正身载三绑全字段）+**时点倒挂**判读（signed_at/批时点倒挂=红）
- cho-2：close 先于联审致 **digest 0**（联审前 close 的 digest 面禁发/红形）

## 雷钉三件套

- 影响面: close_skill_spawn.py 三绑段（n1 行号图定位）
- 回滚形: git revert 单 commit+bak 锚
- 测试判据: 白盒三绑案（缺绑拒/false 绑拒/倒挂拒/digest0 拒四形）+rc.1 消解读数（cos-2/cos-5/cos-7 三绑全空·审批链误报·cao-26/27/28 时点倒挂族）

## 输出

改码单 commit+白盒三绑案族+消解读数入 n6 卷。
