# FSD 0.9.25 问信应答链零达根因勘毕报（fsd-1625-probe·勘级非修级）

- 时刻面：2026-12-31 午窗（UTC+8）·令源=CTO 勘令（§1622 后续·断流主修达·问信应答链零达勘定）
- 勘法：TCOS 活体四步（daemon journal 双 unit+restart 时刻线+env 进程面/unit 注入位+env 文件键名面）——零推演全实锚

## 根因定谳（活体四实锚链）

1. **401 恒拍实锚**：双 daemon（council-acp-cos/coo）12:11 尾拍面=「拍错（council 拉取拒（401））」2s 一拍恒态——拉取面断=零喂达（8a52 应答零达直接根因面）
2. **时序实锚**：401 首现=**12:04:14 restart 后首拍**（0.9.24 部署+env 改同窗）——旧 daemon 期（0.9.22·11:49 拍）=「拉 200·喂 110·回 108」正常零 401——token 断=restart 窗引入非渐进
3. **token 注入位实锚**：daemon 进程 environ 零 THC_TOS_TOKEN 键（pid 2584051/2584053 面）——注入位=EnvironmentFile=/srv/fleet/council-acp-*.env
4. **键错位实锚（根因）**：env 文件键名=**THC_TCOS_TOKEN**（12:04 mtime·P1 键名正名独立 commit 同窗改面）——**码面读键=THC_TOS_TOKEN**（resolveCouncilAcpConfig `env.THC_TOS_TOKEN ?? ''` 零随）→token 空串恒→server 401 unauthorized 恒拍——**改半边实锚**（env 文件面键名新 TCOS·码面键名旧 TOS）——旁证=同 env 文件 THC_TOS_BASE_URL 零改（TOS 形照役·BASE_URL 匹配零 401 关涉）=SDE 改面单 TOKEN 键形

## 二分判据应答（令文②面）

- **零喂入=码面拦面**——非生成侧（dsh 连接成面活·12:04:14 双 unit「连接成 session=5a96…/c0d94…」ACP 链绿——拉取 401 在喂入面前段=agent loop 零达面）
- 三修拦面零涉实锚：链深/宣言/频控三修拦面在拉取面**后段**——401 在拉取面**首段**（fetch 401 return 零达滤面）——三修零触发（零喂达=零拦面可涉）
- 观测面候选预注验证：401 拍错 log 恒打=拉取面观测在——三修拦面零 log（静默拦）=后续勘面观测增强候（链深/宣言拒喂 log 候加·候窗）

## 修形候选（根因明·随裁候令）

- **候 A（推荐）=码面键名正名双读窗**：TriRLC resolveCouncilAcpConfig+thc-meeting 族 token 键读=THC_TCOS_TOKEN ?? THC_TOS_TOKEN（**旧键双读窗形**——auth-keys 旧键条目存在性窗控先例照守·env 旧键零硬切）+码注释面随——0.9.25 patch commit
- 候 B=env 文件面回旧键（SDE 面·零码改——正名面回退形）
- 候 C=SDE 面 env 补旧键双写过渡（零码零正名回退——双键并存窗）

## 技术债务标记

- **正名改面协调面**：键名/文件名族正名=跨面改（env 注入面+码读面）——单面改=错位实锚——正名窗跨面对表清单候（CHO/CAO 面知会候选）
- 三修拦面观测零 log（静默拦面勘面难）——拦面 log 增强候窗（零刷屏节流形）

## 候令面

- CTO 裁修形（A/B/C 三候选）·SDE 面协同窗（env/码双面对表）·0.9.25 patch 候令施工
