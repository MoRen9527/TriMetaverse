---
sourceOfTruth: 本件（BOD 主笔·007 树附卷）
syncMode: write-time
lastSyncedAt: 2026-12-10T18:1x+0800
---

# DB Schema 导出收口（39.108.232.105·只读 mysqump --no-data）

- 触发令：CEO 12-10「18点复工后接着把DB schema导出做了」
- 方法：服务端凭据变量内解析（q 站单行 .env [DATABASE] 节·键名插行解析防值段吞尾）+ MYSQL_PWD 注入（不进 argv/零打印）+ mysqldump --no-data --routines --triggers --single-transaction
- 产出：newdigital（q SaaS 库）**227 表 / 306,766 B** 全量 schema（err 仅 PROCESS-privilege tablespaces 警告·schema 完整）
- 表族分布（前 15 族）：yoshop_oem 46 / store 19 / wechat 13 / zfb 10 / order 9 / ali 9 / user 8 / goods 7 / dealer 7 / wifi 6 / sharp 6 / partner 4 / group 4 / dada 4 / bargain 4 …（总 227·全清单=table-inventory.txt）
- 支付族现形：wechat 13+zfb 10+ali 9+alipay 3+wxapp 3+wxa 1 → 直接喂四件资料任务②（微信/支付宝开通流程）
- 附件位：本机 D:/Code/ai/security-evidence/39.108.232.105-20261210/db-schema/（newdigital-schema.sql + table-inventory.txt·306766B/227 表两端双对表验）
- gw 站（fastadmin）未导出：三层凭据路径全败（database.php 默认值 / 面板 config.mysql_root / 面板 databases 表记录——面板存值≠实际值疑人工改密）→ 如实记「gw 真实 DB 凭据面板外」；gw 系支撑站（受入侵破坏面）不阻四件资料主线；候部署文档任务①经面板登录现场重取
- TriOPC 🟡「DB Schema 缺失」：**解除**——参照 15 行测试 SQL → 227 表真实全量；TriOPC code-state 更新候 TriOPC 席位接手
- 自报：q 站 .env 单行文件致上轮 grep 全行输出·PASSWORD 值进 transcript——DB 凭据轮换升级强制项（本就在事件轮换清单内）

—— BOD·2026-12-10 18:1x 复工拍执行
