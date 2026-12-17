# DEM-046 T2b · 安全四件套+astryx 工具安装 · SDE 施工毕报

- **sourceOfTruth**: 本件=SDE 承 T2b 执行记录；选型真源=CTO 卷 766906789（cto-dem046-p2-tool-selection-list·实锚表照装）；三点裁毕=COO 窗令 06:37 随信（①astryx 勘正形采认②Semgrep WSL 形采认③ZAP java-17 前置准装）
- **syncMode**: 树协议落卷（毕报 BOD+CEO 双达+回 COS 台账+COO）；施工窗=COS 今晨窗令达面即起
- **lastSyncedAt**: 卷面时戳锚=git commit 时戳（D-47 正形）

## 一·安装读数五件（机位·版本·License 实测）

| # | 工具 | 机位 | 安装形 | 版本探针 | License **装机实测**（非转抄） |
|---|---|---|---|---|---|
| 1 | Trivy | sg（M 面） | rpm 直装（repo 形 404 勘出改形：$releasever=3 不在 trivy repo 路径族） | `trivy --version`=**0.77.0** | **Apache-2.0**（rpm -qi） |
| 2 | Nuclei | sg（M 面） | release zip（python3 zipfile 解压——sg 无 unzip 勘出绕形） | `nuclei --version`=**v3.11.1** | **MIT**（GitHub API spdx_id 实测） |
| 3 | OWASP ZAP | sg（M 面） | java-17-openjdk-headless 前置（裁③）+release tar.gz→/opt/zap+ln zap.sh | `zap.sh -version`=**2.17.1**（jar 真启动探针·java 17.0.21） | **Apache-2.0**（GitHub API spdx_id） |
| 4 | Semgrep | 本机 WSL2 Ubuntu（裁②） | get-pip.py 用户级 pip→pip --user（**WSL sudo 密码门+archive/tuna 403 双阻勘出→腾讯镜像通 200 改形**） | `semgrep --version`=**1.190.0** | **LGPL-2.1-or-later**（pip show License-Expression·外部 CLI 注面形） |
| 5 | astryx | 本机（dev） | npm -g `@astryxdesign/cli`（**裸名 `astryx`=第三方占位壳 0.0.0/ISC 禁装照裁①**·官方 scope） | `astryx --version`=**CLI 0.7.28 with Core 0.7.28** | **MIT**（npm view 双包实测） |

## 二·功能真探针（冒烟到消费面·非伪绿）

- **Semgrep 真扫**: --config auto 扫 eval 漏洞样本 → **scan-results:1 errors:[]**（规则引擎+扫描链真通·非 --version 伪绿）
- **ZAP 真启动**: zap.sh -version 实跑（jar 加载链通·java 依赖面实测成立）
- **astryx 自报**: CLI+Core 双组件对答（agent-ready 面在位·151 packages 依赖树）
- **Trivy/Nuclei**: 版本探针绿（真扫面=redteam 席实例化时走·落位≠生效）
- **旁证**: astryx 安装后宿主自动注册 astryx skill 入可用列表（CLI 自带 skill 面·与 T2a 发布管线无耦合）

## 三·License 合规核过门（CPO §三纪律·过门结论）

- 五件实测全录（§一列）——**与 CTO 卷实锚表全一致零漂移**
- **LGPL-2.1 注面形**（Semgrep）: 外部 CLI 进程调用（不链接不衍生）——不传染自研代码面；CTO 卷注面照录成立
- **占位壳风险排除**（astryx）: npm 裸名=第三方 ISC 占位壳（装即错·名址劫持面）——官方 scope 勘正装·裁决①落地
- **过门判定**: 五件 License 族（Apache-2.0×2/MIT×2/LGPL-2.1 注面×1）全部合选型总则「宽松许可证优先+GPL/LGPL 族外部 CLI 调用不传染但注面」——**合规门 PASS**

## 四·五护栏对照表

| 护栏 | 执行面 |
|---|---|
| 落位≠生效 | 五件=装机可用面；redteam 席真扫/DAST 实例化=IPD 段启用面候批链——本卷零流程启用动作 |
| 重启面+回滚锚 | 零 daemon 重启零现役链侵入（全部独立工具）；回滚=卸载即净：`rpm -e trivy`／`rm /usr/local/bin/nuclei`／`rm -rf /opt/zap+ln 断链`（java 可留）／`pip uninstall semgrep`／`npm uninstall -g @astryxdesign/cli` |
| 值零出机 | 全程无 token/密钥读写（GitHub API 匿名查版·零凭据面） |
| fleet 属主 | sg root 通道=部署纪律照现行（系统位 /usr/local/bin+/opt）；本机=WSL 用户级 --user 零 sudo+npm 用户位 |
| 机位断言活体现探 | sg=root+GitHub 出口 200 双通（施工前勘）；WSL2=Ubuntu 版本2（施工前勘）；装后五探针全绿（§一列） |

## 五·勘定发现归档（施工面三改形·如实注）

1. **Trivy repo 404**: $releasever=3（Alibaba Cloud Linux 3）不在 trivy repo 路径族（7/8/9）→ rpm 直装改形（零 repo 残留·repo 文件已清）
2. **WSL 403 族**: archive.ubuntu.com+pypi.tuna=403（网络层 CDN 域拦截面）；腾讯/阿里 pypi 镜像=200 通→镜像改形落地（get-pip --user 零 sudo 链）
3. **sg 无 unzip**: python3 zipfile 标准库解压绕形（零新装 unzip）

## 六·挂账与 next_agent

- **工具真扫实例化**: redteam 席扫描跑（Trivy 依赖面/Nuclei 漏洞面/ZAP DAST/Semgrep SAST）=IPD REDTEAM 段实例化候批——非本件
- **marketplace.json 注**: astryx repo .claude-plugin/marketplace.json=plugin 接线候选面——候 CTO 关口（裁①已注不阻装·本件只装 CLI）
- **star-history**: CTO 卷「批后按需装（轻量 web 工具）」——候 Discovery 段实例化时按需
- **next_agent**: COO/COS（台账收口）·CTO（marketplace.json 关口注·段启用批链）
