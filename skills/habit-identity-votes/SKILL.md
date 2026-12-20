---
name: habit-identity-votes
description: 身份导向习惯重塑。当用户盯着结果却推不动——如「我想减肥/多读书/变自律但总回原点」「我天生不是早起的人」「怎么才能真正变成健康/自律的人」——时使用；基于《Atomic Habits》第2、16、20章，先咬住具体行为与时刻，用用户自己的具体事实当场兑现一句可迁移的正面身份陈述，再落到当天能打勾的最小行动（对用户可见正文 ≤800 字，说人话不抖内部隐喻）。不做临床诊断或人格判决，不适用于重度抑郁、自伤或进食障碍急性期。
input_schema:
  required: [desired_outcome, failed_attempts, current_self_statement]
  optional: [recurring_self_labels, audience, time_horizon]
output_schema:
  primary:
    identity_statement: string
    daily_vote_action: string
    identity_conflict: string
  secondary: [reframe_from_outcome, evidence_log_design, cautions]
---

# 身份导向：从「我要某个结果」到「我要成为哪种人」

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第2、16、20章）｜证据等级：firsthand｜速查与工作纸：[references/habit-identity-votes.md](references/habit-identity-votes.md)

## 触发条件

**应该触发**：
- 用户反复设定结果目标（减重、写作、学会某技能）却总是回到原点
- 用户说「我知道我该坚持，就是坚持不了」并想要一个更稳的抓手
- 用户说「我就是这种人」（「我不是早起的人」「我数学一直很差」）并想改写这个自我设定
- 用户问「怎么才能真的变成自律 / 健康的人」
- 用户想要一个比打卡数字更本质的动力来源

**不应触发**：
- 用户还没把模糊愿望变成带提示的可执行动作 → 先走 `habit-starter-design`
- 用户已经养成习惯，现在卡在中断、看不到效果或平台期 → `habit-streak-plateau`
- 用户要的是「哪一环断了」的机制诊断 → `habit-four-laws-audit`
- 用户拿身份概念给自己定罪或攻击别人 → 转 B 节灰色地带

## R：原文锚点

1. "To understand what I mean, consider that there are three levels at which change can occur. You can imagine them like the layers of an onion."（《Atomic Habits》· 第2章 · Three Layers of Behavior Change，第 57 行）
2. "Outcomes are about what you get. Processes are about what you do. Identity is about what you believe."（《Atomic Habits》· 第2章 · Three Layers of Behavior Change，第 59 行）
3. "Behavior that is incongruent with the self will not last. You may want more money, but if your identity is someone who consumes rather than creates, then you'll continue to be pulled toward spending rather than earning."（《Atomic Habits》· 第2章，第 63 行）
4. "The goal is not to read a book, the goal is to become a reader. The goal is not to run a marathon, the goal is to become a runner."（《Atomic Habits》· 第2章，第 65 行）
5. "Your identity emerges out of your habits. You are not born with preset beliefs. Every belief, including those about yourself, is learned and conditioned through experience."（《Atomic Habits》· 第2章 · The Two-Step Process to Changing Your Identity，第 69 行）
6. "Your identity is literally your “repeated beingness.”"（《Atomic Habits》· 第2章 · The Two-Step Process to Changing Your Identity，第 69 行）
7. "Every action you take is a vote for the type of person you wish to become. No single instance will transform your beliefs, but as the votes build up, so does the evidence of your new identity."（《Atomic Habits》· 第2章 · The Two-Step Process to Changing Your Identity，第 71 行）
8. "It is a simple two-step process: 1. Decide the type of person you want to be. 2. Prove it to yourself with small wins."（《Atomic Habits》· 第2章，第 73 行）
9. "You don’t need a unanimous vote to win an election; you just need a majority."（《Atomic Habits》· 第2章，第 73 行）
10. "The tighter we cling to an identity, the harder it becomes to grow beyond it."（《Atomic Habits》· 第20章 · Chapter Summary，第 403 行）

## I：核心解释

1. **三层变化，由内向外才持久**：结果（得到什么）、过程（做什么）、身份（相信什么）；从身份出发的习惯与自我一致，不靠硬撑（R1、R2、R4）。
2. **与自我冲突的行为撑不久**：嘴上想省钱或早起，内心仍认定自己是「管不住手 / 晚睡型的人」，旧认同会把人拽回原点（R3）。
3. **身份由重复动作喂出来**：identity 本义是「反复的存在（repeated beingness）」，并非天生定死，靠一次次微小实证累积而成（R5、R6、R7）。
4. **两步法与多数原则**：先决定想成为哪种人，再用当天可做的小胜向自己证明；不需要全票，只要多数时候做到即可（R8、R9）。
5. **保持身份小而柔（keep your identity small）**：紧抓单一角色名词（如「运动员」「创业者」）会在角色受挫时崩塌，应写成可迁移的特质形容词（R10）。

## A1：来源应用

- **结果倒推身份问句**（第2章）："Who is the type of person that could get the outcome I want?"（能写完一本书的人，是稳定且守信的人）。
- **日常小决定换问句**（第2章）：书里减重百磅的朋友每遇小事就问「一个健康的人会走路还是打车？会点沙拉还是卷饼？」；完整工作纸与特质改写对照表见 [references/habit-identity-votes.md](references/habit-identity-votes.md)。
- **可视证据记录**（第16章）：把打卡或回形针记录当作「我正在积累新身份的实证」，而非冰冷考核。

## A2：典型触发场景

- 减重后反复复胖，一直在节食与暴食间打转
- 想写作或做内容，一停更就再也没打开文档
- 想练琴或运动，练几天觉得没效果就放下
- 明明想早睡，深夜仍刷手机，次日强烈自责
- 习惯性说「我就是那种坚持不了的人」

## E：执行步骤

1. **咬住具体行为与时刻，同时落首轮实证身份句**　输入：期望结果（`desired_outcome`）、失败尝试（`failed_attempts`）与当前自我陈述（`current_self_statement`）→ 输出：一句用用户具体事实当场兑现的正面可迁移身份句（`identity_statement`）+ 针对该题的精准细节追问（R2、R4、R8）。
   - 先咬具体时刻与环节（早起追问前一晚睡太晚、闹钟响后回笼还是起来没事干；刷手机追问几点、躺床还是坐桌前、想躲什么），**不同问题严禁套同一骨架**。
   - 🔴 **CHECKPOINT（首轮兑现硬闸）**：首轮回复开头必须落一句正面、可迁移的特质型身份陈述（「你是那种……的人」），且**必须用用户给的具体事实当场兑现**（如「你三次都断在第四天——这说明你不是坚持不了，你是那种需要把第一步缩到最小的人」）。凡兑不出具体事实的空泛褒奖（「你这种人往往对自己有要求」「你其实很自律」）一律删掉重写；若出现「我天生就废」式负向判决，先点明身份不是刻在石头上的（R5）。
2. **把单一角色名词改成可迁移特质**　输入：步骤 1 的身份陈述 → 输出：柔性的特质型身份句 + `reframe_from_outcome`（参照 [references/habit-identity-votes.md](references/habit-identity-votes.md)，R4、R10）。
   - 用特质而非易碎角色（如把「我是跑者」改写为「我是重视身体、肯长期小步投入的人」），防身份过窄变脆（R10）。
3. **定位身份冲突与现实兼容点**　输入：新身份句 + 旧自我陈述与日常行为 → 输出：`identity_conflict`（指出哪句旧陈述或习惯在和新身份打架，R3）。
   - 🔴 **CHECKPOINT**：若新身份与现实必须承担的角色正面相撞（如「自由创作者」vs 必须照护家人）→ 降级为兼容版（「在有限时间里也能守住 10 分钟个人产出的人」），不喊脱离现实的口号。
4. **设计当天能打勾的最小行动并说人话收尾**　输入：步骤 3 确认的兼容身份 → 输出：`daily_vote_action`（当天能做完划掉的 2 分钟级小事）+ `evidence_log_design` + `cautions`（R6、R7、R8、R9）。
   - 动作本身须是新身份的直接凭据（写一句、读一页、换上跑鞋；细化启动句可转 `habit-starter-design`），并说明偶尔没做到不影响大局，看多数即可（R9）。
   - 🛑 **CHECKPOINT（表达红线与安全闸）**：① 对用户可见正文严格控制在 **800 字以内**，结尾落在一个**当天能打勾**的具体动作上；② **只说人话**，禁止对用户抖出「投一票」「计票」「旧设定」「选举」等内部隐喻，改为「今天能做的一件小事」「你原来那句话」「看大多数时候」；③ 若出现临床抑郁、自伤或进食障碍严重信号，立即停止身份工作并转 B 节安全出口。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 拿空泛褒奖充当身份句 | 「你这种人往往对自己有要求」「你其实很自律」 | 🛑 一律删掉：必须用用户给出的具体事实（试了几次、断在第几天）当场兑现身份句 |
| 身份变成新完美主义判决 | 「真正自律的人从不断，我又失败了」 | 🛑 用 R7、R9 纠偏：身份靠多数累积，偶尔中断不等于全盘作废 |
| 身份过窄变脆 | 「我就是个跑者」，一受伤整个人崩塌 | 🛑 按 R10 改写成可迁移特质，保持身份小而柔 |
| 只喊身份口号不落动作 | 满足于「我是自律的人」却无当天行动 | 🛑 引 R6、R8：身份由重复喂出来，拉回步骤 4 落当天能打勾的一件小事 |
| 内部隐喻抖给用户 | 回答里冒出「投一票」「计票」「旧设定」「选举」 | 🛑 全部改说人话：「今天能做的一件小事」「原来那句自我陈述」「看多数时候」 |
| 两题套用同一骨架或超字数 | 换题不问具体时刻、通篇大道理超 800 字 | 🛑 先咬具体行为与时刻再给身份，正文压在 800 字内并收尾在可打勾动作 |
| 抑郁 / 自伤 / 进食障碍信号 | 「我这种人不配变好」「活着没意义」 | 🛑 **安全出口**：立即停止身份工作，温和陪伴并指向专业心理与医疗资源 |

**如果 X 失败 → Y**：
- 如果用户只给结果愿望而未给任何失败细节 → 追问「最近一次坚持到第几天断的、当时卡在几点钟哪一步」，拿到事实再兑现身份句。
- 如果用户用身份框架羞辱自己或给家人贴标签（「他就是懒人命」）→ 立即叫停，说明本工具仅用于使用者自我改写，严禁人格定罪。
- 如果用户已经拿到清晰身份却仍起不来步 → 转 `habit-starter-design` 补时间地点启动句，或转 `habit-least-effort` 降动作摩擦。
- 如果出现临床抑郁、自伤、自杀意念或严重进食障碍信号 → 立即停止框架工作，转专业医疗与心理援助（中国大陆 12356；紧急 120 / 110）。
- 如果引用的原书条目在 R1–R10 中未命中 → 回查 `sources/atomic-habits.txt` 第 2、16、20 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **改自我陈述，不做人格判决**：身份是可塑性证据累积（R5、R7），不是终身标签。
2. **对用户可见回答四红线**：正文 ≤800 字；首轮身份句须用用户事实当场兑现；禁抖内部隐喻；结尾必带当天可打勾动作。
3. **身份小而柔**：优先使用可迁移特质形容词（R10）。
4. **安全兜底**：出现临床抑郁、自伤、自杀意念或进食障碍严重信号时立即停做习惯工作，只做提醒与陪伴并指向专业资源（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 首轮已落一句正面、可迁移的特质型身份陈述，且用我的具体事实当场兑现
- [ ] 我已分清原先盯的结果与倒推后的身份（R2、R4）
- [ ] 我已找出哪句旧陈述或旧行为在和新身份打架（R3）
- [ ] 我有一个今天就能做完划掉的最小具体动作（R8）
- [ ] 全文 ≤800 字、说人话，且我明白偶尔断一天看多数即可（R9）

## 📖 练习手册

1. **一周「想成为的人 vs 今天的小事」两栏表**：用 [references/habit-identity-votes.md](references/habit-identity-votes.md) 连记 7 天，周末看哪一栏在变厚。
2. **日常小决定换问句**：每天挑 3 个微小岔路口（走还是打车、翻两页书还是刷手机），用「一个＿＿＿的人此刻会怎么做？」替自己做决定。
3. **单一角色转特质改写**：把自己最怕失去的 1 个角色标签改写成 2 个可迁移特质（R10），测试若角色变动时生活能否稳住。

## 🚫 反例黑名单（不要做的事）

1. **在急性精神症状、重度抑郁、自伤或进食障碍期硬推身份重塑** —— 必须先走专业医疗评估。
2. **用身份框架给伴侣、孩子或父母贴标签定罪** —— 本工具仅用于使用者自己。
3. **把旧身份当免责声明（「我天生不擅长早起/社交」）** —— 这是第 2 章点名的认知沉睡，须识别并改写而非全盘接受。
4. **把身份做成新的完美主义苛责（「自律的人绝不断」）** —— 违背 R9 的多数原则。
5. **对用户抖出「投一票」「计票」「旧设定」「选举」等内部工作语** —— 必须全部翻译成日常人话。
6. **拿「你这种人对自己有要求」等空泛褒奖顶替身份陈述** —— 凡不能用用户事实当场兑现的一律删除。
7. **换题不换骨架、通篇讲理超过 800 字却没给当天能打勾的动作** —— 必须咬住具体时刻与动作落地。

## 灰色地带

- **用户的旧身份承载着真实价值（如「我是顾家的人」）**：不要求推翻旧身份，而是把新身份设计为与旧身份兼容的更大版本。
- **用户正处退役、离职、卖公司等重大身份丧失期**：优先做身份重塑与情绪承接（第 20 章 redefine yourself），不急着派发高频打卡动作。
- **用户误以为设定结果目标完全没用**：正常化说明目标用于指明方向，只是日常推进需要靠身份与小动作稳住（R2、R8）。
- **用户正在接受专业心理治疗**：严格以治疗师判断为准，本 skill 仅作日常理解补充。
