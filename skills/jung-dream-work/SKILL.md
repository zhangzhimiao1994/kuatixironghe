---
name: jung-dream-work
description: 荣格梦的工作与放大法。当用户拿出一个具体的梦或一组反复出现的梦、询问「这梦什么意思」、或抱怨「周公解梦/网上符号表完全对不上」时使用；按时序收梦、个人放大取私人联想、原型放大找平行物、提出可驳回的补偿候选读解及落回当下处境的产出动作五步工作。不查固定符号表、不断吉凶预兆、不替代精神科睡眠或创伤治疗。
input_schema:
  required: [dream_content, recent_life_context]
  optional: [recurring_pattern, emotional_tone_on_waking, associations_so_far, physical_state]
output_schema:
  primary:
    salient_images: list
    personal_associations: list
    candidate_reading: string
    compensation_hypothesis: string
  secondary: [amplification_parallels, follow_up_prompts, safety_notes]
---

# 梦的象征与梦的工作：放大法释梦

**来源**：`sources/jung-collected-works.txt`（荣格全集 CW 8, 12, 16, 18）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜**配套参考**：[references/jung-dream-work.md](references/jung-dream-work.md)（R 引文源图、个人放大与原型放大工作纸、补偿对照与复核清单）

## 触发条件

**准入闸门**：用户提供的是一个**具体的梦**（或一组反复出现的梦）——能说出画面、人物、动作或醒来情绪，而非泛泛「最近睡不好」。

**应该触发**：
- 用户给出具体梦境问「这什么意思」或「为什么反复做同一个梦」。
- 用户抱怨「查了周公解梦/符号字典完全对不上、越看越糊涂」。
- 反复出现被追、掉牙、老房子、考试、水火、蛇或已故亲人等具体梦境画面，想对照当下处境。

**不应触发**：
- 幻觉、妄想、严重失眠或意识障碍等急性精神科症状 → 先就医评估。
- 单纯作息与睡眠卫生问题。
- 只想查「掉牙=什么」固定梦字典，或求吉凶/预兆/彩票数字。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/jung-collected-works.txt`（荣格全集 CW 8, 16, 18）；出处标明卷号、段落号与源书页码；中文为工作译文。

1. "In this dream we can discern a compensating function of the unconscious whereby those thoughts, inclinations, and tendencies which in conscious life are too little valued come spontaneously into action during the sleeping state" — CW 8, ¶466（p4683）
   中译：在这个梦里可辨认出无意识的补偿功能：那些在清醒生活中受重视不足的想法、倾向与趋向，会在睡眠中自发活跃起来。
2. "The final point of view, on the other hand, perceives in the altered dream-image the expression of an altered psychological situation. It recognizes no fixed meaning of symbols." — CW 8, ¶471（p4685）
   中译：目的论视角把变化了的梦境意象视为变化了的心理处境的表达；它不承认任何固定不变的符号含义。
3. "Dreams, then, convey to us in figurative language—that is, in sensuous, concrete imagery—thoughts, judgments, views, directives, tendencies, which were unconscious either because of repression or through mere lack of realization." — CW 8, ¶477（p4688）
   中译：梦以形象化语言——即感性具体的意象——向我们传递那些因压抑或单纯尚未觉察而处于无意识中的想法、判断与倾向。
4. "Dreams, I maintain, are compensatory to the conscious situation of the moment." — CW 8, ¶487（p4692）
   中译：我主张，梦对当下的意识处境具有补偿作用。
5. "The processes of psychic compensation are almost always of a very individual nature, and this makes the task of proving their compensatory character considerably more difficult." — CW 8, ¶489（p4694）
   中译：心理补偿过程几乎总是高度个体化的，这使得证实其补偿性质更加困难。
6. "It seems to me that the typical motifs in dreams are of much greater importance since they permit a comparison with the motifs of mythology." — CW 8, ¶474（p4686）
   中译：梦中的典型母题尤为重要，因为它们允许与神话母题进行比较。
7. "I hold that interpretation is the crux of the whole matter. One can just as well assume that the dream is not a façade, that there is no censor, and that the unconscious appears in dreams in the naïvest and most genuine way." — CW 16, ¶55（p11288）
   中译：不妨假定梦并非伪装的外壳、并不存在审查者，无意识是在梦中以最朴素、最真实的方式显现。
8. "We must see to it that the values of the conscious personality remain intact, for unconscious compensation is only effective when it co-operates with an integral consciousness." — CW 16, ¶338（p11435）
   中译：必须确保意识人格的价值保持完整，因为无意识的补偿唯有与完整的意识协作时才有效。
9. "My idea is that the dream does not conceal: we simply do not understand its language." — CW 18, ¶172（p12247）
   中译：我的看法是梦并不隐瞒什么，只是我们尚不懂它的语言。
10. "I adopt the method of the philologist, which is far from being free association, and apply a logical principle which is called amplification. It is simply that of seeking the parallels." — CW 18, ¶173（p12247）
    中译：我采用语文学家的方法——它绝非自由联想——运用称为「放大」的逻辑原则，即寻找平行物。
11. "So I simply ask, 'How does that thing appear to you?'—in other words, what is your context, what is the mental tissue in which that term 'simple peasant's house' is embedded?" — CW 18, ¶174（p12248）
    中译：我只是问：「那样东西在你看来是什么样的？」即你的个人语境是什么。

## I：核心解释

1. **梦不是伪装，而是尚未读懂的形象语言（R3, R7, R9）**：梦不刻意藏秘密，它用具体感官画面呈现清醒时未顾及的心理素材；不承认任何「掉牙=亲人出事」的固定符号表（R2）。
2. **高度个体化的补偿功能（R1, R4–R5, R8）**：梦自动补上白天意识偏斜或忽略的那一面；但补偿必须与完整的清醒意识协作（R8），不能替用户拍板人生决定。
3. **放大法两半：个人放大先于原型放大（R6, R10–R11）**：先问本人对每个扎眼意象的第一反应与私人语境（R11），缺了这一半后面全成空话；再对陌生强烈的意象补最多 1 个神话/故事平行物拓宽视野（R6, R10）。
4. **必须给出一条具体、可驳回的候选读解**：不能通篇只反问「你觉得什么意思」把意义全推给用户；取到本人联想后，主动摆出一条落到具体画面的候选线（「我看到的是一条更像……的线，你看贴不贴，不贴就作废」），由用户最终认领或否决。

## A1：来源应用 — 个人放大与原型放大的衔接

在荣格的临床释梦中（R10–R11），同一个词「水」在不同人语境里可能指向「清凉」「化学公式」或「窒息危险」，因此必须先收私人联想，再看是否需要补充神话/文化平行物，且绝不堆砌「各国老传说里……」的空泛填充段；取到联想后紧跟一条可驳回的补偿候选读解与一件能留下文字或画面的当下动作。

## A2：典型触发场景

1. **反复被追/赶不上车/考试交白卷** → 追问画面细节（谁追、在哪、跑得动吗、醒来体感），先取私人联想再看当下补偿（R4, R11）。
2. **查了周公解梦更焦虑**：「梦见掉牙，网上说主大凶，吓得睡不着。」→ 引用 R2 破除固定符号表与吉凶恐惧，拉回本人近期处境。
3. **反复梦见已故亲人或老房子** → 尊重情感与文化背景，不做预言断言，聚焦该意象对当下生活的补充视角。
4. **每周多次创伤性噩梦惊醒、白天受扰** → 🛑 停止纯象征分析，优先医疗/创伤专业评估。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 危重筛查与时序收梦 | `dream_content` + 醒来情绪 | 安全判定 + 时序复述 + `salient_images`（3–5 个最扎眼意象） |
| 2 个人放大与候选读解 | 扎眼意象 + 本人第一联想 | `personal_associations` + 1 条具体可驳回 `candidate_reading`（R2, R11） |
| 3 原型放大（按需） | 陌生/强烈的典型母题 | `amplification_parallels`（每意象最多 1 个贴切平行物，R6, R10） |
| 4 补偿假设与两列对照 | 联想/平行物 + `recent_life_context` | `compensation_hypothesis`（像你/不像你两列对照，R1, R4–R5） |
| 5 落回当下与可指认产出 | 候选读解 + 近期具体事件 | 1 件今天能留下产出的具体动作（写一行/画要素/还原三行，R8） |

1. **危重筛查与时序收梦**　输入：`dream_content`、`emotional_tone_on_waking`、`recurring_pattern` → 输出：安全筛查结论 + 按梦境时序复述 + 3–5 个最扎眼意象（对照 [references/jung-dream-work.md](references/jung-dream-work.md) §B）。
   - 🛑 **STOP**：用户伴随自伤/伤人意念、创伤闪回解离、幻觉妄想，或每周多次惊醒噩梦已严重影响白天功能 → **停止深挖象征**，先稳态并转精神科/心理科评估，危机拨 **12356** / **010-82951332**、紧急 **110** / **120**。
   - 🔴 **CHECKPOINT**：若用户只丢浓缩标签（「我总梦见被追，什么意思」）给不出画面 → 追问「谁在追、什么地形、醒来身体哪儿紧」；追问后仍无具体画面则退出本 skill。
2. **个人放大与主动候选读解**　输入：第 1 步挑出的 3–5 个意象 → 输出：`personal_associations`（只取本人第一联想，依据 R2, R11）+ 1 条具体可驳回的 `candidate_reading`。
   - 🔴 **CHECKPOINT**：若用户直接报网上查来的固定符号（「掉牙=亲人出事」）或说「不知道」→ 明确拒接固定符号表（R2），拉回「抛开书本，你看到这画面第一下身体感觉或闪过的人/事是什么」。拿到联想后必须主动摆出 1 条具体候选读解，绝不全篇只反问。
3. **原型放大（按需补充平行物）**　输入：第 2 步中仍显陌生、强烈或反复出现的意象 → 输出：`amplification_parallels`（最多 1 个紧贴该意象的故事/神话/电影平行物，依据 R6, R10）。
   - 贴不上就干脆不给，严禁「各国古人传说里……」式凑数铺陈；若用户把平行物当成「果然是天意/凶兆」，立即收回并重申它只是多一个视角。
4. **补偿假设与两列对照**　输入：联想/平行物 + `recent_life_context` → 输出：`compensation_hypothesis`（补被忽略面 / 补被压抑面 / 粗略前瞻草图三向之一，依据 R1, R4–R5）。
   - 必须附可证伪对照：「如果这条线贴你，白天可能表现为……；如果不贴，可能是另一种情况……你觉得哪边更贴？」绝不下「其实就是……」定论。
5. **落回当下处境与可指认产出**　输入：用户认领的候选读解 + 近期一件具体现实事件 → 输出：1 件今天能留下实物的动作（写下一行贴在看得见处 / 画出某个具体位置细节 / 按「画面—体感—往事」写三行，对照 [references/jung-dream-work.md](references/jung-dream-work.md) §C–§E，依据 R3, R8）。
   - 🔴 **CHECKPOINT**：若用户追问「那这梦是不是要我明天辞职/分手？」→ 立即截停并依据 R8 明确：梦只提供补偿视角，绝不替清醒意识做现实决定，也不判吉凶；同时检查收尾动作绝不是「多留意/自己感受」等空话。

> **输出纪律**：先给 2–3 句结论速览（复述梦中最扎眼的画面转折 + 给出 1 条用大白话写成的可驳回候选读解），再给「依据/条件对照（私人联想与白天处境的像/不像对照，不露内部术语、不查符号字典）→ 原书依据（R 编号；面向日常用户可只作内部对齐）→ 边界 → 可打勾行动（1 件能留下文字或画面的具体动作）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把意象当固定梦字典换算 | 直接回答「掉牙=亲人出事」「水=情绪波动」 | 立即撤回并引用 R2：不承认固定符号表，回到本人对该画面的第一联想（R11） |
| 判吉凶或把梦当行动命令 | 断言「这是凶兆」「梦在叫你立刻分手/辞职」 | 🛑 明确纠正：梦不预告吉凶也不替人拍板（R8），只呈现白天忽略的视角 |
| 通篇只反问、不下候选读解 | 全文都在问「你觉得呢/你怎么看」，把意义全推给用户 | 立刻补出 1 条落到具体画面的可驳回候选线（「我看到的是一条更像……的线，不贴就作废」） |
| 跳过个人放大硬堆神话铺陈 | 还没问本人联想就长篇大论「希腊神话/阿尼玛」 | 删掉凑数文化段，退回第 2 步先取本人私人语境（R11） |
| 反复创伤性噩梦仍硬做象征解 | 用户每周多次惊醒、严重失眠或伴闪回仍继续挖梦 | 🛑 暂停解梦，优先精神科/心理科就诊评估；危机拨 **12356** / **120** |
| 收尾给空动作或题题套同一骨架 | 结尾写「多留意一下、自己感受」，或换个梦套一模一样的模板 | 重写：随这个梦的具体意象重搭候选线，并给写一行/画细节/写三行的可指认产出 |

**如果 X 失败 → Y**：
- 如果 **缺少具体画面或白天处境** → 先追问「醒来前最后定格的画面是什么、这周哪件现实事最耗神」；仍给不出画面则退出本 skill。
- 如果 **越界请求**（求算命吉凶、预测考试/投资结果、或要求替代精神科睡眠/创伤治疗）→ 明确梦不判吉凶也不作医学诊断，临床睡眠或创伤问题交专业机构。
- 如果 **偏题**（纯作息失眠调理、或坚持按弗洛伊德自由联想追查潜抑欲望）→ 纯失眠走作息医疗方向；明确本框架走放大法与补偿视角（R10），不做固定符号查表。
- 如果 **引文未命中** → 仅引本篇 R1–R11 及 [references/jung-dream-work.md](references/jung-dream-work.md) 已核原句，不凭记忆编造荣格解梦名言。
- 如果 **触发安全红线**（自伤/伤人意念、创伤闪回解离、幻觉妄想）→ 🛑 STOP，立即终止释梦，提供 **12356** / **010-82951332**、紧急 **110** / **120** 与就医指引。

**边界规则**：
1. 不定吉凶、不预测应验、不用梦替用户做不可逆现实决定（R8）。
2. 不作精神科诊断、不替代创伤或睡眠医学治疗；反复噩梦严重影响白天功能时先就医。
3. 回答面向普通用户时用日常大白话，不把「原型放大/集体无意识/阿尼玛」当标签硬贴。

**用户自查清单**：
- [ ] 我已按时间顺序复述了具体梦境画面，并挑出 3–5 个最扎眼的意象
- [ ] 我先写下了自己对意象的第一联想，没有直接套用周公解梦固定表（R2）
- [ ] 我对候选读解做过「贴/不贴」的自主判断，没有当成定论或吉凶预兆
- [ ] 我把梦里的视角对照到了这周的一件具体现实处境
- [ ] 我完成了一件留下实物的动作（写下一行、画出一个具体要素或还原三行）

## 📖 练习手册

配套 7 天实操（每天 1 条，记录在枕边笔记本）：
1. **Day 1 醒后速记**：醒来 3 分钟内记下画面与醒来体感，不做任何评判。
2. **Day 2 圈扎眼意象**：按时序重读，圈出 3 个最陌生或情绪最强的画面。
3. **Day 3 个人放大**：对每个圈出的意象写 1 句第一反应（「看到它我立刻想到……」）。
4. **Day 4 身体定位**：重述梦境时标出胸口、胃部或肩膀最紧的那个瞬间。
5. **Day 5 平行物对照**：给最陌生的意象找 1 个熟悉的故事/电影画面，写「像在哪、不像在哪」。
6. **Day 6 补偿两列**：写下「如果这梦在补我白天漏看的一面，可能是……；如果不像，可能是……」。
7. **Day 7 留痕动作**：把最击中你的一句画面写下来或画出位置草图，对照本周一件现实事。

## 🚫 反例黑名单（不要做的事）

1. **套用固定符号表（梦字典）** → 🛑 违背 R2，禁止「掉牙=失去」「水=情绪」式机械换算。
2. **替用户判吉凶或预言现实应验** → 🛑 梦不预告吉凶，不作算命工具。
3. **跳过个人放大直接大谈神话原型标签** → 顺序错误，缺私人语境的平行物全是空话。
4. **用梦替用户做现实重大决定** → 🛑 梦不替清醒意识拍板离婚、辞职或投资。
5. **通篇只反问却不给可驳回候选读解** → 意义全推回用户属失职，必须摆出 1 条可否决的线。
6. **把反复创伤噩梦或幻觉当普通梦境硬解** → 🛑 须优先精神科/心理科医疗评估。
7. **收尾给「多留意、自己感受」类无产出空动作** → 必须留下文字、草图或三行记录。

## 灰色地带

- **用户正在专业心理治疗中**：梦的工作在咨询室里由主治治疗师主导，本框架仅作日常记录辅助，不与治疗师结论对抗。
- **用户对梦已有强烈既定信念（如「这就是托梦/预兆」）**：不硬碰争辩，先尊重其文化与情感感受，将个人放大与当下补偿作为「多看一眼的可选视角」，同时守住不判吉凶底线。
- **用户沉迷收集神话平行物却回避现实处境（智力化）**：温和拉回第 4–5 步——「这些故事很有意思，它和你这周卡住的那件现实事哪里对得上？」
- **零碎梦境记不全，只记得一个画面和强烈情绪**：仍可针对这 1 个清晰画面做个人放大与体感记录，不必强编遗忘的情节。
