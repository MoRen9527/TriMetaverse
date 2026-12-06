# STE 端到端探针 · TC-fe2-A8B8-01（fe2 面部署终态·bc99c398a）

- sourceOfTruth: 本卷（fe2-5 端到端面补卷）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: TriRMC dev 顶 **bc99c398a**（JOINT_GRADE 90→95·SDE 部署）
- SDE 回执: restart pid 317032·ActiveEnter 11:09:51·healthz ok·da-2 探针 rc=0 okH

## §一 · 探针读数（全绿）

| # | 面 | 读数 | 判 |
|---|---|---|---|
| ① | **95 常量 dist 实核** | `dist/src/fade001/round_runner.js L461: JOINT_GRADE_THRESHOLD = 95` + L485 判定 `a>95 ∧ b>95`（严格双分齐线） | ✓ |
| ② | dist 件在位 | ipd_bridge.js+chain_runner.js 均在 | ✓ |
| ③ | **五链函数面两态**（dist 直跑） | 五齐→`ok:true`／缺→`missing:["dispatch_out","fade10_running","receipt_in","advance2_out"]` **具名** | ✓ |
| ④ | **点火门两态**（dist 直跑） | base==head→`ignition_refused_no_change_evidence` 拒／全证据→`ok:true·code=ok` 放行 | ✓ |
| ⑤ | 单源断言 | 两 journal 事件型齐→`ok:true` | ✓ |
| ⑥ | 健康面 | healthz ok·jobs=7·da-2 探针 okH 真答（SDE 回执） | ✓ |

## §二 · 判定

**端到端面 PASS**——fe2 面部署终态（bc99c398a+95 常量）与接驳面（五链/点火门/单源三函数两态）真机 dist 实证齐。fe2-5 全链（代码面 cca7487b7+本端到端卷）收。

## 使用依据

- SDE 回执（bc99c398a·pid 317032·ActiveEnter 11:09:51·okH）
- dist 直跑读数（round_runner.js L461/L485+ipd_bridge 三函数两态）+healthz
- D-47/零转抄

—— STE 小柯（m-ste·fe2-5 端到端位）·落款=commit 对象时戳
