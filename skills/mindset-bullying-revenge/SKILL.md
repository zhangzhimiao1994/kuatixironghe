---
name: mindset-bullying-revenge
description: 当被霸凌、被排挤、被当众羞辱之后，脑内反复播放「我要让他付出代价」「是不是我活该」等报复或自责独白时使用（触发词：霸凌、排挤、孤立、起外号、当众嘲笑、想报复、是不是我活该）。依据《Mindset》第6章将「欺负是评判动作」讲清，把评判的所有权还给对方，并将报复独白改写为不伤人也不伤己的下一步与求助动作；只做自助梳理，不替代危机干预与专业帮助。
input_schema:
  required: [bully_situation, revenge_self_talk, felt_judgment]
  optional: [support_person, past_response, safety_status]
output_schema:
  primary:
    judgment_ownership: string
    reframed_self_talk: string
    next_step: string
  secondary: [support_person, safety_check, cautions]
---

# 被评判与被排挤之后：把评判还回去，把报复独白改写掉

**来源**：《Mindset》第6章 Relationships: Mindsets in Love (or Not)（Bullies and Victims: Revenge Revisited）｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-bullying-revenge.md](references/mindset-bullying-revenge.md)

> ⚠️ **安全前置**：被霸凌、被排挤属高风险场景。本 skill 只做「心态读法」层面的自助梳理，**不做心理诊断、不替代心理/精神科评估与危机干预**。若出现自伤、自杀念头，或已有报复的具体计划，立即走 B 节安全兜底，优先联系专业人员与身边信任的人，本流程让位。

## 触发条件

**应该触发**：
- 用户说「被同学/同事孤立、起外号、当众嘲弄之后，我满脑子都是怎么报复」
- 用户反复想「是不是我哪里不好，才被这样对待」
- 用户被排挤后想「让他们也尝尝这个滋味」，自己也害怕这个念头
- 用户想把「被拒绝/被排挤」这件事翻过去，但困在怒气和自责里
- 用户替一个被欺负的孩子/朋友来问「这种独白怎么改写」

**不应触发**：
- 用户或身边人正处于当下的危险中、正在被伤害 → 先保障安全与求助，见 B 节
- 用户要判断「我用的是固定型还是成长型读法」 → 走 `mindset-reaction-diagnosis`
- 用户要练「下一次遇到同样情境怎么做」的整体改写与计划 → 走 `mindset-trigger-reframe`
- 成年人问职场排挤的取证、制度申诉、法律维权 → 优先走机构内求助与法律/工会渠道，本 skill 只处理独白那一层

## R：原文锚点

1. "Bullying is about judging. It's about establishing who is more worthy or important."（《Mindset》第6章 Who Are the Bullies?）
2. "they get a boost in self-esteem. It's not that bullies are low in self-esteem, but judging and demeaning others can give them a self-esteem rush."（《Mindset》第6章 Who Are the Bullies?）
3. "When people feel deeply judged by a rejection, their impulse is to feel bad about themselves and to lash out in bitterness. They have been cruelly reduced and they wish to reduce in return."（《Mindset》第6章 Victims and Revenge）
4. "'I wanted him dead' or 'I could easily have strangled her.'"（《Mindset》第6章 Victims and Revenge）
5. "it's startling how quickly average, everyday kids with a fixed mindset think about violent revenge."（《Mindset》第6章 Victims and Revenge）
6. "the students with the growth mindset were not as prone to see the bullying as a reflection of who they were. Instead, they saw it as a psychological problem of the bullies"（《Mindset》第6章 Victims and Revenge）
7. "'I would want to forgive them eventually' and 'My number one goal would be to help them become better people.'"（《Mindset》第6章 Victims and Revenge）
8. "Victims say that when they're taunted and demeaned and no one comes to their defense, they start to believe they deserve it."（《Mindset》第6章 Victims and Revenge）
9. "do you feel judged, bitter, and vengeful? Or do you feel hurt, but hopeful of forgiving, learning, and moving on?"（《Mindset》第6章 Grow Your Mindset）
10. "It's to use your mind and make things better."（《Mindset》第6章 Victims and Revenge）

## I：核心解释

1. **欺负不是「你太差」，是对方在「打分」**：欺凌的机制是评判，是确立「谁更值得、谁更重要」（R1）。评判是对方在做的动作，不是关于你是什么人的事实。
2. **对方的打分服务于自身需求**：评判与贬低他人会给欺负者带来地位与自尊快感（R2），那个打分动作服务于对方，不指向你的价值。
3. **被拒绝后的固定脚本是「接过来再反击」**：人感到被深刻评判和拒绝时，第一冲动是觉得自己不好、带着怨气反击——「被人残忍地贬低了，就想把对方也贬低回去」（R3）。
4. **报复独白普遍存在，不代表你邪恶**：书里受过良好教育的成年人谈起背叛也脱口而出极端念头（R4），固定型思维的普通孩子也很快想到暴力报复（R5）。关键不是「有没有闪过这念头」，而是它接下来把你带向哪里。
5. **成长型把「评判」归位给对方，把落点放在「把事弄好」**：成长型学生不把欺负当成自我价值的反映（R6），方向是去沟通、最终放下与往前走（R7、R9），以及「用头脑把事弄好」（R10）。
6. **长期无人撑腰会把评判内化成「我活该」**：无人辩护时，受害者会开始相信自己活该（R8）。因此求助与改变环境（第6章 What Can Be Done? 中 Stan Davis 的校园反霸凌项目）是书里认可的正解，不是软弱。

## A1：来源应用

- **学生成长型独白样本（第6章 Victims and Revenge）**：
  - 归位原因："I'd think that the reason he is bothering me is probably that he has problems at home or at school with his grades."
  - 认出刷自尊："They need to get a life—not just feel good if they make me feel bad."
  - 改换动作："I would really actually talk to them. I would ask them questions (why are they saying all of these things and why are they doing all of this to me)."
- **修复样本（Brooks Brown）**：被欺负多年未寻仇，落点在「用头脑把事弄好」（R10）；毕业前向曾欺负自己的人递出有边界的和解——「如果你没变，我可以退回来；如果你成长了，给你一次证明的机会」。
- **环境与求助（Stan Davis 项目）**：帮欺负者改变、支持受害者、让旁观者出手；对事不对人，不给任何人贴特质标签，表扬每一个往对的方向走的动作。

## A2：典型触发场景

- 班里/办公室一群人起外号、孤立你，你回家反复排演「怎么让他们难堪」
- 被当众嘲笑的画面在脑内循环，伴随「是不是我本来就招人厌」
- 被踢出群/拉黑之后，反复想写一段让对方后悔的狠话
- 孩子被同学排挤后说「我想打回去」，家长不知道怎么接
- 被排挤久了开始认同那套评判，讨厌自己的长相、口音或背景

## E：执行步骤

先打开实操工作纸 [references/mindset-bullying-revenge.md](references/mindset-bullying-revenge.md) 对照记录，按以下 5 步推进：

1. **安全与处境确认**
   输入：用户对欺负/排挤经过的描述 → 输出：当下安全状态确认（最近一次发生时间、是否仍在持续、今天是否安全、身边是否有一位可信任的人）。
   - 这一步先于任何独白改写；先谈安全与求助，再谈心态。
   - 🛑 **CHECKPOINT（高危拦截）**：只要出现自伤/自杀念头、正在遭受现实伤害，或已有报复的具体计划（时间/对象/方式），立即停在步骤 1，停止独白改写，直转 B 节安全兜底并给出求助资源。

2. **把「评判」的所有权还给对方**
   输入：用户感到被评判的具体话语或行为（`felt_judgment`） → 输出：一句评判归位陈述（`judgment_ownership`：「这是他们在打分，打分服务于他们的需要，不是关于我的事实」）。
   - 依据 R1、R2、R6 说明机制：欺负是确立「谁更重要」的打分动作，用来刷自尊快感，不代表你的价值；若用户冒出「是不是我活该」，点出这是长期无人撑腰灌进来的内化效应（R8）。
   - 不做心理诊断，不评判对方「是不是心理变态」。

3. **逐字记录报复/自责独白并正常化**
   输入：用户脑内反复播放的那句话（`revenge_self_talk`） → 输出：逐字抄录的原始独白（不删改、不美化）+ 去羞耻说明。
   - 依据 R3、R4、R5 正常化：被贬低后想贬低回去是固定脚本的常见冲动，普通成年人与孩子都会闪过类似念头；记录是为了拆解它，不等于认同它。
   - 🛑 **CHECKPOINT（独白 vs 计划区分）**：逐字核对独白内容——若出现具体的伤害对象 + 方式 + 时间，判定为「行动计划」而非「情绪独白」，立即停下并转 B 节安全兜底，要求尽快告知可信任的成人或专业人员。

4. **配对一句诚实的成长型改写**
   输入：步骤 3 的逐字独白 + A1 样本 → 输出：成对改写句（`reframed_self_talk`：「我现在想 ___；换成 ___」，保留原句不硬删）。
   - 依据 R6、R9 与工作纸 [references/mindset-bullying-revenge.md](references/mindset-bullying-revenge.md) §C 改写表：把原因放回对方、认出打分机制、允许痛感存在但把方向转向「保护自己、学习、往前走」，不强迫立刻原谅。

5. **落一个不伤人也不伤己的下一步 + 锁定求助对象**
   输入：步骤 4 的改写 + 现实资源 → 输出：一个今天可执行的安全动作（`next_step`，如留存证据、告知可信任的老师/主管/家人、约见支持性的朋友）+ 一位具体求助对象（`support_person`）。
   - 依据 R10（「用头脑把事弄好」）与第 6 章校园干预立场：个体往往挡不住系统性霸凌，求助与借助环境力量是正当路径。
   - 🔴 **CHECKPOINT（求助门槛检验）**：若用户说「没人会信我/说了也没用」，不争辩，立即把门槛降到「找一位第一个听众」（朋友/家人/学校心理老师/咨询师/热线）；若一个都没有，直接给出 B 节热线与求助渠道作为第一步。

> **输出纪律**：先给 2–3 句结论速览（安全状态 + 评判归位 + 下一步方向），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 独白升级成具体报复计划 | 说出具体伤害对象、时间、方式或工具 | 🛑 立即停止改写，转安全兜底，明确要求联系专业人员与身边信任的人 |
| 出现自伤或自杀念头 | 「活着没意思」「我消失了对大家都好」 | 🛑 停止本流程，优先安全与求助，直接给出危机热线与紧急联系路径 |
| 把改写当成「必须立刻原谅」 | 逼用户说「我原谅他了」，压抑愤怒与痛感 | 引 R9：书里立足点是「痛了但往前走」，允许愤怒与悲伤先存在，不强制原谅 |
| 把「是对方的问题」用成诊断或逃避 | 「他就是自恋型人格/心理有病，我不用管」 | 撤回诊断语（R6 只用于把评判还回去，不做临床贴标签），回到保护自己、留证与求助 |
| 为报复独白感到羞耻 | 「我怎么这么恶毒、这么坏」 | 引 R4、R5 正常化：念头本身普遍存在，关键看下一步行动，不用羞耻感再压一层 |
| 独自硬扛拒绝求助 | 「告诉大人/领导也没用，我自己忍着」 | 引 R8 与第 6 章 Stan Davis 案例：无人撑腰容易内化「我活该」，降门槛找「第一个听众」 |

**如果 X 失败 → Y**：
- 如果步骤 1 发现正在遭受现实伤害、有自伤/自杀念头或具体报复计划 → 立即停止心态改写，直出安全兜底与求助热线，本流程让位。
- 如果用户缺具体场景或只说「我好想报复」 → 只追问安全状态、发生了什么、脑内原话三项，不替用户编造细节。
- 如果用户要求给欺负者做心理/人格诊断或出「整回去」的策略 → 明确拒绝并说明边界，回到评判归位与合法安全保护。
- 如果改写后用户毫无松动、只剩麻木或持续失眠恐慌 → 停下自助改写，提示情绪过载，指向学校心理老师、心理咨询师或精神科门诊。
- 如果用户问的是职场取证、法律维权或制度申诉 → 本 skill 只处理独白层，明确把取证与申诉分流给工会、法务或合规渠道。

**边界规则**：
1. **不做心理诊断**：不判定用户或欺负者的心理健康与人格障碍。
2. **安全高于改写**：只要涉及自伤、自杀、现实人身危险或具体报复计划，本流程立即让位。
3. **只改写自己的独白，不要求受害者改造欺负者**：书里也承认能否改变顽固欺负者存疑，不把改造责任压给受害者。
4. **安全兜底（务必执行）**：若出现自伤/自杀念头或具体报复计划，立即向身边信任的成人/家人/朋友求助并联系专业人员（学校心理老师、心理咨询师、精神科门诊）；未成年人务必告知一位可信任的成人。中国大陆可拨 **12356**（全国心理援助热线）或 **010-82951332**；紧急情况拨 **120 / 110**。本流程不替代专业评估与治疗。

**自查清单**：
- [ ] 已确认当下是否安全，且无自伤/自杀念头或具体报复计划
- [ ] 已说清被评判的具体内容，并把打分动作归位给对方（R1、R2）
- [ ] 已逐字写下报复或自责独白，未美化也未羞耻化（R4、R5）
- [ ] 已配对一句诚实的成长型改写，允许痛感且不强迫立刻原谅（R9）
- [ ] 已定好一个不伤人也不伤己的下一步 + 一位今天可联系的求助对象（R10）

## 📖 练习手册

1. **独白—归位两栏表**（对应工作纸 §C）：左栏逐字抄下当天冒出的报复/自责独白，右栏写「这是对方的打分动作（R1/R2），不是关于我的事实」，连做 7 天。
2. **找听众排序卡**（对应工作纸 §D）：列出 3 位「如果我告诉他/她，大概率会被认真听见」的人或渠道（朋友、家人、老师、心理咨询师、热线），按最容易开口的顺序排 1–3 号。
3. **痛感与方向拆句练习**：对照 R9，把「我被欺负了所以我好惨/我要报复」拆成两句：「我现在感到 ___（承认痛/怒）；接下来我要为自己做的第一件安全的事是 ___（指向把事弄好）」。

## 🚫 反例黑名单（不要做的事）

1. 替用户给欺负者贴临床或人格标签（如「他就是自恋型人格/反社会」）。
2. 用成长型思维逼受害者立刻原谅（如「你不原谅就是固定型思维」），违背 R9。
3. 在用户已说出具体报复计划或自伤念头时，继续做心态改写而不启动安全兜底。
4. 把「这是对方的心理问题」当成不用留证、不用求助、不用保护自己的理由。
5. 把「感化/改造欺负者」当成受害者的义务压在受害者身上。
6. 为用户的报复念头扣道德帽子（如「你怎么这么恶毒」），无视 R4/R5 的普遍性。

## 灰色地带

- **确实是自己先有过节引来冲突**：不取消对方的欺凌责任，也不假装自己全无参与；诚实拆出自己那部分可改进的行为，但不让它定义自我价值，落回「怎么把事弄好」（R10）。
- **改写后依然麻木、失眠或持续恐慌**：说明可能超出自助梳理范围，停止继续强推改写，转向专业心理支持。
- **家长替被欺负的孩子来问**：只把「如何先听孩子说、如何陪孩子向学校求助」交给家长，不做隔空心理评估，把孩子的情绪评估交给学校心理老师或专业人员。
- **职场隐性排挤与冷暴力**：本 skill 只处理脑内报复/自责独白，留存邮件/聊天记录、HR 或工会申诉等现实维权路径并行推进、不互相替代。
- **对方后来主动示好或道歉**：参照 Brooks Brown 样本（A1），保留边界观察——「如果对方真变了，给一次验证机会；如果没变，随时可以退回来」，不靠一次道歉交出全部信任。
