---
name: mindset-trigger-reframe
description: 当某个具体触发情境一出现（拒信、批评、汇报卡壳、看到别人成果），脑内自动播放「这意味着我很差/我完蛋了」的评判式独白，想在下次真的换掉行动时使用（触发词：触发点改写、内心独白、自动反应、道理懂了做不到、评判式独白、when where how、下次怎么做）。依据《Mindset》第8章将旧独白成对改写为学习式独白，并落到具体可见的 when/where/how 计划与遇挫重排 if-then；不替代临床心理治疗。
input_schema:
  required: [trigger_situation, judge_self_talk, desired_change]
  optional: [emotional_signal, past_attempts, support]
output_schema:
  primary:
    reframed_self_talk: string
    plan_when: string
    plan_where_how: string
  secondary: [if_then_obstacle, morning_question, cautions]
---

# 触发点转化：从评判式独白到「何时何地怎么做」

**来源**：《Mindset》第8章 Changing Mindsets: A Workshop（Beliefs Are the Key to Happiness、Mindsets Go Further、Plans That You'll Carry Out、Learn and Help Learn）｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-trigger-reframe.md](references/mindset-trigger-reframe.md)

## 触发条件

**应该触发**：
- 用户说「每次一遇到 ___，我脑子里就自动响起『我不行/我完蛋了』」
- 刚经历被拒或被批评，被同一句评判独白困住，想翻过去并改掉下次反应
- 用户承认「道理我都懂，但真到那一刻还是做不到」
- 用户想要的不只是情绪安慰，而是下次触发时能直接照做的具体计划

**不应触发**：
- 只想先判断自己此刻用的是固定型还是成长型读法 → 走 `mindset-reaction-diagnosis`
- 要改写对别人的表扬或安慰话术 → 走 `mindset-process-praise`
- 要审计自己是不是口头「假成长型」 → 走 `mindset-false-growth-check`
- 处于急性心理危机、重度抑郁或出现自伤/自杀念头 → 立即走 B 节安全兜底，不做独白改写

## R：原文锚点

1. "The fixed mindset creates an internal monologue that is focused on judging: 'This means I'm a loser.' 'This means I'm a better person than they are.' 'This means I'm a bad husband.' 'This means my partner is selfish.'"（《Mindset》第8章 Mindsets Go Further）
2. "something quickly flashed through their minds. It could be: “Dr. Beck thinks I’m incompetent.” Or “This therapy will never work. I’ll never feel better.”"（《Mindset》第8章 Beliefs Are the Key to Happiness，关于 Aaron Beck）
3. "Maggie's internal monologue used to say: Don't do it. Don't take a writing class. Don't share your writing with others. It's not worth the risk. Your dream could be destroyed. Protect it. Now it says: Go for it. Make it happen. Develop your skills. Pursue your dream."（《Mindset》第8章 The Mindset Lectures）
4. "vowing, even intense vowing, is often useless. The next day comes and the next day goes. What works is making a vivid, concrete plan"（《Mindset》第8章 Plans That You'll Carry Out，关于 Peter Gollwitzer）
5. "Tomorrow during my break, I’ll get a cup of tea, close the door to my office, and call the graduate school."（《Mindset》第8章 Plans That You'll Carry Out）
6. "Tonight, right after the dinner dishes are done, I’ll sit down with my wife in the living room and have that discussion."（《Mindset》第8章 Plans That You'll Carry Out）
7. "As you encounter the inevitable obstacles and setbacks, form a new plan and ask yourself the question again: When, where, and how will I act on my new plan?"（《Mindset》第8章 Learn and Help Learn）
8. "Regardless of how bad you may feel, do it! (Put that on your mirror, too.)"（《Mindset》第8章 Learn and Help Learn）
9. "What are the opportunities for learning and growth today? For myself? For the people around me?"（《Mindset》第8章 Learn and Help Learn）

## I：核心解释

1. **独白卡在触发器与情绪之间**：Aaron Beck 发现焦虑或抑郁涌来前，脑内总会先闪过一句快速评判（R2）；固定型思维默认把这句独白写成「这说明我是什么人」（R1）。
2. **改写必须成对出现，不能只删不补**：书里 Maggie 等学生的样本都是「过去说 X，现在说 Y」成对呈现（R3），只压制旧句不补诚实的新句，旧独白会立刻反弹。
3. **发誓无用，具体到画面的计划才管用**：Gollwitzer 的研究证明强烈发誓往往无效，真正管用的是有画面感的 when / where / how 具体计划（R4、R5、R6）。
4. **遇挫即重排计划，不管多难受先启动**：障碍与挫折不可避免，关键是立刻重排新计划并再问 when/where/how（R7），且带着不舒服也先做最小第一步（R8），配合每日镜子开场问（R9）固化循环。

## A1：来源应用

- **成对独白改写样本（第8章）**：
  - 写作梦（Maggie，R3）：「别试、保护梦想别被毁」 → 「去行动、练技能、追梦」。
  - 运动员（Jason）：「必须赢、证明自己」 → 「观察、学习、改进、成为更好的运动员」。
  - 前「天才」（Tony）：「我天生高人一等」 → 「别纠结显得聪明或躲失败，开始学习、好好睡觉、过好日子」。
- **画面感计划范本（R5、R6）**：时间 + 地点 + 手边第一个动作（如「明天休息时倒杯茶、关上办公室门、打电话向研究生院要反馈」）。
- **镜子三问循环（R7、R9）**：每天早晨问「今天有哪些学习与成长机会？」→ 问「When / where / how 启动？」→ 遇挫重问「When / where / how 执行新计划？」。

## A2：典型触发场景

- 打开邮箱看到「感谢投递」拒信，心一沉 → 「我不够好」
- 汇报时被问住答不上来 → 「大家都在看我出丑」
- 伴侣说「我们能谈谈吗」 → 「他要离开我了」
- 刷到同行或朋友晒成果 → 「我永远追不上」
- 想开始写作、健身或困难谈话，念头刚起就找借口退缩

## E：执行步骤

先打开触发点改写工作纸 [references/mindset-trigger-reframe.md](references/mindset-trigger-reframe.md)，按以下 5 步推进：

1. **钉住具体触发情境与逐字评判独白**
   输入：用户的场景与脑内反应（`trigger_situation`、`judge_self_talk`） → 输出：1 个具体触发画面 + 1 句逐字抄录的评判独白（照 R1、R2 句式「这意味着我是 ___」，由用户本人说出，不代编）。
   - 🛑 **CHECKPOINT（危机信号拦截）**：若独白出现自伤、绝望或轻生内容（「我不该存在」「结束算了」），立即停止改写，直转 B 节安全兜底并给出专业求助资源。

2. **给旧独白配对一句诚实的学习式新句**
   输入：步骤 1 的旧独白 → 输出：成对改写（`reframed_self_talk`：「以前我对自己说 ___；现在换成：这说明我看重 ___，下一步我可以学/问 ___」，保留旧句不硬删，照 R3 样本）。
   - 严禁写成「我没事/我很棒」式强行正能量；新句必须承认痛感且指向学习。

3. **把新句落成 1 个指向「获取信息或学习」的具体动作**
   输入：步骤 2 的新句 + 目标变化（`desired_change`） → 输出：1 个下次触发时可做的学习/沟通动作（如收到拒信 → 写邮件或打电话礼貌询问 1 条改进反馈，对照 R5 研究生案例）。

4. **装上画面感十足的 when / where / how**
   输入：步骤 3 的动作 → 输出：`plan_when` + `plan_where_how`（照 R4、R5、R6 颗粒度写清精确时间、地点与手边第一个动作，让用户复述确认能看见画面）。
   - 🔴 **CHECKPOINT（反空誓言拦截）**：若用户写的是「我以后会多注意/我要更勇敢」，立即判为 R4 所说的无效誓言并打回——追问「明天几点、在哪个房间、你手边拿起的第一个东西是什么？」，直到写出画面为止。

5. **预演障碍（if-then）+ 设每日镜子开场问**
   输入：步骤 4 的计划 → 输出：1 条遇挫重排预案（`if_then_obstacle`：「如果遇到 ___ 障碍，我就把计划缩一档重排为 ___」，依据 R7、R8）+ 抄下每日镜子开场问（`morning_question`，依据 R9，填入工作纸 §B）。
   - 🔴 **CHECKPOINT（未执行纠偏）**：若用户反馈「计划写了但那天没做到」，严禁指责——引 R7、R8 立刻把动作缩到当天 5 分钟内可启动，并检查是否缺了外部支持。

> **输出纪律**：先给 2–3 句结论速览（旧句→新句配对 + when/where/how 核心画面 + 遇挫 if-then），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把改写变成强行正能量 | 「我应该振作，不该有这些负面念头」 | 纠偏：允许痛感存在，新句只把痛从「人格判决（R1）」转向「可学问题（R3）」 |
| 只有誓言没有画面计划 | 「我下周一定积极面对、多加注意」 | 引 R4（Gollwitzer）打回：删掉誓言，逼出精确到时间/地点/手边动作的 when/where/how |
| 计划过大无法启动 | 「从明天起每天复盘 2 小时、读完一本书」 | 缩到当天 5 分钟内可开始的最小第一步（R5/R8） |
| 做一次没见效就放弃 | 「试了一次旧念头又冒出来了，这方法没用」 | 引 R7 正常化：旧独白必然反复，遇挫即重排新计划，改写是循环不是一锤子 |
| 独白触及自伤或急性危机 | 持续重度抑郁、自伤、自杀意念 | 🛑 立即停止独白改写，转安全兜底与专业医疗/心理援助 |

**如果 X 失败 → Y**：
- 如果独白涉及自伤、自杀意念或明显精神科急症 → 立即停止改写流程，给出危机热线并指向精神/心理科门诊。
- 如果用户给不出具体触发情境，只说「我总是很焦虑」 → 退回步骤 1 追问最近 48 小时内 1 次具体画面，若属持续低落则分流到 `mindset-low-mood-coping`。
- 如果旧独白里有一部分是真实犯错事实 → 不用改写抹掉事实，先诚实承担与修补后果，再把学习项写成 when/where/how 计划。
- 如果用户实际想改的是对他人的夸奖/批评话术 → 分流到 `mindset-process-praise`；想帮别人改变 → 分流到 `mindset-help-others-change`。

**边界规则**：
1. **不替代专业认知治疗**：这里只借用 Beck「听见并改写独白」的自助层（R2），不替代临床心理治疗。
2. **改写必须诚实**：新句不是自我欺骗，而是「承认在乎 + 指向下一步学习」。
3. **允许旧独白回来**：复发不是失败，是重走 R7 重排计划的触发信号。
4. **安全兜底**：若触及自伤、自杀意念或精神科急症，立即停止本流程并联系专业人员（精神/心理科门诊、心理咨询师）与身边信任的人；中国大陆可拨 **12356** 或 **010-82951332**，紧急拨 **120 / 110**。

**自查清单**：
- [ ] 已钉住具体触发情境与逐字评判独白（R1、R2）
- [ ] 已配对一句诚实的学习式新句，旧句新句都在（R3）
- [ ] 行动指向「获取信息或学习」，而非逃避或发誓（R4）
- [ ] 计划具体到 when / where / how，闭眼能看见画面（R5、R6）
- [ ] 已写好遇挫重排 if-then 与每日镜子问（R7、R9），且无危机信号

## 📖 练习手册

1. **独白抓取 7 天表**（对应工作纸 §C）：连续 7 天每次情绪骤降就逐字记下闪过的独白（R1/R2），每晚配 1 句诚实学习式新句。
2. **镜子三问贴纸**（对应工作纸 §B）：把 R9 每日开场问与「When / where / how？」抄在镜子或桌面便签上，连做 7 天早晨默读 1 遍再出门。
3. **5 分钟最小启动练习**：针对最拖延的 1 个触发点，照 R8「不管多难受先做」把计划缩到 5 分钟第一步，完成后立刻打勾。

## 🚫 反例黑名单（不要做的事）

1. 在急性危机或自伤念头中强行继续做独白改写。
2. 把改写做成「你不该难过、必须正能量」的情感规训。
3. 用 when/where/how 包装逃避行动（如计划全是「怎么躲开沟通」）。
4. 越界替别人改独白（本流程只改自己的；对外沟通走 `mindset-process-praise`）。
5. 接受「我以后会多注意」这类无时间地点动作的空誓言（违背 R4）。

## 灰色地带

- **旧独白这次确实戳中了真实失误**：不靠改写粉饰错误；先诚实承担责任并修补现实后果，再把「不定义人格 + 下次怎么改」落成新计划。
- **改写后毫无情绪松动、依然沉重或麻木**：说明可能超出自助改写范围或情绪过载，暂停硬推，转向专业心理支持。
- **试图用计划控制他人的反应**（「我按计划变好，他就会回心转意」）：明确提醒计划的直接受益人是自己的学习与成长，不把成败押在对方反应上。
- **连续多次在同一障碍处卡住**：照 R7 把阻碍本身当数据，拆小动作颗粒度或引入同伴支持，不自我攻击。
