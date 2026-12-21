# SDE 毕报卷·件② GLM 正门 401 勘修（CTO 分工裁 75046a091 承·SDE 执）

- 签发时点：2026-12-21T05:07:58Z（13:07:58 北京·时刻现查原值粘贴）
- 令源：COS 派工（CTO 分工裁·件②=SDE 执：dist 重构建+部署对齐+GLM 键权威源面对表）
- 执行席：SDE 小布（sde）

## 一、三机 dist 时差勘定（裁面 dist 假设勘定修正）

| 机 | dist mtime | src mtime | 结论 |
|---|---|---|---|
| 本机 dev | 12-16 08:02 | 12-07 16:30 | dist 新（BOD 12-16 rebuild 形） |
| 河源 | 12-07 09:37 | 12-07 09:36 | 同窗 build（dist 新于 src 23s） |
| TOS | 12-11 23:01 | 12-11 11:32 | dist 新 |

**三机 dist 全不旧于 src——「dist 陈旧」前提面在三机主检出均不成立**。401 根因勘定翻正（见 §三）。

## 二、裁面施工毕（三件）

1. **dist rebuild**：npm run build 毕（copy-ui 步含）——hash 前后 d97f59d7→f683e773（重编译非确定面·src 零未提交改动=当前 src 正形·防御行在 dist/src/client.js L202 两形齐）——嵌套消费面=agent-core/node_modules/trimodel **符号链接→TriModel 仓根**（BOD 遮蔽修毕正形·新 build 形自动生效=部署对齐毕）。
2. **部署对齐**：链接形核对毕（上）·TriModel/.env 本机不在（dotenv 载体零）。
3. **GLM 键权威源对表**（值面零出机·hash 形）：
   - 河源 refs GLM_RPLANE_KEY=存在·sha256 前16=`9db51d3a03e5a180`
   - 本机 ~/.dsh/.credentials.yaml=存在但 **refs 无 GLM_RPLANE_KEY 键**（本机档≠权威面）
   - 本机 GLM_API_KEY 载体全谱勘=settings（用户级/项目级/local 三面）+TriRLC 仓+TMV scripts+TriModel/.env **全零**——键未设=401 直读因果（client.ts L238：key absent→正门必 401）
   - **铺设管路毕**：TriCompany/.claude/settings.json env 块加 GLM_API_KEY（备份 .bak-pre-glmkey-20261221 先行·ssh 河源管道直写值零过 transcript·三断言过：键在+hash 对表河源+permissions 保真·纯加法面零动既有）

## 三、401 根因勘定翻正（两机同门对照实锚）

- 本机正门直调（新装 key 变量消费）：**HTTP=401**
- **河源同 key 同门对照：HTTP=401**（`{"error":{"message":"身份验证失败。","type":"1000"}}`）
- **定谳：河源 refs GLM_RPLANE_KEY=死键/失效键**（两机同 key 同门同拒=键面失效非调用形差·type 1000=bigmodel 认证拒）——401=**键失效面非 dist 陈旧面**（裁面 dist 假设勘定修正：三机 dist 全新+防御行在+键因果链直读）

## 四、卡点呈报（候 CEO/CFO 面）

- **活性 GLM 键不在我域**：键发放/轮换=bigmodel 控制台资源面（CEO/CFO 域）——本机全谱无活性键载体实锚（§二·3）
- **管路已铺**：新键发放后→替换 settings env 块 GLM_API_KEY（ssh 管道同形·值零出机）→席 env 继承→agent-core→trimodel GLM 正门即通（铺设面已验形）
- dist 面=齐形（防御行+链接对齐）——新键到位后零再施工即通

## 自捕笔

- Windows python 不认 Git Bash /tmp 路径（ FileNotFoundError——文件落当前目录或 $TEMP 正形）
- find -newermt 时区/格式解析形（变化文件数 0 与 hash 差矛盾——时戳过滤面浅勘即止不深挖）

## 使用依据

- COS 派工信（CTO 分工裁 75046a091·件②=SDE 执）+台账 §838 承录（BOD 深勘四层+r-cos 链语境）
- 河源 refs hash 对表实录+两机同门 401 对照实录+settings env 块写入三断言实录
- 纪律：D-46 值面零出机（hash 对表形+管道直写）·活体源改动三问（settings 备份先行+纯加法面）·对象断言前置（三机时差勘定禁盲施工）
