# FSD 毕报卷·T1 体验课壳件（D-116 任务书 16b7587a1+79ea90700 authorized=true·双线审齐·CFO 供数落形）

- **门裁终态**：CTO **ACCEPTED✓**（2026-12-29 11:34·三轴全过：构成逐位+值面三律抽勘实锚（quota 七键全守兜底三律·weekly_reset 动态字段感知）/活体 21/21 独立复跑逐位一致/技术债五条认收）——**部署窗准**（SDE tcos systemd 8720 随发）·部署毕判据两条=①首启链冒烟（UI 渲染验证门·非作者手测=STE 窗/CEO 面）②cache wire 字段名真通道 smoke 勘（债①销证）·本门收口
- **时刻锚**：2026-12-29 11:08 接令（COO T1 派工令）→形态勘定链（任务书两 commit→CTO 技术段 5703e125f→CPO §1297）→形态提案 A 案双线快审（CTO 架构认 11:10 三补充+CPO 产品面四维认 11:10）→CFO 供数卷（1dbe424a1 值面三行+纪律两条）→全量施工→毕
- **交付锚**：TriCompany dev `5413e7f`（5413e7f17b994f…d8b·6 文件 +767·已推 sg-server ls-remote 顶验 ✓）

## 施工形落卷（双线审三面合形）

### 技术面（CTO 认形三补充全落）
- **方案 A**：web 单页壳+TCOS 薄 API（TriCompany `src/trial/` 新目录·与 os/council 零共享路径·部署位 tcos systemd 新服务直上——端口 TRIAL_PORT 缺省 8720 零撞现役口）
- **TRIAL_QUOTA 缺省=3 次/访客**（保守小值宁拒勿放·env 显式恒覆盖·CFO 供数后 env 定放开）
- **一期护栏=IP 级+访客 id 双形**（x-trial-visitor header 优先·缺=IP 兜底）+调用日志全量（trial_usages 表）——重度滥用升指纹/验证形候窗零过度设计
- **同源零 CORS**（薄 API 同服静态单页）·零新依赖（原生 fetch+node:sqlite）

### 产品面（CPO 四维全落）
- ①单页自涵闭环（进入→玩→转化卡点全一页·匿名先玩渐进身份——卡点前零身份要求）+薄边界（API 只透问答与会额计数·白盒案断言池规则数值零泄漏）
- ②关卡式骨架（教学阶梯 LLM 助教动态生成·system 提示语守门 ≤200 字+互动问题·首关进页即发 60 秒正反馈·关卡间零小卡点=配额唯一总闸）
- ③转化卡点三段式（实绩回放→继续玩需要什么→即时奖励·单点呈现弹层·白皮书禁词守卫白盒断言）
- ④卡点出口接 §1297 双口注册位（前端 cta 接入位占位·TriMEM 面 T2 期会师）+**品牌文案位全页占位**（勘正落：data-brand 段「AI 学院」占位·品牌线定稿替换·禁工程师命名直出）

### CFO 供数落形（值面三行+纪律两条全落）
- 周份额硬顶 10pt（≈233M tokens·pt 换算 env TRIAL_PT_TOKENS 候重标）·达顶即停新会话在途收尾（单轮形自然满足）
- 单日尖峰顶 2pt 独立双层+告警线 8pt/1.6pt（80% 位触达通报非停·同窗去重一拍）
- weekly_reset 字段值变化检测（不硬编码重置时刻——detectWeeklyReset 纯函数·基线切换=周累计清零自然达成）
- **DS 零备援**（llm.ts 单挂 GLM·零 fallback 路径·白盒断言败=记账零行）·**provider usage 为准**（本地零估算·prompt+completion 双计 cacheR/C 分列零折现·白盒逐条对表）

## CFO 验收锚四断言读数（全过）

| 锚 | 断言 | 读数 |
|---|---|---|
| 1 meter 对表 | provider usage 逐条一致（抽 3 会话形） | ✓ 三会话 prompt/completion/cacheR/C 四值逐条等（白盒锚 1） |
| 2 硬顶停止 | 干跑达顶→新会话拒+在途收尾 | ✓ 日顶干跑注 47M→convert=daily_pt 拒新·准入当轮照常收尾（白盒锚 2·访客级 3 次顶正交单测） |
| 3 告警触达 | 8pt 模拟→CFO 通报件生成 | ✓ trial_alerts 通报件落卷（非停准入照常·同窗去重一拍断言） |
| 4 重置解顶 | weekly_reset 感知→清零+跨边界归属 | ✓ R1→R2 值变化→新基线周累计 0（旧基线行不计新窗）→准入恢复（白盒锚 4） |

**selftest**：trial 白盒 **7/7 绿**（四锚+薄边界+DS 零备援+纯函数边界族）·supreme-council 双件合跑 **21/21 零交叉破坏**。

## 部署面（SDE 窗随卷·systemd 形）

```ini
# /etc/systemd/system/trial.service（tcos·形照 trimodel-server.service 同族）
[Unit]
Description=TriCompany Trial Shell (T1)
After=network.target
[Service]
WorkingDirectory=/srv/fleet/TriCompany
ExecStart=/opt/node22/bin/node dist/src/trial/trial-server.js
Environment=TRIAL_PORT=8720
Environment=TRIAL_DB=/srv/fleet/TriCompany/data/os/trial.db
# Environment=TRIAL_LLM_API_KEY=<部署面配键·值面零进卷 D-46>
# Environment=TRIAL_WEEKLY_RESET=<GLM weekly_reset 字段面·CFO 线随批更新>
Environment=POWERSHELL_UPDATECHECK=Off
Restart=always
[Install]
WantedBy=multi-user.target
```
- 构建前置：fresh worktree=**子包 build 先行**（@tricompany/protocol-adapter file:packages——SDE 0.9.3 坑卷注同源）再 `npx tsc -p tsconfig.json`（全仓 build 超 10min 时定向 tsc 形）
- 配键面：TRIAL_LLM_API_KEY（GLM 面部署键·值面零进卷）+TRIAL_WEEKLY_RESET（GLM weekly_reset 字段值·CFO 线随批）——部署后真通道 smoke=cached 分列字段名实勘随勘（llm.ts 双读兼容已预埋）

## 技术债务标记

1. **GLM cache 分列 wire 字段名未真勘**（双读兼容预埋——真通道 smoke 后对表·白盒 mock 顶层形候随改）
2. 告警通报=trial_alerts 记录面（notify 腿主动推 CFO 候窗——现为拉面·CFO 巡检位读）
3. 双维成员/关卡内容深度（教学阶梯大纲粒度）候 CPO 定稿随 patch——品牌文案位全页占位候品牌线
4. 转化 cta 接入位空形（§1297 双口注册=TriMEM 面 T2 期会师——T1 期转化链一单实证=运营面线下承接位）
5. 首单路径验收锚②=引流→体验→正课转化链一单实证——技术面就绪·运营面随 T1 期推进（COO 线）

## 使用依据

D-116 任务书（16b7587a1+79ea90700·authorized=true）·CTO 技术承载段（5703e125f 四底座+承载位 tcos）·CPO §1297 五对表点+四维快审回执·CFO 供数卷（1dbe424a1 值面+纪律+四锚）·CTO 快审三补充（06b2824e 回执线）·兜底三律/D-46/§1426 假 io 教训族（三修实锚：listen 无回调 hang/cache wire 形差双读/注池行落当日炸日顶）·DEM-024 五要素（本线=双仓单锚 TriCompany·diffstat 6 文件 +767/selftest 21/21 如上）
