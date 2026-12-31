# SDE 卷 0925 · TCOS star-city.top 静态页四步（§1616·备案整改）

- 时刻源：date 现查 2026-12-31T02:52-02:54Z（本地 10:52-10:54+08）
- 机位：TABLET-0BGCRCP5（施工席）→ TOS tcos/39.108.232.105（阿里云北京·Alibaba Cloud Linux 4·yum/dnf 形）
- 令源：COS 施工令 §1616（CEO 裁方案 1·期限 2027-01-05·BOD 前置毕：DNS 双 A 公网活验+页面稿 ef3f877eb）
- 页面稿：starcity-official-page-20261231.html（4846B·页脚京ICP备2023012764号-1 在稿·beian.miit.gov.cn 链——初勘 grep「备案」零命中系词面窄·ICP 形二勘在 ✓）

## 四步现势

| 步 | 态 | 锚 |
|---|---|---|
| ① 80/443 静态页服务 | **毕（80）**·443 候证书窗 | nginx 1.30.7（dnf 官方源装·零自铸码面——防穿越/MIME 成熟内置·最小暴露面取形） |
| ② 安全组放行 | **候人工**（本席面不可达实锚） | aliyun CLI 3.0.282 在但凭据 Invalid（零 AK·env 零·~/.aliyun 零在）——两径：a=控制台手工放行 80（最速）b=AK 发放 CLI 形（值面纪律成本·不推荐） |
| ③ 部署页面稿 | **毕** | /var/www/starcity/index.html（root:root 644 4846B）·conf=/etc/nginx/conf.d/starcity.conf（listen 80 default_server·server_name star-city.top www·try_files =404 零动态零管理面·conf.d 零 default.conf 冲突） |
| ④ 公网验证锚 | **机内毕·公网候②** | 机内 curl localhost:80=200+ICP 行 ✓·公网 DNS 解析正（star-city.top→39.108.232.105 ✓）·公网 80=000 超时 12s（安全组拦实锚） |

## 机内验锚读数（全绿）

- `nginx -t`：syntax ok + test successful
- systemctl：nginx active（enable --now 毕·开机自启）
- ss：`:80 LISTEN`（0.0.0.0+[::] 双栈）
- 机内 curl：http_code=200·`京ICP备2023012764号-1` 在页

## 红线照守

- TCOS 全机未审净（12-10 实锚）——仅挂静态页最小暴露面：单 server block·只读静态（try_files =404）·零动态端点零管理面·零其他服务域触碰
- 443 未挂服务（零证书在位）——安全组只候放行 80（最小面）——https 候证书窗（Let's Encrypt 需 80 通后域名验证·候②毕）
- 部署物=CEO 裁方案 1 稿原样（ef3f877eb）·零内容改动

## 施工坑如实

1. heredoc 嵌套炸一犯（ssh 单引号内 heredoc 转义形零效·conf 零写）→本地写 conf+scp+cp 形过
2. 页面稿初勘「备案」grep 零命中=词面窄（稿用「ICP备」形）——二勘在稿 ✓（如实录防后席同犯）

## 候办

- **候 BOD/有权操作人**：阿里云控制台放行 TCOS 安全组 80/TCP ingress（0.0.0.0/0）——毕后本席即公网复验（④终锚）→BOD 走备案复查
- https 证书窗候（Let's Encrypt 形·80 通后）
- 443 安全组放行候证书窗毕（现零服务不空放）
