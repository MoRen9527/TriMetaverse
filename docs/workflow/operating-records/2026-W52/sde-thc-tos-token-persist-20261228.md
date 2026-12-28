# SDE 部署卷·本机 THC_TOS_TOKEN 常驻配置（CEO §1419 根因定位闭环）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W52/sde-thc-tos-token-persist-20261228.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-28（本机窗内·date 现查见毕报信面）
- **执行席**: m-sde（小布）
- **令源**: COS 修令派发（BOD 实勘定位 §1419：本机 THC_TOS_TOKEN=UNSET——401=council 端点拒·非新形故障；ceo token 注入后 200 通同源实证）

## 一、对象与形

- 落点：TABLET 用户级环境变量 THC_TOS_TOKEN（HKCU\Environment 注册表持久·.NET SetEnvironmentVariable User 级写随广播 WM_SETTINGCHANGE=新开终端即有）
- 值源：c-sz-1（TOS）/srv/fleet/tcos-env/tcos.env TCOS_CALLER_TOKENS 之 ceo 键（server-side python 抽取·管道直写·值面零进 transcript）

## 二、配置读数（探针形·值面零出）

- 键清单对表（10 键）：c-duty-coo, c-duty-cos, ceo, dev, m-cos, m-duty-cos, r-cos, r-duty-cos, trimmc, trirlc——ceo 在册
- User-level SET present = True；registry-present = True
- len = 64（token_hex(32) 形吻合）；matches-source = True（注册表值与 TOS 源逐字符一致）

## 三、冒烟读数（CEO 复测锚前置自验）

- 进程内显式从注册表重建 env（启动器显式重建教训族照守）→ `thc --meeting --supreme`（stdin EOF·timeout 25 兜底）
- 首段=「最高会议 journal 尾段（最近 0 条·GET /v1/council/log·tail 20 缺省边界）」→ journal 空 0 条，rc=0
- 判定：council 端点 200 通·401 消失——与 BOD 实锚一致；「尾段先吐历史」达成（0 条=历史空非拒答）
- 「两视图交互」段归 CEO 新开终端手测终验

## 四、执行坑如实（教训形态）

1. **stderr 抑制盲区**：首抽 2>$null 吞 stderr=exit1 len0 盲败；放开后见真因。教训：诊断阶段禁抑制 stderr（值面出真值才需抑制，诊断阶段让 stderr 说话）。
2. **双层转义搅碎**：python 内嵌单行经 PowerShell→ssh 两层引号转义到达远端时引号错位（SyntaxError·嵌套转义坑族再现·与嵌套 pwsh $env 转义坑同族）。正形=PowerShell here-string（单引号 @'...'@ 字面零展开）构造 python 代码→stdin 管喂远端 python3 -——零转义层冲突。
3. **tcos.env 值形态**：TCOS_CALLER_TOKENS 值带引号包裹（非裸 JSON）——server-side 取键值须先剥引号再 json.loads；后续取键方照此形。

## 五、毕报与候验

- 毕报 COS（msg 53c3f591）候集转呈；候 CEO 新开终端复测（尾段吐 journal·无 401·两视图交互）

## 六、回滚态

- 回滚=删 HKCU\Environment\THC_TOS_TOKEN 键（注册表单键删除·零其他面触碰）；值面全程未落本机任何文件
