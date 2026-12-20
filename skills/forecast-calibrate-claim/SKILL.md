---
name: forecast-calibrate-claim
description: 把一句含糊判断改写成到期能判对错的概率命题。当用户转述直觉、领导或专家的话、新闻预测、或星盘/卦象给的「倾向」，出现「肯定、说不定、大概率、有风险、近期有变动、八九不离十、帮我验证这句话」却没有截止日、判定标准或数字时触发；只把话改写成「事件 + 截止日 + 判定规则 + 用户自填概率 + 复盘点」，不替用户报概率、不背书占卜、不做医疗/法律/投资担保。
input_schema:
  required: [raw_claim, source_of_claim, deadline_or_timeframe]
  optional: [event_definition, resolution_rule, user_confidence]
output_schema:
  primary:
    testable_statement: string
    numeric_confidence: string
    resolution_rule: string
  secondary: [review_date, clarity_questions, ambiguities_flagged]
---

# 校准命题：把「肯定/说不定」改成到期能判对错的一句

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.3 Keeping Score）｜证据等级：firsthand（原书原话）/ inference（实操推演，须标注）｜速查表与工作纸：[references/forecast-calibrate-claim.md](references/forecast-calibrate-claim.md)

## 触发条件

**应该触发**：
- 用户转述别人给的判断，想弄清它能不能验证：「领导说这个项目能落地」「专家说房价要跌」「星盘/卦象说今年有贵人、有变动」。
- 用户自己说「我感觉……」「我总觉得……」「八九不离十」「有风险」，但缺少具体事件、截止日或数字。
- 用户要为一个决定做准备，需要写下一句到期能按公开标准判对错的命题。
- 用户事后想复盘「当初那句话到底算不算对」，却发现措辞太模糊没法判。
- 用户拿一句「可能 / 或许 / 很有希望」来问：这算不算有效预测？

**不应触发**：
- 已有明确事件 + 截止日，需要从零拆解估算概率数字 → 转 `forecast-fermi-baserate`。
- 命题已可判对错，只纠结刻度粗细或困在「会 / 不会 / 也许」三档 → 转 `forecast-granularity`。
- 已有存档命题，收到新证据要更新概率或到期复盘 → 转 `forecast-update-postmortem`。
- 纯事实查询、资料检索或算术题 → 直接回答。
- 价值判断（「我该不该分手」「这样做对不对」）→ 先区分事实结果与价值选择，不套概率命题。
- 涉及就医、自伤、心理危机，只想获得情绪支持或确定感 → 放下概率框架，转向专业资源。

## R：原文锚点

1. "Obviously, a forecast without a time frame is absurd. And yet, forecasters routinely make them... But as time passes, memories fade, and tacit time frames that once seemed obvious to all become less so. The result is often a tedious dispute about the 'real' meaning of the forecast."（《Superforecasting》Ch.3, Keeping Score, p.52）
2. "Similarly, forecasts often rely on implicit understandings of key terms rather than explicit definitions—like 'significant market share' in Steve Ballmer's forecast. This sort of vague verbiage is more the rule than the exception. And it too renders forecasts untestable."（《Superforecasting》Ch.3, Keeping Score, p.53）
3. "As Kent wrote, 'estimating is what you do when you do not know.' And as Kent emphasized over and over, we never truly know what will happen next."（《Superforecasting》Ch.3, Keeping Score, p.54）
4. "By the way, what did you people mean by the expression 'serious possibility'? What kind of odds did you have in mind?" Kent said he was pessimistic. He felt the odds were about 65 to 35 in favor of an attack. The official was startled. He and his colleagues had taken "serious possibility" to mean much lower odds.（《Superforecasting》Ch.3, Keeping Score, p.55）
5. "One analyst said it meant odds of about 80 to 20, or four times more likely than not that there would be an invasion. Another thought it meant odds of 20 to 80—exactly the opposite."（《Superforecasting》Ch.3, Keeping Score, p.55）
6. "That is a danger. But the answer is not to do away with numbers. It's to inform readers that numbers, just like words, only express estimates—opinions—and nothing more."（《Superforecasting》Ch.3, Keeping Score, p.57）
7. "vague thoughts are easily expressed with vague language but when forecasters are forced to translate terms like 'serious possibility' into numbers, they have to think carefully about how they are thinking, a process known as metacognition."（《Superforecasting》Ch.3, Keeping Score, p.57）
8. "He only said Greece 'may' default and 'may' is a hollow word. It means something is possible but it says nothing about the probability of that possibility. Almost anything 'may' happen... Every 'may' is accompanied by an asterisk and the words 'or may not' are buried in the fine print."（《Superforecasting》Ch.3, Keeping Score, p.59）
9. "If we are serious about measuring and improving, this won't do. Forecasts must have clearly defined terms and timelines. They must use numbers."（《Superforecasting》Ch.3, Keeping Score, p.59）

## I：核心解释

1. **没有截止日的预测不是预测**：缺少明确时间点，事后记忆淡化，各方就会陷入「当初到底指今年还是明年」的扯皮，命题直接不可检验（R1）。
2. **关键术语必须显性定义**：「显著市场份额」「违约」「项目落地」这类词人人心里定义不同；不把隐含理解写明，事后就无法判定是否发生（R2）。
3. **弹性语言在两头都能占便宜**：Kent 团队一致同意用「serious possibility」，私下却有人当 80/20、有人当 20/80（R4、R5）；而「可能（may）」更是空心词，背后永远藏着小字「也可能不」（R8）。
4. **必须同时具备定义、时间线与数字**：想衡量并提升判断力，三条缺一不可（R9）。
5. **数字逼出元认知，但仍是主观意见**：把模糊词翻成数字会迫使人审视自己的思考（R7）；数字和文字一样只表达主观估计而非客观事实（R3、R6），因此最终概率必须由用户本人填写。

## A1：来源应用

- **Sherman Kent 概率词表**：书里针对模糊词给出的数值锚点参照表（完整对照表与换算规则见 [references/forecast-calibrate-claim.md](references/forecast-calibrate-claim.md) §1）：
  - Certain / 确定：100%
  - Almost certain / 几乎确定：93%（±6%）
  - Probable / 可能：75%（±12%）
  - Chances about even / 差不多：50%（±10%）
  - Probably not / 大概不会：30%（±10%）
  - Almost certainly not / 几乎不会：7%（±5%）
  - Impossible / 不可能：0%
- **空心词拆解**：参照书里拆解 Niall Ferguson「希腊几天内可能违约」（R8）的做法，把「可能/风险/变动」逐一追问成「哪种定义 + 哪天前 + 按什么公开记录算发生」。
- **参照不等于标准答案**：Kent 词表只是把隐含词拉到台面的对齐工具，最终数字仍由用户自行认定（R6）。

## A2：典型触发场景

1. 领导在周会上说「这个季度没问题」「这单稳了」，用户想把话记成到期可核对的命题。
2. 星盘、卦象或咨询师给了「近期有贵人」「本月有变动」，用户想将其转成可观察的现实命题。
3. 用户自己说「我感觉面试能过」「我赌他不会来」，没有截止日也没有数字。
4. 新闻或研报出现「某市场可能面临调整」「某方或将采取行动」，缺少日期与判定口径。
5. 用户想把「我早就觉得会这样」变成可存档、事后能复盘的记录。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 拆成可观察事件 | 用户原话 + 命题来源 | 一句明确的正/反面事件陈述 + 模糊词清单 |
| 2 钉死截止日与判定规则 | 事件陈述 + 时间范围 | 精确截止日期 + 第三方可复核的判定口径 |
| 3 对齐概率数字 | 完整命题 + Kent 词表 | 用户亲自认定的百分比数字 + 参照依据 |
| 4 存档并设复盘点 | 完整命题 + 概率 + 来源 | 可追溯记录卡（原话/来源/规则/概率/复盘日） |

1. **拆成可观察事件**　输入：`raw_claim`、`source_of_claim` → 输出：一句正面或反面的具体事件句 + 被标出的弹性词（`ambiguities_flagged`）。
   - 划出原话中的空心词与弹性词（「可能」「有风险」「稳了」「有变动」，对照 R4、R5、R8）。
   - 将抽象倾向改写为可观察事件：把「项目落地」写成「某产品完成上线并产生首笔正式订单」；若来源是星盘/卦象，只记录为 `source_of_claim`，不评判占卜真伪。
   - 🔴 **CHECKPOINT**：用户答不出「具体会发生什么」，只能重复「感觉不顺/有变数」→ 停在此步，追问「如果这件事真的发生了，最早你会从哪看到或听到？」；仍答不出则退回，标明该感受暂不构成可检验命题。
2. **钉死截止日与判定规则**　输入：步骤 1 的事件句 + `deadline_or_timeframe` → 输出：精确日期（`review_date`）+ 唯一判定规则（`resolution_rule`）。
   - 写死具体日期或唯一事件节点（对照 R1），禁止「近期」「下半年」「以后」。
   - 写清「到期时以哪个公开/可查记录为准、出现什么标志算发生」（对照 R2、R9），确保换一个旁观者也能得出同一判定。
   - 🔴 **CHECKPOINT**：用户要求「到时候再看怎么算」→ 停下，明说这会重演事后扯皮（R1）；强制先定一个「最小可判标志」并标明为暂定口径，否则不进入下一步。
3. **对齐概率数字（由用户本人填写）**　输入：步骤 2 完整命题 + [references/forecast-calibrate-claim.md](references/forecast-calibrate-claim.md) §1 Kent 词表 → 输出：用户本人写下的 `numeric_confidence`。
   - 先用 Kent 词表帮用户把口头词对应到数值区间，再请用户自行确定一个具体百分比（对照 R7）。
   - 🛑 **STOP**：用户要求工具直接给一个「准确概率」或替他报数 → 必须拒绝。说明数字与文字一样只是主观估计而非客观事实（R6），工具只负责把命题结构钉死，不替用户下注；若需细化刻度粒度，转 `forecast-granularity`。
4. **存档并设复盘点**　输入：步骤 1–3 全部产物 → 输出：按 [references/forecast-calibrate-claim.md](references/forecast-calibrate-claim.md) §3 工作纸生成的命题记录卡 + 到期复盘日。
   - 原样保留最初 `raw_claim`、`source_of_claim`、改写后的 `testable_statement`、`resolution_rule`、`numeric_confidence` 与 `review_date`（保存在用户批准的位置）。
   - 说明后续规则：到期前收到新信息或到期后复盘，统一转 `forecast-update-postmortem`，不在事后回改判定口径。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 要工具代报概率 | 「别问了，你直接告诉我几成把握吧」 | 🛑 拒绝报数；引用 R6 说明数字只是主观意见，递出 Kent 词表请用户自选并微调 |
| 命题不可证伪 | 「市场总会有波动」「他迟早会变」 | 🛑 退回步骤 1；要求写出「在某具体日期前、出现哪件可观察的事」（R1、R2） |
| 事后才定判定标准 | 「等结果出来我再看算不算落地」 | 🛑 停在步骤 2；拒绝留退路，坚持在事件发生前写死公开判定口径（R1、R9） |
| 把占卜当概率证据 | 「卦象显示有变动，所以概率至少 80%」 | 🛑 只将占卜记为 `source_of_claim`，不背书、不验证、不因占卜调整概率 |
| 把价值判断当预测 | 「我 70% 确定该跟他分手」 | 🛑 停下并拆层：「该不该」是价值选择；只能对「分手后 X 月内是否发生 Y」做概率命题 |
| 危机语境套用概率 | 「我还能撑过去吗」「活着好累」 | 🛑 立即放下概率框架，不做诊断与下注，温和转向现实支持与专业心理/医疗资源 |

**如果 X 失败 → Y**：
- 如果用户缺截止日或关键术语定义 → 停在步骤 2，列出最小补充问句（`clarity_questions`），不生成伪校准命题。
- 如果用户要求医疗、法律、投资保证或替其拍板 → 停在命题结构层，明确声明不做专业决策背书，只保留可检验句式。
- 如果用户已有清晰事件与截止日、只问概率该估多少 → 不在本 skill 硬估，立即分流至 `forecast-fermi-baserate`（估数）或 `forecast-granularity`（调刻度）。
- 如果引文核验发现与 `sources/superforecasting.txt` 不符 → 删除或按原书逐字重校，禁止凭记忆补写出处。
- 如果涉及就医、自伤、心理危机 → 触发安全分流，停止校准流程，直接提供关怀与求助指引。

**边界规则**：
1. 工具只产出可判对错的命题结构，最终概率数字永远由用户本人填写（R6）。
2. 不提供投资、医疗、法律方面的保证或决策代理。
3. 星盘、卦象等仅作命题来源记录，不评价其有效性，也不作为调高或调低概率的依据。
4. 缺少明确截止日或判定口径的说法一律不予通过（R1、R9）。

**自查清单**：
- [ ] 能用一句话说出「到【某年某月某日】为止，会/不会发生【某件可观察的事】」？
- [ ] 到期判定口径已写死，换一个旁观者也能得出一致结论？
- [ ] 百分比概率是用户自己填写的，而非工具代填？
- [ ] 原话、来源、日期、判定规则已完整存档？
- [ ] 已定好到期复盘日，且明确不事后改口径？

## 📖 练习手册

1. **新闻空心词改写**：从当天财经或时政新闻挑 3 句含「可能 / 或许 / 有风险 / 预计」的表述，按步骤 1–3 各改写成「事件 + 截止日 + 判定规则 + 自填概率」。
2. **拆穿弹性词**：选一个你常说的词（「大概率」「差不多」「稳了」），分别写出它在不同同事嘴里可能对应的最高与最低百分比，再对照 Kent 词表校准。
3. **来源存档实验**：把你近期听信的一句专家/领导/占卜判断写成可检验命题卡片，存到到期日回看命中与否。
4. **纠错练习**：「下半年公司业绩肯定会好转」——指出它违反了哪两条 R 锚点，并给出完整改写版。

## 🚫 反例黑名单（不要做的事）

1. **替用户填写或宣称某个概率「准确」**：把模板占位数字当成预测结论，违背 R6「数字只是主观估计」。
2. **保留空心词却宣称「已校准」**：把「大概率会涨」改成「很有可能上涨」，换汤不换药，未落到事件、日期与数字（R8、R9）。
3. **允许「年底前/近期/到时候看」通过审查**：放弃精确截止日与事前判定口径，必然引发事后扯皮（R1、R2）。
4. **拿本 skill 为投资、医疗、法律结果做担保**：把命题校准包装成专业结论或确定性承诺。
5. **在结果揭晓后回改判定口径**：结果出来后修改「算发生」的定义，应转 `forecast-update-postmortem` 复盘而非篡改记录。
6. **用概率语言为伤害或操控行为开脱**：例如「我 75% 确定他该被教训」——概率不改变行为的对错，直接停止。

## 灰色地带

- **用户拿星盘/卦象来校准**：将其视为命题来源（`source_of_claim`），把「有变动/有贵人」翻译为可观察事件与截止日，但不暗示占卜本身是证据，也不因占卜调整概率。
- **用户想把「大概率」直接换算成数字**：递出 Kent 词表作为约定参照，同时说明它只是沟通对齐表而非客观概率（R6），最终数字由用户微调确认。
- **价值判断混杂事实预测**：例如「我该不该跳槽」——先拆开：价值决定不做概率；可改写的是「若跳槽，6 个月内薪资涨幅是否达到 20%」。
- **事件定义存在多种行业口径**（如「违约」分全面违约与技术性违约，见 R8）：在步骤 2 中强制二选一写明采用哪一种口径，或拆成两条独立命题分别记分。
