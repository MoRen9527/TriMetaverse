# FSD 分件毕报 · §1170 readme 线 R3 内容实写对表件（安装段实写+使用段试点期分级）——双腿

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报（轻量对表件）
- lastSyncedAt: 2026-12-24T03:57:00Z（时刻现查·+08=11:57）
- author: FSD 小全（m-fsd）
- 状态: `DONE`（R3 实写毕·推顶验真一致）

## 一、落码（thc 仓 `9680b6d`·README +33/-11）

**安装段实写**（六步链逐项与实际行为对表·2026-12-24 实锚 TriRLC `8d7594b`）：
- 用法三形（全链 --tos-host/交互兜底/--list/--only 单步）。
- 六步表：I1（检测+版本面报·缺则提示引导）/I2（双平台 hosts+ssh config 双写幂等·TTY 交互问·**双拒缺省 fail-closed**·非 TTY 显式拒）/I3（`:22` 主探效果锚路径+`:8708` 分级如实报〔未起=报状态非失败〕）/I4（ed25519 幂等+公钥显出 stdout+本地档·人工录后效果锚达成）/I5（已装跳过·三发行版装）/I6（systemd/schtasks 两分支）。
- 验收门四条段（一次通/效果锚〔公钥人工录后实证〕/幂等重跑/留痕）。

**使用段试点期分级（防漂移核心）**：
- **可用面**：入口面（--help/--version/--list）/安装器（全实现）/命名会话（-n seat -p daemon 通道形+-n 前台形·thc 引擎形）/`thc trirlc` 试点域（daemon start·thc-resident 14 席档）。
- **候窗面如实照录（未实现不描述）**：`thc TOS` 等四域常驻（试点期 not-wired·候部署窗）/-c claude-code（次批）/-c dsh/-c dsh-acp 外引擎执行分派（计划形已落·候薄执行层窗）/真 dsh-acp 联调（部署窗）。
- license/badges 占位维持（照单）。

## 二、推顶验真读数

- thc 仓 main：4abd055..**9680b6d** 推成 · **ls-remote 顶=9680b6d02d2853d99bcf20ce238a17bcb69b1972** 验真一致（+33/-11）

## 三、对表读数表（README 各段↔实际行为逐项）

| README 段 | 实际行为锚 | 对表 |
|---|---|---|
| `thc install --tos-host` 全链 | 六步链实锚（dev 机只读面 I1/I5/I3 三步实跑 1/1·TriRLC 8d7594b） | ✓ 实写 |
| I2 双拒缺省+非 TTY 拒 | cli-install.ts fail-closed（兜底三律） | ✓ 实写 |
| I3 22 主探+8708 分级 | node net TCP 探（dev 机 22 可达实锚） | ✓ 实写 |
| I4 人工档形 | 公钥显出 stdout+本地档（端点形候 TOS 扩面窗照录） | ✓ 实写 |
| I6 两分支 | systemd/schtasks（真链候部署窗照录） | ✓ 实写 |
| `thc TOS` 域常驻 | **试点期 not-wired**（P2.4 判据）——占位骨架原写「域常驻」=未实现面 | **R3 勘正→候窗面如实照录** |
| `-c claude-code` | not-wired（次批） | ✓ 候窗面照录 |
| license/badges | 占位维持（照单） | ✓ |

## 四、使用依据

COO 派工单（R3 实写对表件·防漂移约束照守）· §1162 终形+五定形卷（aceb3c61e/addf83aca）· 安装器实锚（TriRLC 8d7594b·六步链 APPROVED e2e33ae4e）· P2.4 判定矩阵（域模式 not-wired 现役形）
