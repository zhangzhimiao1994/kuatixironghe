---
name: forecast-granularity
description: 把「会 / 不会 / 也许」的三档直觉展开成更细的概率刻度——把「也许」细分到能捕捉真实区别的最细处，给判断留出微调与自我修正空间。当用户说「就是会或不会没有中间」「五五开/说不好」「该报 5% 还是 1% 的粒度」「我们只用高/中/低打分」「想把 70% 收成 65%」时触发；逐档展开并剔除假精度（bafflegab），不替用户定刻度、不把细位数当准确率、不做医疗/法律/投资担保。
input_schema:
  required: [raw_judgment, current_scale, event_definition]
  optional: [distinction_examples, known_anchors, update_history]
output_schema:
  primary:
    three_settings_to_scale: string
    granular_probability: string
    real_distinction_test: string
  secondary: [coarsen_or_finen_hint, adjustment_note, bafflegab_flags]
---

# 把三档直觉展开成细刻度：「也许」还要再细分

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.6 Superquants?）｜证据等级：firsthand（原书原话）/ inference（实操推演，须标注）｜速查表与工作纸：[references/forecast-granularity.md](references/forecast-granularity.md)

## 触发条件

**应该触发**：
- 用户的判断停在两三档：「我觉得会 / 不会」「就是有没有的事，没有中间」「八成吧」。
- 用户拿「五五开」「不好说」「也许」当作 50%，实际上是在用 50% 替代「不确定」。
- 用户询问「该报到整十、5% 还是 1% 的粒度」「我想把 70% 收一收，该收到哪」。
- 团队或个人目前只用「高 / 中 / 低」或五档/七档打分，想评估是否需要细分。
- 用户怀疑自己或别人报出的精细数字（如「73.4%」）到底是真实分辨力还是假精度唬人。

**不应触发**：
- 命题本身还含糊、缺事件定义或截止日 → 先转 `forecast-calibrate-claim`（刻度无处安放）。
- 要用历史 Brier 分数检验谁更准或评估粒度是否真的带来准确度提升 → 转 `forecast-keep-score`。
- 已有存档预测，收到新消息要决定更新幅度或复盘 → 转 `forecast-update-postmortem`。
- 还没有任何初值，需要从零拆解并找基准率 → 转 `forecast-fermi-baserate`。
- 纯算术、资料查询或就医/心理危机语境 → 直接处理或转专业资源。

## R：原文锚点

1. "In dealing with probabilities, he said, most people only have three settings: 'gonna happen,' 'not gonna happen,' and 'maybe.'"（《Superforecasting》Ch.6, Superquants?, p.136）
2. "A three-setting dial gives quick, clear directions. Is that a lion? YES = run! MAYBE = stay alert! NO = relax. The ability to distinguish between a 60% probability and an 80% probability would add little. In fact, a more fine-grained analysis could slow you down—and get you killed."（《Superforecasting》Ch.6, Superquants?, p.137）
3. "So 'maybe' has to be subdivided into degrees of probability."（《Superforecasting》Ch.6, Superquants?, p.141）
4. "And those numbers should be as finely subdivided as forecasters can manage. That might mean 10%, 20%, 30%...or 10%, 15%, 20%...or 10%, 11%, 12%. The finer grained the better, as long as the granularity captures real distinctions—meaning that if outcomes you say have an 11% chance of happening really do occur 1% less often than 12% outcomes and 1% more often than 10% outcomes. This complex mental dial is the basis of probabilistic thinking."（《Superforecasting》Ch.6, Superquants?, p.142）
5. "Now I say the probability is 60%—and we can argue over whether it's 59 or 60%."（《Superforecasting》Ch.6, Superquants?, p.142）
6. "Forecasters who use a three-setting mental dial are much likelier to use 50% when they are asked to make probabilistic judgments because they use it as a stand-in for maybe."（《Superforecasting》Ch.6, Superquants?, p.144）
7. "How can we be sure that when Brian Labatte makes an initial estimate of 70% but then stops himself and adjusts it to 65% the change is likely to produce a more accurate estimate?"（《Superforecasting》Ch.6, Superquants?, p.145）
8. "This is granularity as bafflegab. It is unfortunately common."（《Superforecasting》Ch.6, Superquants?, p.145）

## I：核心解释

1. **三档直觉是进化默认设置**：大脑默认只有「会发生 / 不会发生 / 也许」三档（R1）；在草原躲避狮子时三档够快够救命，细分 60% 和 80% 反而误事（R2）。
2. **信息时代必须切开「也许」**：绝对确定是幻象，只留一个「也许」毫无信息量，必须把「也许」细分成连续的概率刻度（R3）。
3. **细度上限取决于「能否捕捉真实区别」**：从整十细到 5% 再到 1%，前提是你说 11% 的事长期确实比 12% 略少发生、比 10% 略多发生；分不出区别的细分只是装腔（R4、R8）。
4. **高频报 50% 往往暴露仍在三档**：停在三档的人常把 50% 当作「不好说/也许」的代号（R6），而不是真正评估出对半概率。
5. **细刻度才容得下小步自我修正**：像 Rubin 助手从「绝对能过」改口「60%，可争 59 还是 60」（R5），或 Labatte 把 70% 停一下收成 65%（R7），只有细刻度能让微小证据转化为校准动作。

## A1：来源应用

- **实证证据与刻度阶梯**（完整对照表与检核标准见 [references/forecast-granularity.md](references/forecast-granularity.md) §1~§2）：
  1. **粒度预测准确度（Barbara Mellers）**：用 1% 刻度的预测者准于用 5% 的，用 5% 的准于用 10% 的；将超级预测者数字向 0.05 取整都会明显掉分，普通预测者向 0.2 取整却几乎无感。
  2. **Labatte 自我收窄示范**：闲聊时随口说「大概 70%」后立刻停顿收成「65/35」（R7），把微调变成日常习惯。
  3. **组织刻度进阶**：国家情报委员会（NIC）采用五档或七档，远胜三档，但仍不如精细百分数；高后果极小概率事件（如疫情暴发、早期独角兽）里，1% 与 0% 是本质区别。

## A2：典型触发场景

1. 「这事我就觉得会成，或者不会，没有中间。」（典型三档直觉）
2. 「我说不好，就五五开吧。」（把 50% 当「也许」代号）
3. 「我想把 70% 再收一收，可不知道该收到 65% 还是 68%。」（细刻度微调）
4. 「我们团队周会只让报高 / 中 / 低，这样是不是太粗了？」（组织刻度升级）
5. 「同事报了个 73.4%，这是真有分辨力还是在唬人？」（识别假精度 bafflegab）

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 摊开三档、揪出伪 50% | 原始判断 + 当前刻度 | 三档诊断（是否停在会/不会/也许或把 50% 当也许） |
| 2 逐档下探至可分辨最细处 | 初步区间 + 已知锚点 | 候选刻度阶梯（整十 → 5% → 1%）+ 用户站得住的档位 |
| 3 检验真实区别、剔除假精度 | 候选刻度 + 区分案例 | 真区别/假精度判定 + 最终刻度建议（退粗或保留） |
| 4 小步自我修正并挂回命题 | 最终刻度 + 事件定义 | 微调后的细粒度概率 + 调整理由 + 命题挂载记录 |

1. **摊开三档、揪出伪 50%**　输入：`raw_judgment`、`current_scale` → 输出：三档定位诊断（`three_settings_to_scale`）。
   - 追问：「你说的『会』是指 100% 还是 85%？你说的『五五开』是真的正反势均力敌，还是『我说不好』？」（对照 R1、R6）。
   - 🔴 **CHECKPOINT**：用户连事件与截止日都说不清，只是烦躁地说「不知道」→ 停在此步，先转 `forecast-calibrate-claim` 把命题钉死，再回来谈刻度。
2. **逐档下探至可分辨最细处**　输入：步骤 1 诊断 + `known_anchors` → 输出：候选细度阶梯 + 当前站得住的档位。
   - 按 [references/forecast-granularity.md](references/forecast-granularity.md) §1 阶梯逐层推进：先整十（0/10/20…100），能分清再进 5%（25/30/35…），仍能说出实质区别再进 1%（对照 R3、R4）。
   - 每进一步只问一句：「上一档和这一档之间，你能不能说出一条具体理由把它们区分开？」分得清就进，分不清就停在上一档。
   - 🔴 **CHECKPOINT**：用户报出小数（如「73.4%」）或堆砌统计术语装专业 → 立即判定为假精度（R8，granularity as bafflegab），强制退回到能清楚解释「为什么不是相邻一档」的刻度。
3. **检验真实区别、剔除假精度**　输入：步骤 2 候选刻度 + `distinction_examples` → 输出：真实区别检核结论（`real_distinction_test`）+ `bafflegab_flags`。
   - 用 R4 判据自检：「你说 11% 的这类事，长期真的比 12% 略少发生、比 10% 略多发生吗？」
   - 若缺乏同类参照且说不出相邻档区别，主动退粗一档；若想用历史实绩验证细刻度是否真提准，明确后续交由 `forecast-keep-score` 记分检验。
4. **小步自我修正并挂回命题**　输入：步骤 3 确认刻度 + `event_definition` + `update_history` → 输出：微调后的 `granular_probability` + `adjustment_note`。
   - 参照 Labatte（R7）停顿复核：写下初值（如 70%）后自问「要不要微调 3~5 个百分点到 65%？」，把动这几个点的具体理由写进 [references/forecast-granularity.md](references/forecast-granularity.md) §3 工作纸。
   - 🛑 **STOP**：用户误以为「报到 1% 就一定更准」→ 停下纠偏：细刻度只提供准确度上限的潜力，不是准确度保证；最终准不准必须靠 `forecast-keep-score` 的长期 Brier 分检验，而收到新消息后的更新幅度归 `forecast-update-postmortem`。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把「也许」写成 50% | 「我也说不准，先写 50% 吧」 | 🛑 引用 R6 戳破伪 50%；追问真实偏向，若确实毫无信息则标明「暂缺依据」而非冒充 50% |
| 假精度唬人（bafflegab） | 报「73.4%」或夹带术语却答不出与 73% 的区别 | 🛑 引用 R8 退回粗一档（5% 或 10%），直到能说清相邻两档的具体差异 |
| 盲目追求 1% 教条 | 毫无历史参照却硬拆到个位数百分比 | 🛑 引用 R4 重申「细度以捕捉真实区别为限」，分不出即退粗 |
| 把细位数当准确率 | 「我报 64% 比你报 60% 更专业、更准」 | 🛑 区分粒度与准确度；引导至 `forecast-keep-score` 用大批实绩与 Brier 分检验 |
| 命题未成型硬调刻度 | 事件与截止日模糊，却在争 60% 还是 65% | 🛑 停在步骤 1，先转 `forecast-calibrate-claim` 钉死命题与判定规则 |
| 危机/伤害语境精算 | 「我 87% 确定该教训他」或医疗生死概率 | 🛑 立即停止；概率不改变行为对错，危机语境转专业支持与医疗资源 |

**如果 X 失败 → Y**：
- 如果命题缺少明确事件、截止日或判定口径 → 停在步骤 1，分流至 `forecast-calibrate-claim`。
- 如果用户要求验证某个细刻度长期到底准不准 → 分流至 `forecast-keep-score` 跑校准与 Brier 分。
- 如果用户是因新消息要调整已有预测幅度 → 分流至 `forecast-update-postmortem`。
- 如果引文核验发现与 `sources/superforecasting.txt` 不符 → 按原书逐字更正或删除，严禁凭记忆编造。
- 如果涉及就医、自伤、心理危机或伤害他人的精算 → 触发安全分流，停止刻度作业并转向专业资源。

**边界规则**：
1. 工具不替用户指定最终刻度，停在多细完全由用户「能否说清相邻两档区别」决定（R4）。
2. 分不出真实区别的细度一律退粗，绝不制造假精度（R8）。
3. 不提供投资、医疗、法律方面的专业结论或结果担保。
4. 刻度必须挂载在可判对错的命题上，脱离命题的百分数没有意义。

**自查清单**：
- [ ] 已跳出「会 / 不会 / 也许」三档，且未把「不知道」偷写成 50%？
- [ ] 能用具体理由说清当前所选刻度与相邻两档的区别？
- [ ] 已停在「分得清的最细处」，剔除了小数或术语堆砌的假精度？
- [ ] 已做过一次类似 70% → 65% 的停顿微调并记下理由？
- [ ] 该细粒度数字已挂载在「事件 + 截止日 + 判定规则」完整命题上？

## 📖 练习手册

1. **三档拆解**：挑出你今天说过的 3 句「会 / 不会 / 也许」，各强制展开成百分数并写下参照理由（对照 R1、R3）。
2. **拆穿伪 50%**：记录一周内你说「五五开/不好说」的次数，每次逼自己往 40% 或 60% 偏一格并写出偏哪边的理由（对照 R6）。
3. **抓假精度**：找一条财经或体育评论里的精细数字，问自己「作者分得出 1% 还是 5% 的区别吗？」（对照 R4、R8）。
4. **Labatte 停顿微调**：下次给工作任务估把握度时，写完初值停顿 10 秒再审视一次，看要不要收窄 3~5 个百分点并记录原因（对照 R7）。

## 🚫 反例黑名单（不要做的事）

1. **把「不好说/也许」直接填成 50%**：用数字伪装三档思维，严重拉低校准表现（R6）。
2. **用小数点或专业黑话制造假精度**：报出「73.4%」却解释不出与 73% 的差异，属典型 bafflegab（R8）。
3. **在含糊命题上纠结 60% 还是 65%**：事件与截止日没钉死前调刻度纯属空转，必须先走 `forecast-calibrate-claim`。
4. **把刻度越细等同于预测越准**：细刻度只是提升空间，必须经 `forecast-keep-score` 长期实绩检验（R4）。
5. **在团队里永久固守高/中/低三档而不尝试升级**：在可分辨的议题上放弃信息量（R2、R3）。
6. **用精细百分比给伤害或操控行为背书**：如「87% 确定该报复他」，直接停止。

## 灰色地带

- **组织制度目前只允许五档或七档打分**：先肯定五档/七档已大幅优于三档；在组织允许的框架内取最细档位，并在个人复盘记录里保留更细百分数以便用 `forecast-keep-score` 追踪进步。
- **用户只在意行动门槛而不在意具体数字**：例如「只要高于 30% 我就一定动手」——对照书里奥巴马决策案例，当行动门槛明确且远高于/低于阈值时不必死抠 1% 差异，转 `forecast-triage-question` 聚焦真正值得花精力的题目。
- **用户想被夸「考虑得很细」**：不附和虚荣心，直接用 R4 判据检验「相邻两档有没有真实区别撑着」，没有就果断退粗。
- **极小概率高后果事件（如 0.5% vs 2%）**：在重大安全或黑天鹅议题上，1% 以内的细度确有实质决策价值（如疫情暴发），此时允许在有基准率支撑下保留小数位，但必须明示估算依据。
