# DISCOVERY-A · TUI 会议室/群聊方案盘点卷（DEM-039 A 面·m-cmo 执）

- sourceOfTruth: 本件（DEM-039 discovery A 面·TUI 群聊/会议室方案盘点卷·D1 验收锚）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 任务书: `pm-discovery-research-charter-draft-20270102.md` §一 A 面（令源=CEO 2027-01-02 09:55 裁·池登记 `dda4c7275`·BOD 代发·路由变更至 m-cmo）
- 格式基准: 盘点卷模板 v0.1 三节形（`2026-W51/trees/dem046-four-seat-checklist-20261218/pm-dem046-inventory-template-v0.1-20261218.md`）·§一栏位按任务书 D1 六栏特化
- 纪律对表: D-127 拿来主义纪律①前置检索义务（本卷=其履行件）·事实引用须可溯源（全部字段锚 API/源文件）·负路径禁编造

## §零 · 卷头必填（模板 v0.1 对表）

| 字段 | 填写 |
|---|---|
| 盘点对象 | DEM-039 会议室 TUI 渲染线 IPD minimal→full·A 面——市面 TUI 群聊/会议室方案族渲染架构+消息流盘点（架构定型输入·拿来主义对标先行） |
| 盘点范围声明 | ☑ GitHub 仓库面（14 案实读） □ 同类产品产品手册面（本卷未盘——A 面任务书范围未含闭源手册面·如需另派附卷） |
| 执行席/时点 | m-cmo 小敏·2027-01-02T10:17:51+0800（现查原样粘贴·D-47 正形）·采集窗 10:05–10:18 +0800 |
| License 合规声明 | 本卷只录功能语义与架构思想·零代码复制（复刻=思想吸收·实现自研） |

## §一 · 方案清单总表（D1 六栏·14 案）

活跃度栏口径：`Nc/30d`=近 30 天 commit 数（30 天整窗·起点现查时回推·2027-01-02 采集）；`rel`=最新 release（tag@UTC）；`pushed`=末次推送（UTC）。全部读数 GitHub API 现查。

| 方案（族） | 仓库 | 渲染法 | 消息总线形 | License | 活跃度 |
|---|---|---|---|---|---|
| WeeChat（irc 系） | weechat/weechat | ncurses（CMakeLists.txt `BUILD_NCURSES … ON`·C） | 插件总线+headless 核心+relay 远端接口（weechat 协议·README「Remote access」节三连证） | GPL-3.0 | 100c/30d·rel v4.10.7@2026-12-31·pushed 2026-12-31·极活跃 |
| irssi（irc 系） | irssi/irssi | ncursesw（meson.build `textui_dep` ncursesw/ncurses/tinfo·C） | 进程内核心/前端分层（src/=`core`+`irc`+`fe-common`+`fe-text`+`fe-none`）+perl 脚本插件（src/`perl`·scripts/） | GPL-2.0（COPYING=「Version 2, June 1991」正身·+OpenSSL 例外·GitHub API NOASSERTION） | 0c/30d·rel 1.4.5@2023-10-03·pushed 2026-11-06·维护态（分支有动·release 节奏停） |
| senpai（irc 系） | delthas/senpai（GitHub 镜像·正身 sr.ht/~delthas/senpai） | vaxis（go.mod `go.rockorager.dev/vaxis v0.17.1`·Go） | 内嵌 IRC 客户端·IRCv3 CHATHISTORY+bouncer-networks（README「history is fetched from the server via CHATHISTORY」） | ISC | 镜像 0c/30d·镜像 pushed 2026-11-20·上游 sr.ht 未现查（局限注） |
| tiny（irc 系） | osa1/tiny | 自维护 termbox（workspace `crates/termbox`+`crates/libtiny_tui`·Rust/tokio） | 内嵌 IRC 客户端·单进程多 crate 分层（`libtiny_client`/`libtiny_tui`/`libtiny_wire`/`libtiny_logger` 分置） | MIT | 0c/30d·rel v0.13.0@2024-12-31·pushed 2026-03-19·停滞 |
| slack-term（slack-terminal 族） | jpbruinsslot/slack-term（原 erroneousboat 仓 301 迁移·gh api 重定向后 full_name 实锚） | termui fork（`erroneousboat/termui`）+termbox-go（go.mod·Go） | Slack RTM websocket（go.mod `slack-go/slack v0.6.3`+`gorilla/websocket`） | MIT | 0c/30d·rel v0.5.0@2020-03-14·pushed 2024-04-23·实质弃维护（协议耦合死亡·§三教训） |
| wee-slack（slack-terminal 族） | wee-slack/wee-slack | 无自渲染（寄宿 WeeChat ncurses·Python 插件形） | WeeChat python 插件·「Connects via the Slack API, and maintains a persistent websocket for notification of events」（README 正身） | MIT | 0c/30d·rel v2.11.0@2024-10-09·pushed 2026-08-17·维护态 |
| gomuks（Matrix 族） | gomuks/gomuks | tcell/v2 v2.9.0（go.mod·Go）·TUI 前端=legacy 移植实验态（README「terminal is a port of legacy gomuks…still experimental」#662） | **backend/多前端分离：backend=内嵌 SDK 或 remote server（bouncer 形）**·web 前端成熟+Electron/Android/wasm（README 正身四连证） | AGPL-3.0 | 31c/30d·rel v0.2612.0@2026-12-16·pushed 2027-01-01·极活跃 |
| iamb（Matrix 族） | ulyssa/iamb | ratatui 0.30.2+ratatui-image（Cargo.toml·Rust/tokio） | 内嵌 matrix-rust-sdk（Cargo.toml `matrix-sdk/bundled-sqlite`） | Apache-2.0 | 4c/30d·rel v0.13.1@2026-10-21·pushed 2026-12-17·活跃（缓） |
| zulip-terminal（云端族） | zulip/zulip-terminal | urwid ~=2.1.2+urwid_readline（setup.py·Python） | 内嵌 REST 客户端（Zulip API 直连轮询） | Apache-2.0 | 17c/30d·rel 0.7.0@2022-05-21（tag 挂旧·开发连续）·pushed 2026-12-18·活跃 |
| discordo（云端族） | ayn2op/discordo | 自维护 tview fork（`ayn2op/tview`）+tcell/v3（go.mod·Go） | Discord Gateway websocket（go.mod `ayn2op/arikawa/v3`+`ayn2op/ningen/v3`+`gorilla/websocket`）·依赖链内嵌 goldmark v2+chroma（markdown/高亮渲染管线·§三跨界注） | GPL-3.0 | 1c/30d·pushed 2026-12-29·活跃（低频·无 release） |
| nchat（云端族·多协议） | d99kris/nchat | ncurses（CMakeLists.txt NCURSES_ROOT_DIR 段·C++） | 多协议 SDK 编译内嵌（「mainly the Telegram library tdlib」README·`--without-whatsapp/--without-telegram` 按协议裁剪·Signal 选配） | MIT | 10c/30d·rel v5.21.36@2026-12-12·pushed 2027-01-02·活跃 |
| gurk（云端族·Signal） | boxdot/gurk-rs | ratatui 0.30.0+ratatui-image（Cargo.toml·Rust/tokio） | 内嵌 presage（libsignal 存储层·Cargo.toml `whisperfish/presage` 锁 rev） | AGPL-3.0 | 0c/30d·rel v0.11.0@2026-11-27·pushed 2026-11-27·维护态 |
| scli（云端族·Signal） | isamert/scli | urwid（README「uses signal-cli and urwid」·Python） | **signal-cli daemon 前置**（薄前端 IPC 形·README「signal-cli -u USERNAME daemon」部署形） | GPL-3.0 | 0c/30d·rel v0.7.5@2024-07-03·pushed 2024-11-30·停滞 |
| profanity（XMPP 族） | profanity-im/profanity | ncurses（repo description 正名「Ncurses based XMPP client」·C） | 内嵌 XMPP 客户端+插件 API（README「### Plugins」·community-plugins Lua 库） | GPL-3.0（COPYING=「Version 3, 29 June 2007」正身·GitHub API NOASSERTION） | 75c/30d·rel 0.20.0@2026-11-19·pushed 2026-12-29·极活跃 |

**D1 自检**：14 案≥5 ✓·六栏零空 ✓·License 全实锚（API SPDX 或 COPYING 正身二取一·零空零猜）✓。

### §一附 · 补充字段（模板 v0.1 §一栏对表）

| 方案 | 语言 | stars | 定位一句话 |
|---|---|---|---|
| WeeChat | C | 3,435 | 模块化聊天客户端（核心+插件·多协议） |
| irssi | C | 3,182 | 经典 IRC 客户端（「The client of the future」） |
| senpai | Go | 46（镜像） | 日常 IRC 客户端（soju bouncer 生态位） |
| tiny | Rust | 1,184 | 极简终端 IRC 客户端 |
| slack-term | Go | 6,608 | 终端 Slack 客户端（史上最广·已弃维护） |
| wee-slack | Python | 2,621 | WeeChat 的 Slack 原生客户端插件 |
| gomuks | Go | 1,744 | Matrix 客户端（backend/多前端架构代表） |
| iamb | Rust | 1,348 | Matrix 客户端（Vim 键位向） |
| zulip-terminal | Python | 892 | Zulip 官方终端客户端 |
| discordo | Go | 5,932 | 轻量功能全 Discord 终端客户端 |
| nchat | C++ | 2,080 | 多协议终端消息客户端（TG/WA/Signal） |
| gurk | Rust | 1,432 | Signal 终端客户端 |
| scli | Python | 540 | signal-cli 的终端 UI 前置 |
| profanity | C | 1,563 | XMPP 终端客户端（加密+去中心化向） |

### 负路径记录（D1 负路径纪律）

- **「WeeTiny」零命中**：WebSearch 精确查询（`"WeeTiny" TUI terminal chat client IRC`·2027-01-02）无任何结果——未检索到同名项目。判读=任务书原文疑为 WeeChat（Wee-）系与 tiny（-Tiny）两案连写·本卷按两案分别收录（WeeChat=§一第 1 行·tiny=§一第 4 行）·如 PM 另有所指候勘正。

## §二 · 渲染架构与消息流逐案拆解（A 面正题）

来源锚格式：`仓库/文件`（gh api raw 实读·点开即达）。

### IRC 系（4 案）

- **WeeChat**——三层总线形，本卷最完整先例：①渲染层=ncurses 接口（CMakeLists.txt 可选编译）；②核心/插件总线=轻量核心+可卸载插件（IRC 即插件·README「All plugins…are independent and can be unloaded」）；③远端形态=`weechat-headless` 后台跑+relay 插件暴露 weechat 协议→任意远端接口（README「Remote access」节）。「核心无协议、协议皆插件、UI 可远端」三段式=插件总线+前后端分离双属性兼有。
- **irssi**——经典单进程分层形：src 树实读 `core`（无 UI 核心）/`irc`（协议）/`fe-common`（前端抽象）/`fe-text`（ncurses 前端）/`fe-none`（无头构建）/`perl`（脚本插件）。渲染层与消息层同进程但以 fe-* 前端抽象隔开——「前端抽象层」思想可借鉴（fe-none 即 headless 形态的历史先例）。
- **senpai**——现代 Go 精简形：渲染=vaxis（Go TUI 新生库·依赖清单唯一 UI 依赖）；消息=内嵌 IRC 客户端+IRCv3 扩展（CHATHISTORY 拉史+bouncer-networks 多网络）——依赖「服务端组件（soju bouncer）承担状态」的瘦客户端形。
- **tiny**——Rust 教学向单进程形：workspace 内 client/tui/wire/logger 分 crate（Cargo.toml members 实读）但编译为单进程；渲染=自维护 termbox 移植。渲染/协议/客户端 crate 级分层——「同进程内的逻辑分层」参考形。

### slack-terminal 族（2 案）

- **slack-term**——反面教材+双教训：渲染=termui fork（termbox-go 系）；总线=Slack RTM websocket（slack-go v0.6.3）。教训①：RTM 被 Slack 官方弃用（Events API/Socket Mode 取代）→2020 后 release 停、2024 后全停——**消息协议耦合死亡的完整样本**。教训②：渲染库 fork（erroneousboat/termui）未上游化。
- **wee-slack**——插件寄生形：零自渲染（寄宿 WeeChat 渲染）+python 插件挂 WeeChat 总线+自持 Slack websocket。同总线架构下活得比 slack-term 久（2026-08 仍有推送）——「挂成熟总线」比「自烘全栈」抗衰性强（判读·两案 pushed 时点对比佐证）。

### Matrix 族（2 案）——会议室场景最接近先例

- **gomuks**——**本卷对 IPD full 最重要先例**（README 正身四连证）：「gomuks is split into a backend and various frontends. The backend can either be used as a traditional SDK that's built into the client, or as a remote server which acts more like a bouncer.」——backend 双形态（内嵌 SDK/远端服务）；web 前端最成熟（Electron/Android/wasm 全家桶）；**TUI 前端反而是实验态滞后项**（「terminal is a port of legacy gomuks, but it's still experimental…A version with the backend embedded is planned, but doesn't exist yet (#662)」）。判定：连 Matrix 生态最活跃的 TUI 客户端都已转身「bouncer 形 backend+多前端」——与 IPD full 的 WebSocket transport 方向同构。
- **iamb**——单进程内嵌形对照面：ratatui 渲染+matrix-rust-sdk 内嵌（bundled sqlite 本地态）。与 gomuks 新架构相反路线——SDK 内嵌=前端自重，功能全但每前端重造一遍客户端。

### 云端族（6 案）

- **zulip-terminal**——官方终端客户端形：urwid 渲染+REST 直连轮询（无 websocket 持连）。Python 生态 TUI 代表。
- **discordo**——Go 全功能形：自维护 tview fork+tcell v3 渲染；总线=自 fork arikawa+ningen 走 Gateway websocket。**跨界注（B 面相关）**：go.mod 含 goldmark v2（markdown 渲染）+chroma（语法高亮）——TUI 内嵌 markdown 管线的现成依赖先例。
- **nchat**——多协议编译内嵌形：ncurses 渲染；tdlib 等各协议 SDK 编译进主进程（README「mainly the Telegram library tdlib」·构建开关按协议裁剪）。多协议=编译期集成而非运行时插件。
- **gurk**——Signal 内嵌形：ratatui 渲染+presage（libsignal 存储层）锁 rev 内嵌。
- **scli**——**薄前端/daemon 分离形**：scli 本体=urwid 前端；消息态全在 signal-cli daemon（README 部署形「signal-cli -u USERNAME daemon」）。「重 daemon+轻 TUI 前端」=IPD full 可直接借的形态之一。
- **profanity**——XMPP 插件形：ncurses 渲染+内嵌 XMPP 栈+Lua/Python 插件 API（community-plugins 库）。75c/30d=本卷第二活跃——XMPP 生态客户端仍高速迭代。

## §三 · 差异面（架构定型输入·模板 §三产出导向）

| 类 | 判读 | 来源回指 |
|---|---|---|
| 总线形谱系（四形） | ①单进程内嵌形（多数派：irssi/tiny/iamb/zulip/discordo/nchat/gurk/profanity）②插件/核心总线形（WeeChat/profanity/irssi 脚本）③后端/前端分离形（**gomuks remote-server 形·weechat-headless relay 形·scli daemon 形**——三案互证成熟）④协议耦合死亡反例（slack-term RTM） | §二 各案来源锚 |
| 渲染法谱系 | ncurses 族（C/C++ 老牌：WeeChat/irssi/nchat/profanity）·ratatui 族（Rust 新生：iamb/gurk）·tview/tcell 族（Go：discordo）·vaxis（Go 新生：senpai）·urwid 族（Python：zulip/scli）·termbox/termui 族（tiny/slack-term·多为自维护 fork）——**自维护 fork 现象集中**（discordo fork tview、tiny 自带 termbox、slack-term fork termui）=上游库不满足需求时的通行解 | §一 渲染法栏·go.mod/Cargo.toml 锚 |
| 教训面（反向差异输入） | ①协议耦合死亡：slack-term 绑死已弃用 RTM→全停（§二）②TUI 前端是最难前端：gomuks web 成熟而 TUI 前端实验态滞后（#662）——full 版 TUI 渲染成本预期要留足③本地态方案分化：SDK 内嵌 bundled sqlite（iamb/gurk）vs 服务端承担（senpai/soju 形） | §二 各案 |
| 差异化机会（输入 DESIGNING 段） | ①消息总线与渲染分层已有三条成熟先例路径（gomuks bouncer 形/weechat relay 形/scli daemon 形）——IPD full 的 WebSocket transport+全路由与三者同构，**方案可抄、无需自证**（D-127①履行结论）②TUI 内 markdown 渲染管线有现成依赖组合（goldmark+chroma·discordo 实锚）③市面方案皆「IM 收件箱」形态，无「会议室专向」（多人房间+全路由+呈现编排）——r-ink-tui 差异化空间存在（本条=CMO 市场判读·候 CTO/CPO 复核） | §二 gomuks/discordo 案·§一 14 案形态总览 |
| 我们独有面 | 会议室场景专向（房间全路由·呈现编排·与 TriDev 研发流集成）——14 案无同形态 | 需求池 DEM-039 回指·§一总览反证 |

## §四 · 证据四元组与负路径

- **来源分级**：A 级=GitHub API 元数据（license/pushed/stars/releases/commits·gh api 已认证面·2027-01-02 采集）→B 级=仓库源文件实读（go.mod/Cargo.toml/CMakeLists.txt/meson.build/COPYING/README·gh api raw）→C 级=WebSearch 页面（名址校正三处：discordo=ayn2op、nchat=d99kris、slack-term 迁移 jpbruinsslot）。
- **采集时点**：2027-01-02T10:05–10:18+0800 逐项 API 现查（活跃度窗口=采集时点回推 30 天整窗）。
- **可验证态**：全部字段可复现——复现命令族=§四附录。
- **样本局限**：①只盘 GitHub 仓库面（闭源商业 TUI/手册面未盘·A 面范围未含·候补派）②senpai 活跃度读自 GitHub 镜像·上游 sr.ht 未现查③irssi 0c/30d 系主线稳定+release 分支停·非弃维护（pushed 2026-11-06 佐证）④License 两仓 GitHub API=NOASSERTION（irssi/profanity）——已换 COPYING 正身实锚⑤渲染法栏「ncurses」类断言中 profanity 一案锚 repo description 非源文件（已注明）。

### §四附录 · 复现命令族（逐条可点开即达）

```bash
# 元数据面（license/pushed/stars/archived）——<owner>/<repo> 换目标仓
gh api repos/<owner>/<repo> --jq '{full_name,license:.license.spdx_id,pushed_at,archived,stargazers_count,language}'
# 活跃度面（30 天窗口起点=采集时点回推 30 天·ISO8601 占位符替换后执行+最新 release）
gh api "repos/<owner>/<repo>/commits?since=<窗口起点ISO8601>&per_page=100" --jq length
gh api "repos/<owner>/<repo>/releases/latest" --jq '.tag_name + "@" + .published_at'
# 源文件面（渲染法/总线形证据·raw 实读）
gh api repos/<owner>/<repo>/readme -H "Accept: application/vnd.github.raw"
gh api repos/<owner>/<repo>/contents/<go.mod|Cargo.toml|CMakeLists.txt|meson.build|COPYING|setup.py> -H "Accept: application/vnd.github.raw"
# 名址迁移实锚（slack-term 301 重定向）
gh api repos/erroneousboat/slack-term   # 重定向后 full_name=jpbruinsslot/slack-term
```

—— m-cmo 小敏（CMO·DEM-039 A 面 discovery 盘点卷·候 BOD/PM 验收）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
