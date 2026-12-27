# CTO 会诊卷 · §1308 春节前自动短视频生产线（技术栈可行性·硬时点 2027-02-05 前 5-6 周）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 会诊卷（三件会诊·评估态零动工·随一期规划候批卷并轨或单列候裁随分诊）
- lastSyncedAt: 2026-12-27T13:18:00Z 前现查（网搜核实时段·front-matter 值随 commit）
- author: CTO 小狄（m-cto·技术栈会诊面）
- 令源: §1308 CEO 增令（台账 §1308 22:16·提案栈=Three.js+Remotion/HyperFrames+FFmpeg·四点=自动短视频/日更 AI 新闻/日更教室课/抖音式互动直播）
- 状态: `EVAL_CONCLUDED`（选型倾向 HyperFrames·产能非瓶颈·4b 破局=广播/交互两类拆分·5-6 周有条件可行）

## ①·Remotion vs HyperFrames 选型辨析

**事实面**（2026 对比评测核·sources 见卷尾）：两者同底层技术（headless Chrome+FFmpeg 帧合成）——Remotion=React 组件渲染（帧号函数）；HyperFrames=纯 HTML+GSAP 渲染转 MP4。

| 维度 | Remotion | HyperFrames |
| --- | --- | --- |
| License | **3 人以下公司免费·以上 $25/月/席**（15 席≈$375/月≈$4.5K/年成本项） | **Apache 2.0 任意团队规模免费** |
| 生态 | React 生态大（组件库/模板多） | AI-agent 友好定位（Claude Code 集成·LLM 生成 HTML=天然管线） |
| 实测性能 | 快（8 first versions 26min·agent 步数约半） | 稍慢（40min）但对日更产能无影响 |
| 授权门槛 | React 开发技能 | HTML 授权门槛低（LLM 生成友好） |

**选型倾向：HyperFrames**（零 license 成本+AI-agent 管线友好+HTML 门槛低——LLM 脚本→HTML 模板→渲染链天然形）；Remotion 优势=生态与性能（产能富余下性能差无感·生态优势候 POC 实测权衡）。**终选建议=POC 形**：两栈各跑一个样片（同脚本同复杂度）一周内对比质量/管线顺滑度/license 实算——POC 决不给想象决。

**产能核算**：日更 AI 新闻（3-5min）+日更教室课（5-15min）=日 2 条——单条渲染典型分钟级（headless Chrome 帧渲染·复杂度决定）——单机日产能 20-50 条带——**产能富余 10-25 倍·渲染产能非瓶颈**。真瓶颈=①TTS 语音链（中文广播级质量·第一周选型落定）②内容脚本质量（LLM 脚本+审校形·语义面）。

## ②·与 4b 直播数字人关系辨析——破局=广播/交互两类拆分

**两条技术路线正名**：程序化渲染（CEO 栈）=预渲染视频·内容固定·质量可控·无实时交互；实时数字人（4b）=LLM 驱动+实时 TTS+口型形象驱动·可实时交互·技术未知度最高。

**四点拆分**（关键破局）：
- ①自动短视频/②日更 AI 新闻/③日更教室课=**广播型内容**（单向·无实时交互需求）——**程序化渲染完全胜任**——数字人形象可用程序化合成（3D 形象+口型预设动画）或画面+TTS 不出数字人——**①②③脱离 4b 依赖独立成线**（春节前交付不受 4b 未解拖累）。
- ④抖音式互动直播=**交互型**（实时弹幕互动/实时生成——真数字人需求只在④）——4b 未知件保留但**缩域**：从「数字人路线未知大件」缩为「④交互直播的驱动件」——4b 勘形破局=**需求拆分后 4b 影响面从全线缩小到④单点**。
- ④降级候选（4b 未解时的春节兜底）：程序化预渲染+人工实时互动混合形（预渲染背景+人工弹幕互动·零数字人依赖）——春节互动不因 4b 未解而空窗。

**4b 勘形结论**：4b 勘形可由此破局——「数字人」需求拆广播/交互两类后·①②③先行交付（程序化线）·④4b 驱动件独立勘形（不拖春节线）。

## ③·5-6 周窗技术可行性+资源需求

**判定：有条件可行**——三条件：
1. **TTS 语音链选型第一周落定**（中文广播级质量·云 TTS/开源系对比实测——语音质量是广播内容的验收关键·第二维瓶颈）
2. **第二周里程碑=渲染管线端到端跑通**（脚本→模板→渲染→合成→发布全自动链·先跑通再加质）
3. **春节假期窗为真约束**：管线须在假期前稳定（假期调试/审校人力受限——自动化管线恰好假期可跑·但质量门人力前置）——**排程倒排**：W1 骨架+TTS 选型·W2 端到端跑通·W3-4 内容质量爬坡（模板库/脚本审校流）·W5 春节互动直播准备·W6 上线调试。

**资源需求**：
- 渲染算力：单机起步可行（渲染产能富余 10-25 倍）——**渲染算力位候勘**（headless Chrome GPU 加速 vs CPU 软渲染——TABLET GPU 有无候勘·GPU 无=软渲染慢 3-5 倍但产能仍富余·云渲染 Remotion Lambda=成本项候 POC 后裁）
- 席位分工：FSD（管线骨架）+CMO/PM（内容模板/脚本审校流）+STE（质量门·广播内容验收）+CTO（架构与验收门）·零新增预算（TTS 云服务成本=唯一现金项·候 POC 报价）
- 风险三条：①TTS 中文质量不达（广播级）→备选=开源系自建/降级字幕无声形 ②抖音平台合规（春节互动直播的 platform 审核面——内容合规预审流程第一周建）③假期人力窗（管线稳定前置·排程倒排应对）

## 四·使用依据

- §1308 CEO 增令（1671da9c7）· HyperFrames/Remotion 2026 对比评测（Motionflare/hyperframes.net/devmotion.app/iart.ai/fluos.io/vibeknow.ai/wireflow.ai/growthcab.com 八源网搜·2026-12-27 核）· §1254 四需求横切（oracle 面·广播/交互拆分同构）· §1301 技术承载段（资源窗框架）

## 五·④互动场参考形对照段（§1310 补注 22:28 承接·dafeiyu-ai-vtuber 参考形）

**GPL-3.0 传染性判定（法务面关键·技术面勘形）**：GPL-3.0 约束**分发**不约束内部自用——参考形按「**独立进程部署+管道级集成+内部自用不分发**」形=GPL 传染不触发·**零污染自研管线**（HyperFrames/Three.js 管线与 dafeiyu 隔离部署·弹幕事件流经 webhook/jsonl 管道交换=「mere aggregation」独立程序边界）。**红线=代码零混**：禁复制 dafeiyu 代码进自研仓（代码引用=衍生作品触发传染）——参考形=架构参考+独立部署·不抄代码。

**弹幕监听链复用价值（省 4b 最大未知项）**：dafeiyu 链（弹幕监听→LLM→TTS→场景驱动→OBS→抖音直播伴侣·268 star 实战验证）把④场最大技术未知=**抖音弹幕接入**踩平（弹幕接口非官方开放·平台对抗坑已踩）——复用形=dafeiyu 独立进程跑（LLM=glm-4.7-flash 现役同栈零迁移·TTS Fish Audio/edge-tts 免费退路）·我方定制=场景皮肤+prompt+品牌面——**4b 未知件的真实未知（弹幕接入+实时驱动）由此大幅收窄**。

**Live2D vs 程序化渲染成本对照（④场路线定形）**：程序化渲染=预渲染**无实时能力**——④互动场（弹幕实时响应）程序化**不适用**（§1308 §二④ 交互型定性落地）；Live2D 形=实时驱动原生（弹幕→口型/动作）·形象成本=Live2D 模型授权/制作·算力=单机实时+OBS 虚拟摄像头标准直播栈·**零 license**。**④路线定形建议=参考形部署（dafeiyu GPL 自用·Live2D 实时链）**——B 档弹幕轻件=参考形内轻量变体（弹幕+LLM+TTS 无 Live2D·纯语音字幕起步形）·混合形可行（dafeiyu 实时链+程序化预渲染垫片插播）。

**两线并存终形**：①②③广播型=程序化预渲染线（HyperFrames/Three.js）·④互动型=dafeiyu Live2D 实时链（GPL 自用管道集成）——**各归各路线非互斥**·共享=LLM（glm-4.7-flash 现役）+TTS 供应商评估+发布运营面。

（对照段：CTO 小狄 2026-12-27T22:28 +08·随 §1309 会诊卷并轨候呈）

（卷成：CTO 小狄 2026-12-27T21:18 前后 +08·评估态零动工·随一期规划候批卷并轨或单列候裁随分诊）

**Sources**（选型事实网搜核）: [Motionflare 对比](https://motionflare.ai/compare/hyperframes-vs-remotion) · [hyperframes.net 对比](https://hyperframes.net/blog/hyperframes-vs-remotion) · [devmotion.app](https://devmotion.app/blog/hyperframes-vs-remotion) · [iart.ai 32 runs](https://www.iart.ai/blog/hyperframes-vs-remotion) · [fluos.io](https://www.fluos.io/blog/hyperframes-vs-remotion) · [vibeknow.ai](https://vibeknow.ai/vs/hyperframes-vs-remotion) · [wireflow.ai](https://www.wireflow.ai/blog/hyperframes-vs-remotion) · [growthcab.com](https://www.growthcab.com/hyperframes-vs-remotion)
