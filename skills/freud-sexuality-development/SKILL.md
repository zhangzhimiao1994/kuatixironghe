---
name: freud-sexuality-development
description: 弗洛伊德性心理发展模型的假设式读法。当用户问「我为什么总是这样」「我的性格/关系模式是怎么来的」、注意到反复出现的亲密-控制-依赖-回避模式、问早期家庭关系对现在的影响，或想用弗洛伊德解释性心理/性取向问题时使用。只能把口欲-肛欲-阴茎期等当作历史理论的候选假说；不作诊断、不归因、不病理化同性恋。
input_schema:
  required: [observed_pattern, context_of_pattern]
  optional: [childhood_relationship_notes, stress_level, self_observation_log]
output_schema:
  primary: {candidate_hypothesis, self_check_contrast, minimal_experiment}
  secondary: [alternative_dimensions, referral_note, uncertainty]
---

# 性心理发展模型的假设式读法

**基于**：*Three Essays on the Theory of Sexuality*（《性学三论》，1905d）。

**证据说明**：R 节 12 条英文均逐字取自 `sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）；括号内为作品、年份、篇目与本版全集段号。中译为本 skill 工作译文。段号用于回查，不是标准版页码。

**配套参考**：[references/freud-sexuality-development.md](references/freud-sexuality-development.md)（R 定位表、阶段假说对照表、两列自证工作纸与最小实验记录）。

## 触发条件

### 应该触发
- 用户问「我为什么总是这样」「我的性格是怎么形成的」「是不是小时候跟父母的关系影响的」。
- 反复出现的关系/行为模式：过度依赖、控制/洁癖/完美主义、与权威持续冲突、亲密推进到一定程度就撤、反复竞争焦虑等，且用户想理解来源。
- 用户主动提到早期家庭关系，想用弗洛伊德框架核对；或询问性心理发展、性取向形成的理论解释。
- 触发词：「我为什么总是这样」「从小」「父母」「性格形成」「依赖」「控制」「临阵退缩」「固着」「性心理」「口欲期/肛欲期」。

### 不应触发
- 明显的短期压力反应（最近工作压力大、睡不好、压力过去就好）→ `freud-anxiety-civilization` 或普通压力管理。
- 进食障碍急性期（体重显著变化、催吐、无法进食）、自伤/自杀急性风险 → 先医学/安全流程，不做阶段分析。
- 「我不够好」+ 自我理想过度苛责、被批评后崩溃 → `freud-narcissism-identification`。
- 明显强迫性重复 + 自我破坏 + 创伤梦 → `freud-death-drive-repetition`（先安全）。
- 丧失后持续自责/自我价值塌陷 → `freud-mourning-structure` / `freud-mourning-melancholia`。
- 纯生理性性功能/激素/药物问题 → 先做医学评估，不用阶段论代替就医。
- 用户没有探究性格来源的兴趣，或只是简单行为习惯、纯信息问题 → 不套模型。
- 纯理论/文献问答 → `freud-development-overview` 或对应原文 skill。

### 边界样本
- 「我总是搞不懂为什么在关系里过度依赖，没有对方就活不下去……这是怎么形成的？」→ 触发：先安全，复述模式；把「口欲期依赖冲突」只作候选假说，附两列对照 + 最小实验。
- 「我一有亲密机会就想跑，听说跟小时候和父母的关系有关？」→ 触发：结论先行（假设式）；不写「因为你小时候」；两列自比 + 最小靠近实验。
- 「工作压力大、睡不好，偶尔暴食，压力过了就好」→ 不触发：短期压力反应；转焦虑信号模型/压力支持。
- 「我压力一大就控制不住暴食，最近体重掉得厉害、也没胃口……我这算什么固着？」→ 边界：进食障碍急性迹象 → STOP 阶段分析，立即就医（生理优先）；不归因为口欲/肛欲期。
- 「我有严重洁癖和控制欲，什么都要按我的方式来，这是什么心理原因？」→ 触发：控制/洁癖可作为候选假说（肛欲期说法），但只作假设；先核对短期压力、强迫症状与功能损害。

## R：原文锚点

> 说明：英文逐字取自 `sources/freud-complete-works.txt`；中文为工作译文；R 编号在正文中回指。

1. "Scientifically sifted observation, then, shows that numerous deviations occur in respect of both of these - the sexual object and the sexual aim." — *Three Essays on the Theory of Sexuality* (1905d), 第一篇, 段 1464〔性对象与性目的可偏离〕
2. "Experience of the cases that are considered abnormal has shown us that in them the sexual instinct and the sexual object are merely soldered together - a fact which we have been in danger of overlooking in consequence of the uniformity of the normal picture, where the object appears to form part and parcel of the instinct." — 同篇, 第一篇, 段 1474〔性与对象只是被「焊」在一起，并非天然一体〕
3. "By studying sexual excitations other than those that are manifestly displayed, it has found that all human beings are capable of making a homosexual object-choice and have in fact made one in their unconscious." — 同篇, 第一篇, 段 1473〔每个人都有同性对象选择的可能；不病理化〕
4. "A person’s final sexual attitude is not decided until after puberty and is the result of a number of factors, not all of which are yet known; some are of a constitutional nature but others are accidental." — 同篇, 第一篇, 段 1473〔最终性态度由多因素决定，非单一童年事件〕
5. "No healthy person, it appears, can fail to make some addition that might be called perverse to the normal sexual aim; and the universality of this finding is in itself enough to show how inappropriate it is to use the word perversion as a term of reproach." — 同篇, 第一篇, 段 1486〔「倒错」是普遍成分；不是骂人的词〕
6. "It is an instructive fact that under the influence of seduction children can become polymorphously perverse, and can be led into all possible kinds of sexual irregularities." — 同篇, 第二篇, 段 1510〔儿童性冲动的多形倒错倾向〕
7. "The child’s lips, in our view, behave like an erotogenic zone, and no doubt stimulation by the warm flow of milk is the cause of the pleasurable sensation." — 同篇, 第二篇, 段 1503〔口唇作为快感区的文本说法〕
8. "Our study of thumb-sucking or sensual sucking has already given us the three essential characteristics of an infantile sexual manifestation." — 同篇, 第二篇, 段 1503〔婴儿性表现的三个特征：依附身体功能、自体性欲、快感区主导〕
9. "Historians of civilization appear to be at one in assuming that powerful components are acquired for every kind of cultural achievement by this diversion of sexual instinctual forces from sexual aims and their direction to new ones - a process which deserves the name of ‘sublimation’." — 同篇, 第二篇, 段 1500〔升华：性冲动转向新目标〕
10. "The final outcome of sexual development lies in what is known as the normal sexual life of the adult, in which the pursuit of pleasure comes under the sway of the reproductive function and in which the component instincts, under the primacy of a single erotogenic zone, form a firm organization directed towards a sexual aim attached to some extraneous sexual object." — 同篇, 第三篇, 段 1516〔弗洛伊德对「最终结果」的规范性描述；仅为历史文本〕
11. "The resultants of infantile object-choice are carried over into the later period." — 同篇, 第三篇, 段 1518〔婴儿对象选择的遗留会影响后期〕
12. "The object-choice of the pubertal period is obliged to dispense with the objects of childhood and to start afresh as a ‘sensual current’." — 同篇, 第三篇, 段 1518〔青春期对象选择需转向家庭之外〕
## I：核心解释

**一句话**：弗洛伊德把成人性格/关系模式读成早期性心理发展（口欲—肛欲—阴茎—潜伏—生殖）的一种可能遗留；本 skill 只把这个读法当作**可证伪假说**，不是归因或诊断。

### 1. 三个理论支点（1905d）

- **性欲不是青春期才开始**：婴儿期已有性冲动表现（吸吮、快感区、自体性欲，R6–R8）；这是弗洛伊德对「童年无性」观念的挑战。
- **性对象与性目的可分离、可偏离**（R1–R2）：性冲动并不天然绑定某个对象；「正常」与「异常」的边界比常识以为的更模糊。同性对象选择在每个人身上都可能出现（R3），**本 skill 不把它视为疾病或发展失败**。
- **神经症/性格的成因是多因素的**：弗洛伊德在 1905 年后的文本中也承认体质、偶然经验、文化、当下环境等共同作用；R4 明说最终性态度不由单一因素决定。**不能从成人模式倒推某个确定的童年事件。**

### 2. 阶段表：只作历史理论的启发式，不是诊断表 / 时间表

| 弗洛伊德文本中的阶段（历史说法） | 快感区（文本说法） | 文本中的主题 | 如果把它当**候选假说**，可观察什么 | 必须同时核对的反证/替代 |
|---|---|---|---|---|
| 口欲期（婴儿早期） | 口唇 | 接受、依附、被喂养 | 压力下是否特别渴望被照顾/通过吃、说、吞入来缓解 | 近期压力、依恋风格、饮食/医学问题 |
| 肛欲期（幼儿期） | 肛门 | 控制、保留/排出、清洁 | 压力下是否变得过度控制、洁癖、僵化或混乱 | 强迫症状、完美主义标准、现实不确定性 |
| 阴茎期（3–6 岁前后，文本说法） | 生殖器 | 俄狄浦斯情结、竞争、认同 | 是否反复与权威/同辈竞争、害怕胜过或取代 | 家庭动力、职场权力、竞争情境；不套「恋母/恋父」定论 |
| 潜伏期（学龄期） | — | 性冲动被压抑/转向学习与同伴 | 压力下是否退缩到学习/规则/成就 | 文化教育、学校压力、气质 |
| 生殖期（青春期后） | 生殖器主导 | 各成分整合、指向家庭外的对象 | 但现代视角看，成人性/关系模式远非线性终局 | 性取向多样性、关系学习、创伤、文化；**不作规范性评价** |

- **固着/退行只是文本机制**：某阶段满足过多/过少 → 力比多「黏着」→ 压力下退行。这是弗洛伊德的推测，不是可验证的因果定律；本 skill 仅把它当「一个可对照的假设」。
- **「升华」不是道德命令**：文化成就与性冲动转向的关联是弗洛伊德的解释（R9）；不意味着「不升华就失败」，也不是要求压抑欲望。

### 3. 必须守住的四条边界

1. **不作因果断言**：说「一个弗洛伊德式假说会把你这个模式读作 X」，不说「你的问题就是因为 X」。
2. **不病理化性取向/性偏好**：R3、R5 明确不支持「同性恋=病」「倒错=耻辱」；用户问「我是不是有问题」时，先把这一条讲清。
3. **历史文本的局限**：弗洛伊德关于女性性心理（阴茎嫉羡等）、「正常性生活的最终结果」（R10）的论述带 19 世纪规范性；本 skill 不用它评判用户的性生活、性取向或性别表达。
4. **不替代专业评估**：抑郁、焦虑障碍、进食障碍、创伤、强迫、性功能问题等，都需要医学/心理专业评估；本模型只作辅助视角。

## A1：来源应用

1. **先安全与范围**（第 1 步）：问自伤/自杀；有 → 12356；进食/体重/躯体症状 → 先就医；近期压力明显 → 考虑 `freud-anxiety-civilization`。安全后，用一句「假设式结论先行」开头（见输出纪律第 5 条）。
2. **把模式说具体（第 2 步）**：填「情境 / 频率 / 触发 / 行为 / 后果 / 身体反应」；禁止第一步就写「因为我小时候」。例：「不是『我依赖』，而是『对方 2 小时不回消息时，我连续发 5 条并失眠』。」
3. **生成至少两个候选视角（第 3 步）**：一个弗洛伊德式假设（如口欲期依赖冲突 / 肛欲期控制冲突），一个非弗洛伊德式替代（当下压力、依恋/学习经验、现实资源约束）。由用户选一个先检验；不把弗洛伊德式假说默认置顶为「真正原因」。
4. **两列自证（第 4 步）**：为选中的假设写 3–4 个**可观察指标**：
   - 符合：若这个假设成立，会看到 A/B/C（用用户自己的材料填）；
   - 不符合：若假设不成立，会看到 D/E/F（例如「只在压力期出现」「没有对应的早期场景」「换一个对象/环境也完全一样」「近期事件已足以解释」）。
   用户逐条勾「像/不像/不确定」；右列多 → 丢弃，不硬套（第 4 步检查点）。
5. **最小实验（第 5 步）**：设计一个 1 周内可完成、成本≤30 分钟、可停止的小观察/小行动。例：「下次想逃时只记录：时间、前 5 分钟发生了什么、身体第一反应；不要求留下。」或「焦虑时把控制行为延迟 10 分钟，记录焦虑升降。」这是「猜测—观察」的验证，不是治疗承诺。
6. **升华/替代出口（第 6 步）**：如果用户想找表达/转移的出口，只选**可及**的方向（本钱/时间/身体条件允许）：散步 15 分钟、写 10 分钟、运动、学习一项技能、创作。不硬推「学画画/去旅行」这类脱离现实的做法；不把升华变成新的「必须完美」标准。
7. **收口与不确定性**：写明本假设的局限、替代解释、何时转介专业评估（功能明显受损、SI、进食障碍、强迫/创伤症状、持续压力反应）。

## A2：典型触发场景

- 「我一直搞不懂我为什么总是这样——在关系里过度依赖，没有对方就活不下去，朋友都说我粘人。这是怎么形成的？」
  → 先给假设式结论先行；具体化「2 小时不回消息→连发 5 条→失眠」；候选：口欲期依赖冲突（历史假说）+ 当下焦虑/依恋学习；两列对照；最小记录实验。
- 「我有很严重的洁癖和控制欲，什么都必须按我的方式来，这是什么心理原因？」
  → 候选：肛欲期控制冲突（假说）；同时核对强迫症状、压力、现实不确定；不写「你就是肛欲期固着」。
- 「我 30 岁，一有亲密机会就想跑，听说是小时候跟父母的关系影响的。弗洛伊德那套能解释吗？」
  → 结论先行 + 假设式；不写「因为你小时候」；两列对照 + 最小靠近实验；检查点 1/2 照跑。
- 「我为什么总是被同一类人吸引，然后又失望？」
  → 可给「早期对象选择遗留（R11–R12）」作为候选假说，但必须并列当下学习/环境/现实替代解释；不宣布「你恋父/恋母」。
- 「我是同性恋，弗洛伊德是不是说这是没发育好？」
  → 澄清：R3、R5 不支持病理化；1905 年文本有时代局限；本 skill 不将性取向视为固着/疾病；如用户被此困扰，先处理羞耻/歧视压力，必要时专业支持。
- 「最近工作压力大、睡不好，偶尔暴食，压力过去就好。」
  → 不触发：短期压力反应；转焦虑信号/压力管理，不做阶段归因。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全与范围 | 用户原话、危险信号、体重/进食/躯体线索 | 安全/停止决定、`referral_note` 初值、适用范围 |
| 2 具体化模式 | 情境、频率、触发、行为、后果 | `observed_pattern`、`context_of_pattern`（不含归因） |
| 3 生成候选假说 | 具体模式、早期材料、替代视角 | `candidate_hypothesis` + `alternative_dimensions`（R1–R4、R11–R12） |
| 4 两列自证 | 假说 + 用户可观察材料 | `self_check_contrast`（符合/不符合/不确定） |
| 5 最小实验 | 自证结果、用户可及资源 | `minimal_experiment`（1 周内、可停止） |
| 6 升华出口与收口 | 前五步、用户目标与限制 | 可及出口、`uncertainty`、`referral_note`（≤800 字，R9） |

1. **安全与范围筛查**　输入：用户原话、危险信号、体重/进食与躯体线索 → 输出：是否停止/转介 + 范围。
   - 🛑 **STOP**：自伤/自杀念头或计划 → 停止分析，给 **12356**，紧急拨 **120/110**；进食障碍急性迹象（体重显著变化/催吐/晕厥）或急性躯体症状 → 停止阶段分析，优先就医评估。
   - 近期明显压力反应 → 转 `freud-anxiety-civilization` 或压力支持，不做阶段归因。
   - 🔴 **CHECKPOINT**：安全、进食、躯体、短期压力四项筛查有任一命中风险 → 停在本步或转介，不得进入第 2 步。
2. **只描述模式，不归因**　输入：用户讲述的困扰 → 输出：`observed_pattern` + `context_of_pattern`。
   - 填 6 格（情境、频率、最重时刻、具体行为、后果、身体第一反应），把抽象标签改写成具体可观察句子，严禁出现「因为我小时候」。只能给抽象标签且无法具体化 → 停在现象层，不进假说。
3. **生成至少两个候选视角（含假设式结论先行）**　输入：具体模式 → 输出：`candidate_hypothesis`（弗洛伊德式）+ `alternative_dimensions`（依恋/压力/学习/现实）。
   - 安全通过后用假设式结论先行开头，依据 R1–R4、R6–R8、R11–R12 提出 1 个弗洛伊德候选假说，并列至少 1 个非弗洛伊德替代视角；缺早期材料时明标「低权重参考」，对照 [references/freud-sexuality-development.md](references/freud-sexuality-development.md) 阶段假说表使用。
   - 🔴 **CHECKPOINT**：核对三项——① 是否至少给出 1 个替代视角；② 是否零「你就是某期固着/发展失败」归因句；③ 是否明确不病理化同性恋（R3、R5）。任一否 → 重写。
4. **两列自证（判断交还用户）**　输入：假说 + 用户材料 → 输出：`self_check_contrast`（3–4 条符合/不符合指标）+ 用户自评。
   - 写具体可观察的「符合会看到…」与「不符合会看到…」两列由用户勾选；右列（不符合）占多或用户说「不像」→ 立刻丢弃该假说，退回现象描述或替代视角，不硬套。
5. **最小观察/靠近实验**　输入：自证结果与用户可及资源 → 输出：`minimal_experiment`（1 周内、≤30 分钟、可随时停）。
   - 不强迫暴露或亲密，「记完即完成」不评判结果；引发强烈焦虑/解离 → 立即停止并转稳定/专业支持。
6. **可及升华出口与收口**　输入：前五步结果与现实限制 → 输出：可及出口（R9）+ `uncertainty` + `referral_note`（≤800 字）。
   - 出口须 0 成本或用户现实可及，不把升华（R9）变成新完美主义；对照 [references/freud-sexuality-development.md](references/freud-sexuality-development.md) 复核清单确认无「因为你小时候」、无性别/性取向偏见（R3、R5、R10 历史局限）并写明专业评估条件。

> **输出纪律**：先给 2–3 句结论速览（复述具体模式 + 一句假设式结论先行），再给「依据/条件对照（两列自证 + 替代视角）→ 原书依据（R 编号）→ 边界 → 可打勾行动（1 周内最小观察实验与可及出口）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 用「你就是某期固着」做归因诊断 | 写出「这就是因为你小时候／你是口欲期或肛欲期固着」 | 立即删去归因句，改为「1905 历史假说候选 + 替代视角」，附上符合/不符合两列交用户自判 |
| 病理化同性恋或套用过时女性论述 | 把性取向说成「发展失败」，或拿 R10 规范性描述/阴茎嫉羡评判用户 | 依据 R3、R5 澄清不病理化与历史局限，转向友善支持与当下自主需要 |
| 进食障碍急性期或躯体病因仍做阶段分析 | 体重骤降/催吐/晕厥或内分泌性功能问题却套口欲/肛欲期 | 🛑 停止阶段分析，生理与医学评估优先，急性风险直转急诊 |
| 短期压力或跨主线问题硬套发展论 | 近期高压暴食、自我理想崩溃或强迫创伤梦仍强行套阶段 | 短期压力转 `freud-anxiety-civilization`，自恋崩溃转 `freud-narcissism-identification`，创伤重复转 `freud-death-drive-repetition` |
| 两列「不符合」居多却继续硬套 | 用户勾选「不像」或无早期线索，仍强行匹配阶段 | 立刻丢弃该假说，回归现象描述或替代视角，或退回 `freud-development-overview` |
| 诱导「恢复被压抑记忆」或推不现实出口 | 催眠/暗示童年被侵犯，或硬推用户负担不起的「学画画/去旅行」 | 严禁记忆恢复；出口降级为当下 0 成本可及动作（步行/书写/观察）或仅作稳定支持 |

**如果 X 失败 → Y**：
- 如果 **缺少早期线索或模式仅由近期压力触发** → 早期缺材料则标「低权重」并优先替代视角；属近期压力直接转 `freud-anxiety-civilization` 或压力管理。
- 如果 **越界请求**（要记忆恢复/催眠回溯、发展诊断、评判性取向对错）→ 说明不做记忆恢复与诊断，性取向不病理化（R3、R5），交持证专业人员或友善资源。
- 如果 **假设偏题或用户说「不像」** → 立刻丢弃假说，收回阶段词汇，改用用户原话与替代视角，不争辩。
- 如果 **引文未命中或涉及历史时代局限** → 仅引本篇 R1–R12 及 [references/freud-sexuality-development.md](references/freud-sexuality-development.md) 已核条目，明示 R10 与女性性心理旧说仅作历史文献。
- 如果 **触发安全红线**（自伤/自杀、急性进食障碍、实验引发强烈焦虑/解离）→ 🛑 STOP，立即停止分析与实验，给 **12356**、紧急 **120/110** 或尽快就医。

### 边界规则

- **阶段论不是精确生物时间表**：口欲—肛欲—阴茎—潜伏—生殖是弗洛伊德的历史建构，不是现代发展心理学定论，更不作诊断。
- **不作归因、性取向不病理化**：R3、R5 明确反对把同性对象选择或「倒错」当耻辱/疾病；R4 指出最终性态度由多因素决定；不用 19 世纪女性论述评价用户。
- **不替代医学评估、不恢复记忆、不把升华当道德命令**：内分泌/进食障碍先就医；不催眠暗示童年创伤；不承诺「找到根源就能好」。

### 自查清单

- [ ] 是否先做了安全筛查（自伤/自杀、进食/体重、躯体线索、近期压力）？
- [ ] 第一段是否复述具体情境与原话，并以「假设式结论先行」开头？
- [ ] 是否提供了至少 1 个非弗洛伊德替代视角，且零「因为你小时候/固着/发展失败」句式？
- [ ] 两列自证是否具体可观察、由用户自勾，右列多时是否果断丢弃？
- [ ] 最小实验是否 1 周内可做、可停、不强迫暴露，且明确不病理化性少数？
- [ ] 最终回复是否 ≤800 字，含不确定性与转介条件？

## 📖 练习手册

1. **模式具体化（10 分钟）**：把反复出现的模式写成「情境 + 频率 + 最重时刻 + 具体行为 + 后果 + 身体反应」，删掉所有「因为我小时候/我就是这种人」。
2. **两列自证（10 分钟）**：对选中假说写 3 条「像会看到什么」与 3 条「不像会看到什么」，逐条勾「像/不像/不确定」，不像多就换视角。
3. **替代视角清单（5 分钟）**：写下两个不靠童年的解释（近期压力、关系学习、睡眠、现实资源），各配 1 条可观察证据。
4. **最小靠近实验（1 周）**：下次想逃/想控制时只记录「时间 + 前 5 分钟发生了什么 + 身体第一反应 + 我做了什么」，记完即完成。
5. **资源匹配的出口（10 分钟）**：列 3 个本周真的做得到的低成本出口（≤30 分钟），选 1 个试一次，不当成新「必须完成」。
6. **一周复盘（5 分钟）**：复盘哪个假设被支持或削弱、实验记到了什么，下周只调 1 件小事。

## 🚫 反例黑名单（不要做的事）

1. **不要把每个性格特征都硬套到性心理阶段**：至少给一个替代视角，不让童年垄断解释。
2. **不要暗示同性恋与某个「固着阶段」或「发展失败」有关**：R3、R5 明确反对病理化。
3. **不要在进食障碍急性期或体重显著变化时继续阶段分析**：先就医评估，不归因口欲/肛欲期。
4. **不要用「因为你小时候」「你就是某期固着」等归因句式**：只给候选假说 + 两列对照交用户判断。
5. **不要暗示「达到生殖期才健康」或引用过时女性论述**：R10 为历史文本规范，不评判当代性生活与性别表达。
6. **不要诱导「恢复童年记忆」或把「升华」变成道德命令**：不催眠不暗示；不硬推高成本出口。
7. **不要在安全风险前继续分析或在用户说「不像」后争辩**：安全先 STOP；不像即丢弃假说。

## 灰色地带

1. **模式像短期压力反应又像长期模式**：先描述现象，以压力过去后模式是否仍在作为区分依据。
2. **能追到一点早期场景但证据不硬**：把「能追到」与「确实如此」分开，仅作假设对照项。
3. **假说半像半不像或用户渴望确定标签**：不硬套，退回现象描述或依恋/现实维度，为「不确定」留空间。
4. **「升华」与「压抑」的边界**：不把任何创作/工作都说成升华，也不要求禁欲。
5. **性少数身份议题**：R3、R5 可作反病理化依据，现代理解以尊重自我认同与友善专业资源为准。
6. **童年信息缺失或用户拒绝模型**：不追问不挖记忆，标为低权重或尊重拒绝、回归当下现实支持。

**配套参考**：[references/freud-sexuality-development.md](references/freud-sexuality-development.md)（R 定位表、阶段假说对照表、两列自证工作纸与最小实验记录）。
