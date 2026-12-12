# X1·Y 形过渡件最短窗评估卷

- tree: 20261212-tos-b2-report-channel / X1（X 形上报通道）
- author: FSD 小全（m-fsd）
- date: 2026-12-12T12:34:31Z（现查）
- 判据锚: coo-tos-arch-review §R5 + cto-coo-design1 §2.1/§2.4 + J6 P-1/P-2

## 一、X 形现势勘定

| 面 | 现势 | 锚 |
|---|---|---|
| TOS 侧接收面 | **已备**——B1 写入面统一鉴权四路落地（caller/daemon/board+verifier 取鉴权身份），/v1/dispatch=authCaller 401 门 | TC 0f7dbff（W1 闭环·COS 验讫） |
| P1-1 COS_HANDLE 单源 | 已备——cos-handles.ts 四域全表 | 同上 |
| sg→TOS 反向隧道 | **未部署**——纯部署段（J8 管线·SDE 面），码面零新增 | — |
| 席位侧改动 | **零**——席位侧零改动（design1 L52 照守） | design1 §2.1 |

X 形结论：码面已毕，剩部署隧道一段（env 值面走 SDE 值面管道纪律）。

## 二、Y 形过渡件定义与最短窗评估

**Y 形定义**：TOS 侧定时拉取 sg mailbox（pull 形过渡件）——若 X 形隧道部署窗不可得，以 cron 拉取器过渡。

| 维度 | 评估 |
|---|---|
| 实现面 | TOS cron 拉取器（ssh sg 读 mailbox→转投 TOS /v1/dispatch），复用 B1 caller 鉴权（tok-cos）+X3 dedup 闸同形做 msg_id 级去重 |
| 最短窗估计 | 码面≈0.5 天+部署验证一段（依赖 sg mailbox 通道现役正形=POST notify→seat-wake-watcher 已机械化 12-09） |
| 风险 | X/Y 双通道并存期同信双投——须 msg_id 级 dedup（可复用 X3 兜底闸·已实现） |
| 退役面 | Y 形=过渡件，X 形部署成功后须退役（转发壳须有退役时点——TriRLC cron ALLOWLIST 精确等值教训同族） |

## 三、裁量结论

**X 形先行，Y 形拉取器缓建**：

1. X 形码面零新增（B1 已备），剩纯部署段——成本远低于 Y 形码面+去重+退役三重面。
2. Y 形触发条件（候部署窗实锚）：若 X 形隧道部署受阻超 1 个部署窗 → 启 Y 形过渡（最短窗 0.5 天）。
3. 若 X 形部署顺利 → Y 形不建（免双通道去重维护面与退役段）。

本裁量=X1 评估卷交付形；Y 形拉取器不落码（缓建候实锚，非砍除）。

## 四、X1 剩余面（部署段移交）

- 隧道部署归 J8 管线段（SDE 面）：sg→TOS 反向通道+TCOS_CALLER_TOKENS 值面注入（值面管道纪律·禁进打印路径）。
- 部署后验证锚：X 形一封真实上报 200+TOS dispatch-journal 落痕。
