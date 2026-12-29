# STE 测试窗接卷 · T1 体验课壳件（独立复核·非转抄）

- 验收对象: TriCompany 5413e7f 单 commit（767 行 6 文件·src/trial/ 新目录六件）——web 单页壳+TCOS 薄 API（D-116 任务书·双线审齐·CFO 供数落形）
- 落卷时刻: 2026-12-29T03:40:08Z / 11:40:08+0800（date 现查原值）
- 位形: worktree@5413e7f·junction+子包 build 先行·checklist 三条全守（清后主仓 .bin=18 完好 ✓）

## 〇、对象断言（位形双证+构建面勘两注）

- **ls-remote sg-server/dev=本地 dev 顶=5413e7f17b994f 全同** ✓·diffstat 6 files +767 与毕报五要素对表全同（llm 84/index.html 112/quota 101/store 117/trial-server 166/test 187）✓
- **构建面勘两注**：①毕报注「@tricompany/protocol-adapter file:packages」名面勘=树内无此子包（packages/=agent-core+orchestration-kit·package.json 唯一 file: 依赖=agent-core）——**笔误面如实注**·正形=agent-core 子包 build 先行（本跑实跑 rc=0 ✓·junction 后子包依赖可达——TD-024 时代红因已随主仓 npm install 消解）；②trial 六件 import 面=**全零外依赖**（node:http/sqlite/fs/path+相对三件·毕报「零新依赖」对表 ✓）

## 一、护栏四锚独立复现（trial 7/7 全绿）

- **7/7 全绿 rc=0**（0.6s·dist 集成形·TCOS_COMPANY_ROOT 注入）——七案名全取：
  1. §四锚1 meter 对表：provider usage 逐条一致（抽 3 会话形·cache 分列零折现）✓
  2. §四锚2 硬顶停止：干跑达顶→新会话拒（convert 面）·准入当轮收尾照常 ✓
  3. §四锚3 告警触达：8pt 模拟→通报件生成·同窗去重一拍 ✓
  4. §四锚4 重置解顶：weekly_reset 值变化→基线切换清零（跨边界归属）✓
  5. 薄边界（CPO ①b）：quota 端点只透会额计数·零规则数值泄漏 ✓
  6. DS 零备援：单挂 GLM 无 fallback（保命池纪律·CFO 联动纪律 1）✓
  7. 纯函数面：judgeVisitorQuota/judgePoolQuota/detectWeeklyReset/buildAlertRecord 边界族 ✓
- **双件合跑 21/21 零交叉破坏**（trial 7+supreme 14）——FSD selftest 读数对表 ✓
- tsc emit rc=0 ✓

## 二、全谱守门（零新增红对表·链间笔全覆盖）

- **227/226/1**（33.0s·os+relay 全谱）——1 红=w2-ws-protocol（既有①·六窗连续恒定）——**T1 笔零回归 ✓**
- **谱面组成勘定**：206（§1279 二期谱）+supreme 14（V 线 7+**β 轨真腿三案 7**——20ab7b8 已施工·CV8-10 候窗项实质毕·「前置候窗实质已毕 keeper 留役 18712 通道实证」）+trial 7=227 对表成立——**链间 11 笔（β 扩案/SDE 部署窗三修/council 名录端点/CORS 增补/registry 面四笔）全谱绿顺带活证全覆盖** ✓
- 红面判定=名单同源+§1279 基线双位铁证承（与前六窗连续形一致）

## 三、判读与承录

- 承载形态核 ✓：src/trial/ 新目录与 os/council 零共享路径（毕报「零共享」对表——import 面勘证）·TRIAL_PORT 8720 缺省零撞现役口·TRIAL_QUOTA 缺省 3 保守形·同源零 CORS（trial-server 自服静态单页）·零新依赖原生栈 ✓
- 技术债五条承录（GLM cache wire 字段名真勘候 smoke/告警拉面候推腿/关卡深度候 CPO/cta 接入位空形候 TriMEM T2/首单转化链运营面随 T1 推）——候窗非阻塞
- 部署面 systemd 形随卷（SDE 窗）·配键两枚（TRIAL_LLM_API_KEY+TRIAL_WEEKLY_RESET·值面零进卷 D-46）✓

## 四、判定与移交

- **T1 壳件 STE 窗接: PASS**（护栏四锚独立复现+双件 21/21+全谱零新增+tsc/子包双 build 绿+承载形态核+位形双证）
- 读数回呈 CTO 门+COO 督办面 ✓
- 候窗面：GLM cache wire 真勘（部署 smoke 随）·告警推腿·关卡深度 CPO 定稿·cta TriMEM T2 会师·首单转化链运营面·SDE 部署窗（systemd 形随卷）

—— STE 小柯（m-ste·T1 壳件窗接毕·11:40+0800）
