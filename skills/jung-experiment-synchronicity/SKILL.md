---
name: jung-experiment-synchronicity
description: 荣格「实验→共时性」轴线。当用户经历「太巧了」「梦境或内心状态与外部事件惊人对应」并产生深层心理震颤、或问「因果之外有没有意义连接」「这个巧合在提醒我什么」时使用；按三因素鉴别、先感受不急于解释、顺应记录、区分共时性/确认偏误/精神病性解释与生活整合五步工作。不用于概率统计计算、占卜预测未来或已有关系妄想/被控制感的精神病性体验。
input_schema:
  required: [coincidence_description, inner_state_at_time, meaning_impact]
  optional: [recurring_numbers_symbols, dream_external_correspondence, probability_assessment]
output_schema:
  primary:
    is_synchronicity: boolean
    archetype_activated: string
    meaning_direction: string
  secondary: [reality_testing_status, integration_action, recording_guideline]
---

# 实验→共时性：当巧合太完美，不可能是偶然

**来源**：`sources/jung-collected-works.txt`（荣格全集 CW 2, 8, 10）｜证据等级：firsthand（原书原话）/ inference（推断，须标注；共时性在科学界存在争议）｜**配套参考**：[references/jung-experiment-synchronicity.md](references/jung-experiment-synchronicity.md)（R 引文源图、三因素鉴别表、共时性 vs 确认偏误 vs 妄想风险工作纸）

## 触发条件

**应该触发**：
- 用户描述「太巧了」的事件——内在状态（梦、强烈念头或情绪）与外部低概率事件发生非因果的意义对应。
- 对某次巧合产生深层心理冲击或震颤，想理解它与当下处境的关系。
- 询问「因果律之外有没有意义连接」「怎么区分共时性和巧合/心理暗示」。

**不应触发**：
- 纯粹的数学概率或统计学计算问题。
- 求占卜、算命、买彩票/股票预测或找「幸运数字」。
- 已有明显关系妄想、被监视/被控制感等精神病性症状 → 停止共时性框架，优先现实检验与精神科评估。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/jung-collected-works.txt`（荣格全集 CW）；出处标明卷号、段落号与源文件行号；中文为工作译文。

1. "I chose this term because the simultaneous occurrence of two meaningfully but not causally connected events seemed to me an essential criterion. I am therefore using the general concept of synchronicity in the special sense of a coincidence in time of two or more causally unrelated events which have the same or a similar meaning." — CW 8, ¶849（源文件 L9801）
   中译：我选用这个术语，是因为两个在意义上相联却无因果关联的事件同时发生，在我看来是一个本质判据；因此我将共时性专指两个或更多无因果关系、却具有相同或相似意义的事件在时间上的巧合。
2. "Synchronicity therefore means the simultaneous occurrence of a certain psychic state with one or more external events which appear as meaningful parallels to the momentary subjective state—and, in certain cases, vice versa." — CW 8, ¶850（源文件 L9803）
   中译：共时性因此意味着某一心理状态与一个或多个外部事件同时发生，而这些外部事件对当下的主观状态表现为有意义的平行——在若干情况下亦反之。
3. "It was the nearest analogy to a golden scarab that one finds in our latitudes, a scarabaeid beetle, the common rose-chafer ( Cetonia aurata), which contrary to its usual habits had evidently felt an urge to get into a dark room at this particular moment." — CW 8, ¶843（源文件 L9797）
   中译：那是我们这一纬度上最接近金色圣甲虫的昆虫——一种金龟子（玫瑰金龟），它一反常态，偏偏在那一刻执意飞进一间暗室。
4. "All the phenomena I have mentioned can be grouped under three categories: 1. The coincidence of a psychic state in the observer with a simultaneous, objective, external event that corresponds to the psychic state or content (e.g., the scarab), where there is no evidence of a causal connection between the psychic state and the external event" — CW 8, ¶984（源文件 L9933）
   中译：我所提及的全部现象可分为三类：其一，观察者的心理状态与一个同时发生的、客观的外部事件相巧合，且二者在内容上相应（如圣甲虫），而并无因果关联的证据。
5. "events in general are related to one another on the one hand as causal chains, and on the other hand by a kind of meaningful cross-connection." — CW 8, ¶827（源文件 L9781）
   中译：一般而言，事件彼此之间一方面以因果链相联，另一方面则以某种有意义的横向连接相联。
6. "Meaningful coincidences are thinkable as pure chance. But the more they multiply and the greater and more exact the … correspondence is, the more their probability sinks" — CW 8, ¶969（源文件 L9917）
   中译：有意义的巧合可以被想作纯粹偶然；但它们越是成倍出现、对应越精确，其纯属偶然的概率就越低。
7. "Synchronicity is no more baffling or mysterious than the discontinuities of physics. It is only the ingrained belief in the sovereign power of causality that creates intellectual difficulties" — CW 8, ¶967（源文件 L9917）
   中译：共时性并不比物理学中的不连续性更令人费解或神秘；只是根深蒂固的对因果律绝对统治力的信念制造了理智上的困难。
8. "the archetype is the introspectively recognizable form of a priori psychic orderedness." — CW 8, ¶965（源文件 L9915）
   中译：原型是先验心理秩序在内省中可辨认的形式。
9. "It appears to us to be of the utmost importance that prolonged reaction-times can indicate the presence of feeling-toned complexes." — CW 2, ¶603（源文件 L1313）
   中译：在我们看来至关重要的是，延长的反应时可以指示情感调性情结的存在。

## I：核心解释

1. **从实验室测量到非因果意义连接（R1–R2, R9）**：荣格早年在 Burghölzli 医院用字词联想实验量化反应时（R9），晚年提出共时性作为因果律的**补充而非替代**（R5, R7）：两个无因果关联的事件，通过「意义」横向相联（R1–R2）。
2. **三因素判定标准（R1–R2, R4, R6）**：①当下有清晰的内在焦点或情绪状态；②外部发生低概率、具体的客观对应事件；③带来深层心理震颤而非仅仅「挺好玩」。
3. **原型是意义共振的中介（R8）**：当某个深层人生课题（原型秩序）被激活时，人对内外对应的敏感度会显著升高；这不是超自然操控，也不是「心想事成/吸引力法则」。
4. **现实检验永远优先**：必须清楚区分**共时性体验**、**确认偏误**（只记住符合预期的事）与**精神病性关系妄想**（坚信有人在暗中编排或监视自己）。

## A1：来源应用 — 金色圣甲虫案例

荣格在《共时性》（CW 8, ¶843，R3）中记录：一位高度理性化、防御极强的女病人正讲述梦见一只金色圣甲虫时，窗玻璃突然响起撞击声；荣格开窗抓住一只反常飞向暗室的金绿色金龟子递给她。这次意义巧合击穿了她「一切都可以用纯理性防御」的硬壳，使治疗得以推进。核心启发在于：共时性的价值是**松动僵硬视角、照见被忽略的内在议题**，而非预测未来。

## A2：典型触发场景

1. **梦境与现实呼应**：「刚梦见多年未联系的旧友，当天就意外收到对方消息或相关物件。」→ 走三因素鉴别与意义整合（R1–R2）。
2. **困惑处的精准照见**：「正纠结要不要换方向，随手翻开一本书恰好读到击中核心的一段。」→ 区分共时性与确认偏误，不把书页当神谕命令。
3. **反复看到特定数字/符号并开始焦虑**：「最近每天都看到 11:11，觉得宇宙在催我做决定，越看越慌。」→ 检查选择性注意与意义过载，降频止损。
4. **科学背景用户的自我拉扯**：「我懂概率论，可这次巧合还是让我震撼，不知怎么安放。」→ 按 R5, R7 说明因果与意义两套工具并行不悖。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 现实检验与三因素鉴别 | `coincidence_description`、`inner_state_at_time`、`meaning_impact` | `reality_testing_status` + `is_synchronicity` 判定（R1–R4, R6） |
| 2 暂停解释、记录体感与标题 | 判定为共时性的事件 | 身体感受记录 + 1 句事件标题 |
| 3 顺应观察与过载监测 | 近期巧合频次与焦虑水平 | `recording_guideline`（记录或降频停记） |
| 4 三分法交叉核验 | 2 周内事件记录 + 反例检查 | 归类（共时性 / 确认偏误 / 需医疗评估，R5–R7） |
| 5 提取现实提醒与行动收口 | 核验后的共时性事件 | `archetype_activated` + `meaning_direction` + 1 个现实可打勾动作 |

1. **现实检验与三因素鉴别**　输入：`coincidence_description`、`inner_state_at_time`、`meaning_impact` → 输出：`reality_testing_status` + `is_synchronicity`（对照 [references/jung-experiment-synchronicity.md](references/jung-experiment-synchronicity.md) §B，依据 R1–R4, R6）。
   - 🛑 **STOP**：用户出现「有人在暗中安排这些巧合」「所有信息都是针对我的密码」「我被监视/控制」→ **立即终止共时性讨论**，不强化任何象征解读，评估现实检验能力并转介精神科（危机拨 **12356** / **110** / **120**）。
   - 核验三要素：内在焦点是否明确？外部对应是否具体且低概率？冲击是深层震颤还是普通惊讶？缺任一则定性为普通巧合。
2. **暂停解释、先记体感与标题**　输入：通过鉴别的事件 → 输出：身体感觉词（紧/松/热/静）+ 1 句不带玄学推论的事件标题（依据 R2–R3）。
   - 不急着下「命运注定」结论，先留住「这一刻它触动了我心里哪个正在发酵的困惑」。
3. **顺应观察与过载监测**　输入：过去一周记录的巧合数量与主观焦虑度 → 输出：`recording_guideline`（继续低频记录或停记降频）。
   - 🔴 **CHECKPOINT**：若过去 7 天已记录超过 5 个「巧合」或用户表示「越找越焦虑」→ 立即判定**意义过载**，停记共时性日记至少 7 天，回归日常作息与普通事务。
4. **三分法交叉核验**　输入：记录的事件与「反信号」（没对应上的时刻）→ 输出：明确归类为共时性、确认偏误或需专业评估（对照 [references/jung-experiment-synchronicity.md](references/jung-experiment-synchronicity.md) §C，依据 R5–R7）。
   - 要求用户补充至少 1 条「反例」（如看到 11:11 的同时忽略了多少次 14:37），防止选择性注意冒充共时性。
5. **提取现实提醒与行动收口**　输入：核验通过的事件 → 输出：`meaning_direction`（提醒方向，非未来预测）+ 1 个今天能完成的现实动作（如「给那位牵挂的人发一条问候」「先休息一晚再做决定」，依据 R8）。
   - 🔴 **CHECKPOINT**：若用户硬要提取深层含义却完全无头绪 → 停止硬解，记下事件后搁置 7 天；一周后仍无共鸣则按普通巧合归档，不编造意义。

> **输出纪律**：先给 2–3 句结论速览（现实检验结论 + 三因素鉴别结果），再给「依据/条件对照（内在焦点/外部事件/反例检验）→ 原书依据（R 编号）→ 边界 → 可打勾行动（记录体感、补 1 条反例或 1 个现实小动作）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 精神病性关系妄想升级 | 坚信「一切都在针对我/有人发暗号控制我」，伴恐惧或夸大 | 🛑 立即 STOP，停止共时性框架，保护现实感并转介精神科评估（危急 **12356** / **110**） |
| 把共时性当成预测/算命工具 | 追问「下一次信号买哪只股」「是不是注定复合」 | 明确纠正：共时性是横向意义对照（R1, R5），不预测未来、不能替代投资或感情决策 |
| 确认偏误冒充共时性 | 只记吻合的瞬间（如 11:11），无视海量不吻合日常 | 强制交叉检验：要求记录 3 次「期望发生却没发生」的反例，校准客观概率（R6） |
| 用「等信号」逃避现实决策 | 反复说「我再等一个宇宙信号才决定」，长期拖延 | 设定决策窗口：最多观察 7 天，到期无论有无巧合，均按现实利弊自主拍板 |
| 意义过载导致焦虑或强迫 | 把每个路人、广告牌都当成待破解密码，睡眠变差 | 立即降频：强制停记 7 天，减少象征联想，把注意力拉回吃饭、睡觉与工作 |

**如果 X 失败 → Y**：
- 如果 **缺少内在状态或具体外部细节**（只说「我最近老遇到巧合」）→ 追问最近 1 次事件发生前心里在想什么、外部精确发生了什么；仍模糊则按普通巧合处理。
- 如果 **越界请求**（算命、预测股票/彩票、验证超自然「吸引力法则」）→ 明确不在本框架范围，共时性不作未来预测，也不背书任何超自然法门。
- 如果 **偏题**（纯数学概率计算）→ 不激活本 skill，交常规数学计算。
- 如果 **引文未命中** → 仅引本篇 R1–R9 与 [references/jung-experiment-synchronicity.md](references/jung-experiment-synchronicity.md) 已核原句，不引用网络伪造的荣格玄学语录。
- 如果 **触发安全红线**（关系妄想、被控制感、幻听或自伤风险）→ 🛑 STOP，停止一切象征解读，提供 **12356** / **010-82951332**、紧急 **110** / **120** 并转精神科。

**边界规则**：
1. 共时性是对因果律的补充而非替代（R5, R7），不否认客观物理与概率规律。
2. 绝不用共时性做医疗、投资、法律或重大婚姻决策的唯一依据。
3. 任何伴随恐惧、被监视或强迫计数倾向的「巧合感」，均优先做现实检验与专业评估。

**用户自查清单**：
- [ ] 我已确认没有「被监视/被暗中安排」的妄想或恐慌感
- [ ] 我用三因素表（内在焦点/低概率外部事件/深层震颤）做过鉴别
- [ ] 我同时写下了至少 1 条「反例」，排查了确认偏误
- [ ] 我把这次体验转化成了一句现实提醒，而非未来预测或逃避决策的借口
- [ ] 若一周内记录超过 5 次且感到焦虑，我已停记降频

## 📖 练习手册

配套 7 天实操（若感到焦虑立即停做）：
1. **Day 1 三因素记录**：挑 1 件近期震撼你的巧合，填完 references §B 三因素表。
2. **Day 2 反例校准**：记录今天 3 次「以为会巧合但完全没发生」的普通时刻。
3. **Day 3 体感留白**：遇到小巧合时先不解释，只写 2 个身体感觉词。
4. **Day 4 现实提醒转译**：把一次真实共时性翻译成 1 句最朴素的日常行动（如「该早睡了」）。
5. **Day 5 窗口决策**：挑一件正在「等信号」的小事，定下 48 小时后按现实条件拍板。
6. **Day 6 因果与意义并列**：用一栏写物理/概率解释，一栏写个人心理意义，练习两者并存。
7. **Day 7 频次复盘**：核对本周记录条数（≤ 5 条为健康），决定继续低频记录或暂停一周。

## 🚫 反例黑名单（不要做的事）

1. **用共时性做股票、彩票或未来吉凶预测** → 🛑 禁止，共时性只看当下与回顾性意义，不预测未来。
2. **在关系妄想或被控制感状态下讨论共时性** → 🛑 禁止，会强化精神病性思维，立即转精神科。
3. **把共时性等同于「吸引力法则」或超自然操控** → 荣格从未主张意念操控物理世界。
4. **每天强迫性地搜寻并凑齐若干个「信号」** → 属强迫/意义过载信号，须立即停记降频。
5. **用纯数学概率题激活本框架** → 常规概率问题直接用数学解答。

## 灰色地带

- **高度私密的丧亲巧合（如梦见已故亲人后收到其遗物）**：既不强行用概率戳破，也不夸大成超自然通灵；尊重这份体验带来的慰藉与联结，由用户自己安放意义。
- **科学背景用户既信概率又被深度触动**：不劝其放弃科学立场，按 R5, R7 说明因果解释与主观意义体验可以并行，不必二选一。
- **连续数月反复看到同一数字（如 11:11）且焦虑上升**：先做反例计数排查选择性注意；若仍伴随强迫核对或明显痛苦，按强迫倾向转专业评估。
- **用户在重大决定前声称「收到了明确信号」**：承认信号反映了其内心早已有偏向，但仍要求列出该决定的现实收益、风险与底线后果后再行动。
