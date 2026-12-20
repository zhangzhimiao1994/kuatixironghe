---
name: freud-classic-hub
description: 弗洛伊德经典三模型 Hub（历史理论，不作诊断）。当用户用「最基础的那个弗洛伊德模型」「经典模型」「本我自我超我」「我是不是在哀悼还是忧郁」「我很焦虑但不知道怕什么」等说法，且主诉落在内心冲突、丧失后自我谴责、说不清理由的焦虑回避三者之一时使用：按四个维度逐格 0/1 打分（每格只判一次），并列有明确优先级，路由后立即开始目标技能的第一步。其他主题回 freud-hub；安全危机先于路由。
input_schema:
  required: [presenting_problem]
  optional: [emotion_tone, time_feature, body_signal, loss_clue]
output_schema:
  primary: {route_target: string, score: string, reason: string}
  secondary: [routing_checkpoint, sub_skill_read, follow_up_prompts]
---

# Freud Classic Hub —— 弗洛伊德经典三模型路由中心

**来源**：`sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）｜**配套参考**：[references/freud-classic-hub.md](references/freud-classic-hub.md)（打分表、R 引文源图、复核清单）

**理论边界**：结构模型、哀悼与忧郁、焦虑信号理论都是弗洛伊德 1917–1933 年的历史解释框架，不是现代诊断标准，也不是脑科学结论。本 Hub 只负责在三个原始模型之间判分与路由，不作诊断、不承诺疗效；需要诊断、用药或危机干预时交精神科/心理科、持证专业人员或危机热线。

## 触发条件

### 应该触发

- 「我明知道该睡觉了，可就是控制不住想再刷会儿手机，另一个我又骂自己怎么这么没自制力。用最基础的那个弗洛伊德模型帮我看看。」
- 「我失恋三个月了，一直觉得都是我不好、我配不上被爱，什么都怪我。」
- 「用本我、自我、超我看看我现在的纠结。」
- 「我是不是在哀悼还是忧郁？」「丧失后走不出来到底算什么？」
- 「我很焦虑但不知道为什么」「一紧张就躲」——主诉像**说不清理由的焦虑与回避**。
- 用户明确说「弗洛伊德经典模型」「用最基础的那个模型」「三个经典模型里选一个」。

### 不应触发（路由到其他架构）

- 梦、口误、反复忘记 → [`freud-hub`](../freud-hub/SKILL.md) → [`freud-dreams-parapraxes`](../freud-dreams-parapraxes/SKILL.md)
- 查无实据的身体症状 → [`freud-hub`](../freud-hub/SKILL.md) → [`freud-trauma-hysteria`](../freud-trauma-hysteria/SKILL.md)
- 性格／性心理发展／「我为什么会一直这样」→ [`freud-hub`](../freud-hub/SKILL.md) → [`freud-sexuality-development`](../freud-sexuality-development/SKILL.md)
- 压抑／潜意识／越压越反弹 → [`freud-hub`](../freud-hub/SKILL.md) → [`freud-metapsychology`](../freud-metapsychology/SKILL.md)
- 自恋、自我理想、群体压力 → [`freud-hub`](../freud-hub/SKILL.md) → [`freud-narcissism-identification`](../freud-narcissism-identification/SKILL.md)
- 反复重蹈覆辙、创伤噩梦、自我破坏 → [`freud-hub`](../freud-hub/SKILL.md) → [`freud-death-drive-repetition`](../freud-death-drive-repetition/SKILL.md)
- 系统性压力、文明批判、「越努力越痛苦」→ [`freud-hub`](../freud-hub/SKILL.md) → [`freud-anxiety-civilization`](../freud-anxiety-civilization/SKILL.md)
- 纯理论／书单／概念定义 → 直接答，或去 [`freud-development-overview`](../freud-development-overview/SKILL.md)
- 明确的现实危险（暴力、跟踪、霸凌）、纯外部问题 → 现实安全与支持，不用本 Hub 病理化
- 自杀/自伤/伤人风险 → 先走安全流程，不路由

### 边界样本

- 「我既在纠结要不要辞职（应该留下但不想），又一直焦虑、心跳加速、睡不好，两条都挺重。」→ 两模型同分 → 按优先级先 `freud-structural-model`；同时标注焦虑线，先走一步再按需接入。
- 「我面试没过，有点受打击，过两天就好了。」→ 不触发：短期、可恢复的现实挫折，不是经典模型的分析对象。
- 「我老觉得自己不够好，但这是妈妈去世后开始的，已经大半年，总怪自己。」→ 丧失 + 持续自责 → `freud-mourning-melancholia`（先安全筛查）。
- 「我同事升职了，我心里不平衡，这算不算超我太强？」→ 边界的理论好奇：先复述事实，不急着套模型；可做 Four-dimension 或直接答理论。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/freud-complete-works.txt`（Ivan Smith 编）；作品、章节按该全集标注；中文为工作译文。

1. "we see this same ego as a poor creature owing service to three masters and consequently menaced by three dangers: from the external world, from the libido of the id, and from the severity of the super-ego." — *The Ego and the Id* (1923b), Ch. V.
   中译：我们看到自我是一个可怜的、侍奉三位主人的造物，因而受三重危险威胁：外部世界、本我的力比多、超我的严厉。〔结构模型：三方拉扯〕
2. "in its relation to the id it is like a man on horse back, who has to hold in check the superior strength of the horse; with this difference, that the rider tries to do so with his own strength while the ego uses borrowed forces." — *The Ego and the Id* (1923b), Ch. II.
   中译：自我与本我的关系像一个骑马的人，必须约束马匹更强的力量；区别在于骑手用自己的力气，而自我借用的是借来的力量。〔结构模型：自我不是主人〕
3. "It is easy to see that the ego is that part of the id which has been modified by the direct influence of the external world through the medium of the Pcpt.-Cs" — *The Ego and the Id* (1923b), Ch. II.
   中译：容易看出，自我是本我中经由知觉—意识系统受外部世界直接影响而改变的那一部分。〔结构模型：自我与现实〕
4. "Where id was, there ego shall be." — *New Introductory Lectures on Psycho-Analysis* (1933a), Lecture XXXI.
   中译：本我所在之处，自我应当生成。〔结构模型：治疗目标〕
5. "In mourning it is the world which has become poor and empty; in melancholia it is the ego itself." — *Mourning and Melancholia* (1917e).
   中译：哀悼时，是这个世界变得贫瘠空虚；忧郁时，是自我本身变得贫瘠空虚。〔哀悼／忧郁鉴别〕
6. "we perceive that the self-reproaches are reproaches against a loved object which have been shifted away from it on to the patient’s own ego." — *Mourning and Melancholia* (1917e).
   中译：我们看到，这些自我谴责其实是对某个所爱对象的谴责，只是从对象身上转移到了病人自己的自我上。〔哀悼忧郁：自责的转移假设，不是断语〕
7. "This would suggest that melancholia is in some way related to an object-loss which is withdrawn from consciousness, in contradistinction to mourning, in which there is nothing about the loss that is unconscious." — *Mourning and Melancholia* (1917e).
   中译：这提示忧郁在某种意义上与一个被抽离出意识的客体丧失有关；哀悼则不同，哀悼中的丧失没有什么属于潜意识。〔哀悼／忧郁的潜意识差异〕
8. "Thus the shadow of the object fell upon the ego, and the latter could henceforth be judged by a special agency, as though it were an object, the forsaken object." — *Mourning and Melancholia* (1917e).
   中译：就这样，对象的阴影落在自我上；此后自我可以被一个特殊机构评判，仿佛它就是一个对象，那个被抛弃的对象。〔忧郁机制〕
9. "It was anxiety which produced repression and not, as I formerly believed, repression which produced anxiety." — *Inhibitions, Symptoms and Anxiety* (1926d), Ch. IV.
   中译：是焦虑产生了压抑，而不是我过去相信的那样，是压抑产生了焦虑。〔焦虑信号理论：第二次修正〕
10. "the ego wards off internal and external dangers alike along identical lines." — *Inhibitions, Symptoms and Anxiety* (1926d), Ch. II.
    中译：自我抵御内在危险与外在危险，走的是同样的路线。〔焦虑／防御：危险的可比性〕
11. "the ego is the actual seat of anxiety" — *Inhibitions, Symptoms and Anxiety* (1926d), Ch. II.
    中译：自我才是焦虑真正的所在。〔焦虑：是谁在害怕〕
12. "Real danger is a danger that is known, and realistic anxiety is anxiety about a known danger of this sort. Neurotic anxiety is anxiety about an unknown danger." — *Inhibitions, Symptoms and Anxiety* (1926d), Ch. XI, Addenda.
    中译：真实危险是已知的危险，现实焦虑是针对这类已知危险的焦虑；神经症性焦虑则是针对未知危险的焦虑。〔焦虑鉴别：现实危险 vs 未知危险〕

## I：核心解释

### 三个经典模型，各自问一句

| 目标 skill | 核心问题 | 关键概念 | 本轮第一步 |
|---|---|---|---|
| [`freud-structural-model`](../freud-structural-model/SKILL.md) | 「谁在脑子里吵架？」 | 本我（我要）、自我（调解）、超我（你不该／你不配）、现实（不行）（R1–R4） | 把冲突拆成三方的要求与代价 |
| [`freud-mourning-melancholia`](../freud-mourning-melancholia/SKILL.md) | 「你在骂谁？世界空了还是自我空了？」 | 丧失、认同、对象阴影、矛盾情感、哀悼工作（R5–R8） | 先安全与丧失清单，再区分哀悼/忧郁读法 |
| [`freud-anxiety-defense`](../freud-anxiety-defense/SKILL.md) | 「你在怕什么？防御在替你挡住什么？」 | 焦虑信号、危险情境、现实 vs 未知危险、防御机制（R9–R12） | 先分现实危险与信号/自动焦虑，再映射危险 |

### 四维打分矩阵（每格 0/1，先写证据再计分）

| 判定维度 | 指向 structural-model | 指向 mourning-melancholia | 指向 anxiety-defense |
|---|---|---|---|
| **核心冲突** | 「我应该…但我不想」「我控制不住」「像两个我在打架」 | 「我配不上」「我活该」「我不好」「丧失了谁/什么之后我变成这样」 | 「我怕」「我躲」「我不知道怕什么」「一紧张就…」 |
| **情绪基调** | 纠结、拉扯、矛盾、内疚（因冲突而起） | 空虚、自责、无价值、羞耻（因丧失/自我评价而起） | 紧张、回避、恐慌、提心吊胆 |
| **时间特征** | 当下正在发生；围绕一个具体选择 | 可追溯到某个丧失或失败之后开始 | 持续或阵发；常无明确起点，或由某个场景触发 |
| **身体信号** | 通常无明显躯体化；最多是紧张 | 疲劳、食欲下降、兴趣减退、行动变慢 | 心跳加速、出汗、胃紧、失眠（先排医学原因） |

**计分规则（硬规则）**

1. 逐格判断：只根据用户在**这一轮**给出的原话/事实；每格 0 或 1。
2. 同一格多个近义词（例如「控制不住」「应该但不想」）→ 仍只记 1 分，不重复累加。
3. 不把「泛词」当命中：单说「压力大」「关系不好」「小时候」「难受」不构成任何一格。
4. 每给 1 分，在该格写一条证据（引用原话）。没有证据的格子记 0。
5. 某模型得分 = 它所在列的四格之和（0–4）。高分只表示「更接近这个读法」，不是诊断。
6. 同分优先级：**structural-model > mourning-melancholia > anxiety-defense**（仅用于两模型同分）。
7. 三模型都不超过 1 分，或三列完全相同：不强行选；只问一个最有区分力的问题，或回 `freud-hub` 重新匹配扩展主题。

**计分样例：**「我明知道该睡觉了，可就是控制不住想再刷会儿手机，另一个我又骂自己怎么这么没自制力。」

| 维度 | structural | mourning | anxiety |
|---|---|---|---|
| 核心冲突 | **1**：应该睡 × 控制不住（「应该…但不想」） | 0：没有丧失/无价值 | 0：不是怕/躲；是冲动 |
| 情绪基调 | **1**：纠结、自责（「另一个我又骂自己」） | 0：「骂自己没自制力」是冲突内疚，不是整体无价值 | 0：无紧张回避 |
| 时间特征 | **1**：当下正在发生 | 0：不是丧失后开始 | 0：无持续担忧 |
| 身体信号 | 0 | 0 | 0 |
| **合计** | **3/4** | **0/4** | **0/4** |

→ `freud-structural-model`（R1、R2、R4）。注意：「骂自己」不等于忧郁式自我谴责；前者是对具体行为的超我声音，后者是自我价值整体塌陷＋丧失线索。

### 跨模型处理

- **两列同分**：按 `structural > mourning > anxiety` 选一个；路由行里说明另一列也高分，已记为关联项。
- **三列同分或都 ≤1 分**：输出「这几种都不够明确」，提一个最能区分的问题（如「最困扰的是 (A) 内心打架 (B) 丧失后的自我否定 (C) 怕/躲但说不清」），或回 `freud-hub`。若用户要求先走一个，再按首句主诉选，不硬说唯一。
- **经典模型 + 扩展主题**（如既像结构冲突又「反复梦」）：本 Hub 只处理经典三选一；扩展主题交给 `freud-hub` 或相应专项，不在本 Hub 抢答。
- **经典三模型不够用时**：若用户明确要全量、或 3+ 领域 → `freud-complete`；本 Hub 不执着于三选一。

## A1：来源应用 —— 怎么打分与路由

1. **先做安全与范围**：先问/核对有没有自杀、自伤、伤人、急性医疗或无法保证安全；有 → STOP，给 12356／紧急 110、120。无 → 继续。
2. **复述＋收集四维材料**：用用户原话复述；如缺哪一维信息，只补问最小的问题（「这种状态大概从什么时候开始？」「最近的胃口、睡眠、精力怎样？」），不编造。
3. **逐格打分并写证据**：画出 4×3 表，给每个 1 分配一条用户原话。禁止一个词在同一列加两次；禁止把「焦虑」同时当作焦虑列的多个维度。
4. **算分与判并列**：每列求和；两列同分按优先级；三列同分/都低 → 不强行选，问一个区分问题或回 `freud-hub`。
5. **输出路由行，立即开始第一步**：路由行后直接执行目标 skill 的第一步（结构：拆三方要求；哀悼：安全＋丧失清单；焦虑：现实危险与信号/自动焦虑分诊）。不把「请确认」作为回复结尾。
6. **收口与复核**：若用户说「不对」→ 回到第 3 步重打分（不是把分数改到用户想要的模型）；若用户补充新事实 → 重打分，不修补旧结论。

**路由行模板（照抄）**

```
🔴 路由：→ {route_target}（得分 {X}/4；命中：核心冲突 {n}、情绪 {n}、时间 {n}、身体 {n}；依据：R{#}）
（route_target 取 freud-structural-model / freud-mourning-melancholia / freud-anxiety-defense）
先做第一步：{目标 skill 的第一步问题/对照}
若不对，回「不对，应该是……」，我重新按四维打分。
```

> CHECKPOINT 的含义是「展示依据 + 可纠正」；只有安全 STOP 必须停下等处理。没有危机时，用户可一边看第一步一边纠正路由。

## A2：典型触发场景

1. **「用最基础的那个弗洛伊德模型看看：明知道该睡，却控制不住刷手机，然后骂自己没自制力。」**
   → `structural-model` 3/4（核心冲突、情绪基调、时间特征），mourning 0/4，anxiety 0/4；路由后第一步：把「想刷」与「你应该睡」分别写成本我/超我/现实三方的要求和代价。
2. **「我失恋三个月了，一直觉得都是我不好、我配不上被爱，什么都怪我。」**
   → mourning 命中「配不上／都怪我」（核心冲突）、自责（情绪）、失恋后开始（时间）；若伴随食欲/精力下降（身体）→ 3–4/4。路由 `freud-mourning-melancholia`；第一步：先安全筛查，再列丧失清单。
3. **「我最近总是心慌、睡不好，说不清怕什么，一出门就紧张。」**
   → anxiety 命中「说不清怕什么」（核心冲突）、紧张（情绪）、无明确起点（时间）、心慌失眠（身体）→ 3–4/4；第一步：区分信号焦虑与自动/创伤焦虑，并先排医学原因。
4. **「我既在纠结要不要辞职（应该留下但不想），又一直焦虑、心跳加速、睡不好，两条都挺重。」**
   → structural 与 anxiety 同分（3/4 或 4/4）→ 按优先级先 `freud-structural-model`；路由行标注焦虑为关联项；第一步拆三方冲突，随后可按需接入 `freud-anxiety-defense`。
5. **「我不够好，别人一句批评我就崩了，这和哀悼忧郁是一回事吗？」**
   → 没有丧失/丧失线索，更多是自我理想受挫 → 经典三模型得分都低 → 不强行选；回 `freud-hub`（→ `freud-narcissism-identification`）。
6. **「我丢了工作后一直觉得自己很没用，配不上任何机会，活该。」**
   → 工作/地位/自我形象也是丧失；mourning 命中「配不上／活该」+ 失业后 + 自我价值下降 → `freud-mourning-melancholia`；不把它只当求职问题，也不忽视现实支持。
7. **「我是不是哀悼还是忧郁？」（纯比较问题）**
   → 仍先复述其具体丧失与症状；若信息不足，只问最小问题，不凭理论定义硬判；给四维表与 R5–R8 的鉴别，再按分数路由。
8. **「我同事随口一句话，我就崩了——这是不是说明我超我太强？」**
   → 不要顺着术语「诊断」；经典三列若只有「被批评崩溃」而缺冲突/丧失/怕躲，可能都不高 → 回 `freud-hub` 重路由或先复述事实；不把问题硬塞进三模型。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全与范围 | 用户原话、紧迫信号 | 危机 flag；停止或继续；本轮材料范围 |
| 2 复述与四维取证 | 用户主诉、情绪、时间、身体/丧失线索 | 一句复述；四维证据清单 |
| 3 四维打分 | 四维证据 | 4×3 打分表（每格 0/1，附原话证据）；三列总分 |
| 4 判定与并列处理 | 三列总分、优先级规则 | `route_target`；`score`；`reason`（R1–R12）；关联模型 |
| 5 路由 CHECKPOINT 并交接 | 目标 skill、打分表 | `routing_checkpoint`；`sub_skill_read`；第一步与 `follow_up_prompts` |
| 6 收口与重判 | 用户反馈/新事实 | 继续 / 重打分 / 回退 `freud-hub` |

1. **安全与范围筛查**　输入：用户原话与紧迫信号 → 输出：危机 flag + 是否继续。
   - 直接核对：有无自杀/自伤/伤人意念或计划、急性医疗或正在受暴。
   - 🛑 **STOP**：命中危机或无法保证安全 → 不路由、不打分、不「强制转发」任何模型；给 **12356**（或 **010-82951332**），紧急 **110**、急救 **120**，鼓励联系可信任的人。危机稳定且用户愿意后再另给资源。
   - 仅问理论/比较三模型且无个人困扰 → 直接答理论（R1–R4 结构、R5–R8 哀悼忧郁、R9–R12 焦虑防御），不做个人打分。
   - 🔴 **CHECKPOINT**：安全筛查未通过或纯理论未分流 → 停在本步，不得进入第 2 步。
2. **原话复述与四维取证**　输入：用户主诉、情绪、时间、身体/丧失线索 → 输出：一句复述 + 四维证据清单。
   - 复述带用户原话（「明知道该睡」「控制不住」「都怪我」），不改写成理论词；缺材料标「无材料」，不脑补，必要时只补问一个最小问题。
   - 用户带着他人诊断来问 → 说明本 Hub 不确认或推翻诊断，只核对本轮可观察材料。
3. **四维 0/1 逐格打分**　输入：四维证据 → 输出：4×3 打分表（每格 0/1，1 分配原话证据）+ 三列总分。
   - 对照 I 节矩阵与 [references/freud-classic-hub.md](references/freud-classic-hub.md) 打分表逐格判定：structural 对应 R1–R4，mourning 对应 R5–R8，anxiety 对应 R9–R12。
   - 同一格多个近义词只算 1 分；「压力大/难受/关系差」等泛词不计分；两列难分则在备注标「不确定」并记 0，不发明 0.5 分。
   - 🔴 **CHECKPOINT**：检查三项——① 每个 1 分是否都有原话证据；② 有无同格重复加分或泛词凑分；③ 三列是否均 ≤1 分（若是则不强行选，问一个鉴别问题或回 `freud-hub`）。
4. **判定主方向与并列处理**　输入：三列总分 → 输出：`route_target` + `score` + `reason` + 关联模型。
   - 取最高分；两列同分按 `structural-model > mourning-melancholia > anxiety-defense`，并在路由行标明另一列为关联项；三列同分或都 ≤1 分 → 不强行选，问区分问题或回 `freud-hub`。
   - `reason` 须写「最高分维度 + 用户原话 + R 编号（R1–R4 / R5–R8 / R9–R12）」，不写「你就是 X」。用户明确点名某模型时直接尊重并走该 skill，不篡改分数。
5. **路由 CHECKPOINT 并同回复交接第一步**　输入：目标 skill 与打分表 → 输出：`routing_checkpoint` + `sub_skill_read` + 目标 skill 第一步 + `follow_up_prompts`（≤2 个）。
   - 按 A1 模板输出路由行，立即读取目标 skill 并执行第一步（结构：拆三方要求；哀悼：安全与丧失清单；焦虑：现实危险与信号/自动焦虑分诊），不空等确认。
   - 🔴 **CHECKPOINT**：路由行是否含得分、命中维度、R 依据、可纠正入口，且只激活唯一目标并同回复给出第一步？缺一项 → 重写。
6. **收口、复核与重判**　输入：用户反馈或新事实 → 输出：继续 / 重打分 / 回退 `freud-hub`。
   - 用户说「不对」或补充新事实 → 回第 3 步按新证据重打分；出现情绪恶化或危机 → 立即回第 1 步 STOP。
   - 对照 [references/freud-classic-hub.md](references/freud-classic-hub.md) 复核清单，确认 `route_target / score / reason / routing_checkpoint / sub_skill_read / follow_up_prompts` 齐全且无临床诊断。

> **输出纪律**：先给 2–3 句结论速览（一句原话复述 + 路由目标与四维得分），再给「依据/条件对照（4×3 打分与证据）→ 原书依据（R 编号）→ 边界 → 可打勾行动（目标 skill 第一步与重判入口）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 路由被否定或信息不足 | 用户说「不是这个模型」，或四维都缺材料话太短 | 回第 3 步核对证据重打分或取次高分；四维都缺则只问一个区分问题（A 内心打架 / B 丧失自责 / C 怕与躲）或回 `freud-hub` |
| 同格重复计分或泛词凑分 | 把「焦虑/难受」同时给多格加分，或同格近义词算 2 分 | 立刻改回每格 0/1，删掉无原话证据的分数并重算三列总分 |
| 把行为内疚当忧郁诊断 | 把「骂自己没自制力」直接判成 `mourning-melancholia`（R5–R8） | 区分对具体行为的超我责备（R1/R2 结构冲突）与丧失后整体自我价值塌陷（R5/R6 忧郁）；分不清回 `freud-hub` |
| 危机中仍打分或强制转发 | 含自杀/自伤/伤人意念仍输出打分表或强制转忧郁模型 | 🛑 STOP，立即停止打分与路由，给 **12356**（或 **010-82951332**）、紧急 **110/120** 与陪伴指引 |
| 强塞扩展主题进三模型 | 用户主诉是反复梦、查无实据躯体症状或自恋损伤却硬打经典分 | 说明本 Hub 仅管经典三模型，立即回退 [`freud-hub`](../freud-hub/SKILL.md) 走对应专项 |
| 越界诊断或目标读不到 | 输出「你是抑郁症/焦虑症」，或目标 skill 读取失败却编造内容 | 改为历史理论读法并交精神科/心理科评估；目标缺失则用速查表给 2–3 句框架并注明 fallback，改走 `freud-complete` |

**如果 X 失败 → Y**：
- 如果 **四维材料缺失或三列均 ≤1 分** → 不硬打高分、不强行三选一，只问一个区分问题（A 内心打架 / B 丧失自责 / C 怕与躲）或回退 `freud-hub`。
- 如果 **越界请求**（要诊断、药物、病假文书）→ 说明本 Hub 只提供历史理论读法，交精神科/心理科或持证专业人员评估。
- 如果 **偏题或属于扩展专项**（梦、躯体症状、性格发展、自恋、重复、文明压力）→ 不硬塞经典三模型，直接回退 `freud-hub` 路由至对应专项。
- 如果 **引文未命中或目标 skill 读取失败** → 仅引本篇 R1–R12 及 [references/freud-classic-hub.md](references/freud-classic-hub.md) 已核条目；目标缺失则注明 fallback 并改走 `freud-complete`。
- 如果 **触发安全红线**（自杀/自伤/伤人/暴力/急性医疗）→ 🛑 STOP，不路由不打分不强制转发，直接给 **12356** / **010-82951332**、紧急 **110** / **120**。

### 边界规则

- 本 Hub 只做三选一路由；**不把「神经症」「忧郁」当诊断**，只当历史理论读法。
- 得分是「更接近哪个模型」的相对提示，不是严重度、不是人格评判、不是疗效预测。
- **同分优先级是工程规则，不是临床事实**；必须在路由行里说明「同分，按优先级先走」。
- 安全危机中不路由，也不「强制转发」任何模型；危机之后再说资源。
- 经典三模型不覆盖梦、身体症状、性心理、自恋、强迫重复、文明批判——这些回 `freud-hub`。
- 用户拒绝模型/拒绝被分析时，尊重其边界；只做复述与支持。

### 自查清单

- [ ] 是否先做安全筛查？有危机 → 是否停止并给 12356/紧急联系方式（且未强制转发）？
- [ ] 是否先用用户的具体细节复述，而不是先抛模型名？
- [ ] 四维 × 三模型的 12 个格是否都只判 0/1，且每个 1 分都有原话证据？
- [ ] 是否避免了同一格重复计分、泛词凑分？
- [ ] 同分时是否按 `structural > mourning > anxiety`？三列同分/都低是否没有强选？
- [ ] 是否输出了路由行（得分 + 命中维度 + R 依据 + 可纠正）并**立即**给了目标 skill 第一步？
- [ ] 只激活一个目标，且没有诊断、没有「你就是 X」、没有替用户做医疗决定？

### 🆘 安全兜底

- 出现自杀意念、自伤或伤人意念 → **停止路由与分析**，直接提供：全国心理援助热线 **12356**，或 **010-82951332**；紧急危险拨 **110**，急救拨 **120**；鼓励联系身边可信任的人。
- 危机稳定后、用户愿意时，再另行提供 [`freud-mourning-melancholia`](../freud-mourning-melancholia/SKILL.md) 等资源；**不在危机中强制转发**。
- 处于暴力、控制、跟踪等现实危险 → 优先现实安全计划与报警/求助；不做理论分析。
- 需要诊断、用药、法律或病假文书 → 交精神科/心理科或持证专业人员。

## 📖 练习手册

1. **四维自评**：用四维矩阵给一个自己的困扰每个格写证据（0/1），不许在一个格里重复加分；算出三列总分。
2. **同分演练**：写出一个「结构 vs 焦虑」同分的例子，练按优先级选一个并在路由行标注关联线。
3. **低分演练**：写一个三列都 ≤1 分的困扰（如「我面试没过有点难过」），练「不够明确 → 问一个区分问题 / 回 freud-hub」，不硬选。
4. **辨「骂自己」**：把「骂自己没自制力」与「丧失后觉得自己不配好起来」并列，标出前者属结构冲突（R1–R4）、后者需检查哀悼忧郁线（R5–R8，并先安全）。
5. **路由行练习**：把「打分表 + 路由行 + 目标 skill 第一步」写在同一段里；删掉「请确认后我再继续」。
6. **危机脚本**：写一遍遇到「我不想活了」时的回应：停止、12356、紧急 110/120、陪伴；**不**出现「强制转发」。

## 🚫 反例黑名单（不要做的事）

1. **不要跳过安全筛查或危机中强制转发**：自杀/自伤/伤人风险时仍打分、仍强制转发都是错的；先给热线。
2. **不要一个词加多次分或拿泛词凑分**：同一格近义词只算 1 分；「压力大/难受」不构成任何一格。
3. **不要用「骂自己没自制力」证明忧郁**：那更像冲突中的超我声音；忧郁看整体自我价值塌陷 + 丧失线索。
4. **不要在四维都低时硬选一个**：说「不够明确」，问一个区分问题或回 `freud-hub`。
5. **不要把同分优先级说成临床事实**：说「同分，按规则先走结构」，不是「你就是结构冲突」。
6. **不要替用户诊断或停在确认**：不说「你这是忧郁症/焦虑症」；路由行之后立即给第一步。
7. **不要把经典三模型硬套到扩展主题**：梦、身体、性格、自恋、重复、文明 → 回 `freud-hub`。

## 灰色地带

1. **三列同分或都低**：不强行三选一。先问「最困扰的是 (A) 内心打架 (B) 丧失后的自我否定 (C) 怕/躲但说不清」；或回 `freud-hub`。用户要求先走一个 → 按首句主诉选，标「临时方向」。
2. **两列同分**：按 `structural > mourning > anxiety` 选，但不假装焦虑/哀悼线不存在；在路由行里记为关联项，用户可随时改道。
3. **「我不够好」既像自恋又像哀悼忧郁**：先看有没有明确丧失与持续自责；有 → 走哀悼忧郁线（先安全）；没有、只是标准受挫/被批评崩溃 → 回 `freud-hub` → `freud-narcissism-identification`。
4. **「焦虑」既可能是现实焦虑也可能是信号焦虑**：先核对现实危险（R12）；真实威胁不被病理化。现实与神经症性交织时，安全优先，再谈信号。
5. **用户已有自我诊断或拒绝被分类**：已有诊断时不确认也不否定，只按本轮材料打分并交专业评估；拒绝分类则撤掉模型名，只做现象复述与支持。
6. **跨体系混合或未成年人/危险环境**：跨体系只处理弗洛伊德侧，其余交 `cross-system-hub`；未成年人或危险环境先现实安全与可信任成年人/机构。

**配套参考**：[references/freud-classic-hub.md](references/freud-classic-hub.md)（四维打分表、R 引文源图、复核清单）。
