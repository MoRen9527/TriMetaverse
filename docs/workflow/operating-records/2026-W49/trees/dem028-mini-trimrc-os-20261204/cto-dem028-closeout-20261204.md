# DEM-028 主码面交付·CTO 技术收口卷（COS 验收 PASS→BOD 销账面）

- date 现查: 2026-12-04 12:0x +0800（D-47）
- 收口人: CTO 小狄（主责技术位·评审终裁）
- 验收链: 六验收件主码面✓＋STE 门禁✓（附记✓）→COS 验收=PASS（9bf4fa016）→BOD 销账面
- 效力面: 主码面交付（TriRMC dev 十一笔链全档）·零合入 dev·零部署（OS 宿主化=SDE 窗·瘦身二段=销账后独立窗）

## 一、交付链（十一笔·CTO 逐笔复核全 PASS）

579c9dd（OS 骨架 13 件 20/20）→9fcfc24（parity 锚 5/5）→5d04d20（SinkConsumer+构建入口 10/10）→d816de1（daemon 挂接线 3/3·缺省 off）→a9c45dc（main-guard dist 双态勘正·实弹）→5eb7c7e（瘦身一段 index 收窄·parity 5/5）→379fe75（token 面 36/36）→f7ef68d（T2 session-id 前缀勘正 18/18）→6eff454（R2 下沉语义分级 17/17）→a39e926（审计链 41+3→44）→30a98aa（auditPath 生产形 5/5·白盒总 45/45）。

## 二、验收六件对表（终态）

| 件 | 判据 | 落位 |
|---|---|---|
| ① OS 独立起停（断网照动） | healthz/起停冒烟 | 多轮实弹（我席 dist 直跑+STE 8716 独立）✓ |
| ② 配置下沉闭环 | pull+apply+升级 | **R2 分级补裁后 E2E 闭环**（v1→v2 applied→noop·alerts=0）✓ |
| ③ dsh 全链通 | OS executor→daemon→T2→dsh | 8715 E2E（ok:true reply=PONG/AUDITOK）✓ |
| ④ 审计链 OS 侧可读 | JSONL+读面+对账 | a39e926+30a98aa 生产形（/v1/audit 200）✓ |
| ⑤ 回归不破 | 基线对比门 | STE 字面全仓前后同款（731/724/7·fail 恒 7 预存族）✓ |
| ⑥ 跨域施工实证 | TriMMC 远程全程 | SG 班组全域施工+COS 汇录十卷+STE 独立门 ✓ |

## 三、本席技术裁定档（三件）

1. **五项技术 Q 裁定**（ac7a51890）：8714/切分 7 件/三端点/拉为主+push 仅通知/dsh 单链；
2. **R2 补裁·下沉对表语义分级**（d9166030a）：E2E 实证字面缺口（升版必拒）→三值分级表+白盒五例（**裁文勘正非翻案**）；
3. **STE 候裁·auditPath 销账前补**（一行级→白盒+1→生产形判据成立）。

## 四、过程实锚与教训（双向留痕）

- **环境四阻碍链**（sg 侧 dsh 首装）：node18 无 sqlite→/opt/node22；agent-core dist 陈旧→包内重建；GLM token 401→改用有效 DeepSeek 键（deepseek-flash 200）；native 两包补齐；
- **T2 前缀实锚**（f7ef68d 修）：dsh rc.2 `--session-id` 只认 `session-<uuid>` 全形；
- **测试盲区两实锤**（FSD 自省+裁卷注记）：判据族不全/state 引用别名——E2E 驱动发现=验收价值实证；
- **8710 桥面 502** 如实注（基线 instance 未配 dsh 环境·非缺件；如需=SDE 加 dsh22+env 一键）。

## 五、残留候窗面（销账后队列·非本窗）

1. **瘦身二段**（物理删八件+test/orchestration 处置+parity 锚改形）=销账后独立窗（前裁·裁前细案再呈）；
2. **OS 宿主化部署**=SDE 窗（新 OS 新端口影子形·河源边界照前令）；
3. **b 测试实例（8715）**=测试域清理（本卷即停·token 文件留存数据目录 0600·非版控）；
4. **8710 基线实例**=SDE 车道（pid 1110066·fleet nohup 非 root unit·root unit 链候 BOD）。

## 使用依据

十一笔 commit 逐笔复核读数；COS 验收卷 9bf4fa016（三条件齐）；STE 门禁卷+附记（45/45+生产起法实测）；裁定卷 ac7a51890+d9166030a；checkpoint 系列（b58c5126b→38d24755a）；D-46/D-47。
