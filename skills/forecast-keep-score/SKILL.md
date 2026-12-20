---
name: forecast-keep-score
description: 给预测记分、用 Brier 分数（像高尔夫，越低越好）、校准与分辨率、基准与可比性，客观评判谁（自己/专家/团队/方法）看得更准，拒绝靠单次对错或名气下结论。当用户说「这位专家准不准」「他上次说错了所以不靠谱」「怎么公平比较几个人的预测」「想给团队建预测记分或排行榜」「看自己是不是过度自信」时触发；不替用户拍板信谁、不凭单次对错定性、不做医疗/法律/投资担保。
input_schema:
  required: [forecast_records, outcome_or_pending, comparison_target]
  optional: [base_rate_benchmark, time_frame, granularity]
output_schema:
  primary:
    brier_reading: string
    calibration_vs_resolution: string
    benchmark_comparison: string
  secondary: [comparability_note, feedback_actions, scoring_caveats]
---

# 给预测记分：用 Brier 分数判断谁真正看得更准

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.3 Keeping Score）｜证据等级：firsthand（原书原话）/ inference（实操推演，须标注）｜速查表与工作纸：[references/forecast-keep-score.md](references/forecast-keep-score.md)

## 触发条件

**应该触发**：
- 用户想判断某位专家、团队、方法或自己到底预测得准不准，但目前只靠印象或名气。
- 用户说「他上次说 70% 结果没中，所以他不靠谱」或「他上次说中了，真神」——用单次对错定英雄。
- 需要公平比较两个预测者、两种方法或个人与群体共识的准确度。
- 团队或组织要建立预测记分机制或排行榜，询问该怎么记、怎么读、怎么防刷分。
- 用户想通过历史记录查清自己是过度自信还是欠自信、分辨率够不够。

**不应触发**：
- 命题本身含糊、缺少截止日或判定口径 → 先转 `forecast-calibrate-claim`。
- 需要从零拆解并估算一个新概率 → 转 `forecast-fermi-baserate`。
- 已有预测收到新消息需要更新或做单题事后复盘 → 转 `forecast-update-postmortem`。
- 判断一道题值不值得花力气去估 → 转 `forecast-triage-question`。
- 纯算术计算或就医/心理危机语境 → 直接算或转专业资源。

## R：原文锚点

1. "If her forecasting is perfect, rain happens 70% of the time when she says there is 70% chance of rain, 30% of the time when she says there is 30% chance of rain, and so on. This is called calibration."（《Superforecasting》Ch.3, Keeping Score, p.60）
2. "The technical term for this is 'resolution.'"（《Superforecasting》Ch.3, Keeping Score, p.62）
3. "In effect, Brier scores measure the distance between what you forecast and what actually happened. So Brier scores are like golf scores: lower is better. Perfection is 0."（《Superforecasting》Ch.3, Keeping Score, p.64）
4. "A hedged fifty-fifty call, or random guessing in the aggregate, will produce a Brier score of 0.5. A forecast that is wrong to the greatest possible extent—saying there is a 100% chance that something will happen and it doesn't, every time—scores a disastrous 2.0, as far from The Truth as it is possible to get."（《Superforecasting》Ch.3, Keeping Score, p.64）
5. "To do that, we have to interpret the meaning of the Brier scores, which requires two more things: benchmarks and comparability."（《Superforecasting》Ch.3, Keeping Score, p.65）
6. "What a Brier score means depends on what's being forecast."（《Superforecasting》Ch.3, Keeping Score, p.65）
7. "Here, the right test of skill would be whether a forecaster can do better than mindlessly predicting no change."（《Superforecasting》Ch.3, Keeping Score, p.65）
8. "Forecasting the weather in Phoenix is just plain easier than forecasting the weather in Springfield, Missouri, where weather is notoriously variable, so comparing the Brier scores of a Phoenix meteorologist with those of a Springfield meteorologist would be unfair."（《Superforecasting》Ch.3, Keeping Score, p.66）
9. "dredging up old forecasts from newspapers will seldom yield apples-to-apples comparisons because, outside of tournaments, real-world forecasters seldom predict exactly the same developments over exactly the same time period."（《Superforecasting》Ch.3, Keeping Score, p.66）

## I：核心解释

1. **单次概率不可判，大批才看得出校准**：历史无法重跑，单看「报 70% 没发生」判不出对错；只有攒够一批同格式预测，看「凡报 70% 的题里是不是约 70% 真的发生了」，这叫校准（R1）。
2. **光有校准不够，还要看分辨率**：永远停在 40%~60% 暧昧区也能做到校准不错，但毫无决策价值；分辨率（resolution）衡量你能不能把高概率给到会发生的事、低概率给到不会发生的事（R2）。
3. **Brier 分数同时捕捉校准与分辨率**：衡量预测与现实之间的距离，像高尔夫越低越好——满分 0，随机或全报 50% 约 0.5，每次 100% 押错是 2.0（R3、R4）。
4. **裸分无意义，必须配基准与可比性**：没有参照物，0.2 分说明不了好坏（R5、R6）；必须先比「无脑规则」（如永远预测不变，R7），再比其他预测者或共识。
5. **跨题跨窗口硬比是不公平的**：在晴热少变的凤凰城拿 0.2 分很平庸，在天气多变的斯普林菲尔德拿 0.2 分可能是世界级（R8）；公平比较必须同题、同时间窗（R9）。

## A1：来源应用

- **Brier 计算与原书参照系**（完整公式、二元算例与解读表见 [references/forecast-keep-score.md](references/forecast-keep-score.md) §1~§2）：
  - **实时更新记法**：一道题到期前每次更新都计入，不改则沿用原值，到期汇总为该题 Brier 分。
  - **原书参照样本**：超级预测者第一年集体 0.25 vs 普通组 0.37；Doug Lorch 第一年个人 0.22，入超级团队后降至 0.14；Bill Flack 在极难的阿拉法特钋题上拿 0.36（远胜同期预测市场）。
  - **防刷分与自定义权重**：Brier 属于适当记分规则（proper scoring rule），激励报真实信念；若业务里假阴性代价远高于假阳性，可**事先**约定向漏报加权，并配套防 gaming 审计。

## A2：典型触发场景

1. 「这位大 V 名气很大，但他预测到底准不准？」（用可比记录与 Brier 分替代名气）
2. 「上次他说 70% 会成结果没成，说明他不靠谱。」（纠正错边谬误）
3. 「我们三个人各自估了一堆事，怎么排座次才公平？」（同题同窗口 + 基准对照）
4. 「想给团队建预测记分表，怎么设计才不会让大家只报 50% 避险？」（校准 + 分辨率 + 防刷分）
5. 「我想查查过去一年自己是过度自信还是太保守。」（校准曲线自诊）

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 核验可打分资格 | 预测记录列表 | 合格记录集（有命题/时间/数字）+ 剔除/退回清单 |
| 2 计算与拆解 Brier 分 | 合格记录 + 实际结果 | Brier 均值 + 校准（偏高/偏低）与分辨率诊断 |
| 3 建立基准与可比性检查 | Brier 均值 + 比较目标 | 对比无脑规则与共识的胜负 + 同题同窗核验结论 |
| 4 转化为行为校准与防刷分规则 | 分数史 + 粒度记录 | 下一步改进行动 + 组织记分防 gaming 护栏 |

1. **核验可打分资格**　输入：`forecast_records` → 输出：可打分的标准记录集。
   - 逐条检查是否同时具备「明确事件定义 + 截止日 + 数字概率」；检查样本量是否足够（单条或仅 2~3 条不能下「准/不准」定论）。
   - 🔴 **CHECKPOINT**：记录里混入「可能/有风险/大概」等含糊词或只有孤零零 1~2 条预测 → 停在此步，含糊命题先转 `forecast-calibrate-claim` 改写，样本不足则明示「暂只存档攒样，不作准确度排名」。
2. **计算与拆解 Brier 分**　输入：合格记录 + `outcome_or_pending` → 输出：`brier_reading` + `calibration_vs_resolution`。
   - 按 [references/forecast-keep-score.md](references/forecast-keep-score.md) §1 计算 Brier 分（0 完美、0.5 随机/全报 50%、2.0 最糟，对照 R3、R4）。
   - 拆出两项诊断：① **校准**（报 80% 的题实际发生率远低于 80% = 过度自信；远高于 = 欠自信，对照 R1）；② **分辨率**（是否都窝在 40%~60% 不敢表态，对照 R2）。
   - 🔴 **CHECKPOINT**：用户把单次「报 70% 没发生」直接判错 → 停下并纠正错边谬误（wrong-side-of-maybe fallacy）：70% 同时包含 30% 不发生，单次无法定性，必须看批次校准。
3. **建立基准与可比性检查**　输入：步骤 2 分数 + `comparison_target` + `base_rate_benchmark` → 输出：`benchmark_comparison` + `comparability_note`。
   - 先算「无脑规则」基准分（如永远预测现状不变或永远 50%，对照 R5、R7），再比同期共识或其他预测者。
   - 核验比较双方是否预测的是**同一批题、同一时间窗**（对照 R8、R9）。
   - 🛑 **STOP**：用户拿不同难度题目或不同时间窗的 Brier 分直接排名 → 停下并拒绝硬排；引用凤凰城 vs 斯普林菲尔德案例（R8），要求只对交集题目与重叠时间窗做比较。
4. **转化为行为校准与防刷分规则**　输入：步骤 2–3 诊断 + `granularity` → 输出：`feedback_actions` + `scoring_caveats`。
   - 按诊断给具体改进行动：过度自信 → 下次估前强制找外部基准率（转 `forecast-fermi-baserate`）；分辨率低 → 尝试细化刻度（转 `forecast-granularity`）。
   - 若用于团队考核，按 [references/forecast-keep-score.md](references/forecast-keep-score.md) §3 事先写明规则、权重（假警报 vs 漏报）与防刷分审计条款；严禁把分数拿来秋后算账或贴人格标签。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 单次输赢定英雄 | 「他上次押中了，是股神」「说对两回错一回，快判他准不准」 | 🛑 停在步骤 1；明示样本过小且单次不可判（R1），只建档攒样不下结论 |
| 错边谬误追责 | 「你明明说 70% 会成，没成就是你错了」 | 🛑 停在步骤 2；指出 70% 隐含 30% 不发生，必须用批次校准而非单次成败评判 |
| 跨题跨窗口硬排座次 | 把甲在简单题上的 0.18 与乙在难题上的 0.25 直接比高下 | 🛑 停在步骤 3；引用 R8、R9 拒绝跨题比较，仅比较同题同时间窗交集 |
| 窝在 50% 刷校准 | 所有题全报 45%~55%，自称校准曲线贴近对角线 | 🛑 引用 R2、R4 点破分辨率过差（总分接近 0.5 随机水平），毫无预测价值 |
| 把裸分当客观真理 | 「报告里写我 Brier 0.20，证明判断绝对可靠」 | 🛑 引用 R5、R6 说明分数必须脱离真空、配基准解释，数字仍是估计的量化 |
| 指标被 gaming 刷分 | 只挑必中简单题作答、或靠拒接难题刷低 Brier 分 | 🛑 启用步骤 4 护栏：固定统一题池、事先公布权重规则与抽样审计 |

**如果 X 失败 → Y**：
- 如果预测记录缺清晰定义、截止日或数字概率 → 停在步骤 1，先转 `forecast-calibrate-claim` 补齐口径。
- 如果用户要求把记分结果当投资、医疗或法律保证 → 停在分数解读层，明示历史分数不构成未来承诺。
- 如果用户实际需要给单条已有预测做更新或事后复盘 → 分流至 `forecast-update-postmortem`。
- 如果引文核验发现与 `sources/superforecasting.txt` 不一致 → 按原书逐字更正或删除，严禁凭记忆编造。
- 如果议题涉及就医、自伤、心理危机 → 触发安全分流，放下记分框架，直接引导专业支持。

**边界规则**：
1. 工具只做记分核算与校准解读，不替用户决定信谁或不信谁。
2. 不提供投资、医疗、法律方面的专业指导或收益保证。
3. 任何 Brier 分数脱离基准与可比性都不得单独下优劣结论（R5、R8）。
4. 记分规则与奖惩权重必须**事先**公布，禁止事后临时改规则清算人。

**自查清单**：
- [ ] 所有待打分记录都具备明确命题、截止日与数字概率？
- [ ] 已使用多条批次记录而非单次对错来做判断？
- [ ] 已同时核查「校准」与「分辨率」，未漏掉窝在 50% 的问题？
- [ ] 已至少对照了「无脑规则」和/或同期共识两个基准？
- [ ] 比较对象满足同题、同时间窗的可比性条件？

## 📖 练习手册

1. **首轮 Brier 实操**：对你未来 10 条带明确截止日的日常判断各填一个百分数，到期后按工作纸公式算出总 Brier 分（对照 R3、R4）。
2. **打败无脑基准**：用「永远预测现状不变」和「永远报 50%」跑一遍同样的 10 道题，对比你的 Brier 分是否真正赢过无脑规则（对照 R7）。
3. **校准自诊**：翻出过去你报过 70%~90% 的至少 10 件事，统计实际发生比例，判断自己是过度自信还是欠自信（对照 R1）。
4. **可比性纠错**：找出媒体上常见的一句「某分析师去年预测胜率 80%」，列出它缺少哪 3 项可比性前提（对照 R8、R9）。

## 🚫 反例黑名单（不要做的事）

1. **用名气、头衔或电视出镜率替代历史分数**：原书实证表明名气与预测准确度并无正相关，甚至负相关。
2. **拿单次对错给预测者贴「神准」或「不靠谱」标签**：单次概率事件无法验证校准（R1）。
3. **把错边谬误当问责依据**：把「报 70% 未发生」直接当成错误，只会逼大家退回模糊话。
4. **拿不同题目、不同难度、不同时间窗的 Brier 分直接排名**：违背凤凰城 vs 斯普林菲尔德的可比性原则（R8、R9）。
5. **为保校准而全报 50%**：分辨率为零，Brier 停在 0.5 随机线（R2、R4）。
6. **把记分制度变成事后清算或默许挑软柿子刷分**：必须固定题池、事先明规则并配防 gaming 审计。

## 灰色地带

- **新预测者或新团队尚无历史分数**：先用统一模板建档攒样（至少 15~20 条同窗命题），在此之前明确标注「样本不足，暂不评级」。
- **冷门议题找不到其他预测者对照**：至少构建一条「无脑规则」（现状延续或历史均值）作为最低基准，并注明该基准的强弱（R7）。
- **组织内部报数字面临秋后算账风险**：先转 `forecast-leader-culture` 处理 kto-kogo 政治阻力与保护机制，再推进公开排行榜。
- **假阴性代价远高于假阳性的业务场景**（如安全预警）：允许事先约定加权记分规则，但必须书面前置公开，绝不事后拍脑袋调权。
