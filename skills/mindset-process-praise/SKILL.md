---
name: mindset-process-praise
description: 当你要给孩子、学生、下属或伴侣一句表扬或安慰，担心「夸聪明/夸天赋」反而害了他，或在考砸失利后不知如何开口时使用（触发词：过程表扬、夸孩子聪明、怎么夸、怎么安慰、考砸了怎么说、夸天赋、你真棒）。依据《Mindset》第3章与第7章把特质打分句改写成「具体做法 + 策略/毅力 + 下一步/好奇」并预判听感；若要拆解负面标签或人格贬低，走 mindset-negative-labels。
input_schema:
  required: [recipient, situation, original_line]
  optional: [recipient_state, past_pattern, desired_message]
output_schema:
  primary:
    what_it_will_be_heard_as: string
    rewritten_line: string
    why_this_works: string
  secondary: [anticipate_next_snag, alternative_lines, cautions]
---

# 过程表扬改写：别给特质打分，给他看路

**来源**：《Mindset》第3章 The Danger of Praise and Positive Labels、第7章 Parents, Teachers, and Coaches ｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-process-praise.md](references/mindset-process-praise.md)

## 触发条件

**应该触发**：
- 家长/老师问「夸孩子聪明是不是不好？具体该换成什么说法？」
- 孩子、学生或下属考砸、比赛没拿名次，想安慰又怕说错话
- 发现自己张口就是「你真棒」「你太聪明了」「你天生细心」，想改成过程反馈
- 考试或表演前孩子极度紧张，不知怎么给不抬高赌注的安慰

**不应触发**：
- 要处理的是负面标签或指向人格的贬低（「你就是笨」「你天生马虎」「你不靠谱」） → 走 `mindset-negative-labels`
- 诊断自己此刻用的读法 → 走 `mindset-reaction-diagnosis`
- 审计整体成长型思维是不是「只夸努力不换策略」 → 走 `mindset-false-growth-check`
- 改写自己被批评后的内心独白 → 走 `mindset-trigger-reframe`
- 涉及必须上报的儿童伤害、体罚、虐待或自伤风险 → 走 B 节安全兜底与机构/专业流程，本 skill 不适用

## R：原文锚点

1. "Praising children's intelligence harms their motivation and it harms their performance."（《Mindset》第7章 Parents, Teachers, and Coaches）
2. "The minute they hit a snag, their confidence goes out the window and their motivation hits rock bottom. If success means they're smart, then failure means they're dumb."（《Mindset》第7章 Parents, Teachers, and Coaches）
3. "We can praise them as much as we want for the growth-oriented process—what they accomplished through practice, study, persistence, and good strategies."（《Mindset》第7章 Parents, Teachers, and Coaches）
4. "Praise should deal, not with the child's personality attributes, but with his efforts and achievements."（Haim Ginott，引于《Mindset》第7章）
5. "That homework was so long and involved. I really admire the way you concentrated and finished it."（《Mindset》第7章 Parents, Teachers, and Coaches）
6. "We want you to know that we are not evaluating you. We care about your learning, and we know that you’ve learned your stuff. We’re proud that you’ve stuck to it and kept learning."（《Mindset》第7章 Kristina 案例）
7. "But you know, you haven’t really earned it yet. There were many girls there who’ve been in gymnastics longer than you and who’ve worked a lot harder than you. If this is something you really want, then it’s something you’ll really have to work for."（《Mindset》第7章 Elizabeth 案例）
8. "In essence, her father not only told her the truth, but also taught her how to learn from her failures and do what it takes to succeed in the future."（《Mindset》第7章 Elizabeth 案例）
9. "In my family, to be good is to fail. To be very good is to fail. . . . The only thing not a failure is to be great."（《Mindset》第3章 Adam Guettel 案例）

## I：核心解释

1. **夸特质等于把成功与自我价值绑死**：七次实验结论明确——夸智力同时伤害动机与表现（R1），因为一旦「成功=聪明」，一遇挫折就会瞬间滑向「失败=我笨」（R2）。
2. **改的不是「能不能夸」，而是「夸哪一层」**：书里鼓励尽情欣赏，只是把焦点从天赋/人格特质（R4）移到「练习、钻研、坚持与好策略」（R3）——注意必须包含策略，不能只空喊「你好努力」。
3. **事前紧张与失败安慰同样遵循过程原则**：事前紧张时别用「你最聪明这把稳了」抬高赌注，要明说「我们不在评价你，我们在意你的学习」（R6）；失败时别用「裁判不公/你本来能赢」搞虚假安抚，要「先共情、再讲真话、后给路径」（R7、R8）。
4. **天赋型孩子更需要过程反馈**：被长期贴「天才」标签的孩子极易陷入「只要不是最顶尖就是失败」的窒息感（R9）。
5. **预判听感决定改写成败**：同一句话落在得意、受挫、紧张三种状态的耳朵里含义截然不同，改写前必须先预判对方会听成「能力裁决」还是「做法反馈」。

## A1：来源应用

- **日常表扬范式（R5）**：描述具体看到的投入/策略 + 发出好奇提问（如「这幅画用了好多层次的颜色，跟我讲讲你怎么搭的？」），不贴分数式形容词。
- **事前紧张安抚（Kristina 范式，R6）**：先接住「被所有人打分的感觉一定很难受」，再撤掉评判（「我们不在评价你，为你一直坚持学习感到骄傲」）。
- **失利诚实对话（Elizabeth 范式，R7、R8）**：① 共情失望；② 诚实说明差距（「还有很多练得更久更狠的人」）；③ 给出路径（「如果真的想要，接下来怎么练」）。
- **特质自责转过程叙述（Ginott 的 Philip 范式）**：孩子撒了钉子自责「我好笨手笨脚」，父亲纠偏为「我们不说自己笨，我们说：钉子撒了，我来捡起来！」。

## A2：典型触发场景

- 孩子拿回高分，家长脱口而出「你真聪明！」
- 孩子比赛落选，家长想说「裁判不公平 / 这不重要 / 你本来能赢」
- 下属交出高质量方案，经理习惯说「你这个人就是天生细心」
- 伴侣做成一件事，你脱口夸「你简直是天才」
- 老师想鼓励学生，张口却是空泛的「你这次真棒！」

## E：执行步骤

先打开话术改写工作纸 [references/mindset-process-praise.md](references/mindset-process-praise.md)，按以下 5 步完成改写：

1. **按下原话，标出所属类型**
   输入：对象、场景与原本要说的那句话（`recipient`、`situation`、`original_line`） → 输出：类型标注（①评判智力/天赋 ②评判人格特质 ③空洞夸努力 ④已含过程/策略/下一步 ⑤保护式安慰如怪外部/打包票「你本来能赢」）。
   - 🔴 **CHECKPOINT（负向标签分流）**：若原话本质上是负向定性或指向人格贬低（如「你就是笨」「你天生马虎」），立即停下，不在此处做话术美容，直接分流到 `mindset-negative-labels`。

2. **预判对方此刻的「听感」**
   输入：步骤 1 分类 + 对方当前状态（`recipient_state`：得意 / 受挫 / 紧张） → 输出：一句话听感预判（`what_it_will_be_heard_as`：对方会听成「对我是谁的裁决（R2）」，还是「对我做法的看见与路标」）。

3. **按三大情境改写成「过程 + 策略 + 下一步」句**
   输入：步骤 2 的听感预判 + 具体事实 → 输出：落地改写句（`rewritten_line` + `why_this_works`，照工作纸 §B 三情境对照表，用用户自己的口语自然说出）：
   - **表扬成功** → 具体看见的做法 + 策略/专注 + 好奇提问（R3、R5）；
   - **事前紧张** → 先说中感受 + 明确撤掉评价 + 肯定持续学习（R6）；
   - **失败没赢** → 先共情失望 + 诚实说出差距 + 给出真想要时的练习路径（R7、R8），禁用「你有能力下次一定赢」。
   - 🔴 **CHECKPOINT（反伤人顾虑与反空夸检验）**：若用户担心「直接说还不够好会不会伤孩子」，引 R8 守住「先共情 → 再讲真话 → 后给路径」三步缺一不可；若改写后只剩「你好努力啊」却无具体策略或做法，立即打回补上策略层（R3）。

4. **为成年人对象校准姿态（下属/伴侣/同事适用）**
   输入：步骤 3 改写句 + 双方关系 → 输出：去说教化的成人版表达（`alternative_lines`：聚焦具体行为、有效策略与下一步协作，去掉居高临下的「表扬孩子腔」）。

5. **为「下一个坎」预埋一句过程接话**
   输入：步骤 3–4 的落地句 → 输出：一句预设接话（`anticipate_next_snag`：当对方下次遇挫冒出「我太笨了/我搞砸了」时，参照 A1 Philip 范式当场转成「事情发生了，下一步怎么收拾/怎么调」）。

> **输出纪律**：先给 2–3 句结论速览（原话听感风险 + 过程改写句 + 下个坎预埋句），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把过程表扬演成背台词 | 家长生硬套用英文翻译腔，孩子觉得假 | 退回「只描述你真实看到的一个具体细节 + 真诚问一句」（R5），演不出来别硬演 |
| 只夸努力不带策略 | 对着没改进的错题空喊「你努力了就好」 | 引 R3 补上策略层（练了什么方法、下次换哪招）；若已成系统习惯转 `mindset-false-growth-check` |
| 用过程话术逃避讲真话 | 明明练得不够，却说「你已经最棒了」 | 🛑 引 R7、R8（Elizabeth 案例）：虚假捧高只会带来更大失望，补齐「共情 + 真话 + 路径」 |
| 对成年人用哄小孩话术 | 对下属或伴侣说「老师/我好为你骄傲哦」 | 退回步骤 4，改为平等成人视角：「你这次用 X 方法解决了 Y，下一阶段看 Z」 |
| 涉及体罚、虐待或自伤 | 用户描述羞辱式管教、体罚或孩子自伤信号 | 🛑 立即停止话术改写，指向儿童保护机构、学校心理辅导与专业资源 |

**如果 X 失败 → Y**：
- 如果对话中出现儿童被伤害、体罚、虐待或自伤风险 → 立即停止话术工作，指向学校心理辅导、儿童保护机构与危机热线。
- 如果用户给的原话实为负面人格标签（如「你就是懒/笨」） → 立即分流到 `mindset-negative-labels`。
- 如果用户给不出「对方具体做了什么细节」 → 退回步骤 1 追问 1 个可观察的动作（如画了什么、怎么解的、坚持了多久），绝不编造虚假细节去夸。
- 如果对方此刻只是脆弱想求一句温暖确认（如「告诉我我不是坏人」） → 不机械拒绝，先给真诚接纳确认，之后再自然补过程视角。

**边界规则**：
1. **不评判好家长或坏家长**：只改一句话，不做人格审判。
2. **不把努力当万能公式**：承认资源、机会、方法的差异，过程反馈是为了指向路，不是制造新焦虑。
3. **落回自然口语**：所有改写必须贴合用户的真实语气，禁止机械照搬翻译腔。
4. **安全兜底**：若出现儿童被伤害、虐待或自伤风险，立即停止本流程，指向学校心理辅导、当地儿童保护机构或专业人员；中国大陆可拨 **12356**，紧急拨 **120 / 110**。

**自查清单**：
- [ ] 已标出原话类型，并确认不属于负向标签（否则已转 `mindset-negative-labels`）
- [ ] 已预判对方此刻状态下的听感（R1、R2）
- [ ] 新说法包含「具体做法 + 策略/毅力」，无空泛形容词（R3、R5）
- [ ] 失利场景守住了「共情 + 真话 + 路径」，未给虚假打包票（R7、R8）
- [ ] 已为下一个坎预埋好一句过程接话

## 📖 练习手册

1. **一句话改写 7 天卡**（对应工作纸 §C）：连续 7 天，每天记下 1 句你脱口而出（或差点说出口）的特质夸奖/保护式安慰，在右栏写出「具体做法 + 策略 + 好奇问句」过程版。
2. **先对自己用餐桌三问**：每天睡前先问自己「今天学了什么 / 哪个错教了我一件事 / 今天哪件事用了好方法」，熟悉过程语言后再对孩子或同事用。
3. **Philip 转化练习**：把家里或团队里最常听到的 1 句特质自责（如「我就是粗心」），提前写好 1 句过程接话（「这里漏了核对，我们加一步检查清单」）。

## 🚫 反例黑名单（不要做的事）

1. 把过程表扬当操控工具，为了逼孩子多刷题而表演欣赏。
2. 嘴上说「不在意分数」，考差了却冷脸叹气（传递「只有成功才值得爱」，违背 R6）。
3. 失利时用「裁判偏心 / 你本来最有天赋」做保护式安慰（违背 R7、R8）。
4. 只空喊「你好努力、你真棒」，却说不出具体看见了什么策略或细节（违背 R3）。
5. 用「过程表扬」在职场回避本该给出的清晰绩效整改反馈。

## 灰色地带

- **对方脆弱时主动讨一句「你真好/我没那么差吧」**：照第 6 章 Friendship 原则，先给一句真诚的温暖确认，不冷冰冰打官腔，等情绪稳住后再补过程视角。
- **天赋型或明显超前的孩子**：更需要过程反馈（R9，Adam Guettel 案例），防止「天才」标签让他害怕任何不完美的尝试。
- **用户平时习惯极少夸人、不知从哪找素材**：先从「描述一个看见的动作」起步（如「你把错题按类型抄到一起了」），不必一次写很长。
- **团队公开表扬场景**：点名具体拆解问题的方法与协作动作，让其他人能学到可复制的做法，而不是制造「明星天才」崇拜（可衔接 `mindset-leadership-culture`）。
