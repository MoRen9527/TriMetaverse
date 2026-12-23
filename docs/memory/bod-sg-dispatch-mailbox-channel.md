---
name: bod-sg-dispatch-mailbox-channel
description: BOD sg 派工正形=POST notify 信箱→seat-wake-watcher 自动敲席（2026-12-09 CEO 批「切」）·tmux 直打退役为兜底·watcher 四缺陷勘正实录
metadata:
  node_type: memory
  type: project
  originSessionId: a261d389-ef8e-4878-9167-7f0c16446ee2
  modified: 2026-12-12T16:58:30.339Z
---

CEO 2026-12-09 21:32 批「切」：BOD sg 派工退役 tmux 直打。正形链=BOD ssh 到 sg 后本机 curl POST `http://127.0.0.1:8712/internal/v1/notify`（头 X-Internal-Token=TriMMC `.env` 的 TRIMC_INTERNAL_TOKEN；必填六字段 source_seat/target_daemon=trimmc/target_seat/urgent(urgent|normal)/title/body）→TriMMC 落箱→宿主级 seat-wake-watcher（fleet crontab 每分钟）未读信 tmux send-keys 敲入目标值席输入框+独立 Enter→rc 双验后标已读。

**Why**：信到箱≠信到人家族根因=normal 信只落箱不唤醒；BOD tmux 直打=BOD 当打字员不可扩展。watcher 把唤醒腿机械化=信到即席醒，四线机械闭环（quota/chain/cron/seat-wake）。

**How to apply**：
1. sg 值席派工一律 POST 信箱信（正文 ≤300 字自含，长令落树文件信里给指针）；urgent=TriMMC 即时弹显+watcher 敲入双保险。
2. 首派实战四缺陷勘正（2026-12-09）：①cron=fleet 身份内嵌 sudo -u fleet 反向失败（fleet 不在 sudoers）→信未敲达即标读=静默丢失——修=直跑优先+rc 双验才标读；②sg python3.6 无 capture_output（3.7+ 才有）——PIPE+universal_newlines 兼容形；③输入框残稿拼接——capture-pane 探 ❯ 行残稿先 C-u 清（10-23 纪律回收进 watcher）；④**Enter 被 bracketed paste 吞=rc=0≠已提交**（四派信实锚：信文整段躺框未提交·10min 零响应）——修=v4 提交验证环：capture-pane 取**最后一条 ❯ 行**（=输入框；消息回显 ❯ 行在其上方勿误取）空=已提交·未提交补发 Enter 至多 3 次·仍不空 FAIL 不标读下拍重试。
3. **「标读」≠「送达」≠「已提交」**：判据=rc 双验+**空框验证**+pane 对话流增量/席闲转忙；失败形态要响（wake-FAIL 日志）不要静默（假读数家族）。
4. watcher 在役 **v6 busy-guard**（md5 e95900f5·2026-12-10 复工拍部署）：缺陷⑤=**busy 席（esc to interrupt 在挂）Enter 吞噬复发**——typed 文本被吞/排队·提交验证恒败→每分钟 FAIL 打转刷屏；修=wake 前探 busy，忙席 DEFER 留箱下拍重试（信不过期）·idle 才敲+验。推论：**给在转的席敲信必然失败族，别指望忙席收信——信等席闲**。v5 备份留 .bak-*。
5. **POST accepted≠落箱**（2026-12-10 sde/cfo 二信实锚：API 回 accepted 但信箱查无此信）——重要信发后必回查信箱存量（message_id 在不在），不能拿 accepted 当落箱凭证； TriMMC notify API 异常候 CTO 域。**回查假阴性族（2026-12-13 实锚）**：notify-mailbox.json 落盘有延迟窗——POST 后立即回查可能查无（假阴性）而信实际已落+watcher 已敲（sleep 5 重查命中·read=True）——**回查必带延迟重试**（首查未命中≠未落·隔 5s+ 再断言），防误判触发多余重发。
6. watcher 早期 hash 7c2afe09→72b382eb(v5)→e95900f5(v6)；tmux 直发降级为 watcher 故障兜底，用后补记。
5. target_daemon 有名册校验（outbox.ts daemon_seat_mismatch）；source_seat 自由形（bod 可用）；本地箱（TriMLC 侧）无 watcher，仍走旧两段形。

关联 [[m-sg-external-web-dispatch-routing]] [[m004-seat-dispatch-via-sendmessage]] [[silence-is-not-information]] [[truncation-artifact-false-reading]]。
