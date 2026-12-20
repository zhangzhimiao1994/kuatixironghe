---
name: deepwork-craftsman-tools
description: 社交/工作工具的取舍（逐工具算账）。当用户说“我该不该卸载某个 App”“我刷某个 App 停不下来但又觉得有用”“社交媒体到底该不该用”“我是不是离不开 XX”时使用。按你最重要的 2–3 项关键活动，给某个工具逐项打 +/0/－，用书里那套固定口径算总分并念出结论；若还犹豫就加一个 30 天退出实验。不劝人当卢德分子，也不做戒网式的道德评判；若被评的是退不掉的娱乐型站点、要的是“有质量的休闲替代”，走 deepwork-quality-leisure。
input_schema:
  required: [tool_name, life_goals, key_activities]
  optional: [domain, current_usage, quit_experiment_allowed]
output_schema:
  primary: {scored_matrix, verdict, spoken_conclusion}
  secondary: [thirty_day_test, next_tool_to_review]
---

# 网络工具取舍：按关键活动逐项打分，念出留还是走

**来源**：《Deep Work》Rule #3: Quit Social Media（工具取舍部分；子策略 *Don't Use the Internet to Entertain Yourself* 已拆出为 `deepwork-quality-leisure`）｜证据等级：firsthand｜**配套工作纸**：[references/deepwork-craftsman-tools.md](references/deepwork-craftsman-tools.md)

R 节 10 条为英文原文直引，逐条回核 `sources/deep-work.txt`；等权折算分值标“（补充）”。

## 触发条件

**应该触发**：
- “我该不该卸载某个 App？”
- “我刷某 App 停不下来，可又觉得里面有用。”
- “社交媒体到底该不该用？我总怕错过什么。”
- “我是不是离不开某个工具？”
- “有人说不刷就落伍，可我一刷就半天。”

**不应触发**：
- 用户要选深度工作的排程方式 → `deepwork-depth-philosophy`
- 用户要练专注时长 → `deepwork-embrace-boredom`
- 用户要处理浅层工作太多、下班关不掉 → `deepwork-shallow-shutdown`
- 用户要给退不掉的娱乐型站点（资讯/短视频）找有质量的休闲替代、或管理下班后被娱乐拉走 → `deepwork-quality-leisure`
- 用户要戒断的是成瘾行为、或工具有工作硬性要求（如公司指定通讯工具）→ 前者指向专业帮助，后者不套用本 skill 的退出结论

## R：原文锚点

1. "The Any-Benefit Approach to Network Tool Selection: You’re justified in using a network tool if you can identify any possible benefit to its use, or anything you might possibly miss out on if you don’t use it."（Rule #3, *Quit Social Media*）
2. "These services are engineered to be addictive —robbing time and attention from activities that more directly support your professional and personal goals (such as deep work)."（Rule #3, *Quit Social Media*）
3. "The Craftsman Approach to Tool Selection: Identify the core factors that determine success and happiness in your professional and personal life. Adopt a tool only if its positive impacts on these factors substantially outweigh its negative impacts."（Rule #3, *Quit Social Media*）
4. "The Law of the Vital Few * : In many settings, 80 percent of a given effect is due to just 20 percent of the possible causes."（Rule #3, *Apply the Law of the Vital Few to Your Internet Habits*）
5. "all activities, regardless of their importance, consume your same limited store of time and attention. If you service low- impact activities, therefore, you’re taking away time you could be spending on higher- impact activities. It’s a zero-sum game."（Rule #3, *Apply the Law of the Vital Few to Your Internet Habits*）
6. "For each such tool, go through the key activities you identified and ask whether the use of the tool has a substantially positive impact , a substantially negative impact , or little impact on your regular and successful participation in the activity."（Rule #3, *Apply the Law of the Vital Few to Your Internet Habits*）
7. "Keep using this tool only if you concluded that it has substantial positive impacts and that these outweigh the negative impacts."（Rule #3, *Apply the Law of the Vital Few to Your Internet Habits*）
8. "Would the last thirty days have been notably better if I had been able to use this service?"（Rule #3, *Quit Social Media*）
9. "Did people care that I wasn’t using this service?"（Rule #3, *Quit Social Media*）
10. "If your answer is “no” to both questions, quit the service permanently. If your answer was a clear “yes,” then return to using the service."（Rule #3, *Quit Social Media*）

## I：核心解释

1. **默认的决策方式是“any-benefit”**（R1、R2）：只要能想到一个好处，或“万一错过什么”，就把它留下了。这种口径忽略了工具的全部负面——而这些服务被设计成令人上瘾，会从你的时间与注意力里偷走深度工作。
2. **换成“craftsman”口径**（R3）：先定你职业与个人生活里真正决定成败幸福的核心因素，工具只有在这些因素上的正面影响“实质性盖过”负面影响时才采用。书里类比农民 Pritchard：先定土壤肥力基线，再算机会成本。
3. **用二八律把关键活动压到 2–3 项**（R4、R5）：所有活动都消耗同一份有限的时间与注意力，是零和博弈；服务低影响活动就会抽走高影响活动的时间。每个目标只保留 2–3 项决定性活动。
4. **关键活动要“能想象得出、又不绑一次性结果”**：书里的范例是 "regularly read and understand the cutting-edge results in my field"——“多学习”太空，“投中某某会议那篇论文”太具体，都不合格。
5. **结论因人生阶段不同，只给算法不给统一禁令**（R6、R7）：同样是 Facebook，要“维持既有亲密友谊”的人应放弃，要“快速建新关系”的大学新生或驻外军人则应保留。
6. **打分后仍犹豫就上 30 天退出实验**（R8–R10）：停用 30 天、不注销、不宣布，30 天后用两问实测，避免凭感觉或错过焦虑拍板。

## A1：来源应用 — 书里那套工具评估法

- **三步评估（照书）**：① 列出职业与个人生活里为数不多的高层目标（太具体如“今年挣一百万”不合格）；② 每个目标下只留 2–3 项关键活动（具体到能想象在做它，又不绑一次性结果）；③ 对正在用的每个网络工具逐项问是 substantially positive / substantially negative / little impact，只有“实质性正面影响盖过负面影响”才保留（R6、R7）。
- **两个范本**：Michael Lewis（目标：写改变读者看世界方式的叙事故事；关键活动：耐心深入调研、有目的地写作）→ Twitter 在两项上至多显著负面 → 不用；Facebook 对“维持亲密友谊”好处落在关键活动之外 → 放弃，但对大学新生与驻外军人则相反。
- **30 天打包派对实验**：灵感来自 Ryan Nicodemus 的 packing party——停用所有社交服务 30 天、不注销、不宣布；30 天后问 R8 与 R9 两个问题，双否永久退出、双是恢复使用、含糊倾向退出（R10）。
- **娱乐型站点不走本 skill**：书里明说资讯/短视频站点不是“加入”的，退不掉，处理它们的“有质量休闲替代”见 `deepwork-quality-leisure`。

## A2：典型触发场景

- 纠结要不要卸载某个社交/短视频 App，卸载又装回来。
- 总觉得“不刷就错过什么”，但刷完又空虚。
- 想给媒体消费定个边界，不知道从哪入手。
- 想用“某个工具对我的真实目标到底有没有用”来决策，而不是凭内疚感。

## E：执行步骤

工作纸、打分矩阵与 30 天实验记录表见 [references/deepwork-craftsman-tools.md](references/deepwork-craftsman-tools.md)。一次只评一个工具，不连评一堆。

1. **列出高层目标与 2–3 项关键活动**　输入：用户的职业与个人生活目标 → 输出：少量高层目标＋每个目标下 2–3 项关键活动（参照 R3–R5，写入 [references/deepwork-craftsman-tools.md](references/deepwork-craftsman-tools.md) B 表）。
   - 🔴 **CHECKPOINT 1（关键活动太空或太细）**：用户写出“提升自己/多学习”或“这周把报告交了” → 打回重写，必须满足“能清楚想象在做它，又不绑一次性结果”。
2. **对单个工具逐项打 ＋/0/－**　输入：1 个具体工具＋步骤 1 的关键活动 → 输出：`scored_matrix`（每项关键活动标 ＋／0／－，分别对应 R6 的 substantially positive / little impact / substantially negative）。
   - 逼问标准：“用它，会让你**显著更好**地持续做这项活动吗？还是显著更糟？还是没有实质影响？”
   - 🔴 **CHECKPOINT 2（滑回 any-benefit 理由）**：用户用“能娱乐/能看看别人在干嘛/万一错过信息”辩护 → 用 R1、R2 点破：这是次要且随机的好处，必须回到“有没有显著影响关键活动”。
3. **用固定口径汇总并念出结论**　输入：步骤 2 的打分表 → 输出：`verdict`（保留／放弃）＋`spoken_conclusion`（念出来的一句话结论，参照 R7）。
   - **固定汇总口径（等权折算为补充）**：＋ = +2，0 = 0，－ = －2；**当且仅当至少有一项 ＋ 且所有 ＋ 之和严格大于所有 － 之和时才保留**；其余（全 0、有 － 无足够 ＋、正负打平）一律放弃。
   - 念出模板：“在关键活动 A/B/C 上，工具 X 得到 [＋/0/－]；因为它的正影响没有实质性盖过负影响，结论是**放弃 X**（或：正影响实质性盖过负面，结论是**保留 X**）。”
4. **结论模糊或仍犹豫时启动 30 天退出实验**　输入：步骤 3 结论模糊或用户不信结论 → 输出：`thirty_day_test`（停用 30 天安排＋R8/R9 两个复盘问题＋`next_tool_to_review`，记入 [references/deepwork-craftsman-tools.md](references/deepwork-craftsman-tools.md) D 表）。
   - 规则：停用 30 天，不注销账号、不公开发文宣布；30 天后逐条回答 R8、R9，按 R10 决定永久退出或恢复。
   - 🔴 **CHECKPOINT 3（想发动态宣布退网）**：用户准备发“我要退网 30 天” → 立即拦住：宣布会制造“大家在关注我”的错觉，污染 R9 的真实观测。
   - 🛑 **STOP（成瘾／睡眠情绪受损）**：刷工具已严重影响睡眠、日常功能、情绪或出现自伤念头 → 停止工具评估，只做陪伴与提醒，指向专业资源（12356；紧急 120/110）。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 打分变成道德审判 | 一边打分一边自责“我太堕落了” | 拉回中性算账口径（R3），只问是否实质影响关键活动，不做品格评判 |
| 关键活动列成愿望清单 | 列了十几项、每项都“重要” | 回到二八律与零和博弈（R4、R5），每个目标只留 2–3 项 |
| 用 any-benefit 反悔 | “可万一错过重要信息呢？” | 按 R1、R2 点破次要随机好处，回到 R6 的“实质性影响”标准 |
| 把工作必需工具套用退出 | 公司指定通讯工具没法卸载却硬算退出 | 不套用退出结论，改为评估其挤占深度的部分，转 `deepwork-shallow-shutdown` 定上限 |
| 拿本 skill 评退不掉的娱乐站点 | 评资讯流、短视频却发现没账号可退 | 转向 `deepwork-quality-leisure`，用有质量休闲替代娱乐真空 |
| 成瘾或自伤关联 | 刷到严重失眠、情绪恶化或出现自伤念头 | 🛑 停止工具评估，指向专业资源（12356；紧急 120/110），不做诊断 |

**如果 X 失败 → Y**：
- 如果用户未给出高层目标或关键活动太空/太细 → 停在步骤 1 按书里标准重写 2–3 项关键活动，不直接给工具打分。
- 如果用户实际问的是选排程、练专注、浅层封顶或退不掉的娱乐站点 → 分别转 `deepwork-depth-philosophy`、`deepwork-embrace-boredom`、`deepwork-shallow-shutdown` 或 `deepwork-quality-leisure`。
- 如果打分口径或实验步骤与原书（R1–R10）冲突 → 回到 `sources/deep-work.txt` 与 [references/deepwork-craftsman-tools.md](references/deepwork-craftsman-tools.md) 核验，明确标注 +2/0/-2 为补充等权折算。
- 如果用户对打分结果仍不信服 → 不强迫接受，直接进入步骤 4 的 30 天不宣布退出实验（R8–R10），用 30 天实测说话。
- 如果涉及成瘾影响基本生活、严重失眠或自伤念头 → 🛑 停止评估，只做陪伴与提醒，指向心理援助热线 12356（紧急情况拨 120/110）。

**边界规则**：
1. 不做道德评判：不是善恶与自律问题，是成本收益的账（R3）。
2. 一次只评一个工具：连评一堆会互相污染。
3. 汇总口径写死：不许临时改门槛迁就偏好（R7）。
4. 不劝人当卢德分子：工具本身无原罪，只按关键活动筛选。
5. 安全兜底：出现成瘾失控、严重失眠情绪恶化或自伤念头，转向专业支持（12356；紧急 120/110），不做诊断。

**自查清单**：
- [ ] 我有少量高层目标，每个目标下只有 2–3 项关键活动
- [ ] 我的关键活动能想象得出、又不绑一次性结果
- [ ] 我对这一个工具逐项打了 ＋/0/－，不是凭整体感觉
- [ ] 我用固定口径算完，并把结论念出口了
- [ ] 若仍犹豫，已排好不注销、不宣布的 30 天退出实验

## 📖 练习手册

本周只评**一个**最纠结的社交或网络工具：在 [references/deepwork-craftsman-tools.md](references/deepwork-craftsman-tools.md) 写下 1 个高层目标＋2–3 项关键活动，对该工具逐项打 ＋/0/－，用固定口径算完并把结论念出来；若仍犹豫，立刻启动 30 天不宣布退出实验，第 30 天回答 R8、R9 两问。下周再评下一个。

## 🚫 反例黑名单（不要做的事）

1. **把结论强加给所有人**（“所有人都该删掉某 App”）：书里明确结论因人生阶段与关键活动而异，只给算法不给统一禁令（R3、R6）。
2. **用“万一错过什么”当保留理由**：这是典型的 any-benefit 思维（R1）；必须回到是否实质性影响 2–3 项关键活动（R7）。
3. **边打分边自我道德审判**：“我太堕落/不自律”偏离中性算账口径，只会制造羞耻而非清晰取舍。
4. **一次连评五六个工具或把关键活动列成十几项愿望清单**：违反二八律与零和博弈（R4、R5），会稀释判断。
5. **在 30 天退出实验前发动态宣布退网**：会污染 R9 的真实观测结果，测不出别人是否真的在意。
6. **把公司硬性通讯工具套用“退出”或拿本 skill 要求家人朋友退网**：工作硬性工具转 `deepwork-shallow-shutdown` 定上限；评估只用于自己的私人账本。

## 灰色地带

- **用户靠某平台吃饭（自媒体创作者、销售）**：把“获客/发布”当作职业目标下的 2–3 项关键活动之一来算账，而不是默认保留或默认退出；同时把工作发布与个人被动刷分开。
- **用户只是想要“每天少刷点”的通则**：本 skill 给的是逐工具算账，不是通用时长上限；工作浅层封顶走 `deepwork-shallow-shutdown`，下班娱乐真空走 `deepwork-quality-leisure`。
- **用户想彻底退网（受 Baratunde Thurston 故事启发）**：书里指出一刀切退网是不可行的稻草人方案，拉回“手艺人中层道路”——一次评一个工具。
- **公司指定工具挤占深度时间**：不套用卸载/退出，只核算其打断成本并转 `deepwork-shallow-shutdown` 设集中处理时段。
- **30 天实验两问回答含糊**：按 R10 与书中口径，含糊时默认倾向退出，因为以后随时还能恢复，成本极低。
