---
name: attach-style-reading
description: 依恋风格两轴判读与观察。当用户想弄清「我/他到底是安全型、焦虑型还是回避型」「为什么一谈恋爱就变个人」「对方为什么忽冷忽热」「我们是不是焦虑-回避组合」时使用；依据《Attached》第 1、3、4 章的「亲密回避 × 关系焦虑」两轴框架与五条黄金法则（Golden Rules），基于具体可观察互动读出倾向位置与待观察清单。不做临床诊断、不贴死标签，遇暴力或控制优先安全出口。
input_schema:
  required: [target_person, relationship_context, observed_behaviors]
  optional: [self_report_feelings, conflict_reactions, past_patterns]
output_schema:
  primary:
    intimacy_avoidance: string
    relationship_anxiety: string
    likely_style: string
  secondary: [evidence_notes, uncertainty_flags, follow_up_questions]
---

# 依恋风格判读：两条轴，看清你或他在关系里靠多近

**来源**：`sources/attached.txt`（《Attached》第 1 章 + 第 3 章「Step One: What Is My Attachment Style?」+ 第 4 章「Step Two: Cracking the Code—What Is My Partner’s Style?」）｜证据等级：firsthand｜速查与工作纸：[references/attach-style-reading.md](references/attach-style-reading.md)

## 触发条件

**应该触发**：
- 「我好像一谈恋爱就变得特别粘人，这不是平时的我」
- 「他到底是不是喜欢我？为什么他忽冷忽热」
- 「我是安全型还是焦虑型？怎么判断我和他合不合适」
- 「为什么每段关系我都陷得特别深/总想逃」
- 「怎么看出约会对象是不是回避型或安全型」

**不应触发**：
- 精神科急性症状（抑郁发作、惊恐、自伤意念）→ 先转专业评估
- 用户只想倾诉情绪、没有想理解互动模式 → 先倾听陪伴
- 纯外部现实问题（异地政策、家人反对、工作变动）且不涉及亲密模式 → 不属本 skill
- 要「怎么让他主动回消息」这类操控技巧 → 拒绝操控，转 `attach-secure-communication`
- 存在暴力、威胁或限制自由 → 先走安全出口

## R：原文锚点

1. "Basically, secure people feel comfortable with intimacy and are usually warm and loving; anxious people crave intimacy, are often preoccupied with their relationships, and tend to worry about their partner’s ability to love them back; avoidant people equate intimacy with a loss of independence and constantly try to minimize closeness."（《Attached》· 第 1 章 · 第 21 行）
2. "None of the attachment styles is in itself seen as “pathological.”"（《Attached》· 第 1 章 · 第 31 行）
3. "Attachment styles are stable but plastic."（《Attached》· 第 3 章 · 第 69 行）
4. "If you scored high on more than one attachment style, you may find it helpful to learn that two dimensions essentially determine attachment styles: • Your comfort with intimacy and closeness (or the degree to which you try to avoid intimacy). • Your anxiety about your partner’s love and attentiveness and your preoccupation with the relationship."（《Attached》· 第 3 章 · 第 77 行）
5. "There is no one type of personality that is avoidant, nor one that is either secure or anxious."（《Attached》· 第 4 章 · 第 101 行）
6. "Determine whether s/he seeks intimacy and closeness. Assess how preoccupied s/he is with the relationship and how sensitive s/he is to rejection. Don’t rely on one “symptom,” look for various signs. Assess his/her reaction to effective communication. Listen and look for what he or she is not saying or doing."（《Attached》· 第 4 章 · 第 109 行）
7. "That is why there is no one characteristic that can establish someone’s style but rather a combination of behaviors and attitudes that together create a coherent pattern. It is the whole picture that tells the true story."（《Attached》· 第 4 章 · 第 103 行）
8. "However, expressing your needs and true feelings can be a useful litmus test of the other person’s capacity to meet your needs."（《Attached》· 第 4 章 · 第 103 行）
9. "What goes unsaid or undone by your partner can be just as informative as what he or she is doing and saying."（《Attached》· 第 4 章 · 第 105 行）

## I：核心解释

1. **依恋风格是两条轴上的位置，不是静态标签**：横轴为「亲密回避」（靠近是否自在，还是想拉开距离），纵轴为「关系焦虑」（是否常担心对方不够爱、反复琢磨关系）（R4）。两轴交叉形成安全、焦虑、回避与少见的焦虑-回避混合四种位置（R1）。
2. **非病态且稳定但可塑**：没有任何一种依恋风格本身被视为病态（R2）；它们在时间上相对稳定，但会随重要关系与刻意练习移动（R3）。
3. **判读不看外向/内向性格**：性格外向自信的人可能极度渴望亲密，内向寡言的人也可能安全自在——没有哪种人格外表天然对应某一种依恋风格（R5）。
4. **看整体模式，不抓单一症状**：单凭一次晚回消息或一个举动不足以定性，必须把多个情境中的态度与行为拼成一致模式（R6、R7）。
5. **五条黄金法则（Golden Rules）的判读顺序**：先看是否寻求亲密靠近，再看对拒绝的敏感度，三看多点证据组合，四看面对真实需要表达时的实时反应（R8），五看「没说与没做的事」（R9）。

## A1：来源应用

- **两维四象限自评（第 3 章 · 第 77 行）**：低回避 + 低焦虑 = 安全；低回避 + 高焦虑 = 焦虑；高回避 + 低焦虑 = 回避；高回避 + 高焦虑 = 焦虑-回避混合。完整象限速查见 [references/attach-style-reading.md](references/attach-style-reading.md)。
- **五条黄金法则交叉核对（第 4 章 · 第 109 行）**：按「寻求亲密 → 拒绝敏感 → 多信号模式 → 有效沟通试金石 → 未说未做」逐项登记证据。
- **判读后分流**：焦虑自助 → `attach-anxious-style`；回避自助 → `attach-avoidant-style`；安全姿态 → `attach-secure-style`；约会红灯抉择 → `attach-dating-signals`；焦虑-回避循环 → `attach-anxious-avoidant-trap`。

## A2：典型触发场景

- 约会几次后反复琢磨「他忽冷忽热到底什么意思」
- 当面很亲近、一分开就冷淡，拿不准属于回避还是慢热
- 自己单身时很稳、一恋爱就焦虑，想定位自己的两轴位置
- 伴侣常说「你想太多、太黏」，想核对双方的依恋落差
- 怀疑两人陷入「一追一逃」，想先摸清各自倾向

## E：执行步骤

1. **收集 2–3 个具体互动情境，拒接抽象泛化**　输入：用户描述的观察对象与关系背景 → 输出：2–3 件可观察的具体互动事实（何时、发生了什么、各自反应）。
   - 核对是否存在跨次重复的行为模式，不以单次事件定性（R7）。
   - 🔴 **CHECKPOINT**：若用户只给「他忽冷忽热」「我很粘人」等抽象词且拿不出具体事件 → 停在取证层，追问最近两次具体互动；若始终给不出具体事实，停止归类，只说明两轴观察框架。
2. **沿「亲密回避 × 关系焦虑」两轴定位**　输入：步骤 1 的具体互动 → 输出：亲密回避线索列表 + 关系焦虑线索列表 + 初步象限位置（R1、R4）。
   - 剔除性格刻板印象（外向/内向、性别假设），只看靠近时的舒适度与分开/冷淡时的担忧度（R5）。
3. **用五条黄金法则交叉验证，并做安全核查**　输入：步骤 2 的两轴清单 → 输出：五条法则逐项核对结果（见 [references/attach-style-reading.md](references/attach-style-reading.md)）+ 倾向命名与不确定项（R6、R8、R9）。
   - 重点补查第 5 法则（没说、没做的事，R9）与第 4 法则（说出需要时的反应，R8）。
   - 🔴 **CHECKPOINT**：若焦虑与回避线索同时偏强、或样本不足难以分清 → 禁止硬贴单一标签，如实报告两轴并存位置与不确定项（R4、R7）。
   - 🛑 **CHECKPOINT（安全闸）**：若用户描述中出现殴打、威胁、跟踪、限制自由或严重控制，或用户本人出现自伤/急性崩溃 → 立即停止风格判读，转入 B 节安全出口与专业资源。
4. **交付观察清单与下一步路由**　输入：步骤 3 的倾向读数与不确定项 → 输出：下次互动重点观察的 2–3 个具体信号 + 对应后续 skill 分流，并重申「稳定但可塑」（R3）。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把依恋类型当终身人格标签 | 「我就是回避型，注定不适合恋爱」 | 🛑 用 R3、R4 去标签：类型是两轴快照，稳定但可塑 |
| 凭单一症状给对方下诊断 | 「他一次没回消息肯定是回避型」 | 🛑 引 R7 纠偏：单次症状不算数，须收集多点一致模式 |
| 拿性别或性格刻板印象套类型 | 「男人都回避、内向的人都回避」 | 🛑 引 R5 纠偏：没有特定性格或性别天然对应某一种风格 |
| 用类型替越界行为开脱 | 「我是焦虑型，所以查岗/连环打没问题」 | 🛑 明确类型只解释自动倾向（R2），绝不豁免行为责任 |
| 线索模糊却强行归类三选一 | 高焦虑+高回避并存，硬归成单一类型 | 🛑 回到两轴原貌（R4），如实标注混合倾向与不确定项 |
| 暴力/控制情境仍做风格判读 | 伴侣威胁限制自由，仍在分析他是否回避 | 🛑 立即安全出口，停止风格分析 |

**如果 X 失败 → Y**：
- 如果用户仅提供泛化印象而无具体互动 → 追问最近两次具体事件（何时、谁做了什么、怎么收尾）；仍缺则只提供工作纸供用户后续记录，不下风格结论。
- 如果用户意图是「证明对方有病/不可救药」或索要操控话术 → 拒绝定罪与操控，引 R2 说明非病态定位，只描述互动模式或转 `attach-secure-communication`。
- 如果发现暴力、威胁、跟踪、限制自由或精神科急性症状 → 立即中止判读，转安全出口与专业医疗/危机热线（中国大陆 110/120，心理援助热线 12320 转精神卫生；美国全国反家暴热线 1-800-799-7233 / 988）。
- 如果用户追问的细则未在 R1–R9 命中 → 回查 `sources/attached.txt` 第 1、3、4 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **不做临床诊断**：依恋风格不是病理诊断（R2），不给任何人贴「有病/没救」标签。
2. **两轴优先于标签**：先报亲密回避与关系焦虑两轴证据（R4），再给倾向命名与保留的不确定。
3. **判读服务于选择，不服务于改造**：重点是看清互动匹配度，而非替对方「治病」。
4. **人身安全高于一切**：暴力、控制、急性危机优先安全出口。

**自查清单**：
- [ ] 我手上有 2–3 个具体互动情境，不是抽象印象
- [ ] 我分别列出了「亲密回避」与「关系焦虑」两条轴的证据
- [ ] 我对照过五条黄金法则，没有只凭单一行为定性
- [ ] 我给的是两轴快照与待观察项，没有给人贴死标签
- [ ] 我已核对不存在暴力、控制或急性心理危机

## 📖 练习手册

1. **两轴自评打点**：用 [references/attach-style-reading.md](references/attach-style-reading.md) 给自己的「亲密回避」与「关系焦虑」定位，写下各 2 条具体生活证据。
2. **五条黄金法则核对**：针对你正在观察的对象，逐条填写五条法则观察表，特别补齐第 5 条「他没说、没做的事」。
3. **单症状纠偏**：挑一个你最容易秒下结论的行为（如晚回消息），写出至少 2 种非依恋解释，练习不凭单点定罪。
4. **一次试金石记录**：用直接不指责的方式表达 1 条小需要（R8），记录对方实时回应并归档。

## 🚫 反例黑名单（不要做的事）

1. **给用户或伴侣贴「回避型没救」「焦虑型有病」等宿命或病态标签**——违背 R2、R3。
2. **只看一次晚回消息或一次吵架就下定论**——违背 R7 多信号原则。
3. **用「男人都回避、女人都焦虑」或内向/外向刻板印象推断类型**——违背 R5。
4. **把风格判读变成操控指南（教用户欲擒故纵、故意冷落）**——违背有效沟通与真实原则。
5. **忽略混合型（高焦虑 + 高回避）强行塞进三选一**——扭曲 R4 两轴事实。
6. **在暴力、控制或精神科急性危机下继续做风格判读**——必须立即转安全出口或专业医疗。

## 灰色地带

- **用户在心理治疗中**：若本框架的两轴读数与治疗师的临床评估冲突，优先遵循治疗师判断。
- **用户想拿判读「证明伴侣有错」**：先区分「想看清互动模式」与「想收集罪证判刑」；若属后者，停下归类，只还原具体互动事实。
- **情境性应激 vs 长期风格**：刚经历分手、丧亲、裁员或高压期时，人可能短暂变黏或变冷，须看跨时间、跨情境模式，不以特殊时期定性。
- **混合型（高焦虑 + 高回避）**：同时渴望靠近又害怕受伤，须两条线并行解读，不简化为单一标签。
