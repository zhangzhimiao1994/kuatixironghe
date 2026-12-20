---
name: deepwork-depth-philosophy
description: 深度工作排程方式的选择。当用户说“我想每天留整块时间做重要的事却总排不进去”“我该早上固定做还是攒着整块的几天做”“周末到底该不该看工作消息”“我试过专门空出时间但几天就崩了”时使用。按你的岗位产出形态、日程自主度、深度工作熟练度，从禁欲/双峰/节奏/新闻记者四种排程方式里选定一种，给出为什么不是另外三种，并配齐三问仪式与换方式信号；不评价你有没有意志力。
input_schema:
  required: [job_output, schedule_autonomy, focus_skill]
  optional: [non_deep_commitments, prior_attempts, work_environment]
output_schema:
  primary: {chosen_philosophy, why_this_one, why_not_the_other_three}
  secondary: [ritual_requirements, first_week_plan, switch_trigger]
---

# 深度工作排程：从四种方式里挑一种，并说清为什么不是另外三种

**来源**：《Deep Work》Rule #1: Work Deeply，*Decide on Your Depth Philosophy* 与 *Ritualize*｜证据等级：firsthand｜**配套工作纸**：[references/deepwork-depth-philosophy.md](references/deepwork-depth-philosophy.md)

R 节 10 条为英文原文直引，逐条回核 `sources/deep-work.txt`。

## 触发条件

**应该触发**：
- “我想每天留出整块时间做最重要的事，可事情一件接一件，排不进去。”
- “我是该每天早上固定做深度工作，还是攒着整块的几天做？”
- “我周末到底该不该看工作消息？”
- “我试过关掉通知专门做重要的事，坚持不了几天。”
- “我一有空隙就先想把邮件清干净。”

**不应触发**：
- 用户要练的是“能专注多久”本身 → `deepwork-embrace-boredom`
- 用户要处理的是浅层工作太多、下班关不掉 → `deepwork-shallow-shutdown` 或 `deepwork-shutdown-ritual`
- 用户要决定某个 App 该不该继续用 → `deepwork-craftsman-tools`
- 用户已经稳定地在做深度工作，只是问某个具体任务怎么做 → 本 skill 管排程方式，不管任务本身

## R：原文锚点

1. "You have a finite amount of willpower that becomes depleted as you use it ."（Rule #1, *Work Deeply*）
2. "You must be careful to choose a philosophy that fits your specific circumstances, as a mismatch here can derail your deep work habit before it has a chance to solidify."（Rule #1, *Decide on Your Depth Philosophy*）
3. "This philosophy attempts to maximize deep efforts by eliminating or radically minimizing shallow obligations."（Rule #1, *The Monastic Philosophy of Deep Work Scheduling*）
4. "This philosophy asks that you divide your time, dedicating some clearly defined stretches to deep pursuits and leaving the rest open to everything else."（Rule #1, *The Bimodal Philosophy of Deep Work Scheduling*）
5. "This is why the minimum unit of time for deep work in this philosophy tends to be at least one full day."（Rule #1, *The Bimodal Philosophy of Deep Work Scheduling*）
6. "This philosophy argues that the easiest way to consistently start deep work sessions is to transform them into a simple regular habit."（Rule #1, *The Rhythmic Philosophy of Deep Work Scheduling*）
7. "By supporting deep work with rock-solid routines that make sure a little bit gets done on a regular basis, the rhythmic scheduler will often log a larger total number of deep hours per year."（Rule #1, *The Rhythmic Philosophy of Deep Work Scheduling*）
8. "I call this approach, in which you fit deep work wherever you can into your schedule, the journalist philosophy ."（Rule #1, *The Journalistic Philosophy of Deep Work Scheduling*）
9. "This approach is not for the deep work novice."（Rule #1, *The Journalistic Philosophy of Deep Work Scheduling*）
10. "Where you’ll work and for how long . Your ritual needs to specify a location for your deep work efforts."（Rule #1, *Ritualize*）

## I：核心解释

1. **前提：意志力有限且会耗尽**（R1）。人一整天都在和欲望搏斗，自控会消耗有限意志力；排程不是靠“更自律”，而是用固定套路减少决定“何时深度工作”的意志力消耗。
2. **四种方式解决同一问题，选错会在稳固前崩掉**（R2）：禁欲派彻底砍掉浅层（R3）；双峰派切出明确整段深度与开放段（R4）；节奏派把深度做成每日固定习惯（R6）；新闻记者派见缝插针随时切换（R8）。
3. **三把客观尺子（不是性格测试）**：
   - **岗位产出形态**：产出离散、清晰、个人化（写书、做理论），禁欲派才现实（R3）。
   - **日程自主度**：双峰派最小深度单位至少是一整天（R5）；标准办公室岗最常用节奏派（R6）。
   - **熟练度**：新闻记者派明确不适合深度工作新手（R9），从浅切深需要练出来的切换能力与既有成果自信。
4. **双峰 vs 节奏是强度与总量的权衡**（R7）：双峰派单次强度最高，但节奏派更符合人性，一年累计的深度小时数往往更高。
5. **选完方式必须配齐“三问仪式”**（R10）：在哪做、做多久；开始后怎么工作（规则与指标）；怎么支持工作（饮品、材料、走动）。不配仪式就仍要每天耗意志力。

## A1：来源应用 — 书里的四种排程范本

- **禁欲派 Monastic**：Donald Knuth 1990 年起停用邮箱，仅留邮政地址由助理筛信；Neal Stephenson 声明时间已被占满。只适合产出离散清晰、能一刀切拒浅层的人（R3）。
- **双峰派 Bimodal**：Carl Jung 在苏黎世行医讲学，去 Bollingen 石屋闭关时彻底无扰；Adam Grant 把课压在一学期，另一学期每月闭关 2–4 天。要求深度段明确且提前公告（R4、R5）。
- **节奏派 Rhythmic**：Jerry Seinfeld 每天写笑话在日历画红叉“不断链”；Brian Chappell 每天清晨写作两小时再去上班，既高产又无负罪感（R6、R7）。
- **新闻记者派 Journalistic**：Walter Isaacson 度假时见缝插针写完八百多页《The Wise Men》；作者本人也主用此法，但每周、每日初仍会先粗排深度时段以减少临场决策（R8、R9）。

## A2：典型触发场景

- 全职上班＋想读博/写书，纠结早上固定两小时还是攒整块周末。
- 自由职业者日程碎，想把深度工作稳稳塞进每周。
- 研究/创作型岗位，纠结要不要干脆关掉一部分沟通渠道。
- 刚换到标准办公室岗位，以前那套整块闭关行不通了。
- 试过某种方式几天就崩，想知道是人不行还是方式选错。

## E：执行步骤

四种方式对照表、三问仪式卡与第一周记录表见 [references/deepwork-depth-philosophy.md](references/deepwork-depth-philosophy.md)。

1. **确认卡点并核查意志力前提**　输入：用户当前排程尝试与失败经过 → 输出：一句卡点判断（“方式未定”还是“方式不匹配导致意志力耗尽”，参照 R1、R2）。
   - 🔴 **CHECKPOINT 1（自责或耗竭信号）**：用户开口说“我就是不自律/意志力差” → 立刻用 R1 拉回机制，不做品格评判。
   - 🛑 **STOP（临床／耗竭信号）**：若用户描述持续情绪耗竭、失眠、焦虑到影响生活或自伤念头 → 停止排程，先谈休息并指向专业资源（12356；紧急 120/110）。
2. **给岗位产出形态定性**　输入：用户的核心工作产出 → 输出：产出分类（“离散、清晰、个人化” vs “多样、模糊、协作型”，参照 R3，写入 [references/deepwork-depth-philosophy.md](references/deepwork-depth-philosophy.md) B 表）。
   - 职业成功是否来自把一件事做到极致？是 → 禁欲派入候选；否 → 排除禁欲派。
3. **给日程自主度定性**　输入：正常工作日能否消失几小时到几天 → 输出：自主度等级（可消失 ≥1 整天 → 双峰入候选，R4、R5；仅能固定每日一小块 → 节奏入候选，R6；完全不可预测 → 记者入候选，R8）。
4. **给熟练度定性并唯一选定一种方式**　输入：进入深度的难易度＋既有成果背书 → 输出：`chosen_philosophy`＋`why_this_one`＋`why_not_the_other_three`（每条必须引 R3–R9 判据，不许写“你不适合”空话）。
   - 🔴 **CHECKPOINT 2（产出像禁欲派但自主度为零，或新手想选记者派）**：产出离散但必须随时在线 → 降级为节奏派起步并写清降级理由（R2）；深度新手想选记者派 → 依 R9 拦住，先走节奏派或转 `deepwork-embrace-boredom` 练切换。
5. **配齐书里三问仪式**　输入：选定方式与工作环境 → 输出：`ritual_requirements`＋`first_week_plan`（覆盖 R10：在哪做/做多久、开始后怎么工作、怎么支持工作，填入 [references/deepwork-depth-philosophy.md](references/deepwork-depth-philosophy.md) C 表）。
6. **设定“换方式的触发信号”**　输入：第一周落地计划 → 输出：`switch_trigger`（明确什么数据出现时换方式，例如连续两周做不到固定时段就缩短块长或调整，不归因于个人意志力）。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把方式选错当“我不行” | 试了禁欲派两周崩掉，结论是“我做不了深度工作” | 回到 R2：是方式与处境不匹配，不是人不行，按三把尺子重选 |
| 用禁欲派逃避本职 | 协作／管理岗拿“我要闭关”切断必须响应 | 按 R3 排除禁欲派，退回节奏派或双峰派并保留沟通段 |
| 新手直接上新闻记者派 | 没练过且无既有成果背书，却想见缝插针 | 按 R9 拦住，改用节奏派起步或先走 `deepwork-embrace-boredom` |
| 双峰做成临时消失 | 没有提前划清并公告的无扰段，想消失就消失 | 按 R4、R5 补齐明确边界与提前告知，否则改走节奏派 |
| 只排程不配仪式 | 定了时段但每次开工前仍纠结去哪、干啥 | 补齐 R10 三问仪式（地点时长、工作规则、支持条件） |
| 长期耗竭／失眠／焦虑 | 持续疲惫、睡不着、提不起劲、自伤念头 | 🛑 停止排程讨论，先确认安全，指向 12356（紧急 120/110） |

**如果 X 失败 → Y**：
- 如果用户缺岗位产出、日程自主度或熟练度信息 → 停在步骤 2–4 先补齐三项事实，不凭直觉硬推一种方式。
- 如果用户核心诉求是练专注时长、浅层封顶、收工仪式或工具取舍 → 分别转 `deepwork-embrace-boredom`、`deepwork-shallow-shutdown`、`deepwork-shutdown-ritual` 或 `deepwork-craftsman-tools`。
- 如果排程判据或范本与原书（R1–R10）不符 → 回到 `sources/deep-work.txt` 与 [references/deepwork-depth-philosophy.md](references/deepwork-depth-philosophy.md) 核验，绝不自造第五种方式。
- 如果连续两周按选定方式仍排不进任何整块 → 先转 `deepwork-shallow-shutdown` 压浅层，再回本 skill 重选方式。
- 如果出现持续耗竭、失眠、焦虑或自伤念头 → 🛑 停止排程，只做陪伴与提醒，指向心理援助热线 12356（紧急情况拨 120/110）。

**边界规则**：
1. 不做品格评判：意志力有限是机制前提（R1），不是对人的判决。
2. 不发明第五种方式：书里只有四种，情况不符就回退到最贴近的一种。
3. 方式可换：处境变化时按触发信号重选，换方式不是失败（R2）。
4. 安全兜底：持续耗竭、抑郁、失眠或自伤念头出现时立即停止排程，指向专业资源（12356；紧急 120/110），不做诊断。

**自查清单**：
- [ ] 我已明确选定四种里的唯一一种（不是含糊“混合着来”）
- [ ] 我写清了为什么不是另外三种，且理由基于产出/自主度/熟练度
- [ ] 我按三问写好了具体仪式（在哪/多久、怎么工作、怎么支持）
- [ ] 我写下了具体的换方式触发信号
- [ ] 我没有把之前的崩盘归因于意志力差

## 📖 练习手册

第一周只做一件事：按选定的方式和三问仪式执行，在 [references/deepwork-depth-philosophy.md](references/deepwork-depth-philosophy.md) 的 D 表记录每天实际进入深度状态的分钟数与卡点；第 7 天回看记录，判断是方式不合还是仪式没配齐，按 `switch_trigger` 决定保留或切换。

## 🚫 反例黑名单（不要做的事）

1. **把“意志力有限”当成“我很弱”的证明**：R1 是生理机制说明，不是品格判决。
2. **给所有人推禁欲派**：R3 仅适用于产出离散清晰的少数岗位，硬推会伤及多数人的本职协作。
3. **让深度新手直接上新闻记者派**：直接违反 R9，迅速耗干意志力。
4. **用排程名义切断必须的响应**：医护、值班、危机响应等角色必须先守职责，不套用闭关排程。
5. **把双峰或节奏做成“想做了才做”**：临时起意会回到消耗意志力的老路，必须固定时段或提前公告。
6. **只选名字不配三问仪式，或自造第五种排程流派**：缺 R10 仪式无法落地，也不在原书四法之外发明新流派。

## 灰色地带

- **创业者／自由职业者产出既想清晰又想多样**：先按最接近的一种选定并跑两周实测；若仍定不下来，先转 `deepwork-shallow-shutdown` 把浅层压下来，排程方式会自然浮现。
- **用户先问排程，真实卡点是“一停工就内疚”**：属于收工与离线边界问题，转 `deepwork-shutdown-ritual`。
- **用户能腾出半天但腾不出一整天**：不够双峰派 R5“至少一整天”的门槛，归入节奏派的大块变体，不强称双峰。
- **用户在治疗或休假恢复期**：优先遵医嘱与休息，本 skill 只作复工后重建节奏的参考。
