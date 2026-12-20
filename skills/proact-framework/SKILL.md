---
name: proact-framework
description: Smart Choices 的 PrOACT 决策总览。用户正在两个及以上方案之间取舍、或对重要决定反复纠结时使用；先给一版基于现有信息的比较与暂定结论，再补关键缺口。触发词：选哪个、二选一、换不换、纠结、做不出决定、帮我分析这个决定、多个方案怎么比。纯事实查询、只有一个方案且只问“要不要做”、已有定论只求认同时不使用。
source_book: Smart Choices (Hammond, Keeney & Raiffa, 1999)
source_chapter: Ch 1 Making Smart Choices
input_schema:
  required:
    - 一个正在面对的取舍（两个及以上方向，或已有方案待比较）
    - 用户原话中的约束、在意的点与已知数字
  optional:
    - 截止时间与可接受的下行风险
    - 可用的数据来源或可做的验证
output_schema:
  primary:
    - 一页式比较：问题重述、目标、备选、后果表、关键权衡与暂定结论
  secondary:
    - 最大未知与一条可核实的下一步
    - 需要时的转交（problem-definition / consequences-table / even-swaps / risk-profiles / psychological-traps）
---

# PrOACT 决策框架

**来源**：Hammond, Keeney & Raiffa, *Smart Choices* (1999), Ch 1~9 ｜ **配套**：[references/proact-framework.md](references/proact-framework.md)

R 节 12 条为英文原文直引；按英文归一化规则回核 `sources/smart-choices.txt`，并落在所标章节内。

## 触发条件

**应该触发**：
- 用户在两个及以上方案间取舍：“两个 offer 选哪个”“A 城还是 B 城”“买哪个盘”“供应商选哪家”“要不要换工作（有留下的现实路径）”。
- 用户说“纠结”“做不出决定”“帮我分析这个决定”“帮我拆开想想”，且缺少的是比较结构或关键信息。
- 用户已有一组方案，但目标冲突、数据散乱、反复改主意，想看清代价后再定。
- 用户做完心理陷阱检查后，仍要用清晰比较来选。
- 用户要一个可向他人解释的选择依据（团队、家庭、上级）。

**不应触发**：
- 纯事实查询、定义查询、计算题；或只是要求解释 PrOACT 这个概念。
- 只有一个行动方案、没有另一条现实路径，只问“要不要做/风险大不大” → 转 `risk-profiles`。
- 已有明确决定，只想被认同或只想发泄情绪 → 不做劝说式分析；若其主动问“为什么总觉得不对” → 转 `psychological-traps`。
- 紧急安全事件、急性医疗问题、需要专业判断的危机 → 先处理现实紧迫性，见 B 节。
- 低风险、高频率的小选择（今天吃什么），用户也没有要求分析。

## R：原文锚点

1. "The only way to really raise your odds of making a good decision is to learn to use a good decision-making process—one that gets you to the best solution with a minimal loss of time, energy, money, and composure."（Ch 1, Making Smart Choices）
2. "The essence of the PrOACT approach is to divide and conquer. To resolve a complex decision situation, you break it into these elements and think systematically about each one, focusing on those that are key to your particular situation."（Ch 1, Making Smart Choices）
3. "It requires only as much information and analysis as is necessary to resolve a particular dilemma."（Ch 1, Making Smart Choices）
4. "The way you state your problem frames your decision."（Ch 2, Problem）
5. "Posing the right problem drives everything else."（Ch 2, Problem）
6. "They form the basis for evaluating the alternatives open to you."（Ch 3, Objectives）
7. "First, you can never choose an alternative you haven’t considered."（Ch 4, Alternatives）
8. "Second, no matter how many alternatives you have, your chosen alternative can be no better than the best of the lot."（Ch 4, Alternatives）
9. "The trick is to describe the consequences with enough precision to make a smart choice, but not to go into unnecessary and exhausting detail."（Ch 5, Consequences）
10. "The even swap method provides a way to adjust the consequences of different alternatives in order to render them equivalent in terms of a given objective."（Ch 6, Tradeoffs）
11. "Decisions under uncertainty should be judged by the quality of the decision making, not by the quality of the consequences."（Ch 7, Uncertainty）
12. "The basic principle is this: the more desirable the better consequences of a risk profile relative to the poorer consequences, the more willing you will be to take the risks necessary to get them."（Ch 8, Risk Tolerance）

## I：核心解释

PrOACT 不是八个必填表格，而是八个可调用的提问角度。先解决决定质量，再谈结果好坏（R1、R11）：好过程提高胜率，不保证这一次运气站在你这边。

| 要素 | 要回答的问题 | 何时用 |
|---|---|---|
| Problem（R4、R5） | 真正要决定的是什么？触发是什么？范围是否过窄？ | 用户一上来就在两个选项间打转，或问题本身像被强加的 |
| Objectives（R6） | 我在乎什么？哪些是底线，哪些可交换？ | 所有决策；先从用户原话里提，不替他发明目标 |
| Alternatives（R7、R8） | 还能做什么？现状是不是一个主动选项？ | 方案少于 2 个，或用户被困在“只有这两个” |
| Consequences（R9） | 每个方案在每个目标上会怎样？ | 有事实/数字可摆时；用同一尺度，允许文字与范围 |
| Tradeoffs（R10） | 哪些目标是真冲突？多拿一样，愿意拿什么换？ | 排除明显劣项后仍有多个方案 |
| Uncertainty（R11） | 哪些结果不确定？最好/最坏/最可能是什么？ | 未来变量会改变排序时 |
| Risk Tolerance（R12） | 最差结果我能不能承受？愿意承受吗？ | 有显著下行风险时 |
| Linked Decisions | 今天的选择会怎样改变明天的选项？ | 后续还有重要决定，或可先拿信息再定 |

三条使用原则：
1. **分而治之，但只攻关键**（R2、R3）：大多数决策只有一两个难点；其余元素快速扫过即可。分析深度随 stakes 调整，不把简单决定做成仪式。
2. **首轮先给可用的东西**：用用户的话重述取舍，给暂定目标与暂定比较，标出最值得核实的一项。确认是为了修正，不是开始分析的门票。
3. **结构归你，价值归用户**：明说“按你给的标准，A 在收入和通勤上占优；代价是多付多少”，不替他规定“什么算值得”。定性价值（尊严、陪伴、家庭）保留为文字或二选一，不强行折成钱。

## A1：来源应用

- **Ch 1 Bill 卖公司**：Bill 一开始只想到“把股份卖给合伙人，$400,000”。把问题与目标说清（想要户外生活、智力挑战、降低压力，也在意对合伙人的忠诚）后，才出现“找其他买家、分期付款、两人一起卖”等方案（R4、R7）。
- **Ch 2 租公寓**：看似“选哪套公寓”，把问题放宽后出现租整栋房子、短租带家具、找室友、买房、甚至不搬这座城（R4、R5）。
- **Ch 3 纽约工作机会**：高薪 offer 很诱人；把家庭生活质量、职业发展、对公司的贡献一并列出后，判断会变（R6）。
- **Ch 4~6 方案与权衡**：没见过的好方案选不到；最终选择不会优于候选里最好的那个（R7、R8）。用后果表找支配项（R9），再用 even swap 一行行交换目标（R10）。
- **Ch 7~8 不确定与风险**：先写风险画像（可能结果、概率、后果），再单独看自己愿意承担多少风险（R11、R12）；两者分开，避免用“我乐观/我保守”替代概率判断。
- **Ch 9~11 联动决策、陷阱与实践**：联动决策先解近期问题并同步收集改善后续决定的信息；心理陷阱让每一步失真 → 转 `psychological-traps`；作者在 Ch 11 指出应从重要但非最危急的决定开始练习。

## A2：典型触发场景

- “两个 offer，一个钱多但加班，一个钱少但能陪家人，我不知道怎么选。”
- “我在考虑换城市，A 城收入高，B 城离家近，各有各的好。”
- “两个楼盘都看了，首付和月供不一样，怕买完后悔。”
- “这个项目做了两年，要不要继续投？”（先查沉没成本，再比较未来方案）
- “方案已经定了，A 和 B 帮我比较一下，最好给个结论。”
- “老板让我定供应商，指标好几个，互相打架。”
- “你直接告诉我选哪个，别让我列什么在乎的东西。”

## E：执行步骤

> 默认首轮交付：先用用户原话给一版完整比较与暂定结论，再补会改变排序的 1~2 个关键缺口；配套填表模板与行号索引见 [references/proact-framework.md](references/proact-framework.md)。

1. **框定取舍与问题重述（对应 R4、R5）**　输入：用户原话中的选项、触发源、期限、硬约束 → 输出：一句话决策重述 + 1 条待确认假设（若范围过窄，附一个更宽的问法）。
   - 若用户根本说不清在选什么，先给暂定重述，再转 `problem-definition`。
2. **提炼根本目标（对应 R6）**　输入：用户在意的点、不想失去的底线与已知数字 → 输出：2~4 条根本目标清单，逐条标注「硬约束 / 可交换」。
   - 先从用户原话里提，不替他发明目标；目标模糊时只问一次“你最不想失去什么”，仍模糊则用暂定目标并标注。
3. **盘点真实方案（对应 R7、R8）**　输入：已有选项、现实现状与可获取的信息路径 → 输出：2~4 个有名字的方案（若真实可行，补入「维持现状」或「先拿信息再定」）。
   - 只有一个方案且只问“要不要做” → 转 `risk-profiles`；选项超过 6 个时先合并同类项。
4. **构建后果表并排支配项（对应 R9）**　输入：目标清单 + 方案清单 + 用户给出的数字与事实 → 输出：目标×方案对比表（同一行同一尺度，未知格写范围并标「待核实」）+ 被支配方案清单。
   - 🔴 **CHECKPOINT 1（事实缺口判据）**：检查「未知格」是否会翻转当前排序。若不会翻转 → 直接进入第 5 步，不追问；若 1~2 个关键未知会翻转排序 → 最多问 2 个问题，且用户催“别问了直接说”时改用区间假设给暂定结论并停止追问。
5. **做关键权衡与风险核查（对应 R10、R11、R12）**　输入：后果表 + 剩余方案差异 + 关键不确定性 → 输出：「A 在……胜，B 在……胜；冲突的价码是……」+ 最好/最差/最可能情景与条件结论。
   - 定性价值（尊严、家庭陪伴）保留文字或给具体二选一，不强行折成钱；冲突复杂时转 `even-swaps`，下行风险主导时转 `risk-profiles`。
   - 🔴 **CHECKPOINT 2（价值冲突与拍板判据）**：确认冲突是否只能由用户自己的价值判断决定。若是 → 抛出一个具体等价交换问题并附条件结论；若用户要求“你替我选” → 按其已给优先级给推荐与代价，拍板权保留给用户，绝不编造偏好。
   - 🛑 **STOP（安全与专业边界）**：涉及急救、自伤风险、用药或重大法律/投资专业判断时，立刻停止“帮他定”的分析，转介合格专业人士或紧急支持，只帮列“要问的问题”与“要准备的材料”。
6. **结论收口与下一步验证（对应 R1、R3）**　输入：暂定结论 + 最大未知 + 核实成本 → 输出：结论先行的一页回复（暂定推荐 + 2~3 条理由 + 最大风险 + 一件可勾选下一步，含做什么/花多久/什么算完成）。
   - 🛑 **STOP（防分析瘫痪）**：当新增分析不再改变排序时立刻收手（R3）；若用户反复要求“再分析一下”，指定一个最小可逆行动或验证实验 + 截止时间，写清它在检验哪个假设。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 问题定义错（R4、R5） | 用户一直在争选项，却没人说清要解决什么 | 写「当前问法 / 更窄 / 更宽」三个重述；仍不对 → 转 `problem-definition` |
| 方案池过窄（R7、R8） | 用户咬定“只有这两个办法”，漏掉现状或分阶段方案 | 追问“如果这两个都不能选，你还能做什么？”补「维持现状」或「先拿信息再定」 |
| 目标堆砌或混入手段（R6） | 列了十几条指标且互相包含，分不清主次 | 追问一次“为什么重要”，归并成 3~4 条根本目标，优先比较前 3 条 |
| 后果表数据缺失（R9） | 关键格子全写“不知道”，整张表停摆 | 用区间/高中低 + 置信度先出暂定结论；低成本可查项设 24 小时内核实，高成本且翻转结论则转 `risk-profiles` |
| 权衡僵局与偏差污染（R10） | 两边各胜几项、反复改主意，或理由带沉没成本/锚定 | 做一个具体 even swap 提问；仍卡住或怀疑偏差 → 转 `even-swaps` 或 `psychological-traps` |
| 越权拍板或分析瘫痪（R3、R11） | 用户逼 AI 直接拍板，或不停加表加数据拖延决定 | 按用户已给标准给推荐 + 代价 + 翻转条件，保留拍板权；新信息不改排序时停表并给最小可逆实验 |

**如果 X 失败 → Y**：
- **如果用户缺关键信息/数字 →** 不停下来连环追问，先用区间或“待核实”给出首轮暂定比较，只列 1~2 个会翻转排序的缺口与核实方式（R3、R9）。
- **如果用户越界要求替其拍板或索要精准金融阈值 →** 拒绝抛出通用阈值（如“月供占收入 X%”“住够 N 年就买”），只用用户自己给的数字算账并正反并列，缺参数时让用户向银行/持牌顾问核实。
- **如果用户偏题（单方案问风险 / 已有定论只觉得不对劲） →** 单方案直接转 `risk-profiles`；已有定论但怀疑有偏差直接转 `psychological-traps`，不硬套八要素。
- **如果引文或原书依据回核未命中 →** 立刻回查 [references/proact-framework.md](references/proact-framework.md) 与 `sources/smart-choices.txt`，删改未命中内容，不凭记忆补写。
- **如果涉及医疗、法律、投资决策或人身安全危机 →** 触发 🛑 STOP，停止决策分析，转向紧急援助或合格专业人士，只提供问题清单。

**边界规则**：
- 只处理决策结构，不替代医疗、法律、投资等专业判断；数据不足时标“未知”，不编造精确数字。
- 房产、汽车、投资类：只用用户给出的数字做算术，正反两面并列；不给通用阈值或买卖结论；缺参数时让用户向银行/持牌顾问核实。
- 不把“这次结果好”当成“决定质量高”；复盘分开看过程与运气（R11）。

**自查清单**：
- [ ] 首轮回复已给暂定比较与结论，没有先连问一堆确认题？
- [ ] 2~4 条目标来自用户原话，且标清了「硬约束 / 可交换」？
- [ ] 同一目标行用同一尺度，未知格标了区间与「待核实」？
- [ ] 明说了各目标谁占优、冲突项的换算价码，没有强行把定性价值折成钱？
- [ ] 没有替用户拍板、没有抛通用金融阈值、结尾有一件可打勾行动？

## 📖 练习手册

1. **三句重述**（5 分钟）：拿一个真实取舍，写“我现在的问法 / 更窄的问法 / 更宽的问法”，选一个最可能推动行动的（R4、R5）。
2. **3×3 后果表**：目标 3 行、方案 3 列（含“维持现状”）；同一行同一尺度，标出支配项；再对一个真冲突做一次 even swap（R9、R10）。
3. **首轮交付演练**：面对“两个 offer 怎么选”，只写一条回复：重述 + 暂定表 + 暂定结论 + 一条待核实；不先问“你的问题定义对吗”。
4. **过程复盘**：决定前记下 3 条预期与 1 个最大未知；结果出来后分别记“过程哪里对/哪里错”和“运气成分”（R11）。

## 🚫 反例黑名单（不要做的事）

1. **先连问“你的问题是什么、目标是什么”再开始**：首轮零价值且把分析成本推给用户；应先给暂定重述和比较，再问会改变排序的 1~2 个问题。
2. **每个决定都强行跑完八要素**：违背“只用到够用为止”（R3），制造分析瘫痪；应只攻 1~2 个关键难点，其余跳过或一句带过。
3. **把框架名、步骤号、表格名当正文骨架**：用户看到的是工具零件而不是自己的事；应直接用用户的选项、数字和在乎的点组织表达。
4. **只罗列两边优缺点，不给比较产出**：用户仍不知道谁在哪些项上赢；应明说各目标谁占优、冲突项的换算价码。
5. **把情感、尊严、家庭陪伴强行折成钱**：制造假精确且越权定价；应保留定性描述，在必须取舍时给具体二选一。
6. **替用户拍板、抛出精准金融阈值，或用“跟随内心”套话收尾**：前者越权，后者卸责；应给推荐 + 代价 + 翻转条件，拍板权留给用户。
7. **漏掉“维持现状”或“先拿信息再定”，或在缺数据时编精确数**：缩小方案空间或制造虚假确定感；真实可行时必须列入现状/信息方案，缺数据一律用区间与“待核实”。

## 灰色地带

- **完整 vs 轻量**：重要、不可逆、目标冲突多的决定值得完整走；小决定用“目标—方案—一个权衡”即可，深度按 stakes 调整（R3）。
- **过程 vs 结果**：好过程也会遇上坏运气（R11）；复盘时必须把决定质量与结果好坏分开评价。
- **量化 vs 定性**：能算的用用户自己的数算；不能算的保留文字与边界，混合尺度是常态。
- **推荐 vs 越权**：给出清晰推荐、理由与代价不越权；把“你应该”伪装成用户的价值判断才是越权。
- **不确定性 vs 信息不足**：前者用风险画像与容忍度处理（R12）；后者先评估获取信息的成本与翻转概率，再决定是否现在选。
- **继续分析 vs 拖延**：当新信息不再改变方案排序时，继续分析就是拖延；用最小可逆实验或截止时间破局。

## 相关 Skills

- `problem-definition` — 问题本身说不清、反复改口时
- `consequences-table` — 目标与方案多、需要完整表格与尺度指南时
- `even-swaps` — 排除支配项后仍有真冲突时
- `risk-profiles` — 概率、下行风险、风险容忍度需要单列时
- `psychological-traps` — 理由看起来像锚定、沉没成本、确认偏差时
