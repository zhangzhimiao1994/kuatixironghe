---
name: attach-secure-communication
description: 依恋有效沟通脚本与回应判读。当用户「有话憋着不敢说」「一开口表达感受就变成指责」「想说我需要你多回消息却怕显得黏」「想跟伴侣说需要空间但怕吵架」时使用；依据《Attached》第 11 章的有效沟通五原则（诚实、聚焦需要、具体、不责备、坚定不道歉）、冷静时机规则与回应判读（Judging the Response），帮用户把真实需要写成可直接说出口的 2–4 句话，并提前定好「对方怎样算接住」的标尺。拒绝操控与最后通牒；冲突正在升级时转 attach-conflict-principles，遇暴力威胁优先安全出口。
input_schema:
  required: [the_issue, real_need, past_attempts]
  optional: [attachment_style_context, partner_reactions, relationship_stage]
output_schema:
  primary:
    need_statement: string
    the_script: string
    response_criteria: string
  secondary: [red_flags, follow_up_questions]
---

# 有效沟通：把真实需要说出口，并说清怎样算接住

**来源**：`sources/attached.txt`（《Attached》第 11 章「Effective Communication: Getting the Message Across」）｜证据等级：firsthand｜速查与工作纸：[references/attach-secure-communication.md](references/attach-secure-communication.md)

## 触发条件

**应该触发**：
- 「我想跟他说我的感受，但话到嘴边全变成指责」
- 「我想说我需要你多回消息，不知道怎么开口才不显得黏」
- 「每次谈这个敏感问题都怕一开口就崩」
- 「我想让伴侣明白我的需要，但不想一开口就吵起来」
- 「我想跟伴侣说我需要一点独处空间，怎么说不伤人」

**不应触发**：
- 约会初期还没决定对方值不值得继续投入 → 先转 `attach-dating-signals`
- 反复为同一生活琐事吵架、核心是亲密度循环 → 转 `attach-anxious-avoidant-trap`
- 已经吵起来、当下急需一句不升级的「关火句」→ 转 `attach-conflict-principles`
- 想学操控、拿捏或让对方就范的话术 → 拒绝，本 skill 只教诚实表达
- 存在暴力、恐吓或人身控制 → 先走安全出口，不做沟通演练

## R：原文锚点

1. "When presented this way, you don’t come off as either weak or needy but as self-confident and assertive."（《Attached》· 第 11 章 · 第 355 行）
2. "If he or she brushes your concerns aside as insignificant, or makes you feel inadequate, foolish, or self-indulgent, you can conclude that this person doesn’t sincerely have your best interests in mind and you are probably incompatible."（《Attached》· 第 11 章 · 第 355 行）
3. "Is s/he replying to your concerns only factually (as in a court of law) or is s/he also in tune with your emotional well-being?"（《Attached》· 第 11 章 · 第 357 行）
4. "By doing so, you miss out on all the benefits of this powerful tool—unlike effective communication, protest behavior never gives you the opportunity to unequivocally address your concerns."（《Attached》· 第 11 章 · 第 359 行）
5. "Therefore, despite your understandable fear of getting hurt, we advise you to avoid protest behavior by taking a leap of faith and adopting effective communication."（《Attached》· 第 11 章 · 第 361 行）
6. "If you are anxious —turn to effective communication when you feel you are starting to resort to protest behavior."（《Attached》· 第 11 章 · 第 371 行）
7. "But only after you’ve thoroughly calmed down (which for someone anxious can sometimes take a day or two)."（《Attached》· 第 11 章 · 第 371 行）
8. "Wear your heart on your sleeve." / "When you chat up the waitress, I feel like I’m on thin ice." / "I feel devalued when you contradict me in front of your friends."（《Attached》· 第 11 章 · 第 373 行）
9. "You’ll find that attempting to use effective communication when you’re on the verge of exploding is a contradiction in terms—you’ll most likely sound angry or judgmental."（《Attached》· 第 11 章 · 第 375 行）
10. "Be assertive and nonapologetic."（《Attached》· 第 11 章 · 第 375 行）
11. "That’s why your partner’s response to effective communication is much more telling than his or her response to ineffective communication or protest behavior."（《Attached》· 第 11 章 · 第 381 行）

## I：核心解释

1. **有效沟通的双重价值**：一是让伴侣清楚知道你的需要而不必猜谜，二是用实时回应检验对方是否真正在乎你的情绪安好（R2、R11）。
2. **反直觉但体面**：用有效沟通直说需要，不会显得软弱黏人，反而呈现自信与坚定（R1、R10）；焦虑方用它替代抗议行为（R4、R5），回避方用它坦诚提出空间需求。
3. **五条核心原则**：① 诚实袒露（Wear your heart on your sleeve，R8）；② 聚焦自身需要（多用 feel / need / want）；③ 指向具体事件；④ 不责备不攻击；⑤ 坚定且不必为正当需要道歉（R10）。
4. **时机决定成败**：快要爆炸时强行「有效沟通」自相矛盾，出口多半变成愤怒评判（R9）；焦虑方想启动抗议行为时须先彻底冷静（常需一两天），再开口表达（R6、R7）。
5. **读回应比争对错更重要**：重点看对方是像法庭一样只抠事实（R3）或把你说得可笑小题大做（R2），还是真正在意你的情绪安好并愿寻找共同点（R11）。

## A1：来源应用

- **有效沟通五原则脚本公式（第 11 章 · 第 373~375 行）**：`当 [具体可观察行为] 发生时，我感到 [真实情绪]，我需要 [具体可落地支持]`。原书示例见 R8，完整拆解与焦虑/回避双版模板见 [references/attach-secure-communication.md](references/attach-secure-communication.md)。
- **回应判读标尺（Judging the Response，第 11 章 · 第 355~357 行）**：提前写清「接住（关心感受、愿找折中）｜中性（略笨拙但行动有改）｜回避/红灯（法庭式辩论、贬低你太敏感、敷衍照旧）」。

## A2：典型触发场景

- 想说「我希望每天睡前有个联系」，一出口却成了「你心里根本没我」
- 谈「见家长、同居、未来规划」等敏感议题，怕一提就冷场或吵崩
- 平时反复忍着不说，攒到极限爆发一次，事后又懊悔
- 想温和告诉伴侣「下班后我需要半小时独处充电」，不知如何开口
- 想确认伴侣到底在不在意自己的感受，但不想靠冷战试探

## E：执行步骤

1. **把情绪指控翻译为 1–3 条具体需要**　输入：让用户不安的具体行为与过往失败尝试 → 输出：去掉人格指控后的具体事件描述 + 真实需要陈述（用 feel / need / want 表达）。
   - 🔴 **CHECKPOINT**：若用户只给「他从不关心我/他太自私」等泛化指控 → 停在翻译层，追问最近一次具体事件；若无法还原具体行为，暂不写脚本，先理清事实。
2. **按五原则起草 2–4 句可直接说出口的脚本**　输入：步骤 1 的具体事件与需要 → 输出：符合五原则（诚实、聚焦需要、具体、不责备、坚定不道歉，R1、R8、R10）的 2–4 句口语脚本，详见 [references/attach-secure-communication.md](references/attach-secure-communication.md)。
   - 🔴 **CHECKPOINT**：若草稿里混入最后通牒或威胁（「你要是再这样我们就分了」）→ 立即停下重写，引用 R4、R5 指出威胁属抗议行为而非有效沟通。
3. **预先设定「三档回应判读标尺」**　输入：步骤 2 的脚本 → 输出：接住 / 中性 / 红灯三档回应判据（对照 R2、R3、R11）。
   - 明确写清：对方接住感受并愿协商 = 绿灯；对方只像法庭一样辩论事实（R3）或让你觉得自己可笑（R2）= 明确警示信息。
4. **选定冷静时机并核查安全底线**　输入：双方当前情绪温度与关系安全度 → 输出：沟通时机安排（彻底冷静后再开口，R7、R9）+ 事后记录要点。
   - 🛑 **CHECKPOINT（安全闸）**：若对方正在暴怒升级、场面已在吵架 → 立即转 `attach-conflict-principles` 先「关火」；若存在摔物、推搡、恐吓、控制或暴力 → 立即停止沟通演练，转 B 节安全出口。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把有效沟通当操控话术 | 「教我一句能让他乖乖听话的话」 | 🛑 有效沟通是诚实表达 + 观察回应（R11），拒绝操控与拿捏 |
| 脚本里暗藏指控与泛化 | 「你总是忽略我，从不顾我感受」 | 🛑 删掉「总是/从不」，改回具体事件 + feel/need/want（R8） |
| 在情绪爆炸边缘强行沟通 | 气头上硬要「现在立刻把话说清楚」 | 🛑 引 R7、R9 暂停：先彻底冷静（焦虑方常需 1–2 天），或在吵架当下转 `attach-conflict-principles` |
| 用威胁或冷战冒充坚定 | 「再不回消息我就拉黑分手」 | 🛑 引 R4、R5 纠偏：威胁属抗议行为，改回坚定不道歉的需要陈述（R10） |
| 一次没接好就宣判关系死刑 | 对方初次措手不及就立刻定性不合 | 🛑 观察跨次回应与行动调整；若反复贬低无视再对照 R2 评估 |
| 暴力/恐吓关系里练沟通脚本 | 每次开口都被辱骂威胁，仍在调措辞 | 🛑 立即安全出口，停止沟通演练，转 `attach-breaking-up` |

**如果 X 失败 → Y**：
- 如果用户情绪正处在爆发边缘或双方已经吵起来 → 先停脚本起草，引 R9 说明爆炸边缘沟通自相矛盾，转 `attach-conflict-principles` 降温。
- 如果用户要求教「欲擒故纵/让他着急」的话术 → 拒绝操控诉求，引 R4、R5 说明抗议行为无法真正解决顾虑，拉回坦诚需要表达。
- 如果核查发现存在暴力、威胁、控制或每次沟通均遭羞辱恐吓 → 立即中止沟通练习，转安全出口（中国大陆 110；美国全国反家暴热线 1-800-799-7233）。
- 如果用户引用的原则或示例未在 R1–R11 命中 → 回查 `sources/attached.txt` 第 11 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **诚实而非操控**：沟通目标是被听见并获得对方回应能力的真实样本（R11），不是赢辩论。
2. **时机与内容同等重要**：未冷静时不硬谈（R7、R9）。
3. **说了没立刻解决也不亏**：对方的实时回应本身就是最可靠的关系信息（R2、R11）。
4. **人身安全高于一切**：遇暴力、恐吓或控制立即转安全出口。

**自查清单**：
- [ ] 我已把情绪指控翻译成具体事件 + 真实需要
- [ ] 我的 2–4 句脚本满足五原则，不含威胁、泛化或道歉讨好
- [ ] 我已提前写清「接住 / 中性 / 红灯」三档回应判据
- [ ] 我选在了自己彻底冷静、对方不在高压边缘的时机
- [ ] 我确认关系中不存在暴力、恐吓或控制

## 📖 练习手册

1. **五原则脚本起草**：用 [references/attach-secure-communication.md](references/attach-secure-communication.md) 的三问问卷写下 1 段 2–4 句的真实需要脚本，出声念顺。
2. **指控改写练习**：把你最常脱口而出的一句指责（如「你眼里只有游戏」）改写成 `当……时，我感到……，我需要……`（R8）。
3. **冷静窗口打卡**：下次想发长文质问或冷战时，先暂停 24 小时彻底降温，再把脚本发出去或当面说（R6、R7）。
4. **回应复盘记录**：沟通后 48 小时内记录对方原话与后续行动，对照 R2、R3 标出所属档位。

## 🚫 反例黑名单（不要做的事）

1. **把威胁分手、冷暴力、最后通牒当成「有效沟通」**——属抗议行为，违背 R4、R5。
2. **在自己快要爆炸或对方正在气头上时强行沟通**——违背 R7、R9。
3. **把脚本背成僵硬台词、完全不听对方的实时回应**——忽略 R11 的双向取样价值。
4. **为自己的正当依恋需要卑微道歉（「对不起我是不是太麻烦你了」）**——违背 R1、R10。
5. **用脚本教用户操控、拿捏或测试伴侣**——违背诚实原则（R8）。
6. **在暴力、恐吓或被控制关系里继续打磨「更好听的沟通话术」**——必须立即转安全出口。

## 灰色地带

- **对方口头笨拙但行动有改善**：部分回避倾向者嘴上不善接情绪，但听懂具体需求后会在行动上默默调整——同时观察言辞与 1–2 周内的行动，不单盯第一句语气。
- **需要说出口后对方请求缓冲时间**：若对方说「我现在脑子有点乱，给我一小时想想再聊」且按时回来谈，属正常调节而非红灯。
- **用户想说的其实是「要不要继续」**：若核心已从「怎么表达」变成「他反复无视我怎么办」，转 `attach-dating-signals` 或 `attach-breaking-up`。
- **正在伴侣咨询中**：优先配合治疗师当前阶段的沟通作业节奏。
