---
name: forecast-fermi-baserate
description: 从零估一个概率，把「能不能按时完成」「会不会发生」拆成可检查的部件。当用户面对没有现成数据的估计问题（「这项目几月能交付」「他会不会答应」「这事几成会成」「我随手报了 30% 靠不靠谱」「工期三天能做完吗」）时触发；通过费米拆解 → 外部视角（基准率）→ 内部视角加减 → 换算法核对，产出有据可查的估计与区间，不提供「唯一准数」、不替用户拍板、不做医疗/法律/投资担保。
input_schema:
  required: [question, case_details, target_date_or_threshold]
  optional: [comparable_cases, base_rate_source, alternative_decomposition]
output_schema:
  primary:
    decomposition: string
    base_rate: string
    adjusted_estimate: string
  secondary: [alternative_estimate, check_questions, uncertainty_range]
---

# 拆开再估：从「说不准」到一个有根据的概率

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.5 Supersmart? / Ch.7 Supernewsjunkies? / Appendix Ten Commandments 第 2~3 条）｜证据等级：firsthand（原书原话）/ inference（实操推演，须标注）｜速查表与工作纸：[references/forecast-fermi-baserate.md](references/forecast-fermi-baserate.md)

## 触发条件

**应该触发**：
- 用户要把一个明确的「能不能 / 会不会」变成概率或工期估计：「这活儿周五前能干完吗」「他会不会答应」「这事几成能成」。
- 用户面对没有现成数据的问题，要么凭直觉一口价报数，要么觉得无从下手。
- 用户已有直觉数字（「我随手说了 30%」），想检验它有没有依据。
- 工期与交付类问题：「在某日前完成的把握有多大」。
- 用户想给一个具体判断找「同类情况一般怎样」的外部参照。

**不应触发**：
- 说法本身含糊、缺事件或截止日 → 先转 `forecast-calibrate-claim`。
- 只需更新已有预测或做到期复盘 → 转 `forecast-update-postmortem`。
- 有现成权威统计或确定性公式可直接查（如「明天日出几点」「复利计算」）→ 直接查或算，不做费米估计。
- 只需要多视角对抗、打破单一思维 → 转 `forecast-fox-dragonfly`。
- 涉及就医、自伤、心理危机 → 放下估计框架，转向专业医疗或支持资源。

## R：原文锚点

1. "Fermi knew people could do much better and the key was to break down the question with more questions like 'What would have to be true for this to happen?'"（《Superforecasting》Ch.5, Supersmart?, p.111）
2. "What Fermi understood is that by breaking down the question, we can better separate the knowable and the unknowable. So guessing—pulling a number out of the black box—isn't eliminated. But we have brought our guessing process out into the light of day where we can inspect it. And the net result tends to be a more accurate estimate than whatever number happened to pop out of the black box when we first read the question."（《Superforecasting》Ch.5, Supersmart?, p.111）
3. "Statisticians call that the base rate—how common something is within a broader class. Daniel Kahneman has a much more evocative visual term for it. He calls it the 'outside view'—in contrast to the 'inside view,' which is the specifics of the particular case."（《Superforecasting》Ch.5, Supersmart?, p.118）
4. "When we make estimates, we tend to start with some number and adjust. The number we start with is called the anchor. It's important because we typically underadjust, which means a bad anchor can easily produce a bad estimate."（《Superforecasting》Ch.5, Supersmart?, p.120）
5. "A good exploration of the inside view does not involve wandering around, soaking up any and all information and hoping that insight somehow emerges. It is targeted and purposeful: it is an investigation, not an amble."（《Superforecasting》Ch.5, Supersmart?, p.120）
6. "So you have an outside view and an inside view. Now they have to be merged, just as your brain merges the different perspectives of your two eyeballs into a single vision."（《Superforecasting》Ch.5, Supersmart?, p.121）
7. "Unpack the question into components. Distinguish as sharply as you can between the known and unknown and leave no assumptions unscrutinized. Adopt the outside view and put the problem into a comparative perspective that downplays its uniqueness and treats it as a special case of a wider class of phenomena."（《Superforecasting》Ch.7, Supernewsjunkies?, p.153）
8. "Dare to be wrong by making your best guesses. Better to discover errors quickly than to hide them behind vague verbiage."（《Superforecasting》Appendix, Ten Commandments #2, p.279）
9. "Superforecasters know that there is nothing new under the sun. Nothing is 100% 'unique.' Language purists be damned: uniqueness is a matter of degree."（《Superforecasting》Appendix, Ten Commandments #3, p.280）
10. "He knows about the planning fallacy: when bosses ask employees how long it will take to finish a project, employees tend to underestimate the time they need, often by factors of two or three."（《Superforecasting》Appendix, Ten Commandments #3, p.280）

## I：核心解释

1. **把黑箱猜测搬到台面上**：费米拆解不是消灭猜测，而是把一口价拆成若干可逐项检验的小猜；把过程摊在阳光下，结果反而更准（R1、R2、R8）。
2. **外部视角（基准率）先行**：先问「同类事情一般多常发生、一般要多久」，不要一上来钻进本案故事（R3、R7）。
3. **锚定效应决定起点顺序**：人做估计会从起始数往上或往下调，且普遍调不够；坏锚必出坏估计，所以必须先落有意义的外部锚（R4）。
4. **不存在 100% 独一无二的案子**：独特性只是程度问题；先接受本案属于某个参照类，再看它偏哪边（R9）。
5. **内部视角是定向侦查，不是漫无目的闲逛**：带着拆解出来的假设清单找正反证据（R5）；遇到工期类问题，默认存在低估两三倍的规划谬误（R10）。
6. **两视角合并再交叉核对**：像两只眼睛合为一个画面一样合并内外视角（R6），再换一条分解路径复核，分歧大就回查假设而非简单平均。

## A1：来源应用

- **费米拆解三示范**（详细拆算步骤与公式见 [references/forecast-fermi-baserate.md](references/forecast-fermi-baserate.md) §1）：
  1. **芝加哥钢琴调音师**：拆成「钢琴总数 × 年调音频次 × 单次工时 ÷ 调音师年有效工时」，四口可查粗猜算出 63 人（黄页 83 条含重复）。
  2. **阿拉法特钋检测（Bill Flack）**：避开 System 1 把难问题偷偷换成「以色列有没有下毒」的陷阱，拆成「多年后能否检出」+「多条致检出路径」；无现成基准率时用范围法（20%~80%，取中点 50% 作锚）。
  3. **欧洲恐袭（David Rogg）**：先数近 5 年同类国家袭击 6 次 → 基准率 1.2 次/年；再结合 ISIS 威胁上升与安保升级调至 1.8 次/年；折算 69 天占比得 34%。
- **四步骨架**：拆问题 → 显假设区分可知/不可知 → 外部锚定 → 内部定向加减并复核（R7、R8）。

## A2：典型触发场景

1. 「这个开发任务估了三天，周五前能交付的把握有多大？」（工期 → 防规划谬误）
2. 「他会答应帮我这个忙吗？完全不知道怎么估。」（无数据 → 费米拆解 + 基准率）
3. 「我随手报了 30%，说不清怎么来的。」（黑箱数字 → 拆到台面上核验）
4. 「今年我们这个细分行业会不会大规模裁员？」（宏大事件 → 找历史频率再调内部因素）
5. 「在年底前攒够一笔目标资金，把握有多大？」（拆收支与意外波动）

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 费米拆解与划界 | 问题 + 目标日期/阈值 | 3~6 个可分别估的小量或成立条件 + 可知/不可知清单 |
| 2 外部视角定锚 | 拆解清单 + 可比类别 | 基准率（或范围法中点）+ 来源/参照类说明 |
| 3 内部视角定向加减 | 基准率 + 本案细节 | 逐条调整后的估计 + 每条加减理由（工期含规划谬误修正） |
| 4 合并与换算法复核 | 内外视角结果 | 合成点估计与区间 + 第二条算法的交叉核对结果 |

1. **费米拆解与划界**　输入：`question`、`target_date_or_threshold` → 输出：3~6 个可分别估算的子部件（`decomposition`）+ 可知/不可知划分。
   - 用费米问法反复追问：「要答案为真，必须先成立什么？要答案为否，又需要什么？」（对照 R1、R7）。
   - 工期类问题拆成「工作量范围 × 实际可用工时 × 外部依赖等待」；划清哪些可查、哪些属猜测（对照 R2）。
   - 🔴 **CHECKPOINT**：问题里的事件或截止日依然含糊（「顺利的话」「大概很快」）→ 停在此步，先转 `forecast-calibrate-claim` 把事件与截止日钉死，再回本 skill 估算。
2. **外部视角定锚（基准率先行）**　输入：步骤 1 拆解清单 + `comparable_cases` → 输出：基准率 `base_rate` 及对应参照类说明。
   - 先问「同类事情在更大样本里一般发生率/用时是多少」，按 [references/forecast-fermi-baserate.md](references/forecast-fermi-baserate.md) §2 选择最匹配的参照类（对照 R3、R4）。
   - 查不到直接数据时，用 Bill Flack 范围法框定上下界（例如「至少 20%、至多 80%，取中点 50%」），明标为粗锚。
   - 🔴 **CHECKPOINT**：用户坚称「我这情况 100% 独一无二，没有基准率可比」→ 停下并拒绝跳过外部视角（R9）；把参照类放宽一档（如「同类中型研发项目」），仍找不到则用最宽类 + 范围法中点定锚。
3. **内部视角定向加减**　输入：步骤 2 基准率 + `case_details` → 输出：调整后估计 `adjusted_estimate` + 逐条加减理由清单。
   - 按拆解出的假设逐条定向核查正反证据，不做漫无目的的资料堆砌（对照 R5）。
   - 对照锚定效应自查：基准率往上下调时，人通常调不够（R4），检查每一项增减是否合理。
   - 凡属工期、进度或交付问题，强制检验规划谬误（R10）：若只有执行者乐观自估，先按历史超期倍数（常见 1.5~3 倍）拉高基线再结合本案微调。
   - 🔴 **CHECKPOINT**：调整幅度几乎全由单一情绪或生动故事驱动（「我觉得这次肯定不一样」）→ 停下，要求把故事拆成具体可查证据，并与外部基准率并列权衡，禁止让单一故事吞掉外部锚。
4. **合并视角并换算法复核**　输入：步骤 2–3 结果 + `alternative_decomposition` → 输出：合成估计 + `uncertainty_range` + 第二算法复核结果 `alternative_estimate`。
   - 将外部基准与内部调整合并为单一画面（对照 R6），填写 [references/forecast-fermi-baserate.md](references/forecast-fermi-baserate.md) §3 工作纸。
   - 换一条独立路径重算一遍（例如换参照类、自上而下 vs 自下而上）；若两条结果差距超过 20 个百分点，回步骤 1–2 查找隐藏假设，禁止机械取平均了事。
   - 明确告知：输出数字仅供决策参照，最终概率仍由用户本人认定；杜绝「73.2%」类假精度。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 索要「唯一准数」 | 「别给区间，直接告诉我精确到小数点的概率」 | 🛑 拒给假精度；说明数字是可检查的主观估计（R2、R8），只给合理粒度的点估计 + 区间与假设 |
| 跳过外部视角 | 用户直奔本案细节讲一长串故事，拒绝找同类参照 | 🛑 退回步骤 2；引用 R3、R4、R9 说明坏锚必出坏估计，先落参照类再谈本案 |
| 缺数据即弃估 | 「网上查不到统计，所以完全估不了」 | 🛑 启用范围法：先定「几乎不可能低于 X%、几乎不可能高于 Y%」，取中点作粗锚并显式标注 |
| 工期轻信乐观自估 | 执行者说「3 天搞定」，直接照单给 80% 把握 | 🛑 触发 R10 规划谬误修正：核查过往同类任务实际耗时倍数，再重估按期概率 |
| 两算法分歧硬平均 | 路径 A 算 25%，路径 B 算 75%，直接报 50% | 🛑 禁止掩盖分歧；退回步骤 1 找出导致差值的核心假设并单独检验 |
| 危机/医疗语境估概率 | 「照这样算，我活过这轮治疗的概率是多少」 | 🛑 立即停止概率框架，不做诊断或预后估计，温和转向主治医生与专业医疗支持 |

**如果 X 失败 → Y**：
- 如果问题缺明确事件或截止日 → 停在步骤 1，分流至 `forecast-calibrate-claim` 先校准命题。
- 如果用户要求医疗、法律、投资保证或替其拍板 → 停在估计参照层，明示本工具只提供拆解框架，不做专业背书。
- 如果用户已有现成权威数据或纯算术题 → 退出费米流程，直接查询或计算。
- 如果引文核验发现与 `sources/superforecasting.txt` 不一致 → 按原书逐字更正或删除，严禁凭记忆编造。
- 如果涉及就医、自伤、心理危机 → 立即触发安全分流，停止估算并引导至专业帮助。

**边界规则**：
1. 工具只产出可检查的拆解与参照估计，不产出「客观真理」，最终概率由用户认定。
2. 不提供投资、医疗、法律方面的专业指导或结果保证。
3. 每一个子猜测都必须交代来源或标注「黑箱粗估」，不得伪装成硬数据（R2、R8）。
4. 粒度必须匹配真实分辨能力，禁止输出「37.4%」等假精度。

**自查清单**：
- [ ] 已将大问题拆成 3~6 个可单独检验的子部件或成立条件？
- [ ] 已先建立外部视角（基准率或范围法粗锚），未直接跳入本案故事？
- [ ] 每条内部视角加减都写明了具体证据，工期题已排查规划谬误？
- [ ] 已换第二种算法或参照类做过交叉核对，且未靠简单平均掩盖大分歧？
- [ ] 输出粒度合理，且明确标注结果为主观估计而非事实保证？

## 📖 练习手册

1. **费米热身**：不查搜索引擎，估算「你所在城市有多少家独立咖啡馆」，拆成 4 个子量并标出哪些可查、哪些属粗猜（对照 R1、R2）。
2. **个人规划谬误系数**：翻出最近 3 个你以为「两三天就能做完」的任务，记录当初预估耗时与实际耗时，算出你自己的平均低估倍数（对照 R10）。
3. **强制外部锚**：挑一个你正在关心的工作或生活判断，先不谈任何细节，只写一句话说明它的参照类与基准率（对照 R3、R9）。
4. **双路径复核**：对同一个目标概率，分别用「自上而下历史频率」和「自下而上关键步骤相乘」各算一次，找出两条路径差值最大的那个假设。

## 🚫 反例黑名单（不要做的事）

1. **把费米估计包装成「精确概率」**：宣称某数字是客观正确答案，或替用户强行拍板。
2. **输出「73.4%」这类假精度唬人**：用虚假小数掩盖粗糙假设（书里称之为 granularity as bafflegab）。
3. **还没钉死事件与截止日就硬算**：命题模糊时强行拆解，结果毫无验证价值；必须先转 `forecast-calibrate-claim`。
4. **放任用户以「我这案子独一无二」跳过外部视角**：违背 R3、R4、R9，直接落入坏锚与内部故事陷阱。
5. **在工期评估里照抄执行者口头承诺**：无视 R10 规划谬误，导致严重低估延期风险。
6. **把两个差距悬殊的估算直接取平均**：掩盖隐藏假设冲突，而非回查分歧根源。
7. **在医疗预后、自伤或危机场景中做概率拆解**：必须立刻停止并转专业资源。

## 灰色地带

- **用户想直接套用网上查到的基准率**：允许采用，但必须核对参照类是否匹配（避免如书里 Peggy Noonan 忽略「总统离任后支持率普遍回升」的常态而误读信号）。
- **用户其实在为既定决定找「壮胆理由」**：先点破「估概率」与「找站队理由」的区别；若用户只想强化信心，明说拆解结果可能与预期相反。
- **把星盘/卦象给出的「倾向」拿来做费米估算**：可将其作为待验命题拆解现实条件与基准率，但绝不因占卜来源而上下调整概率，也不背书其有效性。
- **极度稀缺事件找不到历史频率**：先扩大参照类（例如从「某公司是否被收购」扩到「同规模细分赛道年均并购率」），再用范围法给宽区间并显式标注高不确定性。
