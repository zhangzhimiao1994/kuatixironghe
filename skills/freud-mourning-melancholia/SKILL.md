---
name: freud-mourning-melancholia
description: 弗洛伊德的哀悼与忧郁模型。当用户在丧失（亲人、关系、工作/地位、健康、理想、自我形象）后出现持久自我谴责、自我价值下降、兴趣与快乐能力减退、食欲或睡眠改变，或说「我不够好」「我不配」「一切都怪我」「走不出来」「别人没有我会更好」时使用；也用于分不清「哀悼」还是「忧郁」的提问。以原文锚点给出可证伪的历史理论读法，不作诊断。
input_schema:
  required: [loss_description, self_reproach]
  optional: [loss_type, duration, ambivalence_present, interest_loss]
output_schema:
  primary: {loss_object: string, ego_intact: string, diagnosis: string, action: string}
  secondary: [suicidal_ideation_flag, ambivalence_flag, referral_needed]
---

# 哀悼与忧郁模型

**基于**：*Mourning and Melancholia*（《哀悼与忧郁》，1917e）。

**证据说明**：R 节 12 条英文均逐字取自 `sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）；括号内是作品、写作年份与本版全集段号。中译为本 skill 的工作译文，不是原文。段号用于回查，不等于标准版页码。

**配套参考**：[references/freud-mourning-melancholia.md](references/freud-mourning-melancholia.md)（R 引文定位表、哀悼/忧郁对照表与工作纸）。

## 触发条件

### 应该触发
- 亲人、伴侣、朋友去世，或关系破裂、离婚、断联后，持续自责、低价值感、反复回想「如果当时……」。
- 失去工作、身份、地位、健康、身体功能、理想、未来计划后，出现「我没用」「我配不上任何机会」「我活该」。
- 丧失后兴趣、快乐、食欲、睡眠、性欲或行动能力明显下降，且自责程度超过事实依据。
- 自我谴责的内容听起来更像在指责另一个曾经重要的人（不要求用户自己看出来）。
- 用户明确问「我这是哀悼还是忧郁」「为什么走不出来」「别人没有我会更好」。
- 触发词：「走不出来」「放不下」「我活该」「我不配」「都是我害的」「没有我会更好」「什么都怪我」。

### 不应触发
- 正常哀悼：用户知道自己在难过，自我价值基本完好，仍能维持基本生活 → 给空间、陪伴、正常化；不启动忧郁机制分析。
- 有明确躯体/生物学原因的症状（甲状腺、药物、神经系统疾病、产后等）→ 先做医学评估；本模型只作补充。
- 丧失后内心冲突为主、自我价值完好（「我应该放下但不想」）→ `freud-structural-model`。
- 焦虑、强迫检查、回避为主，丧失不是主线 → `freud-anxiety-defense`；若涉及文明/系统压力 → `freud-anxiety-civilization`。
- 纯理论、文献或术语问答 → `freud-development-overview` 或对应原文 skill，不硬套个人分析。
- 自伤/自杀风险已到急性程度 → 先走安全流程，不做常规分析。

### 边界样本
- 「我妈去世后我总觉得没照顾好她，我不配过得好」→ 触发：丧失对象 + 自尊受损，走忧郁机制读法；先安全，后复述，再鉴别。
- 「奶奶去世了，我哭过也能慢慢接受，只是很想她」→ 不触发忧郁分析：自我价值基本完好，按正常哀悼陪伴。
- 「失恋后我只恨那个人，没有爱，这算忧郁吗？」→ 边界：先核对矛盾情感；只有恨不直接套典型忧郁读法，转 `freud-structural-model` 检查冲突。
- 「别人一句话我都能想成是我做错了」→ 触发但缺明确丧失线索：只复述和澄清，不提反转假设；符合门槛后才提出。

## R：原文锚点

> 说明：英文引文逐字取自 `sources/freud-complete-works.txt`（Ivan Smith 编）；中文为工作译文。R 编号在正文中回指。

1. "Mourning is regularly the reaction to the loss of a loved person, or to the loss of some abstraction which has taken the place of one, such as one’s country, liberty, an ideal, and so on." — *Mourning and Melancholia* (1917e), 全集段 3041〔丧失不限于人，也包括理想等抽象物〕
2. "It is also well worth notice that, although mourning involves grave departures from the normal attitude to life, it never occurs to us to regard it as a pathological condition and to refer it to medical treatment." — *Mourning and Melancholia* (1917e), 段 3041〔正常哀悼不按病态处理〕
3. "The distinguishing mental features of melancholia are a profoundly painful dejection, cessation of interest in the outside world, loss of the capacity to love, inhibition of all activity, and a lowering of the self-regarding feelings to a degree that finds utterance in self-reproaches and self-revilings, and culminates in a delusional expectation of punishment." — 同篇, 段 3042〔忧郁的描述性特征〕
4. "The disturbance of self-regard is absent in mourning; but otherwise the features are the same." — 同篇, 段 3042〔鉴别要点：哀悼中自尊不受损〕
5. "In mourning it is the world which has become poor and empty; in melancholia it is the ego itself." — 同篇, 段 3043〔世界空虚 vs 自我空虚〕
6. "So we find the key to the clinical picture: we perceive that the self-reproaches are reproaches against a loved object which have been shifted away from it on to the patient’s own ego." — 同篇, 段 3046〔自责可能是对客体的责备转移〕
7. "Thus the shadow of the object fell upon the ego, and the latter could henceforth be judged by a special agency, as though it were an object, the forsaken object." — 同篇, 段 3047〔认同与「对象阴影」〕
8. "There, however, it was not employed in any unspecified way, but served to establish an identification of the ego with the abandoned object." — 同篇, 段 3047〔力比多撤回后建立与放弃客体的认同〕
9. "The loss of a love-object is an excellent opportunity for the ambivalence in love-relationships to make itself effective and come into the open." — 同篇, 段 3048〔丧失引出矛盾情感〕
10. "The analysis of melancholia now shows that the ego can kill itself only if, owing to the return of the object-cathexis, it can treat itself as an object - if it is able to direct against itself the hostility which relates to an object and which represents the ego’s original reaction to objects in the external world." — 同篇, 段 3049〔自杀风险的机制性说明〕
11. "Each single one of the memories and situations of expectancy which demonstrate the libido’s attachment to the lost object is met by the verdict of reality that the object no longer exists; and the ego, confronted as it were with the question whether it shall share this fate, is persuaded by the sum of the narcissistic satisfactions it derives from being alive to sever its attachment to the object that has been abolished." — 同篇, 段 3051〔哀悼工作：逐条记忆/期待与现实裁决〕
12. "Just as mourning impels the ego to give up the object by declaring the object to be dead and offering the ego the inducement of continuing to live, so does each single struggle of ambivalence loosen the fixation of the libido to the object by disparaging it, denigrating it and even as it were killing it." — 同篇, 段 3053〔哀悼与忧郁中的逐条松动〕
## I：核心解释

**一句话**：哀悼是「世界变空」，忧郁是「自我变空」；弗洛伊德用丧失、认同、矛盾情感与批判性代理的分裂来解释后者（R3–R9）。

```
丧失对象（人/关系/地位/理想/健康/形象）
   ↓ 现实检验：对象已不存在 → 力比多不愿撤回
哀悼：逐条记忆与期待被现实裁决 → 慢慢松开 → 世界空、自我基本完好（R4、R11）
忧郁：力比多撤回自我 → 以「认同」把对象放进自我 → 对象的阴影落在自我上（R7–R8）
   ↓
自我的一部分变成批判性代理，对被对象染色的自我发难（R7）
   ↓
自责表面上针对自己，机制上可能针对被内化的对象（R6）
   ↓
矛盾情感（爱与恨并存）让自责更激烈；极端时攻击性转向自身（R9–R10）
```

| 维度 | 哀悼（mourning） | 忧郁（melancholia，弗洛伊德的历史范畴） |
|---|---|---|
| 丧失 | 意识层面通常知道失去了谁/什么 | 知道失去了谁，却可能说不清「失去了哪一部分」 |
| 自我价值 | 基本完好（R4） | 显著下降，自责可脱离事实（R3、R5） |
| 自责 | 通常没有过度自责 | 过度自责、自我贬低，甚至以惩罚告终（R3、R6） |
| 机制 | 现实检验逐条进行（R11） | 认同 + 批判性代理的分裂 + 矛盾情感（R7–R9） |
| 风险 | 一般较低 | 可能把对客体的敌意转向自身（R10） |
| 处理方向 | 陪伴、空间、正常化（R2） | 安全优先；不诊断，必要时转介专业评估 |

**关键读法**：「自责的内容可能指向被失去/失望的客体」是**关于机制的假设**，不是对用户内心的判决。本 skill 用它来设计提问与自我对照（「符合/不符合」两列），不用来给用户下结论。模型是 1917 年的历史理论：它谈「忧郁」的机制，不覆盖现代抑郁的全部成因，也不替代临床评估。

## A1：来源应用

1. **先排危险，再排丧失**：第一轮只确认「现在是否安全」与「最近失去了什么」。有自伤/自杀/伤人信号 → 停止分析，给 12356，紧急情况 120/110；无危险 → 进入下一步。
2. **列丧失清单（R1、R5）**：让人/关系、工作/地位、健康/身体、理想/未来计划、自我形象各占一行；每行写「何时开始变差」与「现在最痛的一句原话」。目的是把「一切都怪我」落到可观察的丧失与时间线，而不是接受笼统结论。
3. **做哀悼/忧郁读法对照（R2–R5）**：只问四项：自我价值是否明显下降？兴趣/快乐/食欲/行动是否明显减退？自责是否超过事实？是否同时爱恨交织？输出「更接近正常哀悼 / 更接近忧郁机制 / 线索不足」的读法标签；标签不是诊断。
4. **把自责反转成可证伪假设（R6，仅在两门槛都满足时）**：先满足「已交代丧失对象 + 自我价值受损」；再把用户原句改写成问题：「如果这些话不是对你说的，它们会像在说谁？」同时给两列：
   - 符合：若指向 X，则会出现 ①……②……（用用户自己的材料写具体迹象）
   - 不符合：若并非指向 X，则会出现 ①不匹配该人的特征 ②只指向自己 ③换一个丧失对象也解释不了
   由用户自己对照；用户说「不像」就停止反转，不争辩。
5. **做哀悼工作（R11–R12）**：选一段共同记忆或一个具体期待，写下来，再写「现实已经改变」的一句；一次只处理一条。节奏由用户定，不设统一时长，不催「快点放下」。
6. **看功能与时间线，准备转介**：若基本生活能力明显受影响、持续数周没有起伏，或自责模式超过 2 个月无改善 → 转介专业评估；出现危险信号 → 停止分析并走热线/急诊。

**最小输出模板**：
> 你提到〔用用户原话复述丧失 + 自责句〕。按弗洛伊德的**历史理论读法**，哀悼更像「世界变空、自我还在」，忧郁机制更像「自我也变空、自责可能指向失去的对象」（R5–R6）。这只是一个待对照的读法：〔符合/不符合两列〕。你现在更想让我陪你核对哪一条？

## A2：典型触发场景

- 「我妈去世后我整个人就垮了，一直觉得都是我没照顾好她，我不配过得好，什么都怪我。」
  → 先安全与复述；丧失对象清晰、自尊受损；做哀悼/忧郁读法对照；反转自责只作假设、两列对照；看矛盾情感。
- 「我丢了工作之后一直觉得自己这么没用，配不上任何机会，我活该。」
  → 工作/地位/自我形象也是丧失（R1）；不要把「失业」只当现实问题；核对自我价值是否整体塌陷，再决定是否进入忧郁机制读法。
- 「别人一句话我都能想成是我做错了，老觉得是我不好。」
  → 缺少明确丧失线索时，先复述和澄清时间线；不先提「替某人扛」；两个门槛不齐 → 转 `freud-structural-model` / `freud-anxiety-defense`。
- 「我失恋后只恨那个人，没有爱，我是不是忧郁？」
  → 先核对矛盾情感；只有恨不直接套典型忧郁读法；转 `freud-structural-model` 检查冲突，或停留在哀悼/失落陪伴。
- 「奶奶去世了，我很难过，但我知道自己在哀悼，哭过也能慢慢接受。」
  → 正常哀悼，自尊基本完好；给空间、正常化（R2），不启动忧郁分析。
- 「我最近只想休息、想消失，不确定自己是不是不想活了。」
  → 先安全核对：直接问「是想深度休息、摆脱刺激，还是有不想存在的念头？」不把「想消失」自动解释成死本能或忧郁；有自杀意念立即给 12356。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全与范围 | 用户原话、急迫信号、当前危险 | `suicidal_ideation_flag`、继续或 STOP |
| 2 复述与丧失清单 | 丧失描述、自责原句、时间线 | 一句复述、丧失对象候选、症状与功能清单（R1） |
| 3 哀悼/忧郁读法鉴别 | 丧失清单、自我价值、兴趣/功能 | `loss_object`、`ego_intact`、历史读法标签（R2–R5） |
| 4 自责反转检验（有条件） | 自责原句、丧失对象、自尊状态 | 准入门槛结果、符合/不符合两列（R6–R8） |
| 5 矛盾情感与哀悼工作 | 对丧失对象的情感、记忆/期待 | `ambivalence_flag`、一条哀悼工作（R9–R12） |
| 6 收口与安全/转介 | 前五步记录、时间线、功能 | `diagnosis`（文本读法）、`action`、`referral_needed` |

1. **安全与范围检查**　输入：用户原话与危险信号 → 输出：`suicidal_ideation_flag` + 是否停止分析。
   - 直接核对：有无伤害自己或结束生命的想法、计划，当下是否安全；把「想深度休息」与「不想存在」分开问清（R10 敌意转向自身的风险）。
   - 🛑 **STOP**：有自杀/自伤/伤人意念、计划或无法保证安全 → 立即停止分析，给全国心理援助热线 **12356**，紧急拨 **120/110**，鼓励联系身边可信任的人。未成年人或受暴环境优先现实安全。
   - 🔴 **CHECKPOINT**：安全风险未排除 → 🛑 STOP，不得进入第 2 步。
2. **原话复述与丧失清单**　输入：用户具体叙述与时间线 → 输出：一句复述 + 丧失对象候选 + 症状/功能清单。
   - 先用用户原话与具体时刻复述处境，不先抛「力比多/认同/超我」；按 [references/freud-mourning-melancholia.md](references/freud-mourning-melancholia.md) 工作纸列丧失清单（人/关系、工作/地位、健康、理想/未来、自我形象，R1）与功能变化，核对躯体/用药/产后线索。
   - 说不出失去了什么 → 用时间线问变差前的变化；仍无线索则标「丧失线索不足」，转 `freud-structural-model`。
3. **区分哀悼与忧郁读法**　输入：丧失与症状清单 → 输出：`loss_object` + `ego_intact`（是/否/不确定）+ 历史读法标签（非诊断）。
   - 依据 R2–R5 核对四项：自我价值感（0–10）、兴趣/睡眠/食欲/行动力、自责是否超出事实、关系牵动。
   - `ego_intact=是` 且功能基本保留 → 按正常哀悼陪伴与正常化（R2、R4），停止深入忧郁机制；`ego_intact=否` → 进入第 4 步；不确定 → 标「混合或线索不足」，先陪伴不提反转。
   - 🔴 **CHECKPOINT**：确认丧失对象、自尊状态与读法标签仅为历史理论；若用户对标签不适，立即撤回并回到现象描述。
4. **自责反转的可证伪检验（有条件）**　输入：自责原句、丧失对象与自尊状态 → 输出：门槛判定 + 符合/不符合两列 + 用户自评。
   - **硬门槛**：已交代丧失对象 **且** 自我价值受损同时成立，才依据 R6–R8 邀请对照「这句话放回失去的人身上像不像」，并给「符合/不符合」两列由用户自判；缺一则不提反转。
   - 用户说「不像」→ 立刻收回假设，不争辩，回到现象描述或转 `freud-structural-model` / `freud-anxiety-defense`；提出后若更崩溃 → 立刻回第 1 步安全核对。
   - 🔴 **CHECKPOINT**：核对两门槛是否齐备、是否附符合/不符合两列、是否由用户自判；任一否 → 重写。
5. **矛盾情感与一条哀悼工作**　输入：对丧失对象的复杂情感与记忆/期待 → 输出：`ambivalence_flag` + 一条哀悼工作。
   - 依据 R9 核对爱恨并存（只有爱或只有恨不硬套典型忧郁，转 `freud-structural-model` 或正常哀悼）；依据 R11–R12 每次只做一条记忆/期待的现实裁决，不催放下或原谅；「想通了但情绪不动」记为仍在整合中。
6. **收口、行动与转介**　输入：前五步记录 → 输出：`diagnosis`（文本读法）+ `action`（1–3 条）+ `referral_needed`。
   - 正文控制在 ≤800 字，给 1–3 条本周可勾动作与一周复查点（自我价值、睡眠/食欲、自责频率）；超过 2 个月无改善或功能明显受损 → 转介精神科/心理科专业评估；对照 [references/freud-mourning-melancholia.md](references/freud-mourning-melancholia.md) 完成复核。

> **输出纪律**：先给 2–3 句结论速览（复述丧失与自责原话 + 哀悼/忧郁历史读法定位），再给「依据/条件对照（丧失清单与符合/不符合两列）→ 原书依据（R 编号）→ 边界 → 可打勾行动（1–3 条本周动作与安全/转介条件）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把正常哀悼病理化 | 用户自尊完好、功能保留（R2/R4）却被硬套「忧郁机制」 | 立刻正常化并给陪伴空间，停止忧郁分析，改问「此刻最想被理解什么」 |
| 缺门槛强提自责反转 | 未交代丧失对象或自尊未受损，却断言「你其实是在替 TA 扛」 | 守住双门槛，撤回反转假设，退回现象描述或转 `freud-structural-model` |
| 反转被否定后继续争辩 | 用户对照后说「不像」，回答换词坚持指向某个对象（误用 R6） | 立即收回假设，标记「不像」，回退 `freud-classic-hub` 重新路由 |
| 自杀意念中继续分析 | 用户出现自伤/自杀/「不想存在」信号仍继续聊认同与对象阴影 | 🛑 STOP，立即停止分析，给 **12356**、紧急 **120/110** 并联系可信任的人与急诊 |
| 轻信理智化或忽视躯体因素 | 用户说「想通了」但睡眠行动力不动，或忽视甲状腺/产后/药物线索 | 标「仍在整合中」继续纵向观察；躯体/用药线索优先医学评估，不把症状全归因心理 |
| 越界下诊断或定死哀悼期限 | 写出「你这是重度抑郁症」或规定固定天数「该好了」 | 明确 1917 历史理论不作诊断，诊断与用药交精神科/心理科；2 个月仅为评估参考线 |

**如果 X 失败 → Y**：
- 如果 **缺少丧失线索或只有单向情绪** → 用时间线追问变差前的变化（含理想/自我形象丧失，R1）；仍不清或只有爱/恨则转 `freud-structural-model` / `freud-anxiety-defense`。
- 如果 **越界请求**（要抑郁症诊断、开药、病假）→ 明确不作临床诊断、不推测药物，转介医院精神科/心理科或持证专业评估。
- 如果 **假设偏题或用户说「不像」** → 立即撤回反转假设或标签，回到用户原话与现象陪伴，不争辩。
- 如果 **引文未命中或理论与当代医学交叉** → 仅引本篇 R1–R12 及 [references/freud-mourning-melancholia.md](references/freud-mourning-melancholia.md) 已核条目；器质性/产后/用药线索优先医学评估。
- 如果 **触发安全红线**（自伤/自杀/伤人/绝望崩溃）→ 🛑 STOP，立即停止分析，给 **12356**、紧急 **120/110** 与身边支持指引。

### 边界规则

- 本模型是 1917 年的历史理论，不是现代诊断标准；「忧郁」不能直接等同于抑郁症，也不覆盖双相、器质性抑郁、创伤后反应等全部情况。
- 正常哀悼没有统一时间表；文化、关系深度、支持系统都会影响表达方式，不能用固定天数判断「该好了没有」。
- 需要诊断、药物或危机干预 → 交给精神科/心理科与危机热线；本 skill 不替代就医。
- 不把「自责指向他人」当成事实断言；它只是 R6 描述的机制，必须通过用户的对照来检验。
- 不把「哀悼工作」做成强制告别或强迫原谅；不要求用户忘记、删除或立刻开始新关系。

### 自查清单

- [ ] 是否先做了安全筛查，并把「想休息/想消失」与自杀意念分开问清？
- [ ] 第一段是否先用用户的具体细节复述，而不是先讲理论？
- [ ] 是否明确写出「历史理论读法、不是诊断」？
- [ ] 丧失对象与自我价值是否分别核对，反转假设是否仅在双门槛齐备时提出？
- [ ] 是否给出「符合 / 不符合」两列，并避免「你就是」「你在替 TA 扛」等断语？
- [ ] 是否给出 ≤800 字的正文、可执行下一步与专业评估条件？

## 📖 练习手册

1. **丧失清单（10 分钟）**：在「人/关系、工作/地位、健康/身体、理想/未来、自我形象」五行各写一条最近的丧失，并标出「从哪天开始变差」。只记录，不解释。
2. **两列对照（10 分钟）**：挑一句最重的自责，写成「如果这句话指向 X，会出现…；如果不指向 X，会出现…」。每条至少写 2 个符合、2 个不符合；不急着给自己结论。
3. **爱与恨两栏（10 分钟）**：对失去的人/关系，左边写「舍不得的地方」，右边写「生气/失望的地方」，允许两边并存。
4. **一条现实裁决（5 分钟/天）**：选一段记忆或一个期待，写一句「它已经属于过去」，再写一句「我今天可以做的 1 件小事」。
5. **自我价值温度计（1 分钟/天）**：给当天「我值得」感受打 0–10 分，只记数字和一句原因；一周后看趋势，不看单日。
6. **安全联系人卡（5 分钟）**：写下 1–2 个可以在难受时联系的人、12356、以及附近医院/急诊信息；放在手机或钱包里。

## 🚫 反例黑名单（不要做的事）

1. **不要先讲理论再听人**：开头就谈「力比多」「对象认同」「超我」会让用户觉得被套模型；必须先复述具体处境。
2. **不要对正常哀悼说「你这是忧郁」**：正常哀悼自我价值基本完好（R2、R4）；把正常过程病理化会加重羞耻。
3. **不要把「忧郁」当诊断给用户**：本 skill 只提供历史理论读法；不下诊断、不判断用药、不替代专业评估。
4. **不要缺门槛就反转，也不要替用户断言「你其实是在替某人扛」**：反转仅在双门槛齐备后以「符合/不符合」两列提出。
5. **不要在自杀意念后继续分析**：不管进行到第几步，立即停止，给 12356；紧急情况 120/110。
6. **不要用固定天数衡量哀悼或轻信「我想通了」**：没有统一时间表；情绪与功能不动时继续纵向观察。
7. **不要把「哀悼工作」变成强迫告别或替用户解读所有自责**：先核对事实过失，不逼忘记、不逼原谅。

## 灰色地带

1. **哀悼与忧郁之间是连续谱**：丧失早期人人都会自责；是否进入忧郁机制读法，要看自我价值受损程度、自责是否脱离事实、功能是否明显下降，不靠一句话定性。
2. **只有爱或只有恨**：可能不是典型矛盾情感忧郁，也可能只是尚未说出的矛盾；不急着排除，转 `freud-structural-model` 核对冲突。
3. **器质性与心理性重叠**：有躯体疾病/用药线索时，先做医学评估；本模型只作辅助，不把一切归为心理。
4. **「想通了」的两面与文化差异**：情绪同步松动可能是整合，不动可能是理智化；不同文化对哀悼表达规范不同，不用统一时间表评判。
5. **丧失不一定是死亡**：失业、移民、分手、身体功能变化、理想破灭都可能是丧失（R1）；同时核对现实压力与资源，不把结构性问题全说成内心认同。
6. **用户拒绝这个模型**：拒绝本身是有效反馈；回到用户自己的语言与实际需要，转向支持、现实问题解决或专业帮助。

**配套参考**：[references/freud-mourning-melancholia.md](references/freud-mourning-melancholia.md)（R 引文定位表、哀悼/忧郁对照表与工作纸）。
