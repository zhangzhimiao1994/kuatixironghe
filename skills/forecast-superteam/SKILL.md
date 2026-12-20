---
name: forecast-superteam
description: 组织一队人一起做预测或判断——先各自独立估防群体思维（groupthink），再用精确提问、建设性对抗与事前验尸（premortem）拆解关键主张，借视角多样性放大群体智慧。当用户说「我们几个人要一起估这事成不成」「一开会大家都客气附和没人反对」「一讨论就吵成一团」「老板在场没人敢说真话」「团队全是同专业怕视角单一」时触发；不替团队拍板、不承诺复制原书 23% 实验增幅、不做医疗/法律/投资担保。
input_schema:
  required: [question, members, decision_stakes]
  optional: [shared_info_state, meeting_format, leader_present]
output_schema:
  primary:
    independent_pool: string
    precision_questions: string
    premortem: string
  secondary: [diversity_check, aggregation_note, culture_actions]
---

# 组一支超级预测团队：独立判断、多样视角与建设性对质

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.9 Superteams / Appendix Ten Commandments #9）｜证据等级：firsthand（原书原话）/ inference（实操推演，须标注）｜速查表与工作纸：[references/forecast-superteam.md](references/forecast-superteam.md)

## 触发条件

**应该触发**：
- 一队人要共同评估重大判断或预测：「我们几个人一起估这个新业务明年成不成」。
- 团队开会「太客气、没人反对、第一个发言的人定了调」，怀疑陷入 groupthink。
- 团队讨论火药味重、变成人身攻击与派系争吵，谁也说服不了谁。
- 负责人或资历高者在场导致成员不敢提出质疑，需要事前验尸（premortem）安全出口。
- 成员全是同一专业或同一信源，不确定这样的多人讨论是否真有群体智慧。

**不应触发**：
- 单人单题从零估算概率 → 转 `forecast-fermi-baserate`。
- 待估命题本身含糊、缺少截止日或判定口径 → 先转 `forecast-calibrate-claim`。
- 已有预测收到新消息需要更新或事后复盘 → 转 `forecast-update-postmortem`。
- 负责人纠结「谦卑与果断」两难、授权或组织追责文化 → 转 `forecast-leader-culture`。
- 要给团队成员的历史预测算 Brier 分排座次 → 转 `forecast-keep-score`。

## R：原文锚点

1. "Teams can cause terrible mistakes. They can also sharpen judgment and accomplish together what cannot be done alone."（《Superforecasting》Ch.9, Superteams, p.197）
2. "When people gather and discuss in a group, independence of thought and expression can be lost."（《Superforecasting》Ch.9, Superteams, p.198）
3. "Pointed questions are as essential to a team as vitamins are to a human body."（《Superforecasting》Ch.9, Superteams, p.199）
4. "At the end of the year, the results were unequivocal: on average, teams were 23% more accurate than individuals."（《Superforecasting》Ch.9, Superteams, p.201）
5. "There's also the 'premortem,' in which the team is told to assume a course of action has failed and to explain why—which makes team members feel safe to express doubts they may have about the leader's plan."（《Superforecasting》Ch.9, Superteams, p.203）
6. "It is the diversity of the perspectives that makes the magic work."（《Superforecasting》Ch.9, Superteams, p.209）
7. "Practice 'constructive confrontation,' to use the phrase of Andy Grove, the former CEO of Intel."（《Superforecasting》Ch.9, Superteams, p.200）
8. "Master the fine arts of team management, especially perspective taking (understanding the arguments of the other side so well that you can reproduce them to the other's satisfaction), precision questioning (helping others to clarify their arguments so they are not misunderstood), and constructive confrontation (learning to disagree without being disagreeable)."（《Superforecasting》Appendix, Ten Commandments #9, p.284）

## I：核心解释

1. **团队是双刃剑**：既能酿成猪湾事件式惨败，也能在古巴导弹危机里磨出个人做不到的锐利判断（R1）。
2. **群体智慧的前提是「独立性」**：群体加总之所以更准，靠的是各自独立判断、误差随机抵消；一旦先聚在一起聊天定调，独立性立刻丧失，错误反而累积（R2）。
3. **既防客气顺从（groupthink），也防火药味（rancor）**：共识本身不是正确的证明；破解靠「建设性对抗」——做到反对而不令人反感（R7、R8），核心工具是「精确提问」（R3）。
4. **事前验尸（premortem）给质疑开安全门**：让全员假定方案已经彻底失败并各自写下死因，成员就能安全地说出对领导方案的真实疑虑（R5）。
5. **多样性与能力须调配，而非二选一**：不同视角聚合才产生魔法（R6）；原书随机分组实验里团队平均比个人准 23%（R4），但这是特定线上条件的结果，绝不等于人多就自动更准。

## A1：来源应用

- **原书三大团队手艺与实操范例**（完整话术模板与防 groupthink 工作纸见 [references/forecast-superteam.md](references/forecast-superteam.md) §1~§2）：
  1. **精确提问重演猪湾撤退**：不骂「方案很蠢」，而逐层追问「撤退去哪 → 距离多远（80 英里）→ 地形如何（沼泽丛林）→ 没直升机怎么徒步穿过」，直接把漏洞摊在台面上（R3）。
  2. **破除「绕圈子（dancing around）」**：超级团队靠两句硬习惯打破客气——公开表态「看到我漏掉的尽管 push back」，并对每次建设性批评当众致谢。
  3. **团队三艺（R8）**：换位复述（perspective taking，把对方论点复述到对方满意）+ 精确提问（precision questioning）+ 建设性对抗（constructive confrontation）。
  4. **大方分享者（givers）与背后引领（leading from behind）**：像 Doug Lorch、Tim Minto 主动共享工具与详细推理，带动全队投入并减少搭便车。

## A2：典型触发场景

1. 「三个人拍板明年新业务，一开会大家都说『听你的』，成了我一人拍脑袋。」（独立初估 + 领导最后说）
2. 「小组讨论每次都吵成一团，互相说对方不懂，谁也不服谁。」（转建设性对抗与精确提问）
3. 「老板在场就没人敢反对他的方案，怎么让真疑虑流出来？」（事前验尸 premortem + 离场/匿名）
4. 「团队三人全做技术、看同一批资料，这样一起估够吗？」（视角多样性体检）
5. 「线上小组彼此陌生，想提反对意见又怕得罪人。」（公开 push back 约定 + 精确提问话术）

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 讨论前独立书面初估 | 待判问题 + 成员名单 | 讨论前锁定的「成员 → 独立概率 + 1 条核心理由」清单 |
| 2 精确提问拆解关键主张 | 影响最大或最含糊的主张 | 2~3 条指向定义/证据/时间跨度的精确追问（禁人身评价） |
| 3 执行事前验尸（premortem） | 当前倾向方案或共识 | 每人独立写下的「假设已失败，3 条具体死因」清单 |
| 4 多样性体检与信息聚合 | 独立初估 + 碎片信息 + 死因清单 | 视角同质度诊断 + 汇总后更新判断（含实验边界说明） |
| 5 固化推回约定与防搭便车 | 团队互动现状 | 公开「尽管 push back」规则 + 致谢机制 + 明确分工 |

1. **讨论前独立书面初估**　输入：`question`、`members` → 输出：`independent_pool`（独立判断与理由表）。
   - 强制所有成员在**看不到彼此结论**的前提下，各自写下数字概率与核心理由（对照 R2）。
   - 明确本次讨论目的是交换各自掌握的碎片信息，而不是靠嗓门或资历互相说服。
   - 🔴 **CHECKPOINT**：有人已经听过老板或先发言者的结论，或被要求「先统一思想再估」→ 停在此步，拒绝先统一口径；让受影响者补写「如果没听别人我会怎么估」并标记锚定风险（R2）。
2. **精确提问拆解关键主张**　输入：步骤 1 中分歧最大或最含糊的主张 → 输出：`precision_questions`（2~3 条具体追问）。
   - 只针对主张本身发问（「你说的这个词具体指什么？支撑证据在多长时间跨度内成立？」），禁用「你不对」「这太蠢」等无信息量攻击（对照 R3、R7、R8）。
   - 分歧激烈时先执行换位复述（R8）：先复述对方论点直到对方认可「对，这就是我的意思」，再提质疑。
   - 🔴 **CHECKPOINT**：讨论滑向人身攻击（rancor）或大家客气绕圈子（dancing around）→ 停下重整话术：把攻击改写成指向证据的精确问句；绕圈子则由发起人公开说「看到我盲区尽管 push back，我会致谢」。
3. **执行事前验尸（premortem）**　输入：当前主流倾向 + `leader_present` → 输出：`premortem` 独立死因清单。
   - 宣布：「现在假定一年后这个方案彻底失败了，请每人花 5 分钟独立写下导致失败的 3 个具体原因。」（对照 R5）。
   - 🔴 **CHECKPOINT**：领导在场导致成员不敢对核心方案写死因 → 停下并调整流程：参考原书 Kennedy 做法，请领导先离场或最后发言，改为匿名书面收集死因后再合议。
4. **多样性体检与信息聚合**　输入：步骤 1–3 产物 + `shared_info_state` → 输出：`diversity_check` + `aggregation_note`（填写 [references/forecast-superteam.md](references/forecast-superteam.md) §3 工作纸）。
   - 核查成员专业背景与信息源是否高度重合（对照 R6）：若全组同质，明确标注「视角复制风险」并补入至少 1 名异质视角成员或外部资料。
   - 摊开所有碎片信息后，让成员各自二次独立更新概率再汇总；若团队信息本来已高度共享，不盲目做极端化加总。
5. **固化推回约定与防搭便车**　输入：`meeting_format` + 团队互动现状 → 输出：`culture_actions`。
   - 写死团队规则：「共识本身不是证明」「每次建设性反对必获致谢」；用明确信息搜集分工防止只读不写的搭便车（freeload）；提醒原书 23% 增幅（R4）有严格实验边界，不承诺自动复制。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 先定调再讨论（失独立性） | 老板先表态「我觉得八成行」，其余人纷纷附和 | 🛑 停在步骤 1；引用 R2 拆开重来，强制先匿名独立写初估再发言 |
| 客气顺从（groupthink） | 「大家都同意，说明我们肯定没错」 | 🛑 启用步骤 2~3：明示共识不是证明，跑精确提问与事前验尸（R3、R5） |
| 火药桶人身攻击（rancor） | 互相指责「你不懂业务」「你太保守」，讨论瘫痪 | 🛑 停在步骤 2；强制换位复述（R8）+ 只准对定义/证据/时间窗发问（R7） |
| 同质小圈子假群体智慧 | 5 个人全是同背景、看同一份报告，还以为人多力量大 | 🛑 停在步骤 4；引用 R6 点破视角复制，补入异质信源或外部评委 |
| 事前验尸变批斗清算 | 借 premortem 追责过往失误或搞派系站队 | 🛑 立刻喊停；守回机制——只讨论未来可能失效的机制，禁止对人定罪（R5） |
| 承诺必然提准 23% | 「照这套流程开会，准确度保证提高 23%」 | 🛑 澄清 R4 实验边界（线上、不面对面、特定人群与记分激励），绝不打包票 |

**如果 X 失败 → Y**：
- 如果待讨论的命题本身含糊、缺少截止日或判定规则 → 停在步骤 1，先转 `forecast-calibrate-claim` 钉死命题。
- 如果卡点不在单次小组讨论，而在高层追责文化或「谦卑 vs 果断」两难 → 分流至 `forecast-leader-culture`。
- 如果团队想给成员历史准确度打分排名 → 分流至 `forecast-keep-score`。
- 如果引文核验发现与 `sources/superforecasting.txt` 不一致 → 按原书逐字更正或删除，严禁凭记忆编造。
- 如果讨论议题涉及就医、自伤、心理危机 → 触发安全分流，放下团队方法，转向专业支持。

**边界规则**：
1. 本 skill 只提供群体判断流程与防偏机制，不替团队拍板最终决策。
2. 独立判断是群体智慧的硬前提，任何「先统一思想再估」的请求一律拒绝（R2）。
3. 原书 23% 等提升数字属于特定实验条件下的统计结果，不构成对任意团队的效果承诺（R4）。
4. 不提供投资、医疗、法律方面的专业结论或结果担保。

**自查清单**：
- [ ] 所有成员在讨论前都已独立书面提交初估与理由？
- [ ] 讨论中至少使用了 2 条指向定义/证据/时间跨度的精确提问，零人身攻击？
- [ ] 已跑过一次事前验尸（premortem），且在领导在场时做了离场/后说/匿名保护？
- [ ] 已核查成员视角多样性，未把「同质人多」误当群体智慧？
- [ ] 已公开约定「共识不是证明」并对建设性反对当众致谢？

## 📖 练习手册

1. **独立 vs 讨论对照实验**：让 5 位同事先各自匿名估一个业务指标并算均值，再放一起讨论 15 分钟后重估，对比哪一次更贴近事后结果（对照 R2）。
2. **精确提问改写**：把团队里常见的「我不赞成」「这不靠谱」「你想太多了」各改写成 2 条指向定义、证据或时间跨度的精确追问（对照 R3、R8）。
3. **10 分钟事前验尸**：拿团队下月要上线的一个方案，假定上线后惨败，每人独立写 3 条死因并匿名汇总（对照 R5）。
4. **换位复述演练**：下次会议出现僵局时，要求正反双方先完整复述对方论点并获对方确认满意，再继续辩论（对照 R8）。

## 🚫 反例黑名单（不要做的事）

1. **把「达成共识」当成讨论成功的标志**：共识常是群体思维（groupthink）的副产品，绝非正确证明。
2. **用「人多」替代「独立」**：先开会聊天定调再估数，只会让误差同向累积（R2）。
3. **纵容资历压场或人身攻击**：让人放弃独立思考，破坏建设性对抗（R7、R8）。
4. **把事前验尸做成事后批斗会**：一旦用来追责个人，成员立刻闭嘴，安全出口失效（R5）。
5. **把「多样性胜过能力」曲解成「能力不重要」**：原书明确反对这种假二分，关键是调配两者的比例（R6）。
6. **把原书 23% 或 15%~30% 当成必然收益承诺**：脱离线上实验条件做普遍保证（R4）。

## 灰色地带

- **团队里最准的高手拒绝参与讨论、担心被群体思维带跑**：原书确实存在此类高手；尊重其独立作业风格，将其独立预测纳入最终聚合，但提醒其缺席会令团队少一块碎片信息，不强迫不贴标签。
- **线上协作 vs 线下碰面**：线上更易保持批判距离但也易忽略陌生人或升级语气；线下更易建立「人的维度」从而敢于 push back；可采用「线上独立提交 + 线下适度破冰」混合模式。
- **团队信息已高度共享 vs 信息高度分散**：信息分散时独立聚合增益最大；若成员早已天天看同一批资料、高度共享信息，聚合时不要过度极端化放大，优先引入外部新信源（R6）。
- **紧急情况下没时间跑完整五步**：最低限度也要保留「5 分钟匿名独立写初估 + 5 分钟写 1 条最大死因（微型 premortem）」，绝不跳过独立性底线（R2、R5）。
