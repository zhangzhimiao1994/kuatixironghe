---
name: mindset-help-others-change
description: 当你想帮伴侣、同事、孩子或家人改掉固执做法，对方却不想改、一讲道理就反弹关门时使用（触发词：帮别人改变、伴侣不改、劝不动、一说就关门、孩子怕失败、怎么让别人改变）。依据《Mindset》第8章先咬住对方的原话、给出直接对着他/她的第一步，再通过固定日常场景（如餐桌三问）与倾听持续影响；不做心理诊断，不替代未成年人医疗或危机干预。
input_schema:
  required: [target_person, stuck_pattern, what_you_tried]
  optional: [relationship, his_exact_words, your_own_part, support]
output_schema:
  primary:
    first_step: string
    respond_to_his_words: string
  secondary: [long_term_scene, listen_action, cautions]
---

# 帮别人改变心态：先说准他这句，再给一步，最后靠日常

**来源**：《Mindset》第8章 Changing Mindsets: A Workshop（People Who Don't Want to Change；Changing Your Child's Mindset）｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-help-others-change.md](references/mindset-help-others-change.md)

## 触发条件

**应该触发**：
- 用户说「我想帮伴侣/同事/家人改变，可他觉得问题全在我或全世界」
- 用户想知道「怎么让孩子不害怕失败、愿意面对挑战」
- 用户一直在讲道理、出主意，对方越听越拧、一提就关门
- 用户说「我知道改变要从自己开始，但今晚具体能对他说什么、做什么」
- 用户想在家里建立谈学习与犯错的日常场景

**不应触发**：
- 改写**自己的**触发点独白与计划 → 走 `mindset-trigger-reframe`
- 改写夸奖或批评别人的具体话术 → 走 `mindset-process-praise`
- 维持自己已经开始的改变防反弹 → 走 `mindset-maintain-change-willpower`
- 用户正在被对方施暴伤害，或涉及未成年人被虐待/出现躯体危机 → 先走 B 节安全兜底，本 skill 让位

## R：原文锚点

1. "Many people with the fixed mindset think the world needs to change, not them."（《Mindset》第8章 People Who Don't Want to Change / Entitlement）
2. "Why should you change? You just want your due."（《Mindset》第8章 People Who Don't Want to Change / Entitlement）
3. "For a long time, it's frightening to think of giving up the idea of being superior."（《Mindset》第8章 People Who Don't Want to Change / The Growth-Mindset Step）
4. "Instead of seeing your time at the bottom of the corporate ladder as an insult, you slowly see that you can learn a lot at the bottom that could help you greatly on your rise to the top."（《Mindset》第8章 People Who Don't Want to Change / The Growth-Mindset Step）
5. "Ultimately, a growth mindset allows people to carry forth not judgments and bitterness, but new understanding and new skills."（《Mindset》第8章 People Who Don't Want to Change / Denial）
6. "You decide that, rather than trying to talk him out of the fixed mindset, you have to live the growth mindset."（《Mindset》第8章 Changing Your Child's Mindset / The Precocious Fixed Mindsetter）
7. "'What did you learn today?' 'What mistake did you make that taught you something?' 'What did you try hard at today?'"（《Mindset》第8章 Changing Your Child's Mindset）
8. "The fixed mindset is so very tempting. It seems to promise children a lifetime of worth, success, and admiration just for sitting there and being who they are."（《Mindset》第8章 Changing Your Child's Mindset）
9. "it's your need for perfection that has led to the problem."（《Mindset》第8章 Changing Your Child's Mindset / Effort Gone Awry）
10. "your daughter needed something else: acceptance from her parents and freedom to grow."（《Mindset》第8章 Changing Your Child's Mindset / Effort Gone Awry）
11. "Enter the growth mindset and listen harder."（《Mindset》第8章 Changing Your Child's Mindset / Effort Gone Awry）

## I：核心解释

1. **对方不想改，往往是因为他觉得该改的是世界**：固定型思维让人相信自己只是在要回「应得的」（R1、R2），直接讲道理只会撞在他最硬的防御上。
2. **劝不动不是话术不够好，而是「说服」路径本身失效**：书里指出，与其试图用嘴巴说服对方放弃固定型，不如先活出成长型（R6），但回复用户时必须先给直接对着对方的今晚第一步，不能用「你先改自己」把球踢回给用户。
3. **放弃「我比别人优越」很吓人**：对方并非单纯懒或坏，而是在护住一个让自己安全的身份（R3），且固定型对人很有诱惑力（R8），因此改变慢且会反复。
4. **环境与示范比单次谈话更有穿透力**：靠固定日常场景（如晚饭轮流答 R7 三问，大人先讲自己的错误与学习）把人自然裹进去，而不是开批斗会。
5. **落点是新理解与新技能，不是评判**：成长型让人带走的不是怨气和打分，而是新理解与新技能（R4、R5）。
6. **孩子「太用力」时，先查大人的需要**：当孩子因过度施压出现躯体化症状时，根源常是大人的完美主义需要（R9），孩子真正需要的是父母的接纳与成长空间（R10）。
7. **最后的关键动作是「更用力地听」**：进入成长型，先做愿意听对方说的人（R11）。

## A1：来源应用

- **对觉得「世界欠我的」的人（Entitlement）**：把话题从「位子太低/不公平」转向「在这里能学到什么、能帮到谁」（R4）；先承认改变慢，不指望一次点醒。
- **对听不进劝的人（Denial）**：不急着逼对方听，先问「他是不是一直在向我传递某件我没听进去的话？」，进入成长型再听一次（R11）。
- **对怕输的孩子（The Precocious Fixed Mindsetter）**：晚饭轮流答餐桌三问（R7），大人先聊自己的犯错与学到的东西；孩子炫耀赢了时，全家轻松回一句「那你学到了什么？」。
- **对过度内卷/躯体化报警的孩子（Effort Gone Awry）**：家长先诚实看见自己的完美主义需要（R9），停掉过载项目、转向注重理解与过程的环境，给孩子接纳与喘息空间（R10）。

## A2：典型触发场景

- 伴侣说「我这辈子就这样了」，你怎么劝他都像撞墙
- 弟弟一直拖延，现在一跟他提这件事他就关门
- 团队同事总觉得「公司欠我一个位置」，不肯干基础活
- 孩子下棋赢了才肯玩、输了就掀盘，不敢面对失败
- 你为孩子安排到极致，孩子却开始反复胃痛、失眠、沉默

## E：执行步骤

> **回答纪律**：给用户的最终回复必须咬住「具体是谁 + 他那句原话」，直接用大白话给今晚对着他做的第一步，**不要把「步骤1/2」「两栏」「机制」「仪式」等内部结构词写进给用户的对话里**。先打开工作纸 [references/mindset-help-others-change.md](references/mindset-help-others-change.md) 对照推进：

1. **咬住具体对象与他那句原话**
   输入：用户描述的对象身份、卡住模式与对方原话（`target_person`、`stuck_pattern`、`his_exact_words`） → 输出：一句话精准复述「谁 + 哪句原话 + 他在护着什么」（依据 R1、R2、R3），并按关系类型（伴侣 / 孩子 / 家人 / 同事）区分切口，严禁跨关系套同一骨架。

2. **给出直接对着他的「今晚第一步」**
   输入：步骤 1 的切口 + 用户已经试过的方法（`what_you_tried`） → 输出：一句直接回应对方原话的开口句（`respond_to_his_words`）+ 一个今晚就能对着他做的具体动作（`first_step`），不辩论也不躲（依据 R6）。
   - 🔴 **CHECKPOINT（防踢皮球检验）**：检查草稿是否只写了「你先改变自己/你先活出来」而没有给出今晚对着他做的具体动作；若是，立即打回，必须先补出「今晚具体发什么/说什么/做什么」，再谈长期影响。

3. **搭一个可重复的日常场景（长期裹进去）**
   输入：双方共同出现的固定时段（晚饭/通勤/睡前/周会） → 输出：一个具体日常场景（`long_term_scene`，照 R7 餐桌三问：固定时段 + 你先说自己的犯错与学到的事 + 轮流聊，不打分不纠错）。
   - 🔴 **CHECKPOINT（防考核化检验）**：若用户打算把日常场景变成记分、抽查或借机纠错工具，立即叫停——照 R7/R8 讲清这会让对方防御加倍，退回「你先示范讲自己的错」。

4. **孩子过载与大人需要自查（对象为孩子时必做）**
   输入：孩子的行为或身心表现 → 输出：一句诚实自查——「这件事上，是孩子的需要，还是大人的完美主义需要？」（依据 R9、R10）。
   - 🛑 **CHECKPOINT（未成年人高危拦截）**：若孩子已出现反复胃痛、呕吐、失眠、进食异常、明显焦虑或自伤迹象，或家中存在施暴/虐待，立即停止心态沟通，直转 B 节安全兜底，要求尽快带孩子看儿科/精神心理科并同步学校。

5. **定一个「只听不反驳」的倾听动作**
   输入：前面 4 步的梳理 → 输出：一个具体倾听约定（`listen_action`：明确时间、地点、只听不打断几分钟，填入工作纸 [references/mindset-help-others-change.md](references/mindset-help-others-change.md) §C，依据 R11）。
   - 若用户发现「对方其实一直在说一件事，我一直没听进去」，不追责，把这句当作突破口更新步骤 2 的第一步。

> **输出纪律**：先给 2–3 句结论速览（咬住对方原话 + 今晚直接对着他的第一步 + 长期日常切口），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把球拐回用户自己 | 只答「你先改变自己/先活出来」，没回「今晚怎么对他」 | 补出一个直接对着对方的今晚第一步（怎么开口、做什么），再谈长期示范 |
| 跨关系套同一骨架 | 伴侣、弟弟、孩子、同事全给同一套话术 | 回步骤 1 重新锁定身份与对方原话，重写切口 |
| 把日常场景变成考核纠错 | 晚饭轮流提问变成追问分数、给对方打分 | 引 R7/R8 叫停：场景是裹进去不是纠错，退回「大人先讲自己的错」 |
| 期待一次谈话彻底翻盘 | 「我都按成长型说了，他怎么还是老样子」 | 引 R3、R8 正常化：放弃优越感吓人、固定型诱惑力大，重心回到长期日常与边界 |
| 替对方下心理诊断 | 「他就是自恋型人格/抑郁症，所以不改」 | 立即撤回诊断语，只描述可观察的言行与可控动作 |
| 忽视孩子躯体与安全信号 | 孩子反复胃痛呕吐失眠仍当「矫情/肠胃差」继续施压 | 🛑 引 R9、R10 立即停手，转儿科/精神心理科与学校专业支持 |

**如果 X 失败 → Y**：
- 如果涉及家庭暴力、虐待、或未成年人出现躯体症状/明显焦虑/自伤信号 → 立即停止本流程，优先保障安全并指向医疗、学校与危机热线。
- 如果用户未给出对方身份或对方原话 → 退回步骤 1 追问「是谁、卡在哪件事、对方最近一句原话是什么」，不套泛化模板。
- 如果用户长期示范后对方仍拒绝改变且持续消耗自己 → 引第 8 章边界立场，明确「影响他人」与「划定自己的底线」并行不冲突，不逼用户无限忍耐。
- 如果用户问的是怎么改写自己的触发点独白 → 分流到 `mindset-trigger-reframe`；问怎么夸奖或反馈 → 分流到 `mindset-process-praise`。

**边界规则**：
1. **只对自己的动作负责**：你能控制的是今晚怎么开口、日常怎么活出来、如何倾听，不能保证把对方改造成理想样子（R6、R11）。
2. **不做心理诊断**：不判定伴侣、家人或孩子的心理状态与人格类型。
3. **不拿成长型贴新标签**：不用「你就是固定型、你不成长」攻击不配合的人（违背 R5）。
4. **安全兜底**：若对象为未成年人且出现反复胃痛/失眠/进食问题/明显焦虑/自伤迹象，或家中存在伤害行为，立即停止本流程，优先联系儿科/精神心理科、学校心理老师或可信任成人；中国大陆可拨 **12356** 或 **010-82951332**，紧急拨 **120 / 110**。

**自查清单**：
- [ ] 已点出具体对象身份，并逐字咬住他/她说的那句原话
- [ ] 已给出 1 个直接对着他/她的今晚第一步（未用「先改自己」绕开）
- [ ] 已设计 1 个不打分、不纠错、由我先示范的固定日常场景（R7）
- [ ] 若对象是孩子，已诚实核查「这是谁的需要」并确认无躯体/危机信号（R9、R10）
- [ ] 已约定 1 个「只听不反驳」的具体倾听时机（R11）

## 📖 练习手册

1. **餐桌三问七天卡**（对应工作纸 §C）：连续 7 天在晚饭或固定聊天时段，由你先答「今天学了什么 / 哪个错误教了我一件事 / 今天哪件事试了新方法」（R7），不评判别人。
2. **听见一句没接住的话**（对应工作纸 §D）：连续 7 天每天记下 1 句「对方说过但我当时急着反驳的话」，周末挑 1 句回过去说：「你上次说的那件事，我想再听你说说」（R11）。
3. **原话拆解练习**：把对方最让你冒火的一句原话抄在左栏，右栏用 R1–R3 写「他这句话背后在护着什么面子或安全感」，再写 1 句不撞墙的回应句。

## 🚫 反例黑名单（不要做的事）

1. 把本 skill 当成「说服术」去辩赢对方（违背 R6）。
2. 回复里只写「你先改变自己」，不给直接对着对方的今晚第一步。
3. 把伴侣、弟弟、孩子、同事套进同一套话术模板，不咬住对方原话。
4. 把餐桌三问等日常场景变成记分表、考核会或变相说教。
5. 替对方或孩子下临床/人格诊断（如「他就是自恋/ADHD」）。
6. 用「你就是固定型思维」给不配合的人贴新标签（违背 R5）。
7. 对孩子一味加压、无视反复胃痛/失眠等躯体报警信号（违背 R9、R10）。

## 灰色地带

- **对方正在做伤害你或他人的事**：这超出「心态影响」范围，先保护安全并走求助或制度渠道，本 skill 让位。
- **你已经示范和倾听很久，对方依然不改**：改变需要双方愿意与时间，你可以继续保持成长型态度，同时为自己划清边界与止损线，两者不冲突。
- **家长替已有明显情绪困扰的孩子来问**：本 skill 只帮家长看清自己能调整的那一半（R9、R10），孩子的评估与干预交给学校心理老师或精神心理科专业人员。
- **对方嘴上迎合、行动不动**：照书里「先嘴上站队、行为后跟上」的渐进规律（R8），不急于拆穿讽刺，继续稳住日常场景并观察 2–4 周。
