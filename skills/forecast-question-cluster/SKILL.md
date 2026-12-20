---
name: forecast-question-cluster
description: 问题聚类——把不可评分的宏大问题（「这场冲突会怎么收场」「这个行业十年后会怎样」）拆成一簇可判对错、可累计的小问题，并用「拍脑门测试」筛出直指关键驱动因素的好问题。当用户说「这问题太大没法量化」「这种大事怎么拆开跟踪」「我到底该问什么问题」「怎么把一堆相关事件攒成可累计判断」时触发；只做拆题聚类与边界标注，不硬答不可评分的大问题，并明示聚类逼近大问题是原书待验证设想。
input_schema:
  required: [big_question, scoring_goal, usage_mode]
  optional: [draft_subquestions, time_horizon, existing_answers]
output_schema:
  primary:
    question_cluster: string
    quality_check: string
    cumulative_read: string
  secondary: [smack_forehead_failures, scoring_notes, big_question_status]
---

# 问题聚类：把不可评分的大问题拆成一簇可评分的小问题

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.12 What's Next?）｜证据等级：firsthand（原书原话；其中「用小题簇有效回答不可评分大问题」为作者自陈的未来研究设想，见 R8）｜速查表与工作纸：[references/forecast-question-cluster.md](references/forecast-question-cluster.md)

## 触发条件

**应该触发**：
- 用户面对宏大而含糊的大问题（「这场冲突会怎么收场」「这个行业未来会变成什么样」），无从下手。
- 用户问「这种宏观大事根本没法量化和打分，该怎么办」。
- 用户想把一个长期战略关注点，拆成一组可跟踪、可判分、可累计的小问题清单。
- 用户问「我到底该问什么问题」「怎样判断一个问题值不值得追」。
- 用户手头有一堆零散相关事件，想整合成能逐步更新大走向的「点彩式」题簇。

**不应触发**：
- 单一命题本身含糊、只需把事件与截止日钉死 → 先转 `forecast-calibrate-claim`。
- 已有清晰单题需要从零估算概率 → 转 `forecast-fermi-baserate`。
- 判断一道清晰单题值不值得花力气估（太易 / 太难 / 黄金区）→ 转 `forecast-triage-question`。
- 给一批已有预测算 Brier 分、排座次 → 转 `forecast-keep-score`。
- 纯事实查询、算术题或就医/心理危机语境 → 直接处理或转向专业支持。

## R：原文锚点

1. "So we confront a dilemma. What matters is the big question, but the big question can't be scored. The little question doesn't matter but it can be scored, so the IARPA tournament went with it."（《Superforecasting》Ch.12, What's Next?, p.262）
2. "Seen that way, it's obvious that the big question is composed of many small questions."（《Superforecasting》Ch.12, What's Next?, p.263）
3. "The answers are cumulative. The more yeses, the likelier the answer to the big question is 'This is going to end badly.'"（《Superforecasting》Ch.12, What's Next?, p.263）
4. "I call this Bayesian question clustering because of its family resemblance to the Bayesian updating discussed in chapter 7."（《Superforecasting》Ch.12, What's Next?, p.263）
5. "Each dot alone adds little. But as the dots collect, patterns emerge."（《Superforecasting》Ch.12, What's Next?, p.263）
6. "What qualifies as a good question? It's one that gets us thinking about something worth thinking about."（《Superforecasting》Ch.12, What's Next?, p.264）
7. "So one way to identify a good question is what I call the smack-the-forehead test: when you read the question after time has passed, you smack your forehead and say, 'If only I had thought of that before!'"（《Superforecasting》Ch.12, What's Next?, p.264）
8. "In future research, I want to develop the concept and see how effectively we can answer unscorable 'big questions' with clusters of little ones."（《Superforecasting》Ch.12, What's Next?, p.264）
9. "Another critical dimension of good judgment is asking good questions."（《Superforecasting》Ch.12, What's Next?, p.264）

## I：核心解释

1. **大题与小题的天然两难**：真正要紧的是大问题，但大问题太模糊无法评分；容易评分的小问题又常常显得琐碎（R1）。
2. **拆解与累计是破局之路**：大问题内部由大量近期基础事件构成（R2）；一个个可评分小问题的答案可以不断累加，「是」越多，大问题越偏向对应走向（R3）。
3. **贝叶斯问题聚类如点彩画**：每个小问题的答案就像点彩画上的一个色点，单点微不足道，攒够点数就能浮现清晰图案，宛如逐滴贝叶斯更新（R4、R5）。
4. **好问题是一个独立能力维度**：好问题让人思考真正值得思考的底层驱动因素（R6、R9）；检验标准是「拍脑门测试」——日后回看会感叹「当初怎么没想到问这个」（R7）。
5. **如实标注前沿边界**：作者明确说明，用小题簇有效回答不可评分大问题仍属待发展的未来研究设想（R8），只能作为逼近工具，绝不夸大成确定性解答。

## A1：来源应用

- **原书拆题与筛题示范**（完整对照表与聚类工作纸见 [references/forecast-question-cluster.md](references/forecast-question-cluster.md) §1~§2）：
  1. **朝核大问题拆解**：把「这一切最后会怎样」拆为「是否试射火箭」「是否再做核试验」「是否撕毁停战协定」「是否切断热线」等可判分小问题，逐点累加（R2、R3）。
  2. **拍脑门测试范例（伊拉克宗派问题）**：Friedman 在 2002 年问「是萨达姆造就了今天的伊拉克，还是伊拉克造就了萨达姆？」，直指战后宗派撕裂这一核心驱动因素（R7）。
  3. **把歧义压到最低**：每个入簇小问题必须答清三件事——「多少（指标）？按什么基准（口径）？多长时间内（截止日）？」。

## A2：典型触发场景

1. 「这场地区冲突最后到底会怎么收场？太宏观了没法量化。」（大题拆小题簇）
2. 「AI 行业五年后会变成什么格局？我知道该跟踪，但不知道该问什么问题。」（找驱动因素 + 拍脑门测试）
3. 「我手头有七八件行业动态，怎么攒成一组能累计判断大趋势的题？」（点彩式累计）
4. 「这些战略问题根本打不了分，是不是干脆别研究了？」（承认两难 → 转聚类跟踪）
5. 「我们团队想给年度宏观风险建一套可复盘的小指标清单。」（聚类建表）

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 写清大问题并确认两难 | 宏大问题 + 使用目标 | 原样大问题 + 其不可评分原因说明 |
| 2 按驱动因素拆成可判分小题簇 | 大问题 + 候选小题 | 5~8 条含「事件+时间+口径」的可评分小问题 |
| 3 用拍脑门测试筛题 | 候选小题清单 | 通过/淘汰两栏 + 淘汰原因（太表面/不要紧/不可判） |
| 4 逐题记分与点彩累计 | 通过筛选的小题 + 已知进展 | 各小题概率/结果 + 大问题当前累计走向读数 |
| 5 如实标注聚类能力边界 | 聚类结果 + 时间跨度 | 逼近范围说明 + 原书「待验证设想」声明 |

1. **写清大问题并确认两难**　输入：`big_question`、`scoring_goal` → 输出：明确记录的大问题 + 不可评分原因（`big_question_status`）。
   - 先原样写下大问题，向用户摊开核心两难：要紧的大问题无法评分，能评分的小问题显得细碎（对照 R1）。
   - 🔴 **CHECKPOINT**：用户要求「别拆了，直接告诉我这场危机最后会怎么收场」→ 停在此步，拒绝硬答不可评分的大问题；将目标重设为「建一簇能逐步逼近它、且每条都能验证的小题」。
2. **按驱动因素拆成可判分小题簇**　输入：步骤 1 大问题 + `draft_subquestions` → 输出：5~8 条可判对错的小问题（`question_cluster`）。
   - 先问「决定这个大问题走向的 2~3 个底层驱动因素是什么」，再把每个驱动因素落到近期可观察的基础事件（对照 R2、R5）。
   - 逐条核验每道小题是否写清「多少？什么口径？哪天前？」。
   - 🔴 **CHECKPOINT**：拆出的小题依然宏大含糊（如「双方关系是否恶化」）→ 停下打回重拆，或先转 `forecast-calibrate-claim` 把每条小题的截止日与判定规则钉死。
3. **用拍脑门测试筛题**　输入：步骤 2 小题清单 → 输出：`quality_check` + `smack_forehead_failures`。
   - 逐条执行拍脑门测试：「一年后回看这道题，我会不会拍脑门说『幸好当初问了这个』？」（对照 R6、R7、R9）。
   - 剔除只看表面热闹或对大走向毫无影响的边角题，防止题单无限膨胀。
   - 🔴 **CHECKPOINT**：候选题全部通不过拍脑门测试 → 停下，说明尚未触及真正驱动因素；回步骤 2 重新追问「如果大问题朝最坏/最好方向演进，最先裂开的结构性齿轮是什么」。
4. **逐题记分与点彩累计**　输入：过筛小题 + `existing_answers` → 输出：`cumulative_read` + `scoring_notes`。
   - 对每道小题单独给概率并跟踪到期结果（记分衔接 `forecast-keep-score`），填写 [references/forecast-question-cluster.md](references/forecast-question-cluster.md) §3 工作纸。
   - 综合已揭晓与高概率的「是/否」色点，读出大问题当前的累计偏向（对照 R3、R4、R5）。
   - 🛑 **STOP**：用户看到其中 1~2 道小题答「是」就立刻宣称「大问题定局了」→ 喊停！单个色点微不足道（R5），禁止以点代面，必须看多点累计形成的整体图案。
5. **如实标注聚类能力边界**　输入：步骤 4 结果 + `time_horizon` → 输出：能力边界声明。
   - 显式写明：用小题簇回答不可评分的大问题是作者尚待发展的未来研究设想（对照 R8），当前仅提供概率式走向逼近，不保证准确预言大问题的最终结局。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 硬答不可评分大题 | 绕过拆题，直接断言「这场危机三年内必崩」 | 🛑 退回步骤 1；引用 R1 摊开两难，改做可评分小题簇 |
| 拆出伪小题 | 小题依然是「市场是否承压」「局势是否紧张」 | 🛑 退回步骤 2 或转 `forecast-calibrate-claim`；每条必须写死指标、口径、截止日 |
| 全员通不过拍脑门 | 拆出一堆琐碎数据题，但全答完了仍看不出大走向 | 🛑 退回步骤 3；先定位核心驱动因素，再围绕驱动因素重写小题（R6、R7） |
| 以单点代整体 | 仅凭 1 条小题触发「是」，就断定大问题大局已定 | 🛑 停在步骤 4；引用 R3、R5 重申点彩累计原则，单点不可定性 |
| 把研究设想当铁律 | 宣称「科学证明问题聚类一定能答出大问题」 | 🛑 停在步骤 5；引用 R8 如实标注这是待验证的研究设想 |
| 题海无限膨胀 | 一口气列 40 道小题，根本无法持续跟踪更新 | 🛑 用拍脑门测试砍掉低驱动边角题，收敛到 5~8 条高信号小题 |

**如果 X 失败 → Y**：
- 如果拆出的小题缺少清晰截止日或判定规则 → 停在步骤 2，分流至 `forecast-calibrate-claim` 逐条校准。
- 如果用户只需评估某道清晰小题的初始概率或是否值得花精力 → 分流至 `forecast-fermi-baserate` 或 `forecast-triage-question`。
- 如果用户要求用聚类结果做投资、医疗或法律保证 → 停在趋势逼近层，明示不提供专业决策担保。
- 如果引文核验发现与 `sources/superforecasting.txt` 不一致 → 按原书逐字更正或删除，严禁凭记忆编造。
- 如果大问题指向就医、自伤或心理危机（「我还能撑多久」）→ 触发安全分流，停止拆题，直接转向专业资源。

**边界规则**：
1. 本 skill 只做大问题拆解、好问题筛选与累计趋势读取，不替用户对宏大结局拍板。
2. 必须如实声明「小题簇回答大问题」属原书作者待发展的设想（R8），不包装成已验证定律。
3. 每条入簇小题都必须可判对错，不可判的小题一律不入簇。
4. 不提供投资、医疗、法律方面的专业结论或结果担保。

**自查清单**：
- [ ] 已原样写下大问题并说清它为何不可直接评分？
- [ ] 拆出的 5~8 条小题全部写清了「事件 + 截止日 + 判定口径」？
- [ ] 每条小题都经过拍脑门测试筛选，直指底层驱动因素而非表面热闹？
- [ ] 读累计趋势时看的是多点图案，没有拿单条「是/否」断定大局？
- [ ] 已明确标注问题聚类逼近大问题的能力边界与待验证性质？

## 📖 练习手册

1. **拆一个真实大题**：挑一个你关心的行业或社会大问题，先写出 2 个底层驱动因素，再拆出 6 条半年内可判对错的小题（对照 R2）。
2. **拍脑门回溯**：找 3 年前的一场重大变化，写下 1 个「要是当年问了这个问题，今天会拍脑门」的好问题（对照 R7）。
3. **点彩读图**：给你拆出的 6 条小题逐条打概率并设复盘日，写下「如果其中 ≥4 条为是，大问题将偏向什么方向」（对照 R3、R5）。
4. **砍题练习**：拿一份 15 条的跟踪指标清单，用拍脑门测试砍掉一半，只保留最能揭示结构变化的 5~7 条（对照 R6）。

## 🚫 反例黑名单（不要做的事）

1. **跳过拆解直接断言宏大结局**：无视大问题不可评分的现实，沦为不可检验的空谈（R1）。
2. **把单条小题答「是」当成大问题的确证**：违背点彩画累计原则，以偏概全（R3、R5）。
3. **把同样含糊的大话塞进「小题」栏**：不可判对错的小题堆再多也累计不出清晰图案。
4. **以为「会做预测」就自动「会问好问题」**：好提问是独立维度，必须单独用拍脑门测试打磨（R7、R9）。
5. **把作者自陈的未来设想夸大成已证实的科学定律**：违背 R8 的诚实边界。
6. **在就医、自伤或心理危机语境下拆解「大问题」**：立刻停止，转向专业支持。

## 灰色地带

- **大问题里夹着 1 个近期可预测的具体事件**：可把该具体事件单独拎出来作为可判小题先跟踪，但绝不因此以为整个宏大问题已经可评分。
- **「值得问」与「可评分」发生冲突**：优先用「可评分」守住检验骨架（否则无法累计），同时用「值得问」和拍脑门测试约束选题方向，避免掉进琐碎题海。
- **把一段含糊的专家预警当答案还是当问题**：参照原书读 Friedman 专栏的做法——别把它当可验答案，而把它改写成提醒预测者去盯紧的一组可判小题。
- **区分原书 firsthand 主张与待验证设想**：「大问题由小问题构成」「答案可累计」可作机制框架使用；但「小题簇究竟能多有效地回答不可评分大问题」一律明标为待验证设想（R8）。
