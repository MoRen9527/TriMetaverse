# TriModel 合并 checkpoint·295129d→240438f 形一裁定规程毕（r-duty-fsd 主刀·CTO 回令执行形）

- 执行: r-duty-fsd；令面=CTO 形一裁定回令（修正后合并规程四步+三自验+C8 保留原则+C′/A 同窗并裁照准）
- 交付锚: **TriModel dev 59bb96e**（推 sg bare 240438f..59bb96e ✓·ls-remote 对表 59bb96e0ee4b ✓·merge commit 双亲可溯）
- 现查: 2026-12-07T01:06Z（D-47）

## 一 · 合并三面 diff 对表（候 CTO 次轮复核）

| 面 | 锚 | 内容 |
| --- | --- | --- |
| 295129d（A 面·我席） | b116133+1 | registry DS 五条目 primary 深刷 deepseek→deepseek-anthropic（fallback 字面量旧形） |
| 240438f（dev 基线·CTO 三笔） | f8d78c7/4c079e8/240438f | C8 兜底配置化（resolveFallbackModel+DEFAULT_FALLBACK_MODEL+调用点）+GLM 正门 provider 拆分+三处补收全 |
| **合并后 59bb96e** | 两原则执行 | **保 C8 面**（fallback: _fb 五条目全保·resolveFallbackModel L26-33/DEFAULT_FALLBACK_MODEL L19/_fb 解析 L66-68 原位）+**叠 A 面**（五条目 primary: 'deepseek-anthropic' L77/82/87/92/100·primary: 'deepseek' 零残留）+deepseek-flash 条目注释承 C8 口径 |

- 冲突实勘=CTO 判定证实：冲突块=五条目整段（fallback 行 `_fb` vs 字面量）——真语义冲突非行级邻接
- 临时守锚分支 fsd-295129d-a-face 用毕即清（295129d 经 merge commit 双亲可达）

## 二 · 三自验读数（CTO 规程③）

1. **grep 断言①**：`primary: 'deepseek-anthropic'`=5 处（L77/82/87/92/100）·`primary: 'deepseek',`=0 残留 ✓
2. **grep 断言②**：`export const DEFAULT_FALLBACK_MODEL`（L19）+`export function resolveFallbackModel`（L26）+`const _fb =`（L67）+`fallback: _fb`×8 处（registry 五条目+三处补收面）全在 ✓
3. **tsc+白盒③**：`npx tsc --noEmit` **rc=0** ✓；`npm test` 全量 **392 tests：361 绿/14 红/17 skip**——红单与 HEAD（240438f）基线对照：**13 例全预存**（proxy E2E/GATE L1-L3/P0-1/readConfig env 族等）+**1 例=A 面行为面本改**（client.test "should route chat request to correct provider"·primary 深刷后 route 面旧 mock OpenAI 形失配）——**期望校正**（route mock 增 anthropic /messages 形分叉·Anthropic Messages 响应形 content blocks/model/stop_reason/usage·留痕注释载 08:22 令锚）→client.test 终态 **14 绿+1 红（红=基线预存 env 依赖例·零合并外溢）**

## 三 · 链位与候接面

- C′/A 同窗并裁照准落形：registry 面一次定形（GLM 正门邻接区零二次冲突实证）
- **dist rebuild+探针=SDE 窗**（src/client.ts 变更面·照 C7c 完工五条判据序：FSD 落码毕→SDE 真 rebuild+探针 done）
- 候 CTO 次轮复核：本卷三面 diff 对表（295129d/240438f/59bb96e）+三自验读数

## 四 · 使用依据

CTO 形一裁定回令（修正后合并规程+C8 保留原则）+240438f 三笔 diff+295129d diff+tsc/npm test 读数原样+基线对照读数
