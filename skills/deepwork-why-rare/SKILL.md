---
name: deepwork-why-rare
description: 把“我不够自律”还原成四条结构成因（度量黑洞、最小阻力、以忙碌代替生产力、互联网崇拜），再找个人能动的局部。当用户说“整个办公室和群都在随时打断我”“是不是我不够自律才沉不下来”“公司就这文化，我一个人能改什么”“为什么大家宁可忙着回消息开会也不去做正事”时使用。先给具体分心事件对成因，做一次自责复核，划出不可改的结构与可动的局部，再把一个一人在一周内能试的动作落到时段或响应规则；不把成因当宿命或免责，不替用户做离职决定。排程走 deepwork-depth-philosophy，浅层封顶走 deepwork-shallow-shutdown，练专注走 deepwork-embrace-boredom，工具取舍走 deepwork-craftsman-tools。
input_schema:
  required: [distraction_context, current_belief, control_scope]
  optional: [job_role, org_pressure, prior_attempts]
output_schema:
  primary: {structural_cause, self_blame_recheck, changeable_gap}
  secondary: [advantage_statement, first_move, job_fit_note]
---

# 深度工作为何稀缺：把“我不够自律”还原成结构成因，再找你能动的那道缝

**来源**：《Deep Work》Chapter 2: Deep Work Is Rare（第 2 章整章） ｜ **配套**：[来源地图与工作纸](references/deepwork-why-rare.md)

R 节 11 条为英文原文直引，逐条按归一化规则回核 `sources/deep-work.txt`。

## 触发条件

**应该触发**：
- “整个办公室和群都在随时打断我，是不是我不够自律才沉不下来？”
- “公司就这文化，我一个人能怎么办？是不是只能认了？”
- “为什么大家宁可忙着回消息、开会，也不去啃真正难的事？”
- “我明知该专注，一进公司就被会议和秒回文化推着走。”
- “老板默认我晚上要在线，我连一段完整时间都守不住。”

**不应触发 / 路由**：
- 要在四种排程方式里挑一种（禁欲/双峰/节奏/记者） → `deepwork-depth-philosophy`。
- 要给浅层工作封顶、定固定下班点 → `deepwork-shallow-shutdown`；下班后关不掉 → `deepwork-shutdown-ritual`。
- 要练“能专注多久”或忍无聊 → `deepwork-embrace-boredom`。
- 要判断某个工具/账号该不该留 → `deepwork-craftsman-tools`。
- 用户只问“要不要离职/换岗”，没有具体分心处境 → 本 skill 只摆结构成因与可动点，去留决定交还用户。
- 已出现持续情绪低落、失眠或自伤念头 → 🛑 STOP，先转专业支持，不继续成因分析。

## R：原文锚点

1. "The rareness of deep work, I’ll argue, is not due to some fundamental weakness of the habit."（Chapter 2, Deep Work Is Rare）
2. "My objective is to convince you that although our current embrace of distraction is a real phenomenon, it’s built on an unstable foundation and can be easily dismissed once you decide to cultivate a deep work ethic."（Chapter 2, Deep Work Is Rare）
3. "such metrics fall into an opaque region resistant to easy measurement—a region I call the metric black hole"（Chapter 2, *The Metric Black Hole*）
4. "In a business setting, without clear feedback on the impact of various behaviors to the bottom line, we will tend toward behaviors that are easiest in the moment."（Chapter 2, *The Principle of Least Resistance*）
5. "But without clear metrics to support it, any business behavior is vulnerable to unstable whim and shifting forces, and in this volatile scrum deep work has fared particularly poorly."（Chapter 2, *The Metric Black Hole*）
6. "In the absence of clear indicators of what it means to be productive and valuable in their jobs, many knowledge workers turn back toward an industrial indicator of productivity: doing lots of stuff in a visible manner."（Chapter 2, *Busyness as a Proxy for Productivity*）
7. "This mind-set is not necessarily irrational."（Chapter 2, *Busyness as a Proxy for Productivity*）
8. "Clarity about what matters provides clarity about what does not."（Chapter 2, *Busyness as a Proxy for Productivity*）
9. "It does not make them illegal. It does not make them immoral. It does not even make them unpopular. It makes them invisible and therefore irrelevant."（Chapter 2, *The Cult of the Internet*，书中引 Neil Postman）
10. "The myopia of your peers and employers uncovers a great personal advantage."（Chapter 2, *Bad for Business. Good for You.*）
11. "Assuming the trends outlined here continue, depth will become increasingly rare and therefore increasingly valuable."（Chapter 2, *Bad for Business. Good for You.*）

## I：核心解释

1. **悖论不是深度本身的缺陷**（R1）：第 1 章说深度越来越值钱，现实中公司却偏爱即时协作、随时在线和社交媒体存在感。书里的结论是：这种拥抱分心是真的，但建立在“不稳的地基”上，一旦你决定培养深度工作习惯，它可以被放下（R2）。
2. **四条结构成因**：

| 成因 | 机制 | 关键原文 |
|---|---|---|
| 度量黑洞 | 深度的收益与分心的代价难测，行为缺少清楚的底线反馈 | R3、R5 |
| 最小阻力 | 没有明确反馈时，人倒向此刻最省事的做法：秒回、随手拉会、收件箱驱动一天 | R4 |
| 以忙碌代替生产力 | 说不清“做好工作”指什么，就退回可见的忙；这不一定不理性，但会挤压深度 | R6、R7、R8 |
| 互联网崇拜 | “凡与互联网沾边就是进步”的意识形态，让替代方案变得隐形、因而无关 | R9 |

3. **因此，自责复核有依据**：分心不是“品格差”，而是具体机制在推。理解机制是为了找可动点，不是用结构解释一切。
4. **同时，成因不等于免责**（R2、R10、R11）：地基不稳意味着可以改；别人短视意味着深度更稀缺、更有价值。诊断的落点必须是一个你一个人能试的动作，或一份诚实的“岗位不适配”判断。

## A1：来源应用 — 书里的证据与做法

- **度量黑洞**：Tom Cochran 统计 Atlantic Media 的邮件成本——他一周收 511 封、发 284 封，按每封 30 秒算每天约一个半小时；全公司一年为此花掉远超过一百万美元，每封约 95 美分。但算出这个数要做全公司调查，且难以说清它抵消了多少价值——所以“用数据说服大家”常行不通。
- **最小阻力的反证**：Leslie Perlow 在 BCG 让每个团队成员每周完全离线一整天。团队起初抗拒，怕丢客户、丢饭碗；结果客户没丢、工作没丢，反而更多人享受工作、沟通更好、学到更多，交付给客户的产品也更好。
- **以忙碌代替生产力**：教授有 h-index 这类清晰标尺；很多知识工作者没有，于是退回“看起来很忙”。Feynman 用公开声明挡掉行政事务（“I’m irresponsible. I’m actively irresponsible.”），因为清楚什么最重要，也就清楚什么不重要。
- **互联网崇拜**：书里引 Postman 的 technopoly 与 Morozov 的 Internet-centrism：技术垄断不把替代方案宣布为非法或不道德，而是让它们变得隐形、因而无关。遇到“必须用某平台/必须保持在线形象”的要求，先把工具还原成工具来权衡。
- **收束**：别人和雇主的短视反而构成个人优势（R10）；深度会越来越稀缺、越来越值钱（R11）。
- **（补充）操作化**：把上述材料排成“具体事件→成因→自责复核→两张清单→一个实验→复盘→岗位适配出口”六步，是本 skill 的执行顺序，不是书里的原文结构。

## A2：典型触发场景

| 用户具体场景 | 先做什么 | 容易走偏 |
|---|---|---|
| “一进办公室就被拉进群聊和临时会，晚上才做正事” | 记录一个具体分心事件；对到最小阻力/忙碌代理；再找一个个人能试的响应规则 | 直接说“你要自律”或“大家都在打扰你，没办法” |
| “是不是我不够自律？” | 先做自责复核：把品格句改写成机制句，同时保留一个可动点 | 只安慰“不是你的错”，不给动作 |
| “公司就这文化，我一个人改什么？” | 划两张清单：不可改结构 / 个人可动局部；用 Perlow 的案例说明“必须在线”常是未经验证的假设 | 鼓动用户去改造全公司，或直接劝离职 |
| “为什么大家宁可按时回消息也不做难事？” | 用最小阻力 + 忙碌代理解释，并承认忙碌在有些岗位不一定不理性 | 把同事骂成蠢或坏 |
| “老板要我晚上在线，我该马上辞职吗？” | 给岗位适配的诚实判断与交换代价；去留由用户决定 | 替用户下“必须辞/必须忍”的结论 |

## E：执行步骤

**先复述再分析**：开头用用户的话点出具体事件（谁、何时、什么动作打断、当时在做什么、结果如何）。不要先讲四成因或“这不是你的错”。一次最多问一个必要问题；工作纸与来源地图见 [references/deepwork-why-rare.md](references/deepwork-why-rare.md)。

1. **把具体分心对到四条成因**　输入：用户描述的具体事件、角色、控制范围、当前信念 → 输出：`structural_cause`（主成因＋可选次成因＋依据，对照 R1、R3–R9）。
   - 只取最近 7 天内一件具体事，逐条对照度量黑洞（R3、R5）、最小阻力（R4）、以忙碌代替生产力（R6–R8）、互联网崇拜（R9）。
   - 🔴 **CHECKPOINT 1（缺少具体事件）**：至少有一个最近 7 天内的具体事件才做个人归因；只说“环境不好/大家都这样” → 只讲机制，不贴个人诊断。
2. **做自责复核**　输入：主成因＋用户的自责原句 → 输出：`self_blame_recheck`（“自责原句 → 不是品格问题；是 __ 机制在推，同时我能试 __”，参照 R1、R2）。
   - 用户滑向“都是结构的错，那我躺平” → 用 R2 守住“成因≠免责”，只选一个一周内能试的小动作。
   - 🛑 **STOP（情绪低落／失眠／自伤）**：自责伴随持续情绪低落、失眠、耗竭或自伤念头 → 停止分析，先陪伴并指向专业资源（心理援助热线 12356；紧急情况拨 120/110），不做诊断。
3. **划“不可改”与“可动”两张清单**　输入：岗位、职权、日程、老板／平台约束 → 输出：不可改结构清单（附证据）＋个人单方面可动局部清单（附成本，填入 [references/deepwork-why-rare.md](references/deepwork-why-rare.md)）。
   - 🔴 **CHECKPOINT 2（伪造能动性或全是公司该改）**：核对右列是否真在用户职权内、能否一人单方面试；全是“需要老板批准”则缩回个人动作，确实零自主权则标“岗位可能不支持深度”并转步骤 6。
4. **翻成个人优势并设计一周实验**　输入：步骤 2–3 结果与职业处境 → 输出：`advantage_statement`＋`first_move`（日期、时长、观察信号与回退条件，参照 R10、R11）。
   - 🔴 **CHECKPOINT 3（优势论变鸡血）**：不得把 R10/R11 写成“别人都短视，我必须马上赢/辞职”的鸡血；只选控制权最高、代价最小、可回退的一周小实验。
5. **3–7 天后复盘**　输入：实验记录（是否做到、发生了什么、他人反应） → 输出：`changeable_gap`（保留／调整／停止＋证据＋下一步单变量动作，记入 [references/deepwork-why-rare.md](references/deepwork-why-rare.md)）。
   - 出现负面后果先回退缩小范围，不硬扛；没执行则把动作缩到 10 分钟能启动。
6. **岗位适配的诚实出口**　输入：不可改清单＋实验后证据 → 输出：`job_fit_note`（可局部调整／需谈资源或换岗但由用户决定／岗位基本不支持深度＋交换代价）。
   - 🔴 **CHECKPOINT 4（替用户拍板离职）**：任何指向换岗／离职的判断只摆事实与代价，去留由用户决定；证据不足先做一轮实验或信息收集。

**一步工作纸（可直接照填）**：

```text
事件：__（谁 / 何时 / 触发了什么 / 我当时在做什么）
主成因：__（度量黑洞 / 最小阻力 / 忙碌代理 / 互联网崇拜）
自责原句：“__” → 复核句：“不是品格问题；是 __ 机制在推，同时我能试 __”
不可改：__｜可动局部：__（我单方面能改，成本 __）
本周实验：周__ __:__–__:__ 做 __；观察信号：__；回退条件：__
```

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把成因当宿命 | “反正是结构问题，我改不了” | 用 R2 说明地基不稳可放下，只选一个一周内可试小动作；确实零自主权走步骤 6 |
| 拿成因当指责武器 | “都是老板／同事／公司蠢” | 拉回机制分析而非人身攻击，只看自己能改的局部；团队变动先从自愿试点开始 |
| 停在“都是环境的错” | 分析完很爽，没有任何动作 | 回步骤 3 右列选控制权最高的可动点，缩到 10 分钟能启动 |
| 归因错配或大杂烩 | 所有事都归为“度量黑洞”或四因一起堆 | 用“谁发起／对谁最省事／标准清不清楚”只定主成因＋一条次成因 |
| 优势论变鸡血／忽略窄例外 | 冲动辞职，或把深度硬套给值班/高管岗 | 用 R10 降温回一周小实验；窄例外转 `deepwork-why-valuable` 查岗位证据 |
| 持续自责到低落／失眠 | 情绪明显变差、睡不着、提不起劲、自伤念头 | 🛑 停止成因分析，先确认安全，指向 12356（紧急 120/110），不做诊断 |

**如果 X 失败 → Y**：
- 如果用户给不出最近 7 天内的具体分心事件 → 停在步骤 1 只做四成因概念说明，不贴个人归因标签。
- 如果用户核心诉求是选排程、浅层封顶、收工仪式、练专注或工具取舍 → 分别转 `deepwork-depth-philosophy`、`deepwork-shallow-shutdown`、`deepwork-shutdown-ritual`、`deepwork-embrace-boredom` 或 `deepwork-craftsman-tools`。
- 如果成因解释与原书（R1–R11）对不上 → 回到 `sources/deep-work.txt` 与 [references/deepwork-why-rare.md](references/deepwork-why-rare.md) 核对，明确标注六步实操编排为补充设计。
- 如果右列“可动局部”经核查确实为零自主权 → 如实给出“岗位可能不支持深度”的判断与交换代价，去留由用户决定，不伪造能动性。
- 如果自责伴随持续情绪低落、失眠、耗竭或自伤念头 → 🛑 停止分析，只做陪伴与提醒，指向专业资源（12356；紧急 120/110）。

**边界规则**：

1. 不做品格评判：不自责，也不评价同事“懒/蠢”。
2. 成因 ≠ 免责：解释“为什么难”，同时保留一个可试动作或诚实的岗位判断（R2）。
3. 不鼓动对抗：分析用于自我调整与自愿试点，不用于向同事或公司发难。
4. 不替用户做职业决定：换岗、离职、转行只摆事实与代价。
5. 安全优先：持续低落、失眠、耗竭、自伤念头出现时，时间管理讨论让位于专业支持。

**自查清单**：
- [ ] 已基于至少 1 个最近 7 天具体事件定位主成因（而非抽象抱怨）
- [ ] 已完成自责复核，且未滑向“全是环境错所以躺平”
- [ ] 已区分“不可改结构”与“个人单方面可动局部”
- [ ] 已定出一个带日期、观察信号与回退条件的一周小实验（或诚实标注零自主权）
- [ ] 没有替用户做离职决定，也没有忽略情绪／睡眠危险信号

## 📖 练习手册

1. **7 天分心日志（每天 3 分钟）**：每次被明显打断，记一行：“时间｜谁/什么触发｜我当时在做什么｜我最像哪条成因（先写候选）｜实际后果”。周末数一数出现最多的是哪条成因，不急着解释全部。
2. **自责改写练习（10 分钟）**：写下最近三句“我不够自律/我不行”；每句改写成“不是品格问题；是 __ 机制在推，同时我能试 __”。检查后半句有没有滑成“所以我不必动”。
3. **一次单人边界试探（3–7 天）**：选一条你一直当作“必须”的假设（如“消息必须一小时内回”），做一个低风险试探：固定两个时段集中处理，其他时间关闭提醒。只记录实际后果：有人不满吗？项目受影响吗？你的产出如何？不拿它去要求同事。
4. **两张清单 + 一个小实验（30 分钟）**：在来源文件 A 表写“不可改 / 可动”，从可动列选一个成本最低的实验，写清日期、观察信号、回退条件；实验后才决定下一步，不在纸上直接推导“只能离职”。

## 🚫 反例黑名单（不要做的事）

1. **“你就是不够自律，别人怎么就能专注”**：把结构问题道德化只会制造羞耻；应先按四成因（R3–R9）还原机制，再找个人可动点。
2. **“全是公司的错，你躺平吧”**：把成因当宿命违背 R2；必须保留一个低风险实验或诚实的岗位适配判断。
3. **拿“度量黑洞／互联网崇拜”攻击同事和老板**：分析对象是机制而非人身，团队调整须从自愿试点起步。
4. **把“以忙碌代替生产力”当侮辱**：R7 明确指出这不一定不理性，应分析激励机制而非贬低同事人格。
5. **把“互联网崇拜”理解成“一切技术都该戒”或“度量黑洞＝数据无用”**：工具须按成本收益权衡（转 `deepwork-craftsman-tools`），可观察代理指标仍须记录。
6. **用优势论催用户“马上辞职／梭哈”**：R10/R11 是趋势判断而非冲动指令，职业去留必须交还用户。
7. **把深度工作硬套给高管、一线销售或值班岗**：即时响应可能是其职责核心，须先转 `deepwork-why-valuable` 核查窄例外资格。

## 灰色地带

- **岗位一半靠协作、一半靠深度**：按任务拆，不按整天贴标签。先找“当下最省事但可延后/可批量”的协作，把可延后的挪出深度时段；真必要的协作保留。
- **用户是管理者，想替团队改结构**：先从自己的可动点做示范，再邀请一支团队做自愿实验（类似 Perlow 的做法），不把分析变成命令。短期无权改变全公司时，如实说明。
- **岗位确实以即时响应为核心（值班、急诊、一线销售、高管）**：区分“职责要求的分心”与“自己加上的分心”；前者不硬推深度，后者可用 `deepwork-shallow-shutdown`/`deepwork-shutdown-ritual` 收回。例外资格用 `deepwork-why-valuable` 核。
- **确实零自主权、无任何个人可动点**：不要伪造“你可以选择不看消息”。如实给出“岗位可能不支持深度”的判断与交换代价，把去留决定交还用户，并指出可核实的下一步（谈资源、看岗位要求、评估机会成本）。
- **“我知道是结构问题，但还是动不了”**：检查是动作太大（缩到 10 分钟能启动）、卡在排程/收工（分别转对应 skill），还是已经耗竭/低落（🛑 STOP）。不把“动不了”直接归成又一条品格问题。
- **“我既觉得自己不自律，又觉得都是环境的错”**：两句可以同时成立：不是你的错，也不是你无事可做。用“机制解释 + 可动动作”两句一起收口，不选边。
