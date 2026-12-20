---
name: founder-investor-dilemmas
description: 融资与投资人选择、融资带来的控制权代价。当用户问“要不要拿投资人的钱”“朋友家人 / 天使 / VC 该找谁”“融资会让我失去什么”“清算优先权 / 董事会席位 / supermajority / term sheet 怎么看”“怎么谈才有更多筹码”时使用。给出选项利弊、常见条款含义与谈判杠杆，不替用户拍板；正式法律 / 税务文件由持证专业人士审阅。
input_schema:
  required: [funding_question, startup_needs, founder_motivation]
  optional: [current_capital, investor_options, existing_terms, board_control]
output_schema:
  primary: {investor_fit: string, tradeoffs: string, leverage_plan: string}
  secondary: [term_notes, board_notes, cautions]
---

# 投资人决策：拿谁的钱，会失去什么

**来源**：《The Founder's Dilemmas》CHAPTER NINE "Investor Dilemmas: Adding Value, Adding Risks"｜证据等级：firsthand（R 句逐条回查原书；推断处标 [推断]）

- **配套速查**：[references/founder-investor-dilemmas.md](references/founder-investor-dilemmas.md)（来源地图、经济权/控制权拆解表与小退出推演工作纸）

## 触发条件

**应该触发**：
- 朋友和家人愿意投钱，我到底该不该拿？
- 家人、天使、VC 都在谈，先拿谁的钱、怎么排顺序？
- VC 说的清算优先权、董事会席位、supermajority、drag-along 到底什么意思、有什么代价？
- 融资后我还能控制公司吗？51% 还有用吗？
- 怎么谈融资才有更多筹码？我们现金只够两三周了，正好有 VC 在谈。

**不应触发**：
- 问“创始人之间股权怎么分、比例怎么定” → `founder-equity-splits`
- 问“要不要让位、被换 CEO 后怎么办” → `founder-ceo-succession`
- 问“做大但丢控制权，还是死守控制权”这条路线 → `founder-wealth-vs-control`
- 只问某基金/证券法合规 → 专业律师

## R：原文锚点

1. “in startups, money buys time: time to experiment, to collect and evaluate data about what worked and what did not”（Chapter Nine, "Self-Funding"）
   中译：在创业公司里，钱买的是时间——去试验、去收集和评估“什么有效、什么无效”的数据。

2. “There are two major rights affected by ownership in a startup: economic rights and control rights.”（Chapter Nine, "Costs of Venture Capital: Giving Up Ownership"）
   中译：创业公司的所有权影响两类主要权利：经济权利与控制权利。

3. “These three types of investor tend to enter startups sequentially—first friends and family, then angel investors, and finally venture capitalists.”（Chapter Nine, "Enter the Investor"）
   中译：三类投资人通常依次进入：先朋友家人，再天使，最后 VC。

4. “taking money from friends and family can put important—even crucial—relationships at risk”（Chapter Nine, "Accessible But Risky: Money from Friends and Family"）
   中译：拿朋友家人的钱，可能把重要、甚至至关重要的关系置于风险之中。

5. “If you go into business with money from friends and family, then you will either lose the business or lose your family, and have a very good chance of losing both.”（Chapter Nine, "Accessible But Risky: Money from Friends and Family"）
   中译：拿朋友家人的钱做生意，你多半不是丢生意就是丢家人，而且很有机会两样都丢。

6. “One way around this can be to treat an investment from a friend or relative as a gift rather than an investment; that is, with no particular expectation of being paid back.”（Chapter Nine, "Accessible But Risky: Money from Friends and Family"）
   中译：一种绕开办法是把亲友的投资当作赠与而非投资——不指望被还钱。

7. “the startup would have to exit for at least three times the amount invested in order for the founders and common-stock holders to see a penny of return”（Chapter Nine, "Liquidation Preferences: Giving Up 'Small' Exits"）
   中译：在最极端的清算优先权下，公司要卖到投资额的至少三倍，创始人与普通股股东才能拿到一分钱。

8. “after the A-round of financing, founders were already a minority within the average board, holding 34% of the seats, while outside directors already held 59%.”（Chapter Nine, "Costs of Venture Capital: Losing Control of Decision Making" → "Board Control"）
   中译：A 轮融资后，创始人平均已只占董事会 34% 的席位，外部董事已占 59%。

9. “my research with Matt Marx suggests that founding-team turnover actually increases dramatically when the startup raises its first round of financing”（Chapter Nine, "Investors Forcing Ownership Shifts within the Founding Team"）
   中译：我和 Matt Marx 的研究显示，公司拿到首轮融资时，创始团队流失率会急剧上升。

10. “If we take it down to the wire, the vC will sit on it for a few weeks until they know we don't have money, have to sign their term sheet, and have to take their terms.”（Chapter Nine, "Closing Remarks"）
    中译：如果拖到现金快见底才谈，VC 会拖你几周，直到确认你没钱、只能签他们的条款。

## I：核心解释

1. **融资是拿资源换两类权利，不只是“卖股份”**。所有权同时带来经济权利（退出款、分红按比例分配，但会被清算优先权等条款改写）与控制权利（董事会、投票、否决、任免 CEO、预算与退出决策）。每轮融资通常两类权利都会让出一部分；股权比例不等于实际控制权。
2. **先算缺口，再谈融资**。外部资金用于补人力、社会、资金三类资本缺口：人力资本是“知识+经验里的隐性技能”，社会资本是“信息与关系网络”，资金资本是“钱与有形资源”。高潜公司很少能靠债务（数据集里只有 2% 融过债），所以自筹、客户预付/收入、亲友、天使、VC 是主要顺序；这个顺序也是一个迅速收窄的漏斗，而且拿了某类早期钱可能挡掉后来的 VC。
3. **三类投资人各有代价**：
   - **朋友家人**：最容易、金额小、几乎不带来人力/社会资本，也不提升外部可信度；核心风险是关系破裂与“烧船”效应（为不辜负亲友而过度坚持或变得过度风险厌恶）。拿之前要谈最坏情形，必要时按赠与处理。
   - **天使**：用自己的钱，比亲友更财务驱动；能补从亲友到 VC 之间的空档，部分能提供行业经验、客户或后续融资引荐；但投资人通常更分散（书里 FeedBurner 面对 13 个天使，CEO 被大量电话占用），而且“建设性纪律”通常弱于 VC。2001–2009 年天使轮平均约 45 万美元，投资笔数远多于 VC 但单笔小。
   - **VC**：资金更多、可跨轮跟投，带来社会资本（后续融资、招聘、客户背书）、品牌与董事会指导；代价是股权稀释、清算优先权、强制 vesting、股权重分配、董事会席位、保护性条款与 supermajority、分批注资（staging）、drag-along 等，而且更追求“全垒打”式大退出。
4. **条款决定“小退出”归谁**。清算优先权让投资人在公司出售/清算时先拿回本金或倍数，普通股再分剩余。书里数据：78% 的首轮给 1×，22% 高于 1×（其中 8% 高于 3×）；到第四轮，高于 1× 的比例升到 33%。只看估值、不看清算优先权，最容易在“卖得还不错”的退出里让创始人与普通股归零。
5. **董事会是控制权的主战场**。A 轮后创始人平均只占 34% 席位，B 轮后降到 21%；VC 要求席位、保护性条款/否决权和 supermajority，使控制权超过持股比例。董事会既提供指导，也会在战略、预算、CEO 任免与出售上限制创始人；创始人席位与 CEO 席位是否分开约定，决定被换下 CEO 后是否还能留在董事会。
6. **融资有隐性代价：首轮融资会提高创始团队流失率**。原因常是投资人要求重谈股权与角色、强制 vesting 或重新分配股份（R9）；这应与“融资能提高存活率”一起看。
7. **乐观是最大谈判弱点**。创始人常想“我们肯定能做大”，于是觉得清算优先权不会触发；原书做法正相反：越自信，越应找中立第三方评估“小额退出”的概率，并想清楚是否愿意放弃这种退出里的全部收益。
8. **筹码来自替代方案，不来自嘴硬**。书里的做法：等有了产品、现金流和客户合同再谈；一轮引入两家 VC 各拿一席，避免一家独大；手握竞争性 term sheet 或收购意向；并且**别等现金见底才谈**（R10）。越接近断粮，条款越差。

## A1：来源应用 — 书里给的具体做法

- **用 Figure 9.1 的资金缺口决策图**：先问“我是否还缺人力/社会资本？是否需要大量资金？是否愿意为增长让出控制权并放弃小额退出收益？”→ 能自筹就自筹；只缺少量早期资金可看亲友/早期天使；能补人力/社会资本的经验型天使或顾问优先；需要大量资金且愿意让出控制权/小额退出收益 → 找 VC。缺口不匹配时不要跳级融资。
- **自筹优先，先卖再融**：用客户收入、咨询、预付款验证需求；有设备/应收账款等抵押物才考虑债务；高潜科技/生命科学公司通常没有这种资产。
- **亲友钱的防火墙**：① 当面谈最坏情形；② 书面化；③ 若不能承受投资失败，按赠与处理；④ 只在对方懂生意且能把生意与友情分开时接受；否则不要拿。
- **小退出推演**：用当前/拟议条款，按 1×、2×、3× 退出价各算一遍创始人与普通股拿多少；越自信越要找中立顾问校准概率。
- **按动机分组谈条款**：
  | 更在意控制 | 更在意财富 |
  |---|---|
  | 董事会席位与构成、保护性条款/否决权、supermajority、drag-along、staging | 总体持股、各退出情景下的分配、参与权（participation）、反稀释、累积股息等次要条款 |
  控制导向者优先守住控制相关条款；财富导向者可在控制条款上让步，但要换更大持股与退出分配。
- **积累谈判筹码**：先做出稳固产品、现金流与客户合同再谈；把首轮拆给两家 VC、各拿一席；拿竞争性 term sheet 或收购意向；提前几个月谈，留足 runway。
- **董事会设计**：把创始人席位与 CEO 席位分开约定；控制董事会大小；善用独立董事、观察员、闭门会等安排，但注意这些安排会随融资轮次被稀释或改写。
- **看人也要看具体合伙人**：知名机构不等于每个合伙人都投入；同机构不同 GP 带来的价值不同（书里 GP 原话提到“同是 Sequoia 的钱颜色也不同”）。

## A2：典型触发场景

- 父母/亲戚愿意投钱，既想接受又怕伤关系。
- 亲友、天使、VC 同时有兴趣，不知道该拿谁的钱、先拿谁的钱。
- 收到 VC term sheet，看不懂清算优先权、董事会席位、supermajority 等条款。
- 想知道融资后自己还剩多少控制权、51% 是否还有意义。
- 想在见 VC 前准备筹码，或现金只够几周、正在被 VC 拖。
- 融资成功后突然发现创始团队开始动荡、股权/角色被要求重谈。

## E：执行步骤

🛑 **STOP — 先向用户确认再进入结论**：确认（1）当前阶段或问题焦点，（2）已知事实与待确认项，（3）用户想得到的决定/选项边界。关键事实缺失时只列 `[待确认]` 与可验证动作，不编造事实、不替用户拍板。完整条款拆解表、1×/2×/3× 小退出推演与董事会席位工作纸见 [references/founder-investor-dilemmas.md](references/founder-investor-dilemmas.md)。

**输入→输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 接题与路由 | 用户原话、当前融资/股权状态 | 问题类型（选谁/条款/筹码/越界）+ 待确认项 |
| 2 缺口与替代资金 | 人力/社会/资金缺口、现金流、可自筹渠道 | 自筹 / 亲友 / 天使 / VC 的方向初判与理由 |
| 3 对比投资人并设防火墙 | 候选投资人、各自动机与可带来资源 | 价值 / 经济权 / 控制权 / 关系风险对照表 |
| 4 拆条款与情景推演 | term sheet、董事会构成、拟融资金额 | 经济权+控制权清单、1×/2×/3× 退出推演、席位推演 |
| 5 设计筹码与收口 | 里程碑、竞争报价、现金 runway | 何时谈/跟谁谈/备选方案 + 1–3 个可勾选动作 |

1. **接题与路由**　输入：用户原话、当前融资/股权状态 → 输出：问题类型（选谁/条款/筹码/越界）+ 待确认项。
   先用两句话复述处境，判断用户核心问题属于“选谁/该不该拿”“条款解释”“谈判筹码”还是已越过边界。
   🔴 **CHECKPOINT**：若核心问题是创始人之间股权比例 → 转 `founder-equity-splits`；若问“做大 vs 控制权路线” → 转 `founder-wealth-vs-control`；若问让位 → 转 `founder-ceo-succession`。
   - 如果用户说“别绕了，就说这份 term sheet 该不该签” → 不替拍板：解释关键条款代价、做小退出推演，交律师/税师审阅，由本人决定。

2. **盘点缺口与替代资金**　输入：人力/社会/资金三资本缺口、现金流、可自筹渠道 → 输出：三资本“够/缺”表 + 自筹/亲友/天使/VC 方向初判与理由。
   依据 R1（钱买时间）、R2（所有权分经济权与控制权）与 R3（亲友→天使→VC 漏斗顺序），先算清缺口与可自筹替代（客户预付/收入/有抵押债务），不跳级融资。
   🔴 **CHECKPOINT**：用户并不缺钱却想融资“买个背书”时，引 R2 与 R9 提醒融资同时让出经济权与控制权，且首轮融资可能拉高创始团队流失率；不替其决定融不融。

3. **对比候选投资人并设防火墙**　输入：候选投资人名单、各自动机与可带来资源 → 输出：四列对照表（能补什么｜要什么｜关系风险｜获取难度）+ 亲友钱防火墙方案。
   对比亲友、天使、VC 的真实资源与代价；依据 R4–R6，拿亲友钱须当面谈最坏情形、书面化，不能承受损失则按赠与处理或不拿。
   🔴 **CHECKPOINT**：候选是朋友家人且用户拒绝谈最坏情形或书面化时，引 R4–R6 给出条件化路径“按赠与处理或不拿”；被知名 VC 光环吸引时，将品牌/社会资本与具体合伙人投入、条款代价分列。

4. **拆条款、做两场推演**　输入：term sheet 文本、董事会构成、拟融资金额 → 输出：经济权/控制权两栏清单 + 1×/2×/3× 小退出推演（R7）+ 本轮及下轮董事会席位推演（R8）。
   把条款分成经济权（清算优先权、参与权、反稀释、股息）与控制权（董事会席位、保护性条款/supermajority、drag-along、staging、vesting）逐条白话解释；首次出现即给白话定义。
   🔴 **CHECKPOINT**：如果用户只比估值 → 补做清算优先权（R7）与董事会推演（R8）；如果现金只够 2–3 个月 → 按 R10 标明最弱谈判时点，先列过桥/缩轮/其他来源选项，不承诺结果。

5. **设计谈判杠杆并收口**　输入：产品/现金流里程碑、竞争报价、现金 runway → 输出：何时谈/跟谁谈/备选方案清单 + 1–3 个本周可打勾动作及完成标准。
   依据 R10 提前 3–6 个月启动融资，用产品/现金流/客户合同、并行多家 VC 或竞争性 term sheet 积累筹码；正式合同起草、税务与证券合规交持证律师与税师。
   🔴 **CHECKPOINT**：如果用户无任何替代方案 → 先补里程碑与并行接触，不把“只有一家愿意谈”说成无代价；若要求保证融到钱或永远控制，明确拒绝承诺。

**完整输出样例（假设问题：朋友家人愿意投我钱，VC 也在谈，我该拿谁的？）**
- **investor_fit**：若只是小额启动资金，亲友可解燃眉之急但须按“可能失去这笔钱”设防火墙；若需后续融资、招聘与客户背书，天使/VC 资源更匹配，代价是股权与控制权（R3）。
- **tradeoffs**：亲友钱快、金额小、不加值且伤关系（R4–R6）；VC 钱多、带社会资本，但伴随清算优先权、董事会席位、保护性条款与团队流失风险（R7–R9）。
- **leverage_plan**：避开现金见底再谈（R10）；用客户合同/产品里程碑提升筹码；并行接触两家以上机构。
- **term_notes / board_notes / cautions**：优先核对清算优先权倍数、董事会构成（A 轮后创始人平均仅占 34%，R8）、创始人席位与 CEO 席位分离；正式条款交律师/税师。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 拖到现金见底才谈 | “我们现金只够两三周，正好有 VC 在谈” | 用 R10 说明这是最弱时点；先算 runway、列过桥/缩小轮次/其他来源，不给结果承诺 |
| 只比估值、不看条款 | “谁给的估值高就拿谁的” | 补做清算优先权与 1×/2×/3× 退出推演、董事会和 vesting 检查（R7/R8） |
| 亲友钱不设防火墙 | “关系好，不用写那么细” | 提示关系风险（R4/R5）；谈最坏情形、书面化；必要时按赠与处理（R6） |
| 被知名 VC 光环带偏 | “名气大，条款差一点也签” | 分开列“品牌/资源”和“条款代价”，核实具体合伙人会投入什么；不把有名等同于值得 |
| 把融资当纯好消息 | 忽略团队流失与股权/角色重谈 | 提示 R9；在融资前预想 vesting、股权重分配与角色调整会带来的张力 |
| 以为 51% 等于永远控制 | 忽略董事会、保护性条款、supermajority | 用 R8 的席位数据说明控制权不等同持股；逐条解释控制权条款 |
| 术语堆砌、不说人话 | 满篇 supermajority / drag-along 却没有解释 | 保留术语，首次出现加一句白话；用用户自己的数字举例 |
| 由本 skill 决定签不签 | “你就说这份 term sheet 好不好” | 不替拍板；只解释条款含义与代价，转律师/税师，选择权归本人 |
| 问题不属于融资 | 问创始人股权怎么分、要不要让位 | 分别转 `founder-equity-splits` / `founder-ceo-succession` / `founder-wealth-vs-control` |

**如果 X 失败 → Y**：
- **如果用户只给估值、不给条款或关键事实缺失** → 标 `[待确认]`，按经济权/控制权列缺项清单，不凭估值下结论。
- **如果用户要求“直接拍板该不该签”** → 停在条款代价与 1×/2×/3× 小退出推演层（R7），选择权留给本人。
- **如果问题实际属于创始团队分股、CEO 继任或财富/控制总路线** → 路由 `founder-equity-splits`、`founder-ceo-succession` 或 `founder-wealth-vs-control`。
- **如果引文或书内数据核验未命中** → 回查 `sources/founders-dilemmas.txt` 与 [references/founder-investor-dilemmas.md](references/founder-investor-dilemmas.md)，删改未核表述。
- **如果现金流即将断裂（runway < 2–3 个月）或涉及正式合同签署、税务与证券合规** → 按 R10 标明最弱时点并列应急替代资金；合同/税务/证券合规交持证律师与税师处理。

**边界规则**
1. 只做选项框架、条款释义、代价与谈判杠杆；**不替用户决定**是否融资、拿谁的钱、签哪份条款、是否卖公司。
2. 具体 term sheet 审阅、合同起草、税务与证券合规交由持证律师与税师处理；本 skill 不构成正式法律、税务或投资意见。
3. 涉及控制权与治理：解释机制与代价，不承诺“永远控制”或“一定拿到钱”。
4. 相邻分工：股权比例 → `founder-equity-splits`；让位/被换 → `founder-ceo-succession`；财富 vs 控制路线 → `founder-wealth-vs-control`。

**自查清单**
- [ ] 我先确认了缺口与替代资金，而不是默认要融资
- [ ] 我区分了经济权利与控制权利，并解释了相关术语
- [ ] 涉及亲友钱时给了关系风险与防火墙；只看估值时补了清算优先权推演
- [ ] 我给了谈判筹码与时点方案，且没有承诺融资或控制结果
- [ ] 我没替用户决定签不签；正式条款与税务文件转专业人士

## 📖 练习手册

1. **小额退出推演**：假设投资人投 100 万、按 1× 或 2× 清算优先权；公司分别以 80 万、180 万、350 万出售，创始人与普通股各拿多少？要卖到多少普通股才有分成？再把倍数改成 3× 重算一次。写完后标出“你最不想面对但最该先谈”的那一条。
2. **董事会席位推演**：列出两轮融资后董事会可能的构成（创始人、投资人、独立董事各几席），标出谁决定预算、CEO 任免与出售；再写出“创始人席位 vs CEO 席位”分开约定与不分开的差别。
3. **筹码清单**：写下你目前能拿出的三个替代方案（产品/现金流证据、第二家投资人、收购意向、过桥资金等），并给每个方案标注“多久能拿到”和“拿不到时的退路”。

## 🚫 反例黑名单（不要做的事）

1. **“先把钱拿了，条款以后再说”** → 78% 首轮给 1× 优先权、22% 高于 1×；小额退出时普通股可能一分没有。
2. **“亲戚的钱最容易，先拿 50 万周转”** → 亲友钱可能同时伤生意与关系；不设防火墙就不该拿（R4–R6）。
3. **“这家 VC 有名，条款差一点也值”** → 名声可能带来社会资本，也可能只是光环；要求说明具体合伙人、具体资源与代价，别自动溢价。
4. **“估值高就是好融资”** → 高估值可能伴随更高清算优先权、更多董事会席位或更严的 vesting；看总包，不看单点。
5. **“等现金只剩两周再找 VC，他们会体谅”** → R10 的谈判劣势；VC 会等到你没钱再压条款。
6. **“我持股 51%，当然我说了算”** → 董事会席位、保护性条款与 supermajority 可让控制权超过持股比例；A 轮后创始人平均已非董事会多数。
7. **“你直接告诉我该不该签，我不需要选项”** → 不替本人做决定；把代价与最坏情形摆清后由本人和律师拍板。

## 灰色地带（需谨慎判断）

- **顶级 VC 的不利条款**：书里发现创业者愿为更好的 VC 放弃可观估值（平均超过 400 万美元）；这有时是理性（后续融资、招聘、客户背书），有时是被光环带偏。判断标准是“这些资源是否真的能补你的缺口”，不是名气本身。
- **亲友钱**：当正规资金够不着、且对方懂生意又能分清友情与生意时，亲友钱可以是合理的启动资金；关键不是一律不拿，而是按赠与/书面防火墙处理、并接受关系风险。
- **天使 vs VC**：天使更快、条款通常更轻，但分散、纪律弱、后续融资帮助有限；经验型天使或“超级天使”可能接近早期 VC。VC 钱更多、跟投更稳，但控制权与退出条款更重。
- **自筹 vs 融资**：自筹保留控制权与全部上行，但钱买时间（R1）；如果自筹只能让你在错误方向上多撑几个月、却到不了下一里程碑，省下的股权可能是假省。
- **拿 VC 钱 vs 控制权**：融资提高存活与增长机会，却可能让创始团队流失（R9）；控制动机极强的创始人不一定适合外部融资，或应优先谈控制条款（见 `founder-wealth-vs-control`）。
