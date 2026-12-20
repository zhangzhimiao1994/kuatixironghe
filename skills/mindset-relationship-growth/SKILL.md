---
name: mindset-relationship-growth
description: 当用户把亲密关系当成天生注定、一吵架就怀疑「要努力是不是就说明不是对的人」，或因伴侣没猜到心意、出现分歧而陷入「三观不合/性格缺陷」判决时使用（触发词：关系心态、对的人不用努力、伴侣不合适、三观不合、读心术、他应该懂我、亲密关系冲突、挽回还是分手）。依据《Mindset》第6章识别固定型命定信念、拆掉读心术与必须一致幻想，把冲突重读为可修沟通问题并保留离开选项；不劝人留在虐待控制关系中。
input_schema:
  required: [relationship_story, stuck_belief, what_they_want]
  optional: [partner_reaction, conflict_topic, prior_attempts]
output_schema:
  primary:
    fixed_belief_named: string
    reframe: string
    next_move: string
  secondary: [conflict_reading, partner_potential_check, cautions]
---

# 关系心态：把关系当成一件会长大的东西

**来源**：《Mindset: The New Psychology of Success》第6章 RELATIONSHIPS: MINDSETS IN LOVE (OR NOT) ｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-relationship-growth.md](references/mindset-relationship-growth.md)

## 触发条件

**应该触发**：
- 用户说「如果是对的人，应该不用这么费劲」，或「我们要努力磨合，是不是根本不合适」
- 用户坚信「他应该懂我、不用我说他就该知道」，因伴侣没猜到而受伤
- 用户因为一次分歧就认定「我们三观不合、完了」
- 用户分手或被拒后陷入「我是不可爱的」自我判决或报复循环
- 用户困惑「为什么每段关系都从命中注定滑向战场」

**不应触发**：
- 涉及家暴、威胁、跟踪、胁迫、经济或性控制等安全议题 → 立即走 B 节安全兜底，绝不做「关系要努力」劝说
- 处理被排挤或被拒后的极端报复独白 → 走 `mindset-bullying-revenge`
- 诊断通用四时刻个人读法 → 走 `mindset-reaction-diagnosis`
- 已在进行专业伴侣咨询或心理治疗 → 优先遵循专业结论，本工具仅作补充

## R：原文锚点

1. "You can believe that your qualities are fixed, your partner’s qualities are fixed, and the relationship’s qualities are fixed—that it’s inherently good or bad, meant-to-be or not meant-to-be."（《Mindset》第6章 MINDSETS FALLING IN LOVE）
2. "This is the same belief applied to relationships: If you’re compatible, everything should just come naturally."（《Mindset》第6章 If You Have to Work at It, It Wasn’t Meant to Be）
3. "If we need to work at it, there’s something seriously wrong with our relationship."（《Mindset》第6章 If You Have to Work at It, It Wasn’t Meant to Be，Aaron Beck 语）
4. "A no-effort relationship is a doomed relationship, not a great relationship."（《Mindset》第6章 AGREEING ON EVERYTHING）
5. "there are no great relationships without conflicts and problems along the way."（《Mindset》第6章 Problems Indicate Character Flaws）
6. "People with the growth mindset, on the other hand, can see their partners’ imperfections and still think they have a fine relationship."（《Mindset》第6章 Problems Indicate Character Flaws）
7. "The belief that partners have the potential for change should not be confused with the belief that the partner will change."（《Mindset》第6章 CAN THIS MARRIAGE BE SAVED?）
8. "For people with the growth mindset, the number one goal was forgiveness."（《Mindset》第6章 开篇，rejection 研究）
9. "choosing a partner is choosing a set of problems. There are no problem-free candidates."（《Mindset》第6章 EACH ONE A LOSER）

## I：核心解释

1. **关系里有三样东西可能被当成固定不变**：你、对方、以及「关系本身」（R1），固定型会把每次摩擦都听成「注定不合适」的终审判决。
2. **固定型把「需要经营」当红灯**：把「有天赋就不该费劲」搬到恋爱里，就成了「要努力就说明有问题」（R2、R3）；而事实是「不努力的关系才是注定失败的关系」（R4）。
3. **冲突是好关系的常态，不是性格死刑**：没有任何伟大关系不经历冲突（R5），选伴侣本质上是选择一组问题（R9）；成长型能同时看见伴侣的不完美与一段好关系（R6），把人格指责转回沟通问题。
4. **核心诚实边界：可能改 ≠ 会改**：相信伴侣有改变的潜力，绝不等于他/她一定会改（R7）——对方必须自己愿意并拿出实际行动。
5. **被拒后也能走向前行**：成长型在被拒后的落点不是报复和自我贬低，而是理解、放下与继续生活（R8）。

## A1：来源应用

- **拆掉读心术（Mind Reading，Tom & Lucy 案例）**：不靠脑补「他没说就说明不爱我」，先直接问清对方原话的真实含义。
- **拆掉「必须处处一致」幻想**：承认一对伴侣不可能共享所有预设与期待，允许差异存在再协商。
- **把指责换成有帮助的动作（Ted & Karen 案例）**：想发火指责前先问「成熟、有帮助的做法是什么」，用具体支持替代人格评判。
- **宽恕与离开并存（Cathy / Nicole 案例）**：成长型既包含一起修补，也包含认清现实后体面离开、拥抱未来。

## A2：典型触发场景

- 刚吵完架，脑子里立刻冒出「我们是不是根本不合适」
- 因为伴侣没主动猜到自己的委屈或需求而心灰意冷
- 遇到一次观念或习惯分歧就想直接分手
- 被分手或被拒后反复陷入「我不可爱」或想让对方后悔
- 每段关系都重复「命中注定 → 暴露缺陷 → 看错了人」循环

## E：执行步骤

先打开关系读法工作纸 [references/mindset-relationship-growth.md](references/mindset-relationship-growth.md)，按以下 5 步推进：

1. **抓住「命定信念」与具体摩擦事件**
   输入：用户的关系困扰与原话（`relationship_story`、`stuck_belief`、`what_they_want`） → 输出：一句被复述的固定型信念（`fixed_belief_named`，对照 R2、R3）+ 最近一次具体摩擦经过。
   - 🛑 **CHECKPOINT（虐待/控制高危拦截）**：核查是否存在家暴、威胁、跟踪、胁迫、经济或性控制，或用户出现重度自我否定/自伤念头（「我不配活着」）；一旦命中，立即停止关系心态梳理，直转 B 节安全兜底，绝不劝人留在危险关系里。
   - 🔴 **CHECKPOINT（具体事件检验）**：若用户只反复说「就是不合适」却给不出具体摩擦经过，停在步骤 1 追问最近一次谁说了什么、当时怎么想；拿不出具体事件 → 转 B 节「只有结论没有事件」分支。

2. **定位被当成「固定不变」的是哪一样**
   输入：步骤 1 的信念 → 输出：三选一定位（对照 R1：把「我」、把「对方」、还是把「关系本身」当成不可变）+ 伴侣改变潜力核查（`partner_potential_check`，依据 R7 严格区分「他可能改」与「他自己愿意且正在改」）。

3. **拆掉读心术与「必须一致」幻想**
   输入：用户对伴侣心意或分歧的脑补 → 输出：1 个待当面核实的问题（仿 Tom/Lucy 法：把「我以为他嫌我烦」改为「你刚才那句话具体是指什么？」，填入工作纸 §B）。

4. **把「性格判决」改写成「可修的沟通问题」**
   输入：用户给对方贴的性格定性（如「他就是自私/冷漠」） → 输出：成长型重读（`reframe` + `conflict_reading`，依据 R4、R5、R6、R9：拆掉特质死刑，改写为「具体场景 + 我的感受 + 想协商的做法」）。
   - 若用户只想逼对方认罪（「他必须承认都是他的错」），拉回 R6：看见缺憾不等于对方无责，而是把问题从「判死刑」转到「能不能解」。

5. **定一个最小行动（明确保留离开选项）**
   输入：步骤 3–4 的改写与 R7 现实核查 → 输出：本周 1 个最小具体动作（`next_move`：如当面核实 1 个猜测 / 提出 1 次不带人格指责的协商 / 基于 R7 事实评估是否止损离开）。
   - 🔴 **CHECKPOINT（防「努力=必须留下」检验）**：检查用户是否把「关系需要经营（R4）」理解成了「无论对方怎么对我都必须留下来」；若是，立即引 R7、R8 纠偏——确认对方拒绝改变或持续伤害后选择体面离开，同样是成长型选择。

> **输出纪律**：先给 2–3 句结论速览（固定型信念拆解 + 可能改 vs 会改校准 + 下一步具体动作），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 只有结论没有具体事件 | 只说「我们三观不合」，给不出具体一次争执 | 停在步骤 1，先要回最近一次摩擦的原话与经过，不套框架 |
| 拿「关系要努力」绑住受害者 | 身处家暴、控制或羞辱关系仍被劝「再经营一下」 | 🛑 绝对禁止！立即转安全兜底，优先人身安全与现实求助资源 |
| 用成长型道德绑架伴侣 | 拿 R1–R6 逼迫对方「你必须按我的方式成长」 | 引 R7 叫停：伴侣愿不愿意改由对方决定，本工具只处理自己可控的一半 |
| 把努力曲解成「绝对不能分手」 | 对方长期拒绝沟通且反复伤害，仍强迫自己硬撑 | 引 R7、R8 纠偏：确认后离开、拥抱新生活同样是成长型选项 |
| 把一次小分歧夸大成关系崩盘 | 一次消费或作息分歧就判「彻底完了」 | 引 R5、R9 正常化：没有无问题的伴侣，把分歧降回具体协商事项 |

**如果 X 失败 → Y**：
- 如果涉及家暴、威胁、跟踪、控制，或用户出现自伤/自杀意念 → 立即停止关系心态分析，直出安全兜底与求助资源。
- 如果用户给不出具体争执经过 → 退回步骤 1 补具体事件与原话，不凭空做判断。
- 如果伴侣长期拒绝改变且持续消耗伤害用户 → 引 R7 诚实摊开现实，支持用户评估边界与离开选项，绝不替用户做婚姻决定。
- 如果用户问的是分手/被排挤后的强烈报复独白 → 分流到 `mindset-bullying-revenge`；问如何帮不想改的伴侣跨出第一步 → 分流到 `mindset-help-others-change`。

**边界规则**：
1. **不做诊断与好人/坏人判决**：不替代专业婚姻或心理咨询，不替用户决定结婚或分手。
2. **努力不等于绑死**：成长型包含「一起修（R4、R6）」，也包含「看清 R7 现实后体面离开（R8）」。
3. **安全高于一切**：任何暴力、控制、威胁或重度情绪危机，立即停止心态工作并指向专业援助。
4. **安全兜底**：涉及家暴、跟踪、胁迫请优先确保人身安全并求助警方（**110**）、妇联（**12338**）或法律援助；涉及严重抑郁、自伤或自杀意念，中国大陆可拨 **12356** 或 **010-82951332**，紧急拨 **120 / 110**。

**自查清单**：
- [ ] 已复述出自己信的那句「命定/不用努力」信念及具体一次摩擦（R2、R3）
- [ ] 已定位被当成固定的是「我」「对方」还是「关系本身」（R1）
- [ ] 已诚实区分「对方可能改」与「对方愿意且正在改」（R7）
- [ ] 已拆掉至少 1 处读心术猜测，并把 1 句性格判决改成了沟通问题（R5、R6）
- [ ] 已定好 1 个最小行动，且明确确认无暴力/控制风险、保留离开选项

## 📖 练习手册

1. **三栏「固定 / 可长」表**（对应工作纸 §B）：列出「我」「对方」「我们的关系」三行，左栏写「我把它当成固定的证据」，右栏写「如果它可长，具体能怎么调」，选定自己愿意先动的那一格。
2. **「我以为 / 实际问过没有」7 天追踪**（对应工作纸 §C）：连续 7 天每次因「他没猜到」而委屈时，记下「我脑补的意思」与「我实际问过没有」，挑 1 次当面核实。
3. **成熟动作替代练习**：下次想脱口骂「你就是自私/不在乎我」前暂停 10 秒，照 A1 Ted 案例问自己：「此刻既诚实又有帮助的一句话/一个动作是什么？」。

## 🚫 反例黑名单（不要做的事）

1. 用「关系需要努力（R4）」去劝说受害者留在虐待、家暴或精神控制关系里。
2. 拿「你就是固定型思维」去指责和羞辱伴侣。
3. 把「宽恕/放下（R8）」当成命令，剥夺用户允许自己先伤心的权利。
4. 混淆「对方有改变潜力」与「对方一定会为你改变」（违背 R7）。
5. 替用户做分手、复合或结婚的重大人生决定。

## 灰色地带

- **用户真心喜欢「命中注定」的浪漫感**：不强行拆掉浪漫叙事，只帮他把「享受浪漫」与「遇冲突时误判成不合适」分开看。
- **伴侣嘴上说会改但长期零行动**：引 R7 帮用户以「可观察的实际动作」而非口头承诺做现实评估，把去留决定权交回用户。
- **替家人或朋友的关系来问**（如「我女儿找的对象不行」）：引导回到用户自己能做的支持与边界动作，不隔空给他人伴侣贴标签。
- **已在接受专业伴侣咨询**：以专业咨询师的评估与阶段方案为准，本 skill 仅作日常读法觉察辅助。
