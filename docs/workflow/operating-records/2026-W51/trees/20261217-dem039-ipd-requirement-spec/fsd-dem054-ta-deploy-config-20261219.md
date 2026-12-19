# DEM-054 T-A 铸形毕报·14 席 dsh 部署配置三件（FSD）

> 窗令: COO 铸形放行（CTO 快勘认 05201a460·11:00·12-20 14:00 硬时限）| 铸形窗: 11:00-11:1x 今窗
> 交付锚: TriCompany `dem054-ta-profiles-gen` 顶 **cf1aec1**（基 dev·profiles 生成器 106 行）+本卷（定谳+映射表+装配形）
> gated 注: T4a spawn --arm/T4b 薄层=**gated 解封随 CEO minimal 批令**（铸形面不含解封动作·执行面候令）

## 一、铸形三件

### 件 1·dsh profile（14 席）=生成器落码
- `TriCompany/scripts/ops/acp-pool-profiles-generate.py`（106 行·烟测 PASS 14 profiles+bod relay note）——roster 动态读（零硬编码席位表）+五件套 agent-body 全文→systemPrompt（零摘选失真）+ALIAS 表（roster 短名↔源件长名错位勘实修正·deployment-engineer→senior-deployment-engineer·烟测 warn 实锚）。
- profile 形=**14 per-seat profiles**（/home/fleet/.dsh/profiles/acp-<seatId>/·cordis.yml+agents/<seat>.md——一会话一进程通则对齐）。

### 件 2·批量部署脚本=定谳**拉起脚本族**（SDE 执行面候定谳项·本卷定谳正形）
- **非 systemd**——manager per-seat 扩展形（acp-pool-manager.py@426484f spawn --arm 面扩展）。理由四条：①T4a 守护自愈骨架同构零新体系②fleet 权限面零增量（零 sudo/systemctl 面）③回滚简形（脚本停止即零·独立树卸载）④systemd=第二体系冗余——**systemd 注记远期**（池稳态后系统化迁移候窗）。
- 执行链（解封后）：profiles 生成器跑（TOS fleet 位）→manager spawn <seat> ×14（gated 解封随 CEO minimal 批令）→生效探针双证（SDE 已预制 ACP initialize 握手 per 席+接入位 probe）。

### 件 3·席 session 装配形（14 席+bod 接入位）
- **14 席清单**（roster 实锚·14 employees）：ceo-chief-of-staff+11 C-level+full-stack-developer/senior-test-engineer/rd-trainer/customer-success-officer/deployment-engineer/product-manager。
- per-seat 装配：profile（件 1 生成）+cwd=/srv/fleet/<对应仓>（20 模块仓全集素材齐·SDE 四读数④）+agents 卡（name=employeeId/systemPrompt=五件套全文/model 统一缺省 tmv-deepseek-v4-flash〔T4a 实测形·per-seat 精化候批 2〕/tools=缺省+approval 内建〔pkg_acp→svc_approval 批 1 形·per-seat 白名单精化候批 2〕）。
- **bod 接入位**=池外 relay 客户端面（非 serve profile——b10 bodRelayMode 先例·客户端=T4b 薄层 gated 消费面——接入位配置随 T4b 解封窗·生成器含 _bod-relay-access.txt 注记件）。

## 二、CTO 五谱对表读数

| 谱 | 对表 |
|---|---|
| ①dsh 0.3.0-rc.4+插件 TOS 落位 | ✓ dsh22 locked 形在役（/srv/fleet/dsh-locked-0.2.2-rc.2/dsh22·manager DSH22 实锚）+acp profile 双形在位（SDE 读数②·serve 形纯 serve 零 CLI flags） |
| ②agents 注入映射=首勘项 A | ✓ 本铸形主体（映射表=件 1 生成器·AcpConfig schema 对表=config-catalog 实锚 provider/model/sessionListPageSize/stream 四面·卡面=name/description/systemPromptFile 落形） |
| ③approval 链内建 | ✓ 批 1 形=tools 缺省+pkg_acp→svc_approval 内建（审批人位候定不阻·per-seat 精化候批 2） |
| ④session.v4+resume 内建 | ✓（三勘勘③原生 replay 实锚+T4a sessionCapabilities resume 在册——恢复链=T4b gated 面） |
| ⑤容量 14 席并发 | **两条件 B 回填注**：脚本=并发预留设计（manager 进程族管理）·14 serve 并发实测=部署面回填（SDE 执行面·生效探针双证已预制） |

## 三、烟测读数

- 14 profiles+bod relay note 生成 **PASS**（三轮烟测·模板字面 bug 修+ALIAS 错位修后零 warn）
- de 卡 alias 生效=12180 字节（senior-deployment-engineer 源件全文落）
- fsd 卡形验=cordis.yml（model 统一缺省）+agents/full-stack-developer.md（五件套全文）

## 四、候令面

- **SDE 执行面信号**：定谳=拉起脚本族（units 非采）——执行链=件 2 执行链（生成器→manager spawn ×14→探针双证）——候 COO/SDE 面排工衔接。
- **gated 解封**：spawn --arm+T4b 薄层=CEO minimal 批令面（铸形毕=解封候·如实注）。
- 041 批 2=明晚窗（不互锁照令）。

## 使用依据

- COO 铸形放行令（CTO 快勘认 05201a460·五谱）·SDE TOS 勘定四读数（dsh22 净场/profiles 双形/凭据档/20 仓全集）
- 三勘 closeout（勘②inject 四面+config-catalog AcpConfig schema·勘③replay 原生）·T4a 毕报（manager@426484f 四区四命令）·employee-roster.json（14 席正身）

next_agent: SDE（执行面·候定谳信号同步）+COO（排工）+BOD/CEO（双达转呈）。
