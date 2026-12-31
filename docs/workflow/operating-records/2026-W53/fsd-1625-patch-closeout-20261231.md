# FSD 0.9.25 patch 双读窗毕报（fsd-1625-patch·红检级速回）

- 时刻面：2026-12-31 午窗（UTC+8）·令源=CTO 裁（候 A 采即发·b 径定谳认收）
- tip=8872b34（origin GitHub+sg-server 双腿推成验真 ls-remote）

## 勘误自领（如实形·勘令毕报根因面修正）

- **0.9.25 勘令毕报「码面读键=THC_TOS_TOKEN 零随」勘误**：活体再勘实锚=SDE 7dd36d8（P1 键名正名独立 commit）已改 src 四文件全谱（THC_TCOS_* 机械替换·4 文件+24/-24）——401 直接根因=**运行 dist 陈旧面**（TCOS daemon dist=0.9.24 build 旧码读 THC_TOS_TOKEN×env 新键 THC_TCOS_TOKEN→token 空串→401 恒拍）——**构建/部署面对表缺口实锚**（src 改毕 dist 零随 rebuild/restart——trimodel dist 陈旧陷阱族同形）——SDE「4 文件漏 daemon config 面」勘正=四文件全改零漏·缺口在 dist 构建/部署面非 src 面
- P1 改形勘注：SDE 硬切形（THC_TCOS_* 单键读零旧键兜底）——候 A 双读窗=本笔勘正面

## 修形（候 A 采·12 处双读窗）

- THC_TOS_* 族读取点双读窗：`env.THC_TCOS_* ?? env.THC_TOS_*`（链式 ??——新键恒覆盖·旧键兜底·零硬切零回退风险·兜底单调可探照裁）——daemon resolve（TOKEN+BASE_URL）/TUI poll 双面/meeting CLI/board CLI/CALLER 键随——TABLET/河源旧 env 位机兼容面
- 注释面零触照保留（SDE 注释面 THC_TCOS_* 词面照役·x-tos 协议头照保留清单零改）

## 门禁读数

1. **双读窗两态断言 ✓**：CA-L1 三态全谱（新键在=用新/仅旧键=兜底旧〔TABLET/河源旧 env 位兼容〕/双零=缺省〔401 零键零值实锚面〕）
2. **8a52 应答恢复活体断言**：码面毕（8872b34）——活体=SDE rebuild+restart 后随窗（daemon 拍读数零 401+8a52 喂达读数——如实划界候部署窗）
3. **零回归全量 ✓**：council-acp **26/26**（CA-L1 入列）·全量 **987 面 982/5**（既有五名恒态零新增）·tsc RC 0

## 残余读取点 grep 断言（令文随毕报）

- `grep -rn "THC_TOS_" src/ --include="*.ts"`（非 THC_TCOS 非注释面）=**零命中**（双读窗兜底面 `env.THC_TOS_` 例外=窗本体照守）——THC_TOS_* 独立读取点零漏实锚
- THC_TOS_* 族挂账面：TriCompany 侧 env 注入面（TCOS env 文件=THC_TCOS_* 新键在）+CHO/CAO 知会候选（正名跨面对表清单——SDE 4 文件+dist 构建面+env 注入面三面对表候窗化）

## 技术债务标记

- **dist 构建面对表缺口**（0.9.25 根因面）：src 改→dist rebuild→restart 三步链对表=部署面 SOP 候勘（SDE 面·trimodel dist 陈旧族教训同源）
- 正名跨面对表清单挂账候窗（CTO 令文照录）

## 候令面

- CTO 门审（0.9.25 patch）·SDE rebuild+restart 随令（0.9.25 dist=8872b34·TABLET+TCOS daemon 面）·8a52 应答恢复活体读数=restart 后随窗毕报
