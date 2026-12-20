---
name: mindset-false-growth-check
description: 当用户自称在用成长型思维、把「努力最重要」挂嘴上很久，但成绩或关系没起色、越努力越焦虑、一见效就松懈，或怀疑自己只是在「表演成长」时使用（触发词：假成长、假成长型思维、越努力越焦虑、光努力没效果、只夸努力、见效即停、口头成长型）。依据《Mindset》第2/7/8章对照四种假成长失效形态，定位最先要改的一个替换动作并配 when/where/how 与复燃点；不做人格定罪，不替代心理与医疗评估。
input_schema:
  required: [claimed_practice, evidence_of_gap, effort_target]
  optional: [duration, context, who_benefits]
output_schema:
  primary:
    diagnosis: string
    why_it_stalls: string
    first_replacement: string
  secondary: [checklist_result, what_to_keep, cautions]
---

# 假成长审计：你的「成长型」是在成长，还是在表演成长

**来源**：《Mindset》第2章 Turning Knowledge into Action / Questions and Answers、第7章 Knight / Summitt / Wooden、第8章 Effort Gone Awry / More About Change ｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-false-growth-check.md](references/mindset-false-growth-check.md)

## 触发条件

**应该触发**：
- 用户说「我看了成长型思维的书/课，也在用，但成绩/关系没起色」
- 用户或家长把「努力最重要」挂嘴上，行动却是延长学习时间、加报班，越搞越焦虑
- 用户发现自己一达成阶段目标就松懈停练、绝不多走一步
- 用户说「我很努力了」却拿不出换过什么方法或策略
- 用户怀疑自己的「成长型思维」是不是只停留在话术层

**不应触发**：
- 判断某一次具体时刻的读法（固定型还是成长型） → 走 `mindset-reaction-diagnosis`
- 改写夸奖或反馈孩子/成人的具体话术 → 走 `mindset-process-praise`
- 针对单一触发点做旧句→新句→计划改写 → 走 `mindset-trigger-reframe`
- 用户处于急性焦虑、重度抑郁或被过度努力拖垮身体的状态 → 先走 B 节安全兜底，停审减负并指向专业支持

## R：原文锚点

1. "Sometimes the problem with a child isn’t too little effort. It’s too much. And for the wrong cause."（《Mindset》第8章 Effort Gone Awry）
2. "It’s not that Knight had a fixed mindset about his players’ ability. He firmly believed in their capacity to develop. But he had a fixed mindset about himself and his coaching ability. The team was his product, and they had to prove his ability every time out."（《Mindset》第7章 Coaches: Winning Through Mindset）
3. "But they can’t put this into practice because their basic mindset—their belief in fixed traits—is telling them something entirely different: that success is about being more gifted than others, that failure does measure you"（《Mindset》第2章 Turning Knowledge into Action）
4. "No! It’s true that effort is crucial—no one can succeed for long without it—but it’s certainly not the only thing. People have different resources and opportunities."（《Mindset》第2章 Questions and Answers）
5. "Not just lip service to the idea that all children can learn, but a deep desire to reach in and ignite the mind of every child."（《Mindset》第7章 Teachers (and Parents)）
6. "what they accomplished through practice, study, persistence, and good strategies."（《Mindset》第7章 Parents (and Teachers)）
7. "Success lulls you. It makes the most ambitious of us complacent and sloppy."（《Mindset》第7章 Pat Summitt）
8. "Beware of success. It can knock you into a fixed mindset: “I won because I have talent. Therefore I will keep winning.”"（《Mindset》第7章 Pat Summitt）
9. "“Did I win? Did I lose? Those are the wrong questions. The correct question is: Did I make my best effort?”"（《Mindset》第7章 John Wooden）
10. "What’s more, it’s not as though the fixed mindset wants to leave gracefully."（《Mindset》第8章 More About Change）

## I：核心解释

1. **口头化（lip service）**：书里明言不能只停在口头赞同（R5）；若遇难事时底层的固定型信念仍在运作，嘴上的成长型口号就落不了地（R3）。
2. **只夸努力、不换策略**：过程导向原话明确包含「good strategies（好策略）」（R6），且第2章专门声明努力关键但绝不是唯一因素，资源、机会与方法同样重要（R4）。只加时长不改方法，就会越努力越焦虑。
3. **见效即停（成功催眠）**：Pat Summitt 警告「成功会催眠你，把最有野心的人变得自满松懈」（R7），甚至把人一巴掌打回固定型思维（R8）。
4. **努力在为「证明自己」服务**：最隐蔽的假成长——有时问题不是努力太少，而是努力过多且用错了目的（R1）；教练 Bobby Knight 相信球员能发展，却把球队当成证明自己执教能力的工具（R2）。个人版就是拼命卷时长，只为「别让人看出我不行」。
5. **旧读法不会体面退场**：固定型思维过去曾为人提供过自尊公式，它不会体面离开（R10）；因此审计不是给自己定罪，而是识别旧交易何时又在收利息。
6. **真成长的硬判据**：不是顺境里喊口号，而是遇难时能不能用 Wooden 的问题「我是否尽了全力并持续调策略」（R9）替代「我赢了吗/我是不是很差」。

## A1：来源应用

- **正面判据（第7章 John Wooden）**：不问「我赢了吗？我输了吗？」，改问「我是否尽了最大努力、是否在练习中拒绝糊弄（coasting）？」（R9）。
- **家庭/个人餐桌三问（第8章）**：把对话从结果比较转到过程复盘——① "What did you learn today?" ② "What mistake did you make that taught you something?" ③ "What did you try hard at today?"
- **遇难退缩即刻识破（第2章 Grow Your Mindset）**：当任务变难、突然感到累/烦/饿/头晕想逃时，书里明说别骗自己，"It's the fixed mindset"，识破后换小步继续。
- **不把成长型当全能药（第2章 Q&A）**：成长型只告诉你技能可发展，不保证必然升职或成功，也不强迫你改变个人偏好与价值观。

## A2：典型触发场景

- 「我天天加班/刷题到半夜」，却从没换过方法、复盘错因或请教别人
- 报了一堆课、收藏了一堆书，学完就收手，从不抠透没懂的地方
- 孩子考进重点班或项目刚拿到一次好成绩，全家/团队松口气，练习立刻停摆
- 嘴上说「失败是礼物」，真遇到一次失败就整晚刷手机逃避
- 把「我还在成长中」当成不兑现承诺、不承担责任的挡箭牌

## E：执行步骤

先打开审计工作纸 [references/mindset-false-growth-check.md](references/mindset-false-growth-check.md)，按以下 5 步完成审计：

1. **把口号翻译成可检验的行为**
   输入：用户自述的成长型做法与受阻事实（`claimed_practice`、`evidence_of_gap`、`effort_target`） → 输出：一句可核验的行为陈述（例：「我相信努力重要，所以我每天把刷题延长到 23 点」）。
   - 不接受抽象口号；必须写出「最近 7 天实际做了什么动作」。

2. **逐条对照四种假成长失效形态**
   输入：步骤 1 的行为陈述 + 实际过程细节 → 输出：四项审计结果（`diagnosis` + `why_it_stalls`），标明命中哪几种：
   - ① **口头化**：遇难事时底层判断方式是否仍按「证明/怕丢脸」走（R3、R5）？
   - ② **只拼努力无策略**：有没有换方法、拆错因、找资源，还是只加时长（R4、R6）？
   - ③ **见效即停**：上次拿到小成绩后是否立刻松懈停练（R7、R8）？
   - ④ **努力为证明自己服务**：努力的观众是谁？是为了弄明白，还是为了不被看扁（R1、R2）？
   - 🔴 **CHECKPOINT（第④型防羞耻拦截）**：若命中第④种（努力为证明自己），必须在步骤 3 给出具体替换动作；若用户因此陷入自我攻击（「原来我一直在演、我很虚伪」），立即引 R10 纠偏——旧读法曾保护过你，这是行为审计不是人格定罪。

3. **按优先级锁定「最先改的 1 个替换动作」**
   输入：命中的失效形态 → 输出：唯一一个最小替换动作（`first_replacement`，要求 5 分钟内可启动），并保留目前有效的部分（`what_to_keep`）。
   - 排序规则：先改「为证明自己而拼 → 为弄明白而拼」（第④种最消耗） → 次补策略与换方法（第②种） → 再设成功后 24 小时续做动作（第③种） → 最后改口头表达（第①种）。
   - 🔴 **CHECKPOINT（单点约束）**：若用户想同时改掉全部四种，立即拦住——一次只改 1 个动作，多改等于不改。

4. **给替换动作装上 when / where / how**
   输入：步骤 3 的唯一替换动作 → 输出：精确到时间、地点、具体做法的执行句（填入工作纸 [references/mindset-false-growth-check.md](references/mindset-false-growth-check.md) §C；若需深练具体触发点改写，可衔接 `mindset-trigger-reframe`）。

5. **预设「旧读法复燃点」与第一动作**
   输入：步骤 4 的计划 → 输出：1 个可观察的复燃信号（如「又开始只加时长不问人」或「考完一次好成绩就停练 3 天」）+ 触发该信号时的第一纠偏动作（依据 R10）。
   - 🛑 **CHECKPOINT（身心过载拦截）**：核查用户是否已出现持续失眠、躯体化不适（呕吐/胃痛/崩溃）或自伤念头；一旦命中，立即停止审计与加码，转 B 节安全兜底并减负就医。

> **输出纪律**：先给 2–3 句结论速览（命中形态 + 停滞根因 + 最先改的 1 个动作），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把审计变成自我定罪 | 「原来我全是假的，我真失败」 | 引 R10 纠偏：固定型曾是旧的自尊公式，审计只审「做法」，不判人格 |
| 把「努力」万能化 | 「没起色肯定是我还不够拼，再熬两小时」 | 引 R4、R6 叫停：努力不是唯一因素，资源、机会与换策略缺一不可 |
| 身心已报警还继续加码 | 持续失眠、胃痛呕吐、情绪崩溃仍强撑「要成长」 | 🛑 立即停止审计与任何努力加码，转为减负 + 就医/专业心理咨询 |
| 用「我在成长」逃避现实责任 | 把成长型当挡箭牌，不兑现承诺、不修复错误 | 明确指出成长型要求诚实承担与具体修复动作，退回可验收行为承诺 |
| 拿假成长审计去攻击别人 | 指责同事或家人「你那是假成长型」 | 立即叫停：本工具只用于审计自己的做法，不用于给他人贴标签 |

**如果 X 失败 → Y**：
- 如果用户已出现持续情绪低落、自伤念头或被过度努力拖出躯体症状 → 立即停止审计，转为减负并给出专业医疗与心理援助资源。
- 如果用户只说「我好像没进步」却给不出最近 7 天的具体做法 → 退回步骤 1 追问具体行为与对比事实，不凭空下诊断。
- 如果用户实为「真成长只是尚未到出结果周期」 → 引 R4 说明努力与资源/周期的关系，不误判为假成长，保护正在形成的好习惯。
- 如果用户问的是某一次具体受挫瞬间的读法判定 → 分流到 `mindset-reaction-diagnosis`；问如何夸奖他人 → 分流到 `mindset-process-praise`。

**边界规则**：
1. **只审做法，不判人格**：不给任何人贴「假成长型人」的身份标签。
2. **成长型不强迫改变一切**：不要求改变个人偏好、价值观，也不保证必然升职或成功（R4）。
3. **允许合理休息**：区分「见效即停、自满松懈（R7/R8）」与「阶段恢复后带着新问题回来」。
4. **安全兜底**：若出现持续情绪低落、自伤念头或被努力拖垮身体，停止审计并联系专业人员（心理咨询师、精神/心理科门诊）；中国大陆可拨 **12356** 或 **010-82951332**，紧急拨 **120 / 110**。本流程不做诊断、不保证疗效。

**自查清单**：
- [ ] 已把成长型口号翻译成最近 7 天可检验的具体行为
- [ ] 已逐条核对四种失效形态并说清命中的原书依据（R1–R8）
- [ ] 已分清「拼时长」与「换策略/找资源」，且未把审计变成自我羞辱
- [ ] 本次只锁定 **1 个** 5 分钟内可启动的替换动作，并写了 when/where/how
- [ ] 已写明「旧读法复燃信号」与第一动作（R10），且确认无身心过载危机

## 📖 练习手册

1. **努力—策略双栏记账**（对应工作纸 §B）：连续 5 天，每天记下「今天投入了什么努力」与「今天换了什么方法 / 请教了谁」。若连续 5 天只有前栏无后栏，直接命中第②型。
2. **成功后 24 小时续做清单**（对应工作纸 §C）：每拿到一次好成绩或表扬，24 小时内完成 1 件续做动作（复盘 1 处隐患 / 加难一档 / 讲给别人听），对照 R7、R8 防止成功催眠。
3. **睡前餐桌三问**（A1 来源）：每天用 3 分钟自答或与家人互问——「今天学到了什么？」「哪个错误教了我一件事？」「今天在哪件事上认真调了方法？」。

## 🚫 反例黑名单（不要做的事）

1. 拿「假成长」标签去指责、羞辱孩子、伴侣或同事。
2. 把「你是假成长型」当成对用户本人的身份结论。
3. 在身体或情绪已经报警（失眠、躯体化、崩溃）时继续推「再坚持一下」。
4. 把成长型变成新一轮绩效考核标准（「你怎么还没长成」）。
5. 只指出四类毛病却不落到唯一一个 5 分钟可启动的替换动作，让用户陷入更深的自我怀疑。
6. 忽略资源、机会与方法差异，把所有没起色都归咎于「努力不够」（违背 R4）。

## 灰色地带

- **真成长但尚未见效**：学习曲线存在滞后期，若用户确实在持续复盘、换策略、求助，不误判为假成长，用 R4 保护其正在形成的习惯。
- **高要求家庭或高压职场环境**：区分「高标准 + 教方法」（Wooden 式，R9）与「高标准 + 只加码施压」（Effort Gone Awry，R1），帮用户看清压力来源再定动作。
- **合理休息 vs 见效即停**：停下来休息本身不是问题，判据是休息后「是回到固定型自满比较（R8）」，还是「带着下一个具体问题回到练习」。
- **同时需要外部资源而非心态调整**：若卡点纯粹是缺少关键工具、资金或专业指导（R4），直接把「找资源/换环境」设为第一动作，不用心态话术硬扛。
