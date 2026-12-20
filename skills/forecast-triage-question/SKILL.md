---
name: forecast-triage-question
description: 分诊题目、把精力集中在努力最有回报的 Goldilocks 区（避开太易的 clocklike 题与不可解的 cloud-like 题），并为超出预测范围的未来制定「适应性与韧性」意外计划。当用户说「这事到底能不能预测」「要不要花力气估十年后的格局」「油价/汇率/大选值不值得估」「预测不了怎么准备」「黑天鹅决定历史还预测什么」时触发；不承诺预测黑天鹅或云状题、不做医疗/法律/投资担保。
input_schema:
  required: [candidate_questions, time_horizon, planning_goal]
  optional: [known_unpredictables, resource_constraints, attempt_budget]
output_schema:
  primary:
    triage_classification: string
    goldilocks_focus: string
    surprise_plan: string
  secondary: [stop_loss_list, probability_assumptions, hindsight_check]
---

# 分诊题目：只在 Goldilocks 区下功夫，并为不可预测做计划

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.4 Superforecasters / Ch.11 Are They Really So Super? / Appendix Ten Commandments #1）｜证据等级：firsthand（原书原话）/ inference（实操推演，须标注）｜速查表与工作纸：[references/forecast-triage-question.md](references/forecast-triage-question.md)

## 触发条件

**应该触发**：
- 用户面对一堆待估问题，不知先花力气估哪个，或问「这事到底能不能预测」。
- 用户打算预测明显超出可预测范围的议题（长期油价、汇率、十年后的行业格局或大选）。
- 用户问「既然未来预测不了，应急预案/长期战略该怎么准备」。
- 用户怀疑「我们是不是在浪费时间，硬猜一个根本猜不出的东西」。
- 用户抛出「黑天鹅决定历史，预测是不是白费」或「未来到底能不能预测」的二元对立疑问。

**不应触发**：
- 题目已确认值得估，需要从零费米拆解与找基准率 → 转 `forecast-fermi-baserate`。
- 单一命题还含糊、缺少截止日或判定口径 → 先转 `forecast-calibrate-claim`。
- 宏大不可评分问题要拆成一簇可评分的小题 → 转 `forecast-question-cluster`。
- 要给历史预测算 Brier 分、排座次 → 转 `forecast-keep-score`。
- 涉及就医、自伤、心理危机 → 放下分诊框架，转向专业支持资源。

## R：原文锚点

1. "IARPA was looking for questions in the Goldilocks zone of difficulty, neither so easy that any attentive reader of the New York Times could get them right nor so hard that no one on the planet could."（《Superforecasting》Ch.4, Superforecasters, p.88）
2. "IARPA has commissioned a fool's errand. What matters can't be forecast and what can be forecast doesn't matter."（《Superforecasting》Ch.11, Are They Really So Super?, p.238）
3. "History does sometimes jump. But it also crawls, and slow, incremental change can be profoundly important."（《Superforecasting》Ch.11, Are They Really So Super?, p.240）
4. "If you have to plan for a future beyond the forecasting horizon, plan for surprise. That means, as Danzig advises, planning for adaptability and resilience."（《Superforecasting》Ch.11, Are They Really So Super?, p.244）
5. "'Plans are useless,' Eisenhower said about preparing for battle, 'but planning is indispensable.'"（《Superforecasting》Ch.11, Are They Really So Super?, p.244）
6. "Focus on questions where your hard work is likely to pay off. Don't waste time either on easy 'clocklike' questions (where simple rules of thumb can get you close to the right answer) or on impenetrable 'cloud-like' questions (where even fancy statistical models can't beat the dart-throwing chimp). Concentrate on questions in the Goldilocks zone of difficulty, where effort pays off the most."（《Superforecasting》Appendix, Ten Commandments #1, p.277）
7. "Certain classes of outcomes have well-deserved reputations for being radically unpredictable (e.g., oil prices, currency markets)."（《Superforecasting》Appendix, Ten Commandments #1, p.278）
8. "we usually don't discover how unpredictable outcomes are until we have spun our wheels for a while trying to gain analytical traction."（《Superforecasting》Appendix, Ten Commandments #1, p.278）
9. "We could fail to try to predict the potentially predictable or we could waste our time trying to predict the unpredictable."（《Superforecasting》Appendix, Ten Commandments #1, p.278）

## I：核心解释

1. **分诊（Triage）是投入精力前的第一道闸门**：避开两端——太易的「钟表型（clocklike）」题（简单经验法则就够准）与不可穿透的「云状（cloud-like）」题（花哨模型也打不过扔飞镖的黑猩猩），把精力集中在努力回报最高的 Goldilocks 区（R1、R6）。
2. **分诊本身允许带停损的小步试错**：油价、汇率等类别素有高度不可预测之名（R7），但很多时候人必须先「空转一阵找分析抓手」才知道它不可预测（R8）；决策关键是先权衡「漏掉可预测的」与「浪费在不可预测的」哪种错代价更高（R9）。
3. **直面黑天鹅反驳而不走极端**：书里正面回应 Taleb 的挑战（R2）——坦承对极端黑天鹅的预测能力尚无证据，同时指出历史既会跳跃也会缓慢爬行（R3），且重大事件的后续影响往往可逐段预测。
4. **超出预测地平线，就转向「为意外做计划」**：面向五年以上的长期未来，不要幻想写出应验剧本，而要为适应性（adaptability）与韧性（resilience）做准备（R4、R5）。
5. **为意外设防有成本，取舍必须明说概率**：像东京值得花高价做抗震标准而少震穷地区未必划算，防什么、花多少钱本质上仍是概率 × 后果的显性取舍。

## A1：来源应用

- **三区分类与意外演练法**（完整三区对照表与分诊工作纸见 [references/forecast-triage-question.md](references/forecast-triage-question.md) §1~§2）：
  1. **事后聪明自检（1940→1952 测试）**：问自己「1940 年能否预见 1952 年总统是艾森豪威尔？」若觉得当年就该看出来，说明深陷事后偏见（hindsight bias）。
  2. **Danzig 两步意外演练（R4）**：面向超出预测范围的未来，先想象「现实迎面给你一记耳光」，写出 2 步应对；再想象「现实趁乱再踢你胫骨一脚」，再写 2 步应对。
  3. **时间收窄律**：EPJ 研究显示专家预测在 3~5 年外趋近随机；离节点越近，问题越可能从 cloud-like 收窄进 Goldilocks 区（如 2028 年大选不可估，临近 1 年则可列出核心候选人）。

## A2：典型触发场景

1. 「我在纠结要不要花大力气预测十年后这个行业的格局，值得吗？」（云状题止损 + 转意外计划）
2. 「手头有七八个待估问题，先做哪个、哪个纯属浪费时间？」（三区分诊）
3. 「有人号称能精准预测明年油价和汇率，我该不该信？」（R7 高不可预测类别 + 防单次运气）
4. 「既然黑天鹅和长期未来预测不了，我们怎么准备应急预案？」（Danzig 韧性计划）
5. 「别绕弯子，直接说未来到底能不能预测！」（破除全有全无假二分）

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 三区分诊（钟表/黄金/云状） | 候选问题清单 + 时间跨度 | 三类归属表 + 每题归类理由 + 试错停损预算 |
| 2 黄金区排序、云状区止损 | 分类结果 + 资源约束 | Goldilocks 优先投入清单 + cloud-like 止损清单 |
| 3 范围之外做「意外计划」 | 超出预测范围的目标/威胁 | Danzig 两步韧性应对方案（一记耳光 + 再补一脚） |
| 4 显性化防灾概率与成本取舍 | 资源约束 + 意外清单 | 明说概率假设与资源配比表（防什么、不防什么、为何） |

1. **三区分诊（钟表 / 黄金 / 云状）**　输入：`candidate_questions`、`time_horizon` → 输出：`triage_classification`。
   - 对照 [references/forecast-triage-question.md](references/forecast-triage-question.md) §1 将每道题分入三区：① clocklike（简单规则即可，如明天日出或极高/极低概率常态）；② Goldilocks（难度适中、分析能显著提准，对照 R1、R6）；③ cloud-like（长期油价/汇率/五年外格局，对照 R7）。
   - 🔴 **CHECKPOINT**：某道题一时分不清是 Goldilocks 还是 cloud-like → 停下并设定明确试错停损预算（`attempt_budget`，如最多查 2 小时资料，对照 R8）；同时先问「漏掉可预测的 vs 浪费在不可预测的，哪种错代价更高」（R9）。
2. **黄金区排序、云状区止损**　输入：步骤 1 分类结果 + `known_unpredictables` → 输出：`goldilocks_focus` + `stop_loss_list`。
   - 留在 Goldilocks 区的题，按决策影响排序，准备转 `forecast-fermi-baserate` 估算；落入 cloud-like 的题写入止损清单，明确「不再加码预测」，若其中藏着近期可判子事件则拆出转 `forecast-question-cluster`。
   - 🔴 **CHECKPOINT**：用户坚称某个明显 cloud-like 题「这次一定能猜中」或拿某人猜对一次油价当证据 → 停下并纠偏：单次命中可以是随机运气（扔飞镖的黑猩猩也会偶尔正中），5 年外精度趋近随机，强制转入步骤 3「为意外计划」。
3. **范围之外做「意外计划」**　输入：`planning_goal` + 止损清单中的长期不确定性 → 输出：`surprise_plan`。
   - 用 Danzig 两步法（对照 R4）：写出「现实给你一记耳光」的 2 条应对，再写「现实再踢你一脚」的 2 条应对，重点打造冗余、灵活切换与止损线。
   - 🛑 **STOP**：用户把意外计划写成一份「押注单一具体未来」的死剧本 → 停下并引用 R5（「计划无用，但做计划不可或缺」），把死剧本改回「状态触发式应变选项」。
4. **显性化防灾概率与成本取舍**　输入：`resource_constraints` + 步骤 3 意外清单 → 输出：`probability_assumptions` + `hindsight_check`（填写 [references/forecast-triage-question.md](references/forecast-triage-question.md) §3 工作纸）。
   - 拒绝不计成本全面设防：对照「东京抗震 vs 少震穷地区」，为每类意外显性写出粗略概率与潜在损失，决定哪些值得花钱防、哪些主动承险；若纯属猜测则明标「这是粗猜」，守住「知道自己不知道」的底线。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 在钟表题上过度建模 | 花三天搭复杂模型估一件用常识就能定 98% 的事 | 🛑 停在步骤 1；引用 R6，用简单经验法则收口，省下精力 |
| 在云状题上死磕加码 | 执意精准预测 10 年后汇率、油价或大选结果 | 🛑 停在步骤 2；引用 R7、R8 触发停损预算，转步骤 3 做韧性计划 |
| 拿单次命中证明能预测黑天鹅 | 「某专家猜中了上次崩盘，说明他能预见黑天鹅」 | 🛑 指出随机也会命中且原书坦承对黑天鹅无预测实证（R2），要看大批 Brier 分（转 `forecast-keep-score`） |
| 事后聪明审判当年 | 「这危机十年前就明摆着，当年怎么没人看出来」 | 🛑 跑 1940→1952 事后聪明测试，剥离已知结果带来的记忆扭曲 |
| 把意外计划做成死剧本 | 写出一份详细预测 2035 年唯一场景的战略书 | 🛑 停在步骤 3；引用 R4、R5 改写成适应性与多场景应急触发器 |
| 不计成本全面设防 | 「万一发生呢？所有小概率风险统统按最高标准防」 | 🛑 停在步骤 4；强制列出概率假设与预算约束，按「概率 × 后果」做取舍 |

**如果 X 失败 → Y**：
- 如果题目已确认落在 Goldilocks 区、需要动手估概率 → 退出分诊，分流至 `forecast-fermi-baserate`。
- 如果用户想把不可预测的大问题拆成近期可跟踪的小问题簇 → 分流至 `forecast-question-cluster`。
- 如果用户要求「给个干脆答案，未来到底能不能预测」→ 拒绝全有全无假二分，分清可预测的 Goldilocks 区与须韧性应对的云状区（R3、R4、R6）。
- 如果引文核验发现与 `sources/superforecasting.txt` 不一致 → 按原书逐字更正或删除，严禁凭记忆编造。
- 如果议题涉及就医、自伤、心理危机 → 触发安全分流，停止分诊框架，转向专业支持。

**边界规则**：
1. 分诊是情境判断而非死公式，先比较漏报与浪费精力哪种错代价更高（R9）。
2. 不承诺预测 cloud-like 问题或极端黑天鹅，也不把单次随机命中包装成预测能力。
3. 「为意外做计划」是打造适应性与韧性，不是伪装成精准预言（R4、R5）。
4. 不提供投资、医疗、法律方面的专业结论或收益保证。

**自查清单**：
- [ ] 已将候选问题分入 clocklike / Goldilocks / cloud-like 三类并写明理由？
- [ ] 对边界不清的题设好了试错停损预算，未在云状题上无止境空转？
- [ ] 对超出预测范围的长期风险，产出的是「两步意外应对」而非固化未来剧本？
- [ ] 已把「防哪些意外、花多少成本」落成明说的概率与代价取舍？
- [ ] 已排查事后聪明偏见，并坦承了「知道自己不知道」的边界？

## 📖 练习手册

1. **十题分诊练习**：列出你近期最关心的 10 个工作或投资问题，逐一归入 clocklike / Goldilocks / cloud-like，并给所有 cloud-like 题写下止损理由（对照 R6）。
2. **1940→1952 事后聪明测试**：挑一件你觉得「当年就该看出来」的历史转折，查证当年主流信息，检验自己是否中了事后偏见。
3. **Danzig 两步意外演练**：针对你负责的核心业务，写出「现实迎面给一记耳光（如核心客户突然流失）」和「再补一脚（如同期关键成员离职）」各自的 2 步应对（对照 R4）。
4. **防灾成本取舍表**：列出 3 类低概率高冲击风险，写下你的粗估概率、设防成本与最终取舍（防 / 部分防 / 承险）。

## 🚫 反例黑名单（不要做的事）

1. **在明显 cloud-like 题上反复加码投入**：不设停损预算硬猜长期油价、汇率或十年格局（R6、R7）。
2. **用单次猜中封神、或拿单次失手否定预测价值**：混淆随机运气与长期校准能力。
3. **用今天的已知结果嘲笑当年的判断**：放任事后聪明偏见污染复盘。
4. **把「为意外计划」写成一份押注单一未来的僵化文本**：违背 R4、R5 的适应性原则。
5. **不计成本地为一切极小概率意外设防**：拒绝显性化概率假设，导致资源枯竭。
6. **宣称超级预测方法能够精准预言极端黑天鹅**：原书明确坦承对此并无实证证据（R2）。

## 灰色地带

- **分不清某题属于 Goldilocks 还是 cloud-like**：允许按 R8 先投入有限停损预算（`attempt_budget`）做试探性分析；预算用完仍找不到任何分析抓手，果断归入 cloud-like 止损。
- **整体不可预测类别里的局部可预测子题**：例如「明年油价均价」属 cloud-like（R7），但「下月 OPEC 会议是否宣布减产」可能落在 Goldilocks 区；先拆开再分诊，不因整体难而一刀切放弃。
- **某类意外到底该不该花钱设防**：没有放之四海而皆准的标准，完全取决于本地风险基准率与资源约束（如东京抗震 vs 少震地区），关键是把隐含的概率假设摊开明说。
- **黑天鹅式博弈 vs 稳定预测提准**：原书区分「博少数暴利的风投/黑天鹅策略」与「靠稳定提准赢过对手的策略」——两者适用处境不同、不分高下；组织层面如何兼顾「看得清时预测、看不清时投韧性」，可衔接 `forecast-leader-culture`。
