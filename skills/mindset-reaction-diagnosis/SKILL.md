---
name: mindset-reaction-diagnosis
description: 当用户在「失败/出错、需要付出努力、被批评、看到别人成功」这四类具体时刻卡住，冒出「我就是不行/如果聪明就不用这么费劲/他在否定我」等独白时使用（触发词：固定型还是成长型、证明自己还是发展自己、四时刻诊断、遇事第一反应、看别人成功难受、失败就觉得完了）。依据《Mindset》第1/2/8章用原话对照法定位此刻读法并点明它会把人带向哪里；只判此刻读法不贴人格标签，不替代心理评估。
input_schema:
  required: [moment_type, user_reaction, inner_monologue]
  optional: [context, past_pattern, audience]
output_schema:
  primary:
    mindset_reading: string
    what_the_moment_means: string
    where_it_leads: string
  secondary: [growth_reading, first_step, cautions]
---

# 四时刻读法诊断：你此刻在「证明自己」还是「发展自己」

**来源**：《Mindset: The New Psychology of Success》第1章 The Mindsets、第2章 Inside the Mindsets、第8章 Mindsets Go Further ｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-reaction-diagnosis.md](references/mindset-reaction-diagnosis.md)

## 触发条件

**应该触发**：
- 考砸、项目失败或被拒后脱口而出「我就是不行」「我是个失败者」「我完了」
- 面对难题时想「如果我真聪明/有天赋，就不用这么费劲」
- 被批评后第一反应是「他在否定我这个人」，整段复述都在自证清白
- 看到同事、朋友或同龄人成功，心一沉并想「我怎么这么差」「这本来该是我」
- 想弄清「自己遇事的自动读法到底是固定型还是成长型，接下来会把我带向哪里」

**不应触发**：
- 改写给别人表扬或安慰的具体话术 → 走 `mindset-process-praise`
- 审计自己是不是口头「假成长型」 → 走 `mindset-false-growth-check`
- 已有明确触发情境，要做独白改写 + when/where/how 行动计划 → 走 `mindset-trigger-reframe`
- 处于急性抑郁、自伤或危机状态 → 立即走 B 节安全兜底，不做读法诊断

## R：原文锚点

1. "When you enter a mindset, you enter a new world. In one world—the world of fixed traits—success is about proving you're smart or talented. Validating yourself. In the other—the world of changing qualities—it's about stretching yourself to learn something new. Developing yourself."（《Mindset》第2章 Inside the Mindsets）
2. "In one world, failure is about having a setback. Getting a bad grade. Losing a tournament. Getting fired. Getting rejected. It means you're not smart or talented. In the other world, failure is about not growing. Not reaching for the things you value. It means you're not fulfilling your potential."（《Mindset》第2章 Inside the Mindsets）
3. "In one world, effort is a bad thing. It, like failure, means you’re not smart or talented. If you were, you wouldn’t need effort. In the other world, effort is what makes you smart or talented."（《Mindset》第2章 Inside the Mindsets）
4. "People with the fixed mindset tell us, 'If you have to work at something, you must not be good at it.' They add, 'Things come easily to people who are true geniuses.'"（《Mindset》第2章 Mindsets Change the Meaning of Effort）
5. "The fixed mindset creates an internal monologue that is focused on judging: 'This means I'm a loser.' 'This means I'm a better person than they are.' 'This means I'm a bad husband.' 'This means my partner is selfish.'"（《Mindset》第8章 Mindsets Go Further）
6. "Mindsets are just beliefs. They’re powerful beliefs, but they’re just something in your mind, and you can change your mind."（《Mindset》第2章 Inside the Mindsets）
7. "When I asked people with the fixed mindset, this is what they said: “I’d feel like a reject.” “I’m a total failure.” “I’m an idiot.” “I’m a loser.”"（《Mindset》第1章 A View from the Two Mindsets）
8. "The C+ would tell me that I’d have to work a lot harder in the class, but I have the rest of the semester to pull up my grade."（《Mindset》第1章 A View from the Two Mindsets）
9. "If you like it, by all means keep it. This book shows people they have a choice by spelling out the two mindsets and the worlds they create."（《Mindset》第2章 Questions and Answers）

## I：核心解释

1. **同一事件，进入两个不同的世界**：固定型把事件读成对固定特质的测量（证明自己聪明或有天赋），成长型把事件读成对过程的反馈（拓展能力、发展自己）（R1、R2）。
2. **四时刻是暴露读法的四个探针**：失败、需要努力、被批评、看见别人成功——这四个时刻最容易激活评判式内心独白（R5）。
3. **「需要努力」在固定型里是红灯**：固定型把费劲当成「没天赋」的证据（R3、R4），因此遇难倾向于少努力、躲藏、甩锅、保面子；成长型把努力当成点燃能力的方式。
4. **读法是此刻的信念，不是终身人格标签**：书里明言心态只是头脑里的信念，随时可以改主意（R6），且一个人在智力与性格上的读法可以不同，不必一刀切。
5. **失败依然会痛，区别只在于不被定义**：成长型遭遇 C+ 或挫折同样难受，但不把自己判成「彻底失败者」（R7 vs R8），而是看见还剩半学期可以追。

## A1：来源应用

- **温和挫折并排对照法（第1章 C+ 期中测验案例）**：把用户此刻的独白与书里固定型原话（R7）和成长型原话（R8）并排展示，让用户自己认出「这是我」，不替用户贴标签。
- **「什么时候觉得自己聪明？」探针（第2章 When Do You Feel Smart）**：固定型答「不犯错且毫不费力做成时」；成长型答「靠努力攻克以前做不到的事时」。
- **选择权归还（R9）**：书里明确不强迫任何人改心态——把两种读法的走向与代价摊开，用户自选想住进哪个世界。

## A2：典型触发场景

- 收到差评、退稿或面试拒信后，脑内反复替自己辩护
- 一门课或一个项目刚开始变难，立刻想找体面理由退出
- 上级一句模糊反馈，被瞬间听成对整个人价值的判决
- 刷到同龄人升职或发成果，情绪骤降、觉得自己变小
- 明知该举手提问，却因「怕答错暴露我不行」而全程沉默

## E：执行步骤

先打开四时刻诊断工作纸 [references/mindset-reaction-diagnosis.md](references/mindset-reaction-diagnosis.md)，按以下 5 步完成诊断：

1. **锁定具体落入「四时刻」中的哪一个**
   输入：用户的原话与具体场景（`moment_type`、`user_reaction`） → 输出：归类到四时刻之一（①失败/出错 ②需要努力 ③被批评 ④看见别人成功）+ 还原那一刻的具体画面。
   - 🔴 **CHECKPOINT（具体事件检验）**：若用户只说「我最近一直很丧/我觉得自己很差」而给不出具体时刻，停止强套四时刻——先追问最近一次具体发生了什么（谁说了什么、第一句话是什么）；仍拿不出具体事件 → 转 B 节「泛化情绪」分支。

2. **逐字抓出评判式内心独白**
   输入：步骤 1 的具体时刻 → 输出：一句由用户自己补完的内心独白（`inner_monologue`：照 R5 句式「这意味着我是 ___」）。
   - 🛑 **CHECKPOINT（危机信号拦截）**：若独白出现重度自我否定或自伤念头（「活着没意义」「我没救了」「不想存在」），立即停止认知层读法诊断，直转 B 节安全兜底与专业资源。

3. **用书里两组原话并排对照，由用户自行指认**
   输入：步骤 2 的独白 → 输出：读法定位（`mindset_reading` + `what_the_moment_means`，把用户原话与 R1–R4、R7–R8 并排对照，由用户指认此刻处于「证明自己」还是「发展自己」）。
   - 若用户立刻自责「那我就是固定型人格、没救了」，当场引 R6 纠偏：心态只是此刻的信念，不是身份判决书。

4. **点破这个读法接下来会把你带向哪里**
   输入：步骤 3 的指认 + 步骤 1 的时刻 → 输出：后果推演（`where_it_leads`，不做道德评判，只把因果讲透——固定型会推向少努力/躲避挑战/甩锅/保面子；成长型会推向查缺口/换策略/求反馈）。

5. **给出 1 句成长型替换读法 + 最小动作出口**
   输入：步骤 4 的后果推演 → 输出：成长型读法示例（`growth_reading`）+ 1 个最小行动（`first_step`，填入工作纸 §B）；若用户希望进一步把该触发点做成 when/where/how 执行计划，无缝转介 `mindset-trigger-reframe`。

> **输出纪律**：先给 2–3 句结论速览（命中时刻 + 此刻读法定位 + 接下来走向），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 泛化情绪无具体时刻 | 只说「我一直很丧」，给不出最近一次具体事件 | 停在步骤 1，先降级倾听并要回最近一次具体场景，不硬套四时刻 |
| 把读法诊断听成人格判决 | 「所以我就是固定型人格，改不了了」 | 引 R6 纠偏：心态只是头脑里的信念，你是「此刻用了固定型读法」，不是固定型人 |
| 用成长型话术压抑真实痛感 | 「我不该难过，我应该立刻积极起来」 | 引 R2、R8 正常化：成长型遇挫一样会痛，区别是不让失败定义自我 |
| 抑郁或自伤危机信号 | 出现「活着没意义」「活不下去」「想消失」 | 🛑 立即停止读法诊断，转安全兜底，提供专业援助热线并做陪伴 |
| 用「我在成长」掩盖长期不作为 | 嘴上换了成长型词，行动上依然逃避 | 点出成长型落点在行动与学习（R1、R8），直接分流到 `mindset-false-growth-check` |

**如果 X 失败 → Y**：
- 如果出现临床抑郁、自伤、自杀意念或严重躯体/进食信号 → 立即停止读法诊断，转专业评估与心理援助热线。
- 如果用户给不出具体四时刻场景 → 退回步骤 1 补事实，不凭空贴读法结论。
- 如果用户真心喜欢自己当前的固定型读法（如「知道自己擅长什么很踏实」） → 引 R9 不强迫改变，只把代价摆清，选择权留给用户。
- 如果用户拿本诊断去评判伴侣或同事（「我老公就是固定型」） → 立即叫停，拉回「你自己在这一刻的读法」或分流到 `mindset-help-others-change`。

**边界规则**：
1. **只判此刻读法，不判人格**：不给用户贴「固定型人/成长型人」终身标签（R6），不替代心理评估。
2. **读法不是非黑即白**：一个人在不同领域（智力 vs 性格 vs 关系）读法可能不同，禁止一刀切。
3. **纯外部现实困境先谈资源**：失业、灾害等现实危机不能用读法诊断替代现实援助。
4. **安全兜底**：若出现临床抑郁、自伤、自杀意念等严重信号，停止本流程并指向专业人员与当地心理援助资源（中国大陆可拨 **12356** 或 **010-82951332**，紧急拨 **120 / 110**）。

**自查清单**：
- [ ] 已锁定具体落入四时刻中的哪一个（非笼统情绪）
- [ ] 已逐字说出那一刻脑内的「这意味着我是 ___」独白（R5）
- [ ] 已对照原话完成自我指认，且未把读法当成人格判决（R6、R7、R8）
- [ ] 已看清当前读法接下来会把自己带向哪里（R1–R4）
- [ ] 已写下 1 句成长型替换读法或最小下一步，且无危机信号

## 📖 练习手册

1. **四时刻对照卡**（对应工作纸 §B）：在一张纸上画四栏（失败 / 需要努力 / 被批评 / 看见别人成功），每栏写清「固定型会说什么」与「成长型会说什么」，标出最近一次真实经历落在哪一格。
2. **「这意味着」3 天追踪**（对应工作纸 §C）：连续 3 天每次情绪骤降时，立刻记下 1 句以「这意味着我是 ___」开头的独白（R5），第 3 天晚统一归类到四时刻。
3. **「什么时候觉得聪明」自测**：写下你最近一次觉得自己很能干的瞬间，对照 A1 探针看它属于「轻松不犯错」还是「靠努力攻克难题」。

## 🚫 反例黑名单（不要做的事）

1. 在重度抑郁、自伤或急性危机期强行做四时刻读法诊断。
2. 对遭遇纯外部重大打击（失业、丧亲、灾害）的用户只谈「换个读法」而不顾现实处境。
3. 拿「你是固定型思维」去攻击、审判伴侣、孩子或同事。
4. 把成长型变成新的自证标准（「我要证明我是成长型」），滑回固定型。
5. 替用户贴「你就是固定型人格」的终身标签（违背 R6）。

## 灰色地带

- **用户真诚表示喜欢固定型带来的确定感**：照 R9（「If you like it, by all means keep it」），不强行灌输，只说明两种世界的走向与代价，尊重其选择。
- **用户已在接受专业心理治疗**：一切以治疗师评估与方案为准，本框架仅作日常思维觉察的补充。
- **用户反复谈论别人的固定型读法**：温和把视角拉回「面对他的反应时，你自己此刻的读法是什么」；若确实想帮对方跨出一步，分流到 `mindset-help-others-change`。
- **同一事件里同时夹杂两种读法**：这是常态（书里指出多数人是混合型），拆出「哪半句在证明自己、哪半句在发展自己」即可，不必强判单一标签。
