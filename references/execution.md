# 实际执行与独立接续

检查点保存不会触发下一轮。普通最终回复会结束当前运行。单纯写“继续未决事项”不构成续跑机制；本技能的门禁也只能检测未完成，不能阻止客户端结束或自行唤醒模型。部署端的独立接续检查负责在后续定时触发时恢复已停止的工作。

## 每期账本

在部署的检查点目录维护`run-state.json`，启动先读取；新周期使用周一日期作为run_key，手动改模式保留显式选择，不混用两个模式的候选。不要恢复用户明确取消的旧运行。报告存在不等于完成，旧的仅格式审计通过记录也不能作为完成凭证。

账本字段：`track`、`run_key`、`report`绝对路径、`history_checked`、`laureates_checked`、`inventory_frozen`、`inventory_files`（原始完整候选JSON路径，经济学包括NBER完整批次）、`inventory`（本期所有渠道并集中的规范DOI/NBER ID）、`channels`、`decisions`、`differences_closed`、`cumulative_checked`、`active_jobs`。门禁从原始候选重新提取集合对账，不能只填少量已介绍论文作为全池。NBER的10.3386/w编号统一成w编号；观察条目保留`status=include`并加`placement=observation`。

`channels`按期刊代码（经济学另加NBER）逐项保存`independent_sources`、`reconciliation`及`evidence`。出版社网页与同出版社RSS不算独立源。无法访问的页面必须记错误与替代核验，不能写成目录已查完或零新增。

`decisions`按候选ID逐项保存`status`（include/exclude/duplicate/unverified）及具体`reason`。保留项另存`metadata_evidence`、`abstract_evidence`、`method_evidence`、`translation_checked`与`explanation_checked`。确实未核实项保存至少两个不同备选来源的`attempts`和具体`gap`，不能以“待深入”一词跳过仍能进行的核查。不得用建档日期代替未核实的首发日期。

## 顺序与批量

1. 建历史基线，采集所有刊物及NBER候选；等待已启动采集结束，读取实际输出，不反复启动同一进程。
2. 冻结并集，对所有候选分批筛选，每批约10–20篇。每批写回结论后直接进入下一批，进度只用commentary通报。不能每加入一篇就交付一次部分稿。
3. 对保留项核原文、评分、完整摘要与解释，增量写入同日文件。来源失败采用有限重试：同一端点最多两次，转至少两种合理替代来源；用尽后记录证据缺口，继续其余文章，不在同一403/429上无限循环。
4. 重建累计清单，运行`audit_digest.py`，再运行`audit_run.py --state ... --output .../run-audit.json`。门禁返回非零时，根据`next_action`继续工作，不能把门禁失败变成最终检查点通知。只有无剩余可执行事项、保留内容全部核验且门禁通过，才交付；有源限制则如实标明，不能声称完整覆盖。
5. 若有真实额度/权限/工具中断，记录具体错误及下一操作；独立接续任务再次触发时先核实进程与账本，恢复而非重采。用户明确取消则写`cancelled=true`，停止接续。

## 接续互斥

主任务与接续任务共享每周目录；用`mkdir <周目录>/.run-lock`取得互斥锁，保存owner线程ID。正常完成或确需中断时释放。已存在锁时先检查owner任务状态和采集进程：仍活跃则安静退出接续检查；已结束且存在未完成账本则接管失效锁。不能仅凭文件年龄抢占运行，也不能仅凭任务曾“completed”就判定研究已完成。独立接续在无未完成工作时安静结束，不重复生成同一报告。
