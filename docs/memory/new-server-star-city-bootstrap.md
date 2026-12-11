---
name: new-server-star-city-bootstrap
description: 新服务器 39.108.232.105=fleet+SSH+sudo 已配·12-10 源码对照清杀 9 WebShell 隔离·SaaS 已恢复·CEO 定位=TriCompany OS 目标机·全机未审净禁直接接产
metadata:
  node_type: memory
  type: project
  originSessionId: a261d389-ef8e-4878-9167-7f0c16446ee2
  modified: 2026-12-10T13:02:52.601Z
---

2026-12-10 CEO 授权初始化新服务器 `39.108.232.105`（原有别名 `star-city-server` 保留 root 形）。已创建本机专用 ed25519 密钥 `C:\Users\jedih\.ssh\new-server-39-108-232-105`（私钥不出机），公钥已追加到服务器 `fleet` 的 `/home/fleet/.ssh/authorized_keys`，并验证 `star-city-fleet` 与 `new-server-39.108.232.105` 别名可 BatchMode 登录。

**Why**：phase-2 等新服务器需要独立运维入口；私钥只在本机，服务器只收公钥，root 密码回退保留。

**How to apply**：
- 连接：`ssh star-city-fleet`（或 `ssh new-server-39.108.232.105`）；用户=fleet，home=/home/fleet，shell=/bin/bash。
- 机器实际 OS=CentOS 7；fleet 已加入 wheel。2026-12-10 CEO 明确授权后，已通过 `visudo -cf` 安装 `/etc/sudoers.d/fleet`（`fleet ALL=(ALL) NOPASSWD:ALL`·root:root·0440），并实测 `ssh star-city-fleet 'sudo -n id -u'` 返回 0。
- root 密码登录未禁用，root 的既有 `star-city-server` 别名未改；未配置 root 公钥。
- 首次连接接受的主机公钥指纹（TOFU）：`SHA256:5f9Obq8bmLTl2Fa8M2SzPsBmZmocowJhSmGqpkAlnBg`。
- 机器尚未由 CEO 分配 M/R 面，禁止仅凭 phase-2 语境推定面域；后续迁移/部署先做机位断言。
- **安全状态（2026-12-10 深清后）**：发现并隔离 **9 枚 WebShell/恶意文件**（含 PHP 冰蝎 `date.php`·大壳 `12.php`·伪装日志 `nginx.log`·成人 SEO `index.php`·代理族 `refund/logo` 等）至 `/root/incident-quarantine-20261210/`；权威对照=本地 `TriMetaverse/reference/star_city/`（gw 4518+q 14069 文件）服务器 19409 清单哈希 diff——新增非运行时仅 9 壳+4 合法，变更 3 全良性；参照源码验净并按其恢复 gw 干净入口。SaaS 恢复 200、恶意路径 404。**残留**：全机 rootkit/云凭据未审；MySQL 3306 公网暴露候安全组收口。证据=`D:/Code/ai/security-evidence/39.108.232.105-20261210/`（含 incident-report.md）。
- **DB 凭据轮换毕（2026-12-10 20:1x CEO 令）**：MySQL 5.6.50 三组（root/fastadmin/newdigital）全换新+q `.env`/gw `database.php`/面板 sqlite 三处配置同步；**新值唯一落点=服务器 `/root/.mysql-credentials-20261210`（600 root）**·值零出机；gw DB 连接顺带修复；q/gw 双 200。方法正形=my.cnf init-file（mysql 可读路径）+`systemctl restart mysqld`（真 unit=mysqld 非 mysql 别名）两跳——skip-grant 手拉形弃用（竞态+反常）。未轮换：宝塔 admin/Redis/云与支付凭据（候 owner）。DB schema=newdigital 227 表全量已导（evidence/db-schema/）。
- **宝塔已卸载+root 密码登录退役（2026-12-10 20:5x CEO 三单）**：panel 代码树全除（20900 关·888 phpmyadmin 改 127.0.0.1）·环境保留；q SaaS 业务 cron 6 条从 panel sqlite 备份恢复重建；**vhost/cert 活路径=/www/server/panel/vhost（仅配置+证书子树·代码未还原）**——动 nginx 配置必 `nginx -t` 后**两段式 restart（stop 验死→start·单发 restart 此机竞口不可靠）**；panel 数据备份=`/root/bt-backup-20261210`。root 密钥对=本机 `new-server-39-108-232-105-root`（别名 `star-city-root`）·sshd=禁密码（PermitRootLogin prohibit-password+PasswordAuthentication no）·Aliyun 控制台 VNC=兜底。PHP=**已换 7.4.33+官方 minimal 回迁版**（/www/server/php/74·checker 判定 PATCHED·七 CVE 源码级全打·q/gw 双 200；73 旧二进制保留回滚位 socket 本地不外暴；zip/mcrypt 两扩展候建·redis 已 pecl 补建；patch hash 与细节=bod-duty-ledger §三二一·构建树 /root/php74-build）；两站证书 2025 年已过期（LE 续签链原断·certbot 迁移候决）。
- **CEO 12-10 定位令**：本机=**TriCompany OS 目标机（装 dsh·M-SG 保持 Claude Code）**；star_city→TriMem 走 IPD 全流程（discovery→delivery·本次入侵作 redteam 案例）；升级前四件资料任务（部署步骤/微信支付宝开通流程/TriMem 单台锁破解确认/线上实例对照）已十三派 sg COS 编树派工。
- 临时 root 密码文件已在密钥验证后删除；密码不入记忆、仓库或日志。

关联 [[m-sg-r-hy-server-naming]] [[daemon-plane-locality-matrix]] [[topology-assertion-from-recovery-source-trap]]。
