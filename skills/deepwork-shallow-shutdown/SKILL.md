---
name: deepwork-shallow-shutdown
description: 浅层工作封顶。当用户说“我一天忙到晚却没做成一件真正重要的事”“邮件会议填满整天”“感觉自己时间被切碎”“不知道一天该少做哪些事”时使用。用“培训一个聪明应届生接手要几个月”给任务分深浅，给浅层定上限（30–50%）、定固定下班点与硬配额、用纸面时间块排一天并配邮件三招；到点收工那一刻怎么做（收工仪式）走 deepwork-shutdown-ritual，不评价用户是否自律。
input_schema:
  required: [task_list, work_end_time, deep_work_goal]
  optional: [boss_context, schedule_habit, email_load]
output_schema:
  primary: {shallow_classification, shallow_budget, fixed_schedule_plan, time_block_plan}
  secondary: [email_rules, weekly_review_prompt]
---

# 浅层封顶：给浅层划条线，给一天排上纸面时间块

**来源**：《Deep Work》Rule #4: Drain the Shallows（整章；浅层定义见 Introduction）｜证据等级：firsthand｜**配套工作纸**：[references/deepwork-shallow-shutdown.md](references/deepwork-shallow-shutdown.md)

R 节 10 条为英文原文直引，逐条回核 `sources/deep-work.txt`。

## 触发条件

**应该触发**：
- “我一天忙到晚，却没做成一件真正重要的事。”
- “邮件和会议把一整天填满了，我的正事只能在夜里做。”
- “我想知道自己是不是把太多时间花在浅层工作上了。”
- “不知道一天该少做哪些事，想给杂事定个上限和固定下班点。”

**不应触发**：
- 用户在问下班后怎么真正关掉、收工仪式怎么做 → `deepwork-shutdown-ritual`
- 用户在问该用哪种深度工作排程方式 → `deepwork-depth-philosophy`
- 用户在练“能专注多久”本身 → `deepwork-embrace-boredom`
- 用户在问某个 App 该不该留 → `deepwork-craftsman-tools`
- 用户所在岗位的“浅层”是职责本身（值班、急救、客服一线）→ 不能按 30–50% 硬套，先守住职责

## R：原文锚点

1. "Shallow Work: Noncognitively demanding, logistical-style tasks, often performed while distracted. These efforts tend to not create much new value in the world and are easy to replicate."（Introduction）
2. "How long would it take (in months) to train a smart recent college graduate with no specialized training in my field to complete this task?"（Rule #4, *Quantify the Depth of Every Activity*）
3. "bias your time toward the former."（Rule #4, *Quantify the Depth of Every Activity*）
4. "For most people in most non-entry-level knowledge work jobs, the answer to the question will be somewhere in the 30 to 50 percent range (there’s a psychological distaste surrounding the idea of spending the majority of your time on unskilled tasks, so 50 percent is a natural upper limit, while at the same time most bosses will begin to worry that if this percentage gets too much lower than 30 percent you’ll be reduced to a knowledge work hermit who thinks big thoughts but never responds to e-mails)."（Rule #4, *Ask Your Boss for a Shallow Work Budget*）
5. "doesn’t support deep work is not a job that can help you succeed in our current information economy. You should, in this case, thank the boss for the feedback, and then promptly start planning how you can transition into a new position that does."（Rule #4, *Ask Your Boss for a Shallow Work Budget*）
6. "I call this commitment fixed-schedule productivity , as I fix the firm goal of not working past a certain time, then work backward to find productivity strategies that allow me to satisfy this declaration."（Rule #4, *Finish Your Work by Five Thirty*）
7. "Your goal is not to stick to a given schedule at all costs; it’s instead to maintain, at all times, a thoughtful say in what you’re doing with your time going forward—even if these decisions are reworked again and again as the day unfolds."（Rule #4, *Schedule Every Minute of Your Day*）
8. "to be clear in my refusal but ambiguous in my explanation for the refusal."（Rule #4, *Finish Your Work by Five Thirty*）
9. "I call this approach a sender filter , as I’m asking my correspondents to filter themselves before attempting to contact me."（Rule #4, *Become Hard to Reach*）
10. "I call this the process-centric approach to e-mail, and it’s designed to minimize both the number of e-mails you receive and the amount of mental clutter they generate."（Rule #4, *Become Hard to Reach*）

## I：核心解释

1. **先把深浅的尺子立起来**（R1、R2）：浅层是不需要认知投入、后勤式、常在分心时完成且易复制的任务。面对模糊任务，用书里的思想实验标尺：**培训一个聪明应届生接手需要几个月？** 几十个月＝深度，一两周或两三个月＝浅层，然后把时间偏向深度一侧（R3）。
2. **浅层要有硬上限，不能凭感觉**（R4）：非入门级知识工作岗的默认浅层预算在 **30–50%**。高于 50% 让人抵触，低于 30% 老板会担心失联；明确比例后，原本“每件都合理”的碎片才会被汇成可见总量。若老板答复“需要多少浅层就做多少”，书里指出这说明该岗位不支持深度工作（R5）。
3. **固定下班点（fixed-schedule productivity）是倒推杠杆**（R6）：先钉死“几点必须收工”，再倒推出差、会议、审稿等硬配额；拒绝时做到“拒绝本身清楚，理由保持模糊”（R8），不给对方可拆解的借口或吞日程的安慰奖。
4. **纸面时间块的目标是有意识决策，不是军规**（R7）：每天开工前按最小 30 分钟划块，用保守估时与“溢出条件块”兜底；被打断是常态，在下一个空档重画剩余时间即可。
5. **用邮件三招从源头降浅层**（R9、R10）：发件人过滤器（sender filter）、流程导向回复（process-centric email，一次说清项目、当前步与下一步），以及对含糊/无益邮件的不回复判据。

## A1：来源应用 — 书里 Rule #4 的具体做法

- **Quantify the Depth of Every Activity**：对每项任务套应届生问题（R2），书里举例：编辑学术论文约 50–75 个月（深）、做季度销售 PPT 约 2 个月（浅）、开项目状态会约 3 个月（浅），再偏向深度一侧（R3）。
- **Ask Your Boss for a Shallow Work Budget**：先向老板解释深/浅定义，再定下 30–50% 的浅层预算（R4）；若答复是不限浅层，按 R5 客观记录为岗位不适配信号，去留由用户决定。
- **Finish Your Work by Five Thirty**：Radhika Nagpal 设定每周 50 小时上限，并用“一年最多出差 5 次、限制审稿数”等硬配额倒推满足（R6、R8）。
- **Schedule Every Minute of Your Day**：专用笔记本每天开工前划块，最小 30 分钟，配保守估时与溢出条件块；允许重要洞察出现时推翻原计划，重画剩下时段（R7）。
- **Become Hard to Reach**：sender filter（R9）、process-centric email（R10）与 professorial 不回复三判据（含糊难回／不感兴趣／回了无益不回无害）。

## A2：典型触发场景

- 日历排满会议，一天下来没有一段属于自己的大块时间。
- 邮件与群消息一打开就是两小时，正事只能拖到夜里做。
- 想给团队或自己引入“少开会、多做正事”，但不知道哪些该砍、上限设多少。
- 每天加班到很晚却觉得一事无成，想钉死固定下班点倒逼优先级。

## E：执行步骤

任务深浅评分表、纸面时间块模板与周复盘表见 [references/deepwork-shallow-shutdown.md](references/deepwork-shallow-shutdown.md)。

1. **抓任务清单，逐项打“应届生月数分”**　输入：用户当前任务清单（或口述的一周事务） → 输出：`shallow_classification`（每项任务的应届生接手月数＋深/浅归类，参照 R1–R3，填入 [references/deepwork-shallow-shutdown.md](references/deepwork-shallow-shutdown.md) B 表）。
   - 🔴 **CHECKPOINT 1（入门／一线岗几乎全是浅层）**：不粗暴劝人“拒绝浅层”；入门级先积累技能，改为在现有浅层里挑可批处理、可压缩的部分，腾出小块时间做技能成长；值班／急救／客服一线先守职责，不套 30–50%。
2. **给浅层定一个写在纸上的上限**　输入：步骤 1 的深浅分类与岗位情况 → 输出：`shallow_budget`（具体百分比，默认 30–50%，参照 R4）＋与上级沟通的一句话口径。
   - 🔴 **CHECKPOINT 2（老板拒绝任何浅层预算）**：能谈 → 先解释深/浅定义再定比例；谈不动且明确要求“需要多少浅层就做多少” → 引用 R5 把“该岗位可能不支持深度工作”的事实摆在桌上，去留决定交还用户，不替其拍板。
3. **钉死固定下班点并倒推硬配额**　输入：当前实际收工时间、目标收工时间 → 输出：`fixed_schedule_plan`（固定下班点＋至少 2 条硬配额＋一句“拒绝清楚、理由模糊”的话术，参照 R6、R8）。
4. **排当天的纸面时间块并配邮件三招**　输入：典型工作日安排与消息/邮件负荷 → 输出：`time_block_plan`（开工前最小 30 分钟划块＋溢出条件块，参照 R7）＋`email_rules`（sender filter / process-centric / 不回复三判据任选 1–2 项，参照 R9、R10，写入 [references/deepwork-shallow-shutdown.md](references/deepwork-shallow-shutdown.md) C 表）。
   - 到点收工那一刻的五步交接与完成语 → 转 `deepwork-shutdown-ritual`。
   - 🛑 **STOP（持续耗竭／失眠／危机）**：若用户描述持续疲惫、失眠、焦虑或自伤念头 → 停止时间结构调整，只做陪伴与提醒，指向专业资源（12356；紧急 120/110）。
5. **一周后回看实际浅层占比并只调一项**　输入：一周时间块与浅层记录 → 输出：实际浅层占比＋`weekly_review_prompt`（超限则砍最该砍的一件或合并批处理，未超则保持，记入 [references/deepwork-shallow-shutdown.md](references/deepwork-shallow-shutdown.md) D 表）。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把浅层当敌人全面开战 | 想 100% 深度，拒掉所有邮件与会议 | 回到 R4：多数知识工作岗需要 30–50% 浅层，目标是“封顶驯服”而非消灭 |
| 时间块做成僵硬军规 | 一被打断就自责、死守原表不放 | 回到 R7：被打断是常态，在下一个空档重画剩余时间，保持有意识决定 |
| 拿数值当道德分 | 把 30–50% 当品格好坏，超了就自责 | 比例只用于看见碎片总量，回归 R3“把时间偏向深度一侧”的动作 |
| 忽略岗位性质硬套比例 | 一线值班／急救／客服硬去谈 30% 浅层预算 | 先守住本职响应，仅压缩可批处理的额外杂事 |
| 用固定下班点推掉紧急职责 | 到点直接丢下真紧急事故不顾 | 遇真紧急按规延长工作日，事后复盘为何失控并收紧硬配额 |
| 长期耗竭／失眠／危机 | 持续疲惫、睡不着、提不起劲、自伤念头 | 🛑 停止时间管理讨论，指向专业资源（12356；紧急 120/110），不做诊断 |

**如果 X 失败 → Y**：
- 如果用户未提供任务清单或工作收工时间 → 停在步骤 1 先列出最近 3 天最耗时的 5 项事务，不凭空定浅层比例。
- 如果用户核心问题是下班后脑子关不掉、选排程方式、练专注时长或评估某 App → 分别转 `deepwork-shutdown-ritual`、`deepwork-depth-philosophy`、`deepwork-embrace-boredom` 或 `deepwork-craftsman-tools`。
- 如果比例口径或邮件策略与原书（R1–R10）冲突 → 回到 `sources/deep-work.txt` 与 [references/deepwork-shallow-shutdown.md](references/deepwork-shallow-shutdown.md) 核验，不编造原书外的硬指标。
- 如果岗位结构上零自主权且老板拒绝任何浅层上限 → 按 R5 如实指出岗位不适配风险，把换岗或留任的决定交还用户。
- 如果出现持续耗竭、失眠、焦虑或自伤念头 → 🛑 停止时间结构调整，只做陪伴与提醒，指向心理援助热线 12356（紧急情况拨 120/110）。

**边界规则**：
1. 不做品格评判：不评价自律、工作狂或懒，本 skill 只调时间结构。
2. 不把 30–50% 当僵硬铁律：这是 R4 给的非入门级知识工作默认区间，须按岗位写清依据。
3. 换岗是职业决策：按 R5 摆出事实与逻辑，决定权留给用户。
4. 安全兜底：持续耗竭、失眠、焦虑或自伤念头出现时，停止时间管理，指向专业资源（12356；紧急 120/110），不做诊断。

**自查清单**：
- [ ] 我已对每项主要任务标出“应届生接手月数”并分清深/浅
- [ ] 我有一个写在纸上的浅层占比上限，并记录了本周实际占比
- [ ] 我钉死了固定下班点，并配了至少 2 条倒推硬配额
- [ ] 我每天开工前划纸面时间块（最小 30 分钟），被打断后允许重画
- [ ] 到点收工的五步交接已明确对接 `deepwork-shutdown-ritual`

## 📖 练习手册

第一周在 [references/deepwork-shallow-shutdown.md](references/deepwork-shallow-shutdown.md) 只做两件小事：① 周一开工前用纸划出全天时间块（最小 30 分钟，留 1 个溢出条件块），被打断就重画剩余时段；② 给本周浅层工作写下百分比上限并记录实际占比，周五只挑超限最严重的一项压缩或批处理。

## 🚫 反例黑名单（不要做的事）

1. **把“抓浅层”变成办公室政治**：拿本 skill 去指责同事发邮件多；浅层预算对话是管自己与对齐上级（R4），不是拿来管别人。
2. **用固定下班点逃避必须的紧急职责**：R6 是倒逼优先级的纪律，不是撂挑子的借口；真紧急先处理完再复盘配额。
3. **给入门岗、一线岗硬套 30–50% 浅层上限**：违反岗位现实，入门岗应先积累技能并在浅层中腾出学习块。
4. **把“应届生接手月数”拿来贬低同事**：R2 只是给自己的任务分类的思想实验，不是给他人能力打分。
5. **把纸面时间块当僵硬军规、一被打断就放弃**：直接违背 R7；重画剩余时段才是核心动作。
6. **拒绝请求时编造具体借口或给“安慰奖”**：违背 R8；具体借口会被拆解，安慰奖同样吞掉深度时间。

## 灰色地带

- **管理者自己时间可控但团队时间不可控**：先在自己日程落实浅层预算与纸面时间块，再以自愿试点推动团队通讯规范，不一步到位强推全员。
- **用户真正的问题是“一停工就内疚”或晚上关不掉**：属于收工与注意力恢复，转 `deepwork-shutdown-ritual`；本 skill 只管白天浅层封顶与固定下班点。
- **岗位一半是深度研发、一半是跨部门协调**：按任务拆而非按整天一刀切，把协调类合并到固定下午批处理块，守住上午深度块。
- **用户在治疗或 burnout 恢复期**：优先休息与遵医嘱，本 skill 仅作复工后重建时间结构的参考。
