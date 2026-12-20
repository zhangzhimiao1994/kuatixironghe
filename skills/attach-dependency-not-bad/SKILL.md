---
name: attach-dependency-not-bad
description: 依恋需要正当化与安全基地评估。当用户自责「我是不是太粘人」「离不开伴侣就是软弱」「应该有情绪自己消化、不指望别人」「我是不是共依赖（codependent）」时使用；依据《Attached》第 2 章的生理单元事实、依赖悖论与成人安全基地（secure base），把「需要伴侣」从羞耻还原为生物设定，区分需要正当性与回应缺失，并落出对等求助动作。不做操控话术，不替代精神科危机评估，遇暴力或控制优先安全出口。
input_schema:
  required: [self_label, need_scenario, partner_response]
  optional: [shame_history, cultural_beliefs, stress_context]
output_schema:
  primary:
    reframe: string
    unmet_need: string
    secure_base_gap: string
  secondary: [action, evidence_notes, caution_flags]
---

# 依赖不是坏事：把"我太需要他"从羞耻还原为生物设定

**来源**：`sources/attached.txt`（《Attached》第 2 章「Dependency Is Not a Bad Word」）｜证据等级：firsthand｜速查与工作纸：[references/attach-dependency-not-bad.md](references/attach-dependency-not-bad.md)

## 触发条件

**应该触发**：
- 「我是不是太粘人了？他一不在我就心慌，我讨厌这样的自己」
- 「恋爱里离不开对方，是不是我太软弱、太没出息」
- 「都说幸福要自己给自己、不能依赖伴侣，可我做不到」
- 「我是不是 codependent（共依赖）？」
- 「为什么一有压力就想找他抱一下，这正常吗」

**不应触发**：
- 要「怎么让他回消息」「怎么让他离不开我」这类操控话术 → 转 `attach-secure-communication`
- 伴侣持续贬低、控制、冷暴力 → 转 `attach-breaking-up`，并先走安全出口
- 想判断双方依恋风格、要不要继续投入 → 转 `attach-style-reading` / `attach-dating-signals`
- 精神科急性症状（抑郁发作、惊恐、自伤意念）→ 先转专业评估

## R：原文锚点

1. "Getting attached means that our brain becomes wired to seek the support of our partner by ensuring their psychological and physical proximity. If our partner fails to reassure us, we are programmed to continue our attempts to achieve closeness until they do."（《Attached》· 第 2 章 · 第 41 行）
2. "Attachment principles teach us that most people are only as needy as their unmet needs."（《Attached》· 第 2 章 · 第 41 行）
3. "The more effectively dependent people are on one another, the more independent and daring they become."（《Attached》· 第 2 章 · 第 41 行）
4. "After all, we live in a culture that seems to scorn basic needs for intimacy, closeness, and especially dependency, while exalting independence."（《Attached》· 第 2 章 · 第 43 行）
5. "While the teachings of the codependency movement remain immensely helpful in dealing with family members who suffer from substance abuse (as was the initial intention), they can be misleading and even damaging when applied indiscriminately to all relationships."（《Attached》· 第 2 章 · 第 49 行）
6. "Numerous studies show that once we become attached to someone, the two of us form one physiological unit. Our partner regulates our blood pressure, our heart rate, our breathing, and the levels of hormones in our blood."（《Attached》· 第 2 章 · 第 49 行）
7. "Dependency is a fact; it is not a choice or a preference."（《Attached》· 第 2 章 · 第 49 行）
8. "If you want to take the road to independence and happiness, first find the right person to depend on and travel down it with them."（《Attached》· 第 2 章 · 第 53 行）
9. "After all, our brain assigns our partner the task of being our secure base, the person we use as an emotional anchor and a safe haven, the one we turn to in time of need."（《Attached》· 第 2 章 · 第 59 行）
10. "Having a partner who fulfills our intrinsic attachment needs and feels comfortable acting as a secure base and safe haven can help us remain emotionally and physically healthier and live longer."（《Attached》· 第 2 章 · 第 61 行）

## I：核心解释

1. **需要伴侣是生物事实，不是意志缺陷**：一旦形成依恋，两人就构成一个生理单元，伴侣会调节你的血压、心率、呼吸与激素水平（R6、R7）；大脑预设在压力下寻找伴侣的心理与物理靠近，若未获安抚就会继续尝试（R1）。
2. **「依赖=软弱」是文化偏见，不是科学结论**：当下文化推崇绝对独立、贬低依赖（R4），共依赖（codependency）原用于应对家庭物质滥用成员，被不加区分地套到所有亲密关系时会误导甚至伤人（R5）。
3. **依赖悖论**：真正让人敢向外闯的，是身后有人可依靠——彼此越能有效依赖，反而越独立、越敢冒险（R3、R8）。
4. **「黏」往往来自需要长期未被满足**：多数人只会在需要落空时显得「很需要」（R2）；一旦需要被及时接住，注意力自然转向工作、兴趣与外界。
5. **成人安全基地（secure base）**：大脑把伴侣指派为情绪锚点与安全港湾（R9），拥有可靠的安全基地能让人身心更健康、更敢追求个人目标（R10）。

## A1：来源应用

- **Coan 核磁实验（第 2 章 · 第 51 行）**：面对电击预警时，独自等待的女性下丘脑压力反应最强；握陌生人手次之；握丈夫手下降最明显，且婚姻满意度越高受益越大。
- **Baker 血压研究（第 2 章 · 第 59 行）**：婚姻满意时与伴侣共处可降低血压；婚姻不满意时同处反而升高血压——说明关键在「找对可依赖的人」。
- **Feeney 成人安全基地实验（第 2 章 · 第 57 行）**：伴侣支持个人目标时，讨论后自尊与信心上升；伴侣侵入或不支持时，人会不敢谈目标、下调期待。
- **Karen & Tim 案例对照（第 2 章 · 第 39~41 行）**：高压比赛中需要牵手并非「太黏」；早期及时回应求助，能省掉后续不断「救火」的复合消耗。速查表与工作纸见 [references/attach-dependency-not-bad.md](references/attach-dependency-not-bad.md)。

## A2：典型触发场景

- 压力大时只想找伴侣抱一下，事后却骂自己「太没出息、不够独立」
- 单身时运转良好，一恋爱就自责「我怎么变得这么需要他」
- 伴侣嫌你「太黏」，你也跟着怀疑自己是不是共依赖
- 朋友劝你「幸福只能自己给、别指望伴侣」，你做不到而羞耻
- 伴侣长期不可靠或异地，你反复自我审查是不是自己「太作」

## E：执行步骤

1. **把自我指控还原为具体需要**　输入：用户的自贬原话（如「我太粘人/软弱」）→ 输出：具体情境 + 未被满足的依恋需要（对应 R1、R2）。
   - 追问最近一次触发自责的具体时刻、你当时希望对方做什么、对方实际怎么回应；把评价词替换成可观察的需要陈述。
   - 🔴 **CHECKPOINT**：若用户只给「我很黏/我很软弱/我有病」等抽象标签、拿不出具体事件 → 停在事实收集层，先请用户补出最近一次的具体时刻；若始终给不出，只做情绪陪伴，不硬套理论。
2. **区分「需要正当性」与「回应缺失」**　输入：步骤 1 的具体需要与伴侣回应 → 输出：生理设定校准（R6、R7）+ 文化偏见拆解（R4、R5）+ 回应缺口判定（R2）。
   - 用 R1、R6、R7 点明求助靠近是生物设定而非道德缺陷；用 R5 厘清日常亲密需要不等于病理化「共依赖」；对照 R2 判断「显得黏」是否源自长期未获回应。
   - 🔴 **CHECKPOINT**：若用户把「依赖是生物事实」外推成「他必须随叫随到、24 小时秒回」→ 立即校准：需要本身正当 ≠ 要求伴侣无限可用，具体频率与方式必须双方协商。
3. **评估安全基地（secure base）状态并做安全核查**　输入：伴侣跨次回应模式 → 输出：安全基地三栏观察结果（可得 / 支撑 / 尊重，见 [references/attach-dependency-not-bad.md](references/attach-dependency-not-bad.md)）+ 安全核查结论（R9、R10）。
   - 核对伴侣是让你更安心敢往外走（R3、R8），还是长期无视、贬低或制造持续紧绷。
   - 🛑 **CHECKPOINT（安全闸）**：若伴侣存在持续贬低、羞辱、控制、威胁、限制自由，或用户出现自伤/伤人意念与急性崩溃 → 立即停止依恋需要分析，转入 B 节安全出口与专业资源，不劝「继续体谅」。
4. **把「羞耻依赖」改写为对等的双向求助动作**　输入：步骤 2 的需要与步骤 3 的安全基地缺口 → 输出：一条具体求助句（我在 X 情境下需要 Y）+ 一条对等回馈承诺（我也愿意在 Z 时支持你），并附可打勾的本周动作（R3、R8）。
   - 明确依赖悖论的双向性：互相当安全基地，而非单向索取或用理论施压；若需完整沟通脚本，路由至 `attach-secure-communication`。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 用「生物学」给越界索取开脱 | 「书上说依赖是生物事实，所以他必须随时秒回」 | 🛑 用 R3、R7 校准：依赖是设定 ≠ 要求对方无限可用；区分需要正当性与具体边界 |
| 把理论当武器指控伴侣 | 「你不满足我就是没给我当安全基地」 | 🛑 禁用理论施压，改为具体需要表达（转 `attach-secure-communication`） |
| 忽视关系中的伤害与控制 | 伴侣持续贬低/冷暴力，用户却自责「是我太黏」 | 🛑 立即停止自我检讨，转 `attach-breaking-up` 并核查安全出口 |
| 盲目套用「共依赖」自我贴标签 | 「我需要他抱一下，我就是病态共依赖」 | 🛑 引 R4、R5 纠偏：共依赖原针对物质滥用家庭，日常依恋需要不是病 |
| 拿群体研究当个体医学诊断 | 「我血压高/心慌肯定是因为他不爱我」 | 🛑 明确 R6、R10 是研究层面的群体规律，身体症状须交由医生评估 |
| 急性心理危机仍做理论拆解 | 用户陷入严重惊恐、抑郁或自伤意念 | 🛑 立即中止框架练习，只做陪伴稳定并转专业医疗/危机热线 |

**如果 X 失败 → Y**：
- 如果用户只给自我贬低标签、缺少具体情境 → 追问最近一次「觉得自己太黏」的具体时间与对方回应；仍缺则停在陪伴层，不硬给结论。
- 如果用户要求用本理论逼伴侣服从或提供操控话术 → 拒绝操控诉求，说明依赖悖论要求双向自愿（R3），转 `attach-secure-communication`。
- 如果核查中发现伴侣有暴力、恐吓、控制或用户有自伤/崩溃危机 → 立即中止分析，走安全出口与专业资源（中国大陆 110/120，心理援助热线 12320 转精神卫生；美国 988 / 反家暴热线 1-800-799-7233）。
- 如果用户追问原书以外的生理/医学细节或引文未在 R1–R10 命中 → 回查 `sources/attached.txt` 核验；书外医学问题明说边界，不编造出处。

**边界规则**：
1. **不做诊断**：没有任何一种依恋需要或风格本身是病态；生理研究结论不替代个体医疗诊断。
2. **双向对等**：「依赖是设定」不等于单向索取，任何求助都要留出对方也有需要的空间。
3. **事实优先于自责**：先看伴侣是否提供安全基地（R9），再评估互动缺口。
4. **人身安全高于一切**：遇暴力、控制、急性危机优先安全出口。

**自查清单**：
- [ ] 我已把「我太黏」还原成具体情境下的具体需要
- [ ] 我分清了「需要正当」与「伴侣回应缺失」
- [ ] 我的求助句具体清晰，没有用理论指控或操控对方
- [ ] 我同步写出了「我也愿意怎样支持对方」的对等承诺
- [ ] 我已核对关系中不存在暴力、控制或急性心理危机

## 📖 练习手册

1. **未满足需要日志**：用 [references/attach-dependency-not-bad.md](references/attach-dependency-not-bad.md) 连续 3 天记下你想靠近伴侣的具体时刻、真实需要与对方回应。
2. **羞耻句改写**：把你最常骂自己的一句话（如「我怎么这么没出息」）改写成「我在 X 压力下需要 Y 支持，这是正常的依恋信号」。
3. **安全基地双向表**：在工作纸中并排写出「我希望他怎么接住我」与「我能怎么成为他的安全基地」，选 1 条本周落地。
4. **Karen & Tim 推演**：回想最近一次情绪升级，写下「如果我更早说出需要、对方更早回应，结果会有何不同」。

## 🚫 反例黑名单（不要做的事）

1. **用「共依赖」给正常情感求助贴病态标签**——把针对物质滥用家庭的概念滥用到普通关系（R5）。
2. **拿「生理单元」当理由要求伴侣 24 小时随叫随到、查岗或情绪勒索**——混淆需要正当性与边界尊重。
3. **在伴侣长期贬低、控制或暴力时仍劝用户「多理解、自己消化」**——必须优先安全出口。
4. **用「独立」名义压抑全部求助并羞辱自己**——违背依赖悖论（R3），反而放大内耗。
5. **把脑成像与血压研究结论当作个体临床诊断**——身体与精神急性症状必须交由专业医生。
6. **只索取不回馈**——把安全基地当单行道，忽略双方互为港湾的前提。

## 灰色地带

- **用户在个人或伴侣治疗中**：若本框架解读与治疗师方案存在差异，优先遵循治疗师判断。
- **求助与测试混在一起**：用户嘴上说「我只是需要安慰」，实际在做冷战试探或惩罚——先区分「直说需要」与「抗议行为」，必要时转 `attach-anxious-style` 或 `attach-secure-communication`。
- **伴侣客观长期不可用**（如重病、异地高强度工作、成瘾恢复期）：既不把用户需要说成「太作」，也不简单指责伴侣不爱；同时正视需要的正当性与现实约束，评估外部支持网。
- **家庭与文化对「独立」的高压期待**：尊重用户所处文化语境，不硬推对抗，先在内心撤掉羞耻感，再在亲密关系内小步协商。
