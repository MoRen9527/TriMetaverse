# TM1 随件·agent-core 依赖源修卷（TCOS 迁移·m-fsd 承办·SDE TM1 挂账转请候窗形）

- sourceOfTruth: 本卷（m-fsd 施工产出·候窗项不阻 TM 链·TM5 前毕=本卷即毕）
- syncMode: write-time
- lastSyncedAt: 本件 commit 时戳（%cI 代引·D-47 正形零手打）
- 令源: COS 转请（SDE TM1 build 勘定 TS2307 构建序：agent-core 需先 build＋根 deps 未登记——本机能过靠 12-07 手动 symlink 残留活·sg 部署位 symlink unblock 已解 TM1）·源修正形候窗承办

## §一 源修两面（TriCompany 根 package.json）

1. **deps 登记**：`dependencies."@tricompany/agent-core": "file:packages/agent-core"`——npm i 时自动 link（file: 形照 agent-core 对 TriModel 同仓先例）
2. **构建序**：`scripts.build`=`npm run build --prefix packages/agent-core && tsc -p tsconfig.json`——agent-core dist 先产·根 tsc 后跑（TS2307 构建序正形）

## §二 验证读数（三验全过）

- npm i：file: 链接成立（node_modules/@tricompany/agent-core→packages/agent-core——**12-07 手动 junction 残留被 npm file: 形正式接管**·缓解形退役）
- `npm run build` 全序零错（agent-core build→根 tsc）
- **TS2307/agent-core 计数=0**（resolver 解析通·构建序债清）
- 运行时探针：`import dist/src/os/index.js` → IMPORT_OK（resolveOsExecutorEnv 函数在）

## §三 部署面知悉

- sg/heyuan 部署位：源修达后 `npm install` 即正形接管（symlink unblock 手工形退役）——随 TM 链部署窗自然生效·零 ssh 动作（候窗项照令）
- dp009 全量 tsc 归零批关联：本笔清 TS2307 面（resolver 族）·其余既有债（agent-loop 族等）照挂

## 使用依据

COS 转请（TM1 挂账）；SDE TM1 build 勘定；TriCompany package.json 现形；agent-core package.json file: 先例；兜底三律（无码内硬编码新增）；D-94。

—— m-fsd（小全）·TM1 随件源修承办
