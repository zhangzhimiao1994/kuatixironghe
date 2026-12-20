---
name: mindset-low-mood-coping
description: 当情绪低落、提不起劲、脑内反复咀嚼「我太差了/我完蛋了」且越躺越沉时使用（触发词：情绪低落、提不起劲、不想动、反复咀嚼、反刍、越难受越躺平、今天怎么过下去）。依据《Mindset》第2章把「难受」与「人格判决」拆开，区分反刍放任与行动守住生活，落到一件今天就能做的小行动与真实求助对象；只做自助梳理，不替代专业评估与治疗，遇自伤念头立即求助。
input_schema:
  required: [low_mood_signal, rumination_thought, current_action]
  optional: [duration, support_person, safety_status]
output_schema:
  primary:
    rumination_reframe: string
    today_action: string
    when_where_how: string
  secondary: [support_person, safety_check, cautions]
---

# 低潮中的心态读法：把「反复咀嚼」和「哪怕难受也行动」分开

**来源**：《Mindset》第2章 Inside the Mindsets（Mindset and Depression）｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-low-mood-coping.md](references/mindset-low-mood-coping.md)

> ⚠️ **安全前置（最高优先）**：情绪低落是真实状态，可能属于需要专业评估与治疗的情况。本 skill 只做「心态读法」层面的自助梳理，**不做诊断，不替代专业评估与治疗**。若出现自伤、自杀念头，或低落长期持续并明显影响吃饭、睡觉、工作学习，**立即**转向专业人员与身边信任的人求助（见 B 节）。

## 触发条件

**应该触发**：
- 用户说「我最近很低落，什么都不想做，只想躺着」
- 用户反复咀嚼同一句话（「我太差了」「我又搞砸了」），越嚼越沉
- 用户明明很难受，想知道「今天怎么把日子正常过下去」
- 用户想区分「我今天难受」和「我这个人不行」
- 用户问「为什么有人低落时还能撑住生活，我却全垮了」

**不应触发**：
- 出现自伤、自杀念头或已有具体计划 → 立即走 B 节安全兜底，不做心态梳理
- 改写某个具体触发情境下自动响起的独白 → 走 `mindset-trigger-reframe`
- 处理被霸凌、被排挤后的报复或自责独白 → 走 `mindset-bullying-revenge`
- 诊断整体读法属于固定型还是成长型 → 走 `mindset-reaction-diagnosis`
- 已在接受精神科治疗并咨询用药、停药或临床诊断 → 交给主治专业人员，本 skill 不介入

## R：原文锚点

1. "different students handle depression in dramatically different ways. Some let everything slide. Others, though feeling wretched, hang on."（《Mindset》第2章 Mindset and Depression）
2. "they ruminated over their problems and setbacks, essentially tormenting themselves with the idea that the setbacks meant they were incompetent or unworthy"（《Mindset》第2章 Mindset and Depression）
3. "'It just kept circulating in my head: You're a dope.'"（《Mindset》第2章 Mindset and Depression）
4. "'I just couldn't let go of the thought that this made me less of a man.'"（《Mindset》第2章 Mindset and Depression）
5. "they didn't study what they needed to, they didn't hand in their assignments on time, and they didn't keep up with their chores."（《Mindset》第2章 Mindset and Depression）
6. "The more depressed people with the growth mindset felt, the more they took action to confront their problems, the more they made sure to keep up with their schoolwork, and the more they kept up with their lives. The worse they felt, the more determined they became!"（《Mindset》第2章 Mindset and Depression）
7. "When we taught people the growth mindset, it completely changed the way they reacted to their depressed mood. The worse they felt, the more motivated they became and the more they confronted the problems that faced them."（《Mindset》第2章 Mindset and Depression）
8. "failures may still hurt, but failures don't define them. And if abilities can be expanded—if change and growth are possible"（《Mindset》第2章 Mindset and Depression）
9. "every day I forced myself to get up, shower, shave, and do whatever it was I needed to do."（《Mindset》第2章 Mindset and Depression，学生自述）
10. "One day I really hit a low point and I decided to ask for help"（《Mindset》第2章 Mindset and Depression，学生自述）
11. "this mindset seems to rob them of their coping resources."（《Mindset》第2章 Mindset and Depression）
12. "Temperament certainly plays a role, but mindset is the most important part of the story."（《Mindset》第2章 Mindset and Depression）

## I：核心解释

1. **同一场低潮，存在两种截然不同的走法**：有人让一切滑掉，有人虽然难受仍撑住基本生活（R1），好在状态回升时生活仍然完整。
2. **固定型的核心机制是「反刍 + 放任」**：把挫折反复咀嚼成「我无能、我不配」（R2），脑内像录音带一样循环自我判决（R3、R4），进而放弃功课与日常杂事（R5），反刍不断偷走应对资源（R11）。
3. **成长型的核心机制是「保留痛感 + 行动守生活」**：失败仍然会痛，但不定义你是谁（R8）；越难受越守住日常与面对问题（R6），且这种应对取向可以通过学习改变（R7、R12）。
4. **「撑着做小事」与「主动求助」并行不矛盾**：书里那位大一学生既每天逼自己起床洗漱做该做的事（R9），也在跌到低谷那天果断选择求助（R10）。

## A1：来源应用

- **日记观察法（第2章研究设定）**：简化为每日三行记录——「今日心情几分 / 今天守住了哪一件小事 / 今天循环的是哪句独白」，只观察不审判。
- **双样本对照**：固定型样本是循环判决句（R3、R4）加全面停摆（R5）；成长型样本是守住洗漱/基本任务（R9）并及时求助（R10）。
- **痛与判决分离**：保留「我现在确实很难受」，只剥离「这证明我这个人不行」（R8）。

## A2：典型触发场景

- 连续几天提不起劲，早上起不来，计划全停摆
- 一件小挫折（被批评、考砸、消息已读不回）后，脑内循环「我太差了」
- 越低落越刷手机熬夜，不动手之后更加自责
- 明明难受却还要撑着上班上课，不知道该怎么安排今天
- 别人劝「你要振作」只让你更累，你需要的是「今天怎么过下去」

## E：执行步骤

先打开实操工作纸 [references/mindset-low-mood-coping.md](references/mindset-low-mood-coping.md)，按以下 5 步推进：

1. **安全与功能筛查（最高优先）**
   输入：用户的低落描述（`low_mood_signal`、`duration`、`safety_status`） → 输出：明确判定当前处于「可自助梳理」还是「必须立刻求助」区间（核查三项：有无自伤/自杀念头、持续时长、是否已明显影响吃饭/睡觉/工作学习）。
   - 🛑 **CHECKPOINT（高危拦截）**：只要出现自伤/自杀念头、具体计划，或长期持续且生活功能明显受损，立即停止后续全部步骤，直转 B 节安全兜底与求助资源，不做诊断、不评估风险等级、不追问细节。

2. **逐字抓出脑内循环的「反刍句」**
   输入：脑内反复播放的念头（`rumination_thought`） → 输出：一句逐字抄录的反刍句（如「我太差了」「我完蛋了」），并依据 R3、R4 做去羞耻正常化。

3. **把「难受」和「人格判决」拆成两句话**
   输入：步骤 2 的反刍句 → 输出：成对改写（`rumination_reframe`：「我现在确实很难受」+「但这句独白是在下人格判决，不是事实」，依据 R2、R8、R11）。
   - 严禁写成「别难过了/要开心」；痛感保留，只拆掉判决。
   - 🛑 **CHECKPOINT（隐蔽危机拦截）**：若逐字抄出的独白包含「我不该存在」「结束算了」「消失对大家都好」，立刻停下认知拆解，直转 B 节安全兜底。

4. **选 1 件「状态再差今天也能做完」的小行动**
   输入：当前停摆状况（`current_action`） → 输出：1 件极小、今天就能做完的行动（`today_action`：如起床洗漱、吃一顿热饭、下楼走 10 分钟、发完 1 封邮件，依据 R6、R9 与工作纸 §C 小事清单）。
   - 🔴 **CHECKPOINT（反加码检验）**：若用户写下「明天起每天学 4 小时/彻底翻盘」，立即打回并缩到今天 5–15 分钟能做完的一件小事；同时声明行动量不是新的打分标尺。

5. **装上 when / where / how 并锁定 1 位真实求助对象**
   输入：步骤 4 的小行动 + 身边资源 → 输出：具体执行句（`when_where_how`：时间 + 地点 + 第一步动作）+ 1 位今天可联系的求助对象（`support_person`，名字或专业渠道，依据 R9、R10，填入工作纸 [references/mindset-low-mood-coping.md](references/mindset-low-mood-coping.md) §B）。
   - 若用户反馈「今天还是没做到」，绝不指责：按 R8 把它当信息，把动作再缩一档，并把联系求助对象提前到今天第一步。

> **输出纪律**：先给 2–3 句结论速览（安全状态 + 痛与判决拆解 + 今天唯一小行动与求助对象），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 出现自伤或自杀念头 | 「活着没意思」「结束算了」「想消失」 | 🛑 立即停止本流程，给出 B 节求助热线与紧急联系路径 |
| 把心态自助当抑郁治疗 | 「照这套做就能治好抑郁症，不用看医生」 | 明确纠偏：本工具只处理读法层，绝不替代精神科/心理科专业评估与治疗 |
| 强行正能量取消痛感 | 「我不该难受，我要立刻振作起来」 | 引 R8 纠偏：书里明确承认挫折依然会痛，保留情绪只拆判决 |
| 把行动量当新打分尺 | 「今天连下楼都没做到，我果然是废物」 | 引 R6、R9 纠偏：小行动是为了守住生活基本盘，不是新考试；把动作再缩一档 |
| 长期低落功能受损仍硬扛 | 连续数周失眠、吃不下、无法工作学习却只做自助 | 引 R10（ask for help）：停止纯自助，立刻转向精神/心理科或专业咨询师 |
| 只反刍不落行动与求助 | 反复分析「我为什么这么差」却不动手也不找人 | 引 R2、R5、R11 点出反刍会偷走应对资源，直接拉回步骤 4 的 5 分钟小事与步骤 5 求助对象 |

**如果 X 失败 → Y**：
- 如果出现自伤/自杀念头、具体计划或长期功能明显受损 → 立即停止心态梳理，给出专业求助与危机热线，本流程让位。
- 如果用户已在服药或接受精神科治疗并询问用药/诊断 → 明确交回主治医生，本 skill 不介入临床决策。
- 如果自助 1–2 周毫无松动或反而更沉 → 停下继续自我施压，明确转向精神/心理科门诊或心理咨询师评估。
- 如果用户问的是被霸凌后的报复独白 → 分流到 `mindset-bullying-revenge`；问具体触发情境改写 → 分流到 `mindset-trigger-reframe`。

**边界规则**：
1. **不替代专业评估与治疗**：本流程不作抑郁/焦虑等任何临床诊断，不保证疗效。
2. **先承认痛，再拆判决**：不否定情绪的真实性（R8）。
3. **小行动不是考核**：做不到不是失败，是缩小难度并提前求助的信号。
4. **行动与求助并行**：撑住基本生活（R9）和主动求助（R10）同等重要。
5. **安全兜底（最高优先）**：若出现自伤、自杀念头，或低落长期持续并明显影响吃饭、睡觉、工作学习，**立即**联系身边信任的家人/朋友与专业人员（精神/心理科门诊、心理咨询师、学校心理老师）。中国大陆可拨 **12356**（全国心理援助热线）或 **010-82951332**；紧急拨 **120 / 110**。

**自查清单**：
- [ ] 已完成安全与功能筛查，确认当前处于自助可承接范围
- [ ] 已逐字写下今天循环的那句反刍句（R3、R4）
- [ ] 已把「我现在很难受」与「这是人格判决而非事实」分开写（R2、R8）
- [ ] 已锁定 1 件状态再差也能做完的当天小行动，并写了 when/where/how（R6、R9）
- [ ] 已写下 1 位真实求助对象或专业渠道（R10）

## 📖 练习手册

1. **每日三行观察表**（对应工作纸 §B）：连续 7 天每天只写三行——「今日心情几分 / 今天守住了哪件小事 / 今天循环哪句独白」，不评判只记录；周末给出现最多的那句独白配一句「这是判决不是事实」（R8）。
2. **低潮 5 件小事备用卡**（对应工作纸 §C）：趁状态平稳时提前写好 5 件「状态极差也能做」的小事（洗漱、喝温水、下楼走 10 分钟、发 1 条报平安消息、洗 1 个杯子），低落时免思考直接挑 1 件。
3. **求助开口模板**：提前存好一句低门槛求助话术（如「我最近状态有点沉，不用你帮我解决，就想跟你说说话 / 陪我吃顿饭」），降低关键时刻开口阻力（R10）。

## 🚫 反例黑名单（不要做的事）

1. 在用户出现自伤/自杀信号时继续做认知拆解而不启动安全兜底。
2. 把成长型曲解成「你必须马上振作、别矫情」（违背 R8）。
3. 把当天小行动的完成情况当成新的打分标尺羞辱自己。
4. 暗示「只要换成长型心态就能治好抑郁症」。
5. 劝用户停药、不看医生、只靠心态自助硬扛。
6. 拿「越难受越行动（R6）」去指责身边的抑郁症患者「就是不够努力」。

## 灰色地带

- **有明确现实诱因的悲伤（丧亲、失业、分手）**：这类悲伤是正常反应，不急于「修好」情绪；本流程只用来守住吃饭睡眠等基本盘，允许悲伤存在，若长期无缓解则转向专业支持。
- **自助一段时间毫无松动或反而更沉**：这不是「没练好」，而是明确信号——暂停自助加压，转向精神/心理科门诊或心理咨询师。
- **正在接受药物或心理治疗**：一切以主治专业人员方案为准，本 skill 仅作日常心态层的辅助观察，绝不介入用药或调整医嘱。
- **替低落的家人或朋友来问**：不隔空诊断对方，只提供陪伴、倾听与协助联系专业资源的路径，严禁拿 R6 催促对方「快振作起来」。
