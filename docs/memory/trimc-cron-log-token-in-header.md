# trimc cron 日志 header 嵌 command 全文含 token——tail 前必滤

> 2026-10-02 22:2x BOD 实证：tail /var/lib/trimc/cron/logs/*.log 未滤 → 日志 header 的 `command:` 行以明文嵌 `export TRIMC_INTERNAL_TOKEN=<64hex>` → sg 活体 internal token 进 BOD 会话链（跨机出机档，比 09-30 channel.cmd 同机案多一档；定性=操作瑕疵非安全事故，增量≈零，轮换候裁）。

**正形**：读任何 trimc cron 日志（/var/lib/trimc/cron/logs/）一律先滤 header 两行：

```bash
tail -N logfile | grep -vE "^command:|^runAs"
```

或只取 stdout/stderr/RESULT 段。**禁裸 tail/cat 整日志**。

**同族**：值面字段禁进打印路径（channel.cmd 案 09-30）——凡 daemon 生成的日志/快照/配置类文件，读前先想「里面会不会有凭据行」。

**sg 工作仓 root 污染族**（同晚第二发现）：BOD root 身份在 sg 工作仓跑 git 操作（add/commit/log 勘验）会留下 root 属主文件（.git refs/logs/objects + 工作树），fleet 身份的定时 job（config-sync-apply 等）后续 git pull 时 reflog append 被拒连败。**BOD SSH sg 一切 git 操作后必须 `find <repo> -user root` 清点+chown fleet:fleet 归还**；能以 fleet 身份做的操作不以 root 跑。
**bare 仓变体+静默潜伏面**（2026-10-10 CAO 勘补+BOD 扩勘勘正）：bare 仓（/srv/git/<repo>.git）同族污染症状不同——fleet push 报 `! [remote rejected] ... unable to migrate objects to permanent storage`（对象落点目录 root 属主则写不进；ls-remote 读 refs 不受影响=读通写拒不对称）；且**污染静默潜伏**：10-05 22:19 留痕，10-10 11:3x CAO push b1fcc7a 恰落 b1/ 前缀才爆——未撞上前缀期间一切正常，**「上一次 push 成功」不证明仓净**。~~CAO fleet 侧初扫报「全 21 仓仅 TriCompany.git 24 件中招」~~**被 BOD root 面扩勘推翻：实为 154 件五仓（TriCompany 24+TriRLC 91+TriMMC 25+TriMLC 11+TriTest 3）**。~~fleet 侧 for 循环 find 扫法有静默漏报（权限面/转义面根因候勘）~~**归因勘正（CEO 15:44 定谳）**：漏报根因=**扫描范围窄（CAO 只扫 TriCompany.git 单仓）非 fleet 身份缺陷**——同仓比对 fleet 24=root 24 零漏实证；root 扫的必要性在**清除面**（chown root 属主件 fleet 无权做=谁污染谁打扫）。修正后教训两道分立：①**范围面**——「归零/无污染」断言必须全仓扫，单仓自查=范围缺口（本案 130 件漏报直接根因）；②**身份面**——root 造成的污染必须 root 面清+断言（清除权限对齐污染源）。修法=BOD root 面 `chown -R fleet:fleet`（11:40 已同批清零·全 /srv/git 归零断言读数 0）。

**验证锚**：2026-10-02 22:26:02 chown 修复后 fleet fetch 双 ref 更新零错；22:40 轮 config-sync 绿跑候验。

**二次违犯+判据补全（2026-12-10 复工拍 BOD 实锚）**：BOD sudo bash 跑 git commit+**错形 rebase**（`pull --rebase` 在 dev vs wt/board 19053 笔分歧下=17417 笔全树重放·--abort 复位）→污染不止 .git（401 件）——**rebase/reset 的检出把工作树全域重写为 root（全域 5080+232 件）**；BOD 只清点 .git+树目录子集=漏 5080（COS 复验逮住并补清全域）。判据升级两道：①**清点必 `find <repo> -user root` 全域禁目录子集**（reset/rebase 重写面是全域的）②**sg git 操作一律 `sudo -u fleet` 身份跑·禁裸 sudo bash 直跑 git**（污染不发生>污染后打扫）；另 `pull --rebase` 前必 `rev-list --count` 双向测分歧，千级分歧=全树重放危形禁 rebase。

## 索引行全量快照（2026-10-13 16:0x CAO 压缩施工·MEMORY.md 裁短前存档·细节权威位=本文件历史段+本快照）

- [trimc cron 日志 token 嵌 header](trimc-cron-log-token-in-header.md) — /var/lib/trimc/cron/logs/ header 嵌 command 全文明文 token——tail 前必 `grep -vE "^command:|^runAs"` 滤（2026-10-02 BOD tail 未滤实证，sg 活体 token 进会话链）；同族=sg 仓 root 身份 git 操作留 root 属主文件致 fleet job 连败——root 操作后必 find -user root 清点+chown 归还；bare 仓变体=fleet push 报 remote rejected unable to migrate objects（读通写拒不对称）且污染静默潜伏（撞前缀才爆·上次 push 成功≠仓净）；初扫 24 件单仓被扩勘推翻=实 154 件五仓，**根因勘正（CEO 15:44 定谳）=扫描范围窄（单仓自查）非 fleet 身份缺陷（同仓 fleet=root 零漏）——教训两道分立：范围面「归零」断言必全仓扫禁单仓自查+身份面 root 污染必 root 面清（谁污染谁打扫）**，BOD 11:40 已清零全 /srv/git
