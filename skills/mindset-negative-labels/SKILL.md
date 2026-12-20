---
name: mindset-negative-labels
description: 当自己、孩子、学生或下属被贴上「笨、没天赋、脾气差、女生学不好数学、不靠谱」等负面标签或刻板印象时使用（触发词：负面标签、被说笨、刻板印象、不是这块料、归属感、别人评价我、被定性）。依据《Mindset》第3章与第7章把「别人对我的判定」还原成「别人的看法」，拔掉「永久低人一等」的牙齿，分拣严厉批评并守住归属与下一步；若要改写正面表扬或安慰话术，走 mindset-process-praise。
input_schema:
  required: [target, label, situation]
  optional: [label_source, reaction, belong_context, desired_message]
output_schema:
  primary:
    how_the_label_works: string
    reframe_line: string
    why_this_works: string
  secondary: [belonging_move, alternative_lines, cautions]
---

# 负向标签拆解：把「别人对我的判定」还原成「别人的看法」

**来源**：《Mindset》第3章 Negative Labels and How They Work（含 Do I Belong Here? / Trusting People's Opinions）、第7章 Parents, Teachers, and Coaches ｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-negative-labels.md](references/mindset-negative-labels.md)

## 触发条件

**应该触发**：
- 自己、孩子、学生或下属被打上负面标签（「你就是笨」「你没天赋」「你脾气差」「女孩学不好数学」「不是这块料」），想弄清它为何黏住人并拆掉它
- 被贴标签者开始越来越像那个标签，害怕自己「真的就是那样、活该」
- 因别人一句贬低或轻慢称呼而自我怀疑、动摇自信
- 在负向刻板印象环境里（少数群体、女性学理工）失去归属感、想退出
- 收到严厉但有价值的批评，却把它全盘当成攻击而拒绝学习
- 想给负向反馈，又怕变成贴人格标签，想做到「对事不对人」

**不应触发**：
- 要改写的是正面表扬或安慰话术（如「你真聪明」「你太有天赋了」） → 走 `mindset-process-praise`
- 审计家长/管理者整体成长型思维真伪 → 走 `mindset-false-growth-check`
- 处理刚被批评后的即时报复/情绪独白 → 走 `mindset-trigger-reframe` 或 `mindset-bullying-revenge`
- 涉及必须上报的虐待、体罚或人身伤害 → 走 B 节安全兜底与机构/专业流程，本 skill 不适用

## R：原文锚点

1. "When you're given a positive label, you're afraid of losing it, and when you're hit with a negative label, you're afraid of deserving it."（《Mindset》第3章 Negative Labels and How They Work）
2. "Negative stereotypes say: “You and your group are permanently inferior.” Only people in the fixed mindset resonate to this message."（《Mindset》第3章 Negative Labels and How They Work）
3. "The growth mindset takes the teeth out of the stereotype and makes people better able to fight back. They don't believe in permanent inferiority. And if they are behind—well, then they'll work harder and try to catch up."（《Mindset》第3章 Negative Labels and How They Work）
4. "Prejudice is a deeply ingrained societal problem, and I do not want to blame the victims of it."（《Mindset》第3章 Negative Labels and How They Work）
5. "A growth mindset helps people to see prejudice for what it is—someone else's view of them—and to confront it with their confidence and abilities intact."（《Mindset》第3章 Negative Labels and How They Work）
6. "The growth mindset lets people—even those who are targets of negative labels—use and develop their minds fully. Their heads are not filled with limiting thoughts, a fragile sense of belonging, and a belief that other people can define them."（《Mindset》第3章 Negative Labels and How They Work）
7. "Then I got a Mr. Hellman, a teacher who didn't believe girls could do math. My grades declined, and I never took math again."（《Mindset》第3章 Negative Labels and How They Work）
8. "Girls learn to trust people’s estimates of them. “Gee, everyone’s so nice to me; if they criticize me, it must be true.”"（《Mindset》第3章 Trusting People's Opinions）
9. "He was intensely critical. . . . His comments were helpful and clear, however. I feel I will learn much from him."（《Mindset》第3章 Edward Caldwell III 实验）
10. "In a math class, [female] students were told they were wrong when they were not (they were in fact doing things in novel ways). It was absurd, and reflected poorly on the instructor not to ‘see’ the students’ good reasoning."（《Mindset》第3章 Do I Belong Here?）

## I：核心解释

1. **负向标签的杀伤力只对固定型读法生效**：刻板印象传达「你和你的群体永久低人一等」，只有固定型思维会与这条信息共振（R2）；被贴负标签的人怕的不是字面本身，而是「我是不是真的活该这样」（R1）。
2. **偏见是真实的社会问题，不怪受害者**：书里明言偏见深植于社会、绝不责怪受害者（R4），成长型的作用是把它看穿为「别人的看法」而非「对我的判决」（R5），保住头脑与归属感不被侵占（R6）。
3. **标签会通过「信别人的估计」与「归属感瓦解」起作用**：从小习惯信任他人评价的人，一句贬低就可能动摇自信（R8）；遇上怀有偏见的老师或氛围，人会觉得自己「不属于这里」而彻底退出（R7、R10）。
4. **拔掉标签牙齿的两大抓手**：一是不信「永久低人一等」，把定性改为「此刻落后、可以追」（R3）；二是从严厉批评中分拣出可用信息、丢掉人身攻击（R9）。

## A1：来源应用

- **「判定 → 看法」归位法（R5、R8）**：① 标出评价来源与立场；② 把「他的看法」与「客观事实」分开；③ 给对方评价降权，把焦点移回自己下一步。
- **严厉批评分拣法（Edward Caldwell III 实验，R9）**：把刻薄但有料的评价拆成「攻击（放下）」与「具体可用意见（招募为自己的学习燃料）」。
- **同伴护航守归属（Do I Belong Here?，R10）**：把不公平归因给那个氛围或评判者的局限，同时借助同伴小组讨论与支持，保住「我属于这里」。

## A2：典型触发场景

- 孩子被老师说「你就是笨 / 不是学数学的料」，回家闷闷不乐
- 女生想放弃理科，因为周围「女生学不好数学」的氛围让她觉得自己是外人
- 下属被前上级定性「你这个人就是不靠谱」，从此不敢接关键任务
- 脑内反复回放别人一句「你真没教养 / 你真懒」，越想越信
- 收到严厉但中肯的专业批评，却全盘当成攻击而拒绝修改

## E：执行步骤

先打开标签拆解工作纸 [references/mindset-negative-labels.md](references/mindset-negative-labels.md)，按以下 5 步推进：

1. **认出标签类型与运作机制**
   输入：被贴的标签、来源与反应（`target`、`label`、`situation`、`label_source`） → 输出：定性（`how_the_label_works`：归类为①能力标签 ②人格标签 ③群体刻板印象；标出运作机制：怕「活该」R1 / 失去归属 R6、R10 / 过度信任他人评价 R8）。
   - 🛑 **CHECKPOINT（持续羞辱/虐待拦截）**：若被贴标签者正遭受当众反复羞辱、体罚、霸凌或虐待，立即停止「增强自信」话术——先切开标签与人并明言「这不是你的错（R4）」，转 B 节安全兜底与保护渠道。

2. **把「对我的判定」还原成「他的看法」**
   输入：步骤 1 的标签与来源 → 输出：归位句（点明「这是某人站在其立场上的看法，不是关于你的事实」，依据 R5、R8）。
   - 承认偏见与不公是真实的社会问题（R4），严禁要求当事人「别玻璃心/别在意」。

3. **拔掉「永久」这颗牙**
   输入：标签中的永久定性词（「你就是…」「你永远…」） → 输出：改写句（`reframe_line` + `why_this_works`：把「永久低人一等」改写为「此刻某项具体技能差在哪、下一步怎么追」，依据 R2、R3）。
   - 🔴 **CHECKPOINT（防换皮正面标签检验）**：检查改写句是否滑成了「你不笨，你最聪明了」——若用正面特质标签盖负面标签，立即打回（R1 指出正负标签同源，正面表扬改写走 `mindset-process-praise`），必须改回对事与对下一步。

4. **分拣严厉批评中的可用信息（如来源含真实反馈）**
   输入：原始负向评价全文 → 输出：双栏分拣（左栏「人身定性/刻薄情绪 → 放下」；右栏「可验证的具体行为意见 → 招募为改进项」，依据 R9 与工作纸 §B）。

5. **守住归属感 + 落到下一步**
   输入：步骤 3–4 的结果与所在环境（`belong_context`） → 输出：一句同时含「归属支持（`belonging_move`：如链接同伴小组、把偏见归因给环境，R6、R10）」与「具体下一步动作」的收口方案。
   - 若当事人已内化标签（「我就是暴脾气/我就是笨」），把「我就是…」特质句拨回「刚才发生了什么、下次怎么处理」的过程句。

> **输出纪律**：先给 2–3 句结论速览（标签运作机制 + 看法归位与拔牙改写 + 归属与下一步），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 用正面标签盖负面标签 | 被说「笨」就安慰「你不笨，你最聪明了」 | 引 R1 纠偏：正负标签同属特质打分；改成对事不对人 + 具体下一步，表扬话术转 `mindset-process-praise` |
| 逼受害者「别在意」 | 对被歧视者说「别玻璃心，你努力就行」 | 🛑 引 R4 叫停：偏见是真实社会问题，绝不责怪受害者；先承认不公，再谈保护自己与选择 |
| 把标签当成一切的宿命论 | 「我今天一切不顺全是因为小时候被说笨」 | 引 R3、R6：看清标签运作是为了拿回主动权，同时分析当下做法、资源与机会 |
| 反驳标签时顺带否认真实行为问题 | 对方常迟到被骂「不靠谱」，为了拆标签说「你其实很靠谱」 | 回到步骤 4（R9）：拆掉「不靠谱」的人格定性，保留「近两周迟到 3 次」的具体行为改进 |
| 涉及虐待、体罚或霸凌 | 持续羞辱式管教、体罚、孤立霸凌 | 🛑 立即停止话术拆解，转向学校心理辅导、儿童保护机构或危机求助资源 |

**如果 X 失败 → Y**：
- 如果对话涉及体罚、虐待、羞辱式管教、霸凌或自伤风险 → 立即停止标签拆解，指向儿童保护机构、学校心理辅导与危机热线。
- 如果用户实际想改写的是「你真聪明/你真有天赋」等正面表扬或安慰 → 立即分流到 `mindset-process-praise`。
- 如果用户缺「谁贴的、具体原话、当下场景」 → 退回步骤 1 追问这三项，不空谈抽象刻板印象。
- 如果用户问的是被排挤后的强烈报复独白 → 分流到 `mindset-bullying-revenge`。

**边界规则**：
1. **不诊断、不做人格判决**：不判定任何人「是不是真笨或真脾气差」，只拆解标签运作与归位。
2. **不把结构性偏见简化为心态问题**：承认偏见是深植的社会问题（R4），不替歧视开脱。
3. **不搞努力万能论**：承认能力、资源、机会的客观差异，拆标签是为了不被永久定义（R6）。
4. **安全兜底**：若出现霸凌、羞辱式管教、虐待或自伤风险，立即停止本流程，指向学校心理辅导、儿童保护机构或专业人员；中国大陆心理援助热线 **12356**，紧急拨 **120 / 110**。

**自查清单**：
- [ ] 已识别标签类别（能力/人格/刻板印象）与运作机制（R1、R2、R8）
- [ ] 已把「判定」还原为「某人的看法」，且未责怪受害者（R4、R5）
- [ ] 已拔掉「永久」定性，未用正面特质标签去硬盖（R1、R3）
- [ ] 已分拣出批评里的攻击与可用信息（R9）
- [ ] 已同时给出「守住归属（R10）」与「具体下一步」

## 📖 练习手册

1. **标签溯源三问卡**（对应工作纸 §B）：写下 1 个曾黏住你的负面标签，答三问——谁在什么场合贴的？它当时让我怕什么（活该/不属于这里）？如果当时把它看成「某个人的看法（R5）」，我会怎么做？（对照作者遇 Mr. Hellman 后的复盘，R7）。
2. **换眼 7 天记录**（对应工作纸 §C）：连续 7 天每次捕捉到 1 个负面标签（别人贴的或自己贴的），写下两行——「这是谁的看法」+「此刻可改进的具体动作是什么」。
3. **批评分拣练习**：找 1 条近期最刺耳的反馈，照 R9 画两栏：左栏抄刺耳定性句（划掉放下），右栏抄具体可验证事实（转成 1 个修改动作）。

## 🚫 反例黑名单（不要做的事）

1. 用正面标签盖住负面标签（如「你不笨，你是最聪明的」，违背 R1）。
2. 要求被歧视者「别玻璃心、别在意」（违背 R4）。
3. 把偏见的责任推给受害者（「只要你更努力别人就不会歧视你」）。
4. 换个好听的包装继续贴特质标签（「你其实是个懒惰的天才」）。
5. 把童年标签变成新的宿命论，用来放弃当下一切具体改进。
6. 为反驳人格标签而替真实存在的行为失误洗地。

## 灰色地带

- **标签里夹带了一部分真实行为反馈**：如常迟到被说「不靠谱」——照 R9 拆开「人格定性（丢掉）」与「具体行为（留下来改）」，两者不混为一谈。
- **当事人自己用标签做自我保护**（「我就是暴脾气，改不了」）：不硬怼，温和把「我就是…」拨回「刚才发生了什么、下次怎么做」，尊重其改变节奏。
- **亲友间的玩笑绰号**：先核实当事人是否真的感到受伤或被限制；若当事人自在且无负面影响，不必强行上纲上线；若已感到不适，按步骤 1–3 处理。
- **处于持续存在偏见的职场或学科环境**：心态拆解负责保住头脑与归属感（R6、R10），同时并行评估寻找盟友、申诉或更换环境等现实选择。
