# n3-rface-adapter·R 面 adapter×2（18 点后窗·码面）

- 树: ceo1217-b1-cron-unify-20261217·charter: ceo1217-B1·**窗界标=18 点后窗（码面落位）**

## 目标

TriRLC/TriMLC 两域 adapter 落地——统一形（契约）→本地形（顶层 command+白名单门+SQLite）翻译层——**引擎零改**（策略层全保留·联通≠收编照守）。

## 雷钉三件套

- 影响面: TriRLC/TriMLC cron API 面（adapter 新增层）
- 回滚形: git revert 单 commit/域
- 测试判据: 白盒翻译案+白名单门过门案+存量兼容案（cron-job-state-hygiene·nextRunAtMs 禁抹族）

## 输出

两域 adapter commit+白盒案族。
