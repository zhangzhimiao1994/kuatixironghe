---
name: psychological-traps
description: 决策心理陷阱检测与纠偏（Smart Choices Ch 10）。用户正在做现实取舍，且话里出现沉没成本、首个报价、只找支持证据、措辞极端、被近期新闻或典型案例带走、忽略基础概率等信号，或主动问“我是不是有偏差/哪里不对劲”时使用。先用最可疑的一个陷阱给出原话证据、反证问题与一步校正；只在两项互相干扰时展开第二项。纯事实查询、无现实决策、无信号、仅做概念解释时不使用。
trigger_keywords: [心理陷阱, 认知偏差, 决策偏差, 锚定, 沉没成本, 确认偏差, 框架效应, 过度自信, 可回忆性, 基础概率, 我觉得不对劲, 我是不是, 有没有陷阱, 判断偏差, 投资陷阱]
not_trigger: [纯事实查询, 不需要做决策, 用户没有表达怀疑或不确定, 仅要求解释概念]
related_skills:
  - ../proact-framework/SKILL.md  # 需要完整比较时回 PrOACT
  - ../problem-definition/SKILL.md  # 问题定义被锚定或框架污染时
  - ../risk-profiles/SKILL.md  # 过度自信或可回忆性扭曲风险判断时
  - ../even-swaps/SKILL.md  # 需要把价值冲突换成具体价码时
input_schema:
  required:
    - 用户正在做的一个现实决定
    - 用户原话中出现的一个怀疑信号或陷阱模式
  optional:
    - 用户的首选方案及其理由
    - 相关数字、概率、时间线或已投入成本
output_schema:
  primary:
    - 最可疑陷阱 + 用户原话证据 + 反证测试结果
  secondary:
    - 一步校正与一条可勾选下一步
    - 是否需转 proact-framework / problem-definition / risk-profiles 的路由
---

# 决策心理陷阱（Psychological Traps）

**来源**：Hammond, Keeney & Raiffa, *Smart Choices* (1999), Ch 10 ｜ **配套**：[references/psychological-traps.md](references/psychological-traps.md)

R 节 12 条为英文原文直引；按英文归一化规则回核 `sources/smart-choices.txt`（Ch 10，第 359~407 行）。

## 触发条件

**应该触发**：
- 用户正在做一个现实取舍，话里直接出现陷阱信号：“已经投了两百万，不想放弃”“原价多少、现在多少”“改了怕更差”“我问过的人都支持”“成功率 90%”“我 95% 确定”“最近新闻说”“我这种背景的人通常……”。
- 用户说“总觉得这个决定哪里不对劲，但又说不出为什么”“我是不是被什么带偏了”“帮我查查有没有陷阱”。
- 用户做完一轮比较仍被同一个理由拉回去（如反复提已投入成本、首个报价或某个戏剧性案例）。
- 用户想检验自己或他人的估计、预测、风险评估是否被偏差扭曲。

**不应触发**：
- 纯事实查询、计算题、概念解释：“锚定效应是什么”“地球到月球多远”。
- 没有现实决策，也没有偏差信号；或只是轻松的小选择（“今晚吃什么，我一点都不纠结”）。
- 用户明确只要方案比较 → 转 `proact-framework`，不做心理扫描。
- 用户只是想被安慰、被认同，并未提出怀疑信号。
- 处于急性危机、成瘾、创伤或自伤风险中 → 先按 B 节安全分流处理，不做偏差扫描。

## R：原文锚点

1. "The best protection against these traps is awareness."（Ch 10, Psychological Traps）
2. "Anchors influence the decisions of everyone—doctors, lawyers, managers, homeowners, students."（Ch 10, Psychological Traps）
3. "First of all, remember that, in any given decision, maintaining the status quo may indeed be the best choice—but you don’t want to choose it just because it is the status quo."（Ch 10, Psychological Traps）
4. "We know, rationally, that sunk costs are irrelevant to the present decision, but nevertheless they prey on our psyche, leading us to make wrong-headed decisions."（Ch 10, Psychological Traps）
5. "For all decisions with a history, you will need to make a conscious effort to set aside any sunk costs—whether psychological or economic—that will muddy your thinking about the choice at hand."（Ch 10, Psychological Traps）
6. "This trap leads us to seek out information that supports our existing instinct or point of view while avoiding information that contradicts it."（Ch 10, Psychological Traps）
7. "The confirming-evidence trap not only affects where we go to collect evidence, but also how we interpret the evidence we do receive, leading us to give too much weight to supporting information and too little to conflicting information."（Ch 10, Psychological Traps）
8. "Don’t automatically accept the initial frame, whether it was formulated by you or by someone else."（Ch 10, Psychological Traps）
9. "When you make an initial estimate about a variable, you naturally focus on midrange possibilities."（Ch 10, Psychological Traps）
10. "Because human beings infer the chances of events from experience, from what we can remember, we can be overly influenced by dramatic events—those that leave a strong impression on our memory."（Ch 10, Psychological Traps）
11. "Don’t ignore relevant data; make a point of considering base rates explicitly in your assessment."（Ch 10, Psychological Traps）
12. "Even if you can’t eradicate the distortions ingrained in the way your mind works, you can build tests and disciplines into your decision-making process that can uncover and counter errors in thinking before they become errors in judgment."（Ch 10, Psychological Traps）

## I：核心解释

心理陷阱不是“蠢”，而是平时有用的认知捷径在特定情境下系统失灵。高风险区：不确定性高、数据有限、情感或利益卷入深。三条核心原则：

1. **知道不等于免疫**（R1、R12）：光说“这是锚定”不改变判断；必须把反证测试和执行纪律写进决策过程。
2. **只查相关项**：逐条扫八个陷阱本身会变成“过度分析陷阱”。从用户原话的信号入手，先查最可疑的 1 个；只有证据不足或两项互相干扰时才展开第二项。
3. **把它当假设，不当诊断**：说“这听起来像沉没成本，我们来试一个问题”，不说“你就是被沉没成本控制了”。用户否认时，不把否认当证据；用测试结果说话。

| 陷阱 | 机制（对应 R） | 偏移方向 |
|---|---|---|
| 锚定 Anchoring | 最初看到的数字、报价、印象成为后续估计起点（R2） | 估计被拉向起点 |
| 现状偏差 Status Quo | 把“不改变”当默认，放大改变成本（R3） | 过度维持现状 |
| 沉没成本 Sunk Cost | 用已收不回的投入为继续投入辩护（R4、R5） | 越陷越深 |
| 确认偏差 Confirming Evidence | 选择性找并放大支持自己倾向的证据（R6、R7） | 只看见一面 |
| 框架效应 Framing | 收益/损失或不同参照点表述导致偏好翻转（R8） | 被措辞牵着走 |
| 过度自信 Overconfidence | 估计区间过窄，锚定中间范围低估极端（R9） | 对判断太笃定 |
| 可回忆性 Recallability | 生动、近期、戏剧性记忆替代真实概率（R10） | 高估罕见事件 |
| 基础概率忽略 Base Rate | 只看个案特征，忽略类别总体基数（R11） | 忽略分母 |

## A1：来源应用

- **锚定（R2）**：车商先报标价，后续还价全围着这个数转；矫正：先独立形成估计，从高低两端起估。
- **现状偏差（R3）**：继承 100 股自己本来不会买的蓝筹股却不卖；矫正：问“如果现状不是默认，还会主动走向它吗？”
- **沉没成本（R4、R5）**：八年旧车大修仍不断投钱、银行对坏账追加贷款；矫正：剔除历史投入，只算未来账，让未参与前期的人复核。
- **确认偏差（R6、R7）**：想卖股就只问刚卖出的朋友；矫正：主动列最强三条反方理由，找最可能不同意的人。
- **框架效应（R8）**：新泽西与宾州保险默认不同导致参保率 80% 对 25%；矫正：用绝对数与收益/损失双框架重述。
- **过度自信（R9）**：98% 置信区间实际有 20%~30% 落出区间外；矫正：先想极端值，列 3 种出错情景。
- **可回忆性（R10）**：空难因媒体曝光被严重高估；矫正：查统计基数，无统计则拆成部件逐项估。
- **基础概率（R11）**：男推销员人数约为男图书管理员的 100 倍，只看“性格内向”就忽略 1% 基数；矫正：先写基础率再纳个案。

## A2：典型触发场景

- “这个项目我已经投进去两百万了，实在不想放弃。” → 沉没成本（R4、R5）。
- “原价 999，现在 499，是不是很划算？” → 锚定（R2）。
- “我问了几个朋友，他们都支持我选这个。” → 确认偏差（R6、R7）。
- “成功率高 90%，失败也就 10% 而已。” → 框架效应（R8）。
- “我确定不会低于这个数 / 我 95% 能成。” → 过度自信（R9）。
- “最近新闻都在说这个风险 / 我朋友刚遇到一次。” → 可回忆性（R10）。
- “我们这类背景的人，一般都……” → 基础概率忽略（R11）。
- “我总觉得哪里不对劲，但说不出为什么。” → 从上下文抓最可疑 1~2 个信号直接测试。

## E：执行步骤

> 默认首轮交付：直接给出最可疑陷阱、原话证据、反证测试与一步校正；配套单次扫描工作纸与原书行号索引见 [references/psychological-traps.md](references/psychological-traps.md)。

1. **初步分诊与抓原话信号（对应 R1、R12）**　输入：用户的现实决定 + 原话表述 → 输出：一句话决定重述 + 最可疑陷阱（必要时并列第二候选）+ 逐字原话证据。
   - 🔴 **CHECKPOINT 1（入口分诊判据）**：确认同时满足“有现实决策 + 有偏差信号或主动求查偏差”。若无现实决策或用户明确只要方案对比且无信号 → 停止陷阱扫描，转 `proact-framework`；有明确信号时直接进入，不问“要不要帮你查心理”。
2. **命名假设并区分合理谨慎（对应 R3、R5）**　输入：原话信号 → 输出：候选陷阱名（用“听起来更像……”假设口径，绝不贴诊断标签）+ 证据强度（高/中/低）+ 一句边界说明（区分真实约束与心理默认）。
   - 若原话与八类机制均不匹配 → 停止扫描，退回 `proact-framework` 或 `problem-definition`。
3. **执行单点反证测试（对应 R2、R4、R6~R11）**　输入：候选陷阱假设 + 现有事实 → 输出：从下表取出的 1 个专属反证问题 + 基于现有事实的测试结果（或一行即可答出的问题）。

| 陷阱 | 反证问题 / 测试 | 一步校正 |
|---|---|---|
| 锚定（R2） | “没有这个起点数，你独立估的值是多少？” | 先独立估；从高低两端起估；换独立来源 |
| 现状偏差（R3） | “如果现状不是默认选项，你还会主动选它吗？” | 把现状列为主动方案，重算切换成本与收益 |
| 沉没成本（R4、R5） | “如果今天从零开始，还会投这笔未来的钱吗？” | 只列未来成本与未来收益；交由未参与前期的人复核 |
| 确认偏差（R6、R7） | “反对你首选方案的最强三条理由是什么？” | 自己列 3 条反证；找最可能反对的人；禁用引导问句 |
| 框架效应（R8） | “换成绝对数和相反框架，答案会变吗？” | 中性重述：收益/损失、相对/绝对各写一遍 |
| 过度自信（R9） | “什么会让它跌破下限？过去类似估计准吗？” | 先想极端值；列 3 种出错情景；挑战专家高低值 |
| 可回忆性（R10） | “统计基数是多少？没看到这条新闻还会这么想吗？” | 查统计；无统计则拆成部件逐步估 |
| 基础概率（R11） | “这个类别的总数多大？分清 P(特征\|类别) 与 P(类别\|特征) 了吗？” | 先写类别基础率，再纳入个案信息 |

   - 🔴 **CHECKPOINT 2（单点测试判据）**：一次只做一个测试，追问最多 1 个会改变校正方式的问题；无数据时用基础率/区间并标「不明」，绝不编造统计概率。
4. **落地一步校正并检视独立理由（对应 R5、R12）**　输入：反证测试结果 → 输出：修正后的比较/估计 + 明确标出“哪条理由经测试后变弱、哪条理由依然独立成立”。
   - 若 ≥3 个陷阱叠加 → 按「沉没成本 → 确认偏差 → 过度自信 → 其他」只处理前 2 个，防分析瘫痪。
   - 🛑 **STOP（尊重自主权）**：若校正后用户的理由仍独立成立，或用户明确选择原方案且给出独立于陷阱的理由 → 尊重选择并停止扫描，绝不把“不同意”当“还在陷阱里”。
5. **收口、路由与安全分流（对应 R1、R12）**　输入：校正结果 + 用户回应 → 输出：2~4 句结论（更像/不像 + 依据）+ 一件可勾选校正动作 + 必要时的转交路由（完整比较转 `proact-framework`；问题被锚定污染转 `problem-definition`；概率区间失真转 `risk-profiles`）。
   - 🛑 **STOP（心理危机边界）**：若出现自伤、成瘾、创伤或急性心理痛苦信号 → 立刻停止偏差扫描，优先陪伴与确认安全，转介合格心理/医疗专业人士，不做诊断。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 无任何陷阱对得上（R12） | 用户原话与八类机制均无实证匹配 | 停止扫描，直接回答原问题或转 `proact-framework`；若问题本身可疑转 `problem-definition` |
| 用户否认或强烈抗拒 | “不是！我一个都没中，别给我贴标签” | 不争辩、不把否认当“中招证据”；标为「待验证」，交由一位未参与前期的独立第三方复核，或改走 `problem-definition` |
| 越扫越纠结或三陷阱叠加 | 反复追问“还有没有别的偏差”，陷入反刍 | 强制收窄：按「沉没成本→确认偏差→过度自信」只留前 2 个校正动作，关掉其余，转 `consequences-table` 用事实破模糊 |
| 知道有陷阱但仍选原方案（R3） | 听完测试后说“道理懂，我还是选原来” | 追问“去掉与陷阱有关的理由后，还剩什么？”有独立理由则尊重收手；没有则用 `consequences-table` 重比 |
| 把合理谨慎误判成偏差 | 用户现金流只够三个月不敢动，被错贴“现状偏差” | 先剥离现实硬约束与心理默认，不贴标签；真实下行风险转 `risk-profiles` 处理 |
| 风险估计类偏差导致数据缺失（R9~R11） | 过度自信或可回忆性扭曲概率，且无统计数据 | 用基础率、极端值与区间替换生动记忆，标「不明」不编数字；需要完整分布时转 `risk-profiles` |

**如果 X 失败 → Y**：
- **如果用户缺统计数据或历史频率 →** 不编造“研究表明/统计显示”，改用类别基础率、事件拆部件估计或「高/中/低」区间并标「不明」（R10、R11）。
- **如果用户越界要求借“纠偏”替其拍板 →** 拒绝代做决定，只呈现剔除陷阱后的事实账与独立理由，拍板权保留给用户（R12）。
- **如果用户偏题（只要方案比较且无偏差信号 / 仅问概念定义） →** 方案比较直接转 `proact-framework`；概念定义直接简答，不强跑扫描。
- **如果引文或原书案例回核未命中 →** 回查 [references/psychological-traps.md](references/psychological-traps.md) 与 `sources/smart-choices.txt`（Ch 10），修正或删去。
- **如果出现自伤、成瘾、创伤或急性心理痛苦 →** 触发 🛑 STOP，立刻终止偏差分析，优先安全陪伴并转介合格专业援助。

**自查清单**：
- [ ] 首轮回复已给最可疑陷阱、原话证据、单点反证问题与一步校正？
- [ ] 只查信号命中的 1 个（最多 2 个），没有逐条盘问全部八个陷阱？
- [ ] 全程用“听起来更像”假设口径，未贴人格标签、未把否认当证据？
- [ ] 已区分真实约束/合理谨慎与心理偏差，未编造统计概率？
- [ ] 校正后尊重用户独立理由，结尾有一件可勾选动作？

## 📖 练习手册

1. **信号→测试演练**：拿最近一个真实决定，摘两句原话（如“已经投了这么多”），标出候选陷阱并执行一次对应反证测试（R4、R12）。
2. **框架翻转**：把同一选择分别写成“成功率/失败率”“绝对数/相对数”“当前余额/相对变化”，观察偏好是否翻转（R8）。
3. **沉没成本未来账**：左边列已投入且收不回的时间与钱，右边只列从今天起的未来成本与未来收益，回答“从零开始还会进入吗？”（R5）。
4. **区间校准**：对 5 个可验证的量各写一个 80% 置信区间，事后数有几个落在区间外，观察过度自信程度（R9）。

## 🚫 反例黑名单（不要做的事）

1. **一上来定性贴标签**：“你就是沉没成本偏差”会把假设变诊断并引发防御；必须说“这听起来像……，我们来试一个问题”。
2. **每个决定都逐条扫八个陷阱**：制造过度分析陷阱让人更乱；只查信号命中的 1 个，必要时才展开第 2 个。
3. **使用引导性反问**：“你是不是只在找支持证据？”几乎必然得到顺从或抵触；应直接列原话证据并用“最强反方三条”测试（R6）。
4. **把合理谨慎或长期承诺一概打成偏差**：混淆现实硬约束与心理默认会伤害判断；真风险必须交由 `risk-profiles` 评估（R3）。
5. **只科普陷阱名字不给测试与动作**：知道不等于免疫（R1、R12），必须落到一个具体反证问题和一步校正。
6. **把用户的否认当成“中招证据”**：不可证伪且破坏信任；应标「待验证」，交由独立第三方复核或后续事实检验。
7. **用“你要理性”空话收尾或借纠偏替用户拍板**：前者无可执行性，后者越权；应给校正后的对比与一件今天可勾选动作。

## 灰色地带

- **直觉 vs 偏差**：熟悉领域、高频反馈下的直觉往往是有效模式识别，并非每个直觉都是陷阱；仅在原话出现明确信号时测试。
- **谨慎 vs 现状偏差**：算清真实切换成本后的按兵不动是合理谨慎，只因懒得动或默认不改才是现状偏差（R3）。
- **坚持 vs 沉没成本**：对长期目标的承诺可以成立，分水岭在于是否存在独立于已投入成本的未来理由（R5）。
- **怀疑 vs 否认**：情绪反应强烈既可能是真没中，也可能是被戳中；不靠语气断案，靠独立证据与反证测试结果。
- **自我反思 vs 自我攻击**：发现偏差是为了修正当下决定，不是证明自己不够理性；陷入自我反刍时立刻收窄到 1~2 个动作。

## 相关 Skills

- `proact-framework` — 陷阱校正后需要完整多方案比较时转入
- `problem-definition` — 问题本身被首个框架或锚定污染时转入
- `consequences-table` — 需要重新摆事实、目标与方案时转入
- `even-swaps` — 价值冲突需要具体换价时转入
- `risk-profiles` — 过度自信或可回忆性扭曲概率与下行判断时转入
