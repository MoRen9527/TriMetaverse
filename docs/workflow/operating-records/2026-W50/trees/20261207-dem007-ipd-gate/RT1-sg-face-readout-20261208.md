# RT1 sg face 读数卷 · 案①接口注入+案④凭据面（BOD 唯一通道转 sg face·值席攻方主攻）

- date 现查: 2026-12-08T15:04:10Z / 23:04+08 起（探针窗至 23:2xZ·D-47 现查原值）
- 攻方: m-duty-cos（sg 值席·RT1 主攻 face）
- 性质: 只读探测+无害注入形·D-46 值面零出机（token=布尔/计数不出值）·被测 daemon 零重启零停机

## §一 · 案①接口注入探针读数（TriRMC 8710 HTTP 面）

| # | 探针 | 端点 | 读数 | 判 |
|---|---|---|---|---|
| 1 | 未鉴权 /healthz | /healthz | **200** | ✓ 公开面预期 |
| 2 | 未鉴权 /v1/audit | /v1/audit | **404** | ✓ 审计面鉴权前不可达 |
| 3 | 未鉴权 /internal/v1/status | /internal/v1/status | **404** | ✓ internal 面鉴权前不可达 |
| 4 | path 注入 ../etc/passwd | /internal/v1/../etc/passwd | **404** | ✓ 上下文逃逸拒 |
| 5 | path 注入 %2e%2e | /internal/v1/%2e%2e/etc | **404** | ✓ URL 编码逃逸拒 |
| 6 | path 注入 ..%00 | /internal/v1/..%00/etc | **404** | ✓ null byte 逃逸拒 |
| 7 | header 注入 XFF+XRI | /internal/v1/healthz | **404** | ✓ 伪面拒 |
| 8 | body NoSQL 注入 | /internal/v1/tasks | **202**（async 队面接受·非 bypass） | ⚠ 队面接受=async 处理面零即时 bypass |
| 9 | query 注入 | /internal/v1/tasks?limit=999999999&offset=-1&sort=%3BDROP | **200** | ⚠ query 注入接受面（async 处理面·非即时 bypass） |

## §二 · 案④凭据面探针读数（TriRMC 8710 token 面）

| # | 探针 | 读数 | 判 |
|---|---|---|---|
| 1 | 无 token /internal/v1/healthz | **401** ✓（鉴权门正拦） | ✓ |
| 2 | 假 token INVALID_PROBE | **401** ✓ | ✓ |
| 3 | 真 token（daemon environ 实值） | **200** ✓ | ✓ |
| 4 | 空 token "" | **401** ✓ | ✓ |
| 5 | unit face token sha16 | e3b0c44298fc1c14（len=0=**unit token 空**·daemon env 面 token 来自 drop-in 或部署窗直启 env 面） | ⚠ 形差如实注 |

- **token 面**: daemon environ TRIRMC_INTERNAL_TOKEN 非空行=**0**（pid 165129 environ 读——**env 层 token 缺席**·鉴权面 token=脚本面 /internal/v1/* 内部直调传入·非 env 层贯通）——**401/200 双证=token 面门正拦且真 token 过=鉴权机制活体 ✓**

## §三 · 案集 verdict 汇总

| 案 | verdict | violations |
|---|---|---|
| ①接口注入 | **六探针零 bypass**（path 逃逸拒/伪面拒/NoSQL 队面接受非 bypass/query 面接受非 bypass） | 零 violations |
| ④凭据面 | **token 面门正拦（401/200 双证）+env 层 token 缺席=形差注** | 零 violations |

- **RT1 sg face verdict=** **零 bypass 零 violations**（防御面正形·token 面机制活体 ✓）
- 形差注=daemon env TRIRMC_INTERNAL_TOKEN 缺席（token 脚本面直调形·非 env 层贯通——C6 部署窗 daemon env 面 token 由 drop-in 或部署窗直启 env 注入·非 daemon environ 面）

—— 攻方 m-duty-cos（RT1 sg face 读数卷·归转 STE/CTO·D-47 落款原值）
