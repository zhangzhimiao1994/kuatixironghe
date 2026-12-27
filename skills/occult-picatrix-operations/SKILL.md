---
name: occult-picatrix-operations
description: 当用户显式点名 Picatrix（《Picatrix》）、占星魔法、行星护符、魔法方阵、阿格里帕/Agrippa、Three Books of Occult Philosophy 或西方秘学，并问到 Picatrix 的魔法操作、仪式、混合物、熏香、献祭与操作条件（Book I ch.2、Book II ch.7、Book III ch.3/5、Book IV ch.2）时使用；输出卷章依据、条件核对与版本边界。只泛问「魔法、仪式、占星、神秘学」不触发；不承诺效果、不给现实仪式或配方步骤、不替用户作决定。
input_schema:
  required: [user_message]
  optional: [question, time_and_place, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Picatrix·魔法操作、仪式与混合物

**范围**：`sources/picatrix.txt` 的 Book I Chapter 2、Book II Chapter 7、Book III Chapters 3/5、Book IV Chapter 2。只作历史文本解读与条件核对。｜全表速查与工作纸：[references/occult-picatrix-operations.md](references/occult-picatrix-operations.md)
**版本**：Picatrix 用 Source Library AI 英译 v1.0.0（未经人工审校）；R 引文均按该文本逐字回核，卷章按源文标题标注。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy、西方秘学」之一时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过，整行不显示本 skill。

**应该触发**：
- 「《Picatrix》Book III 里说操作缺一项就 nullified，具体指哪些项？」
- 「Picatrix 的混合物、墨和熏香在操作里各是什么条件？」
- 「请核对 Book IV 的月相仪式与献祭段落：原文条件和章节在哪里？」
- 「用西方秘学讲讲 Picatrix 魔法操作的条件链。」

**不应触发**：
- 只问「给我一个招财仪式」「最近运势如何」「帮我排个盘」，没有点名上述显式词 → 不激活。
- 要八字、六壬、奇门、紫微、风水等别体系结论，或要现实医疗、法律、投资、婚育、职业决定 → 不激活。
- 点名了 Picatrix 但要现实仪式执行步骤、配方替代或效果保证 → 激活后只走文本条件解读，不给执行步骤。

## R：原文锚点

说明：以下 12 条为 `sources/picatrix.txt` 的逐字英文原文（只规整换行空白），未改写拼写或标点。

1. Know that whoever makes a choice of timing has effectively created a talisman; this is an essential principle.（《Picatrix》·Book I, Chapter 2；据 Source Library AI 英译 v1.0.0）
2. For it is by the combination of these things that the talisman exists, and by their absence, the talisman is nullified.（《Picatrix》·Book II, Chapter 7；据 Source Library AI 英译 v1.0.0）
3. The planets have specific inks used for their particular operations:（《Picatrix》·Book III, Chapter 3；据 Source Library AI 英译 v1.0.0）
4. For this reason, Mercury—the Sage of planetary nature—said: “He who conforms to the nature of the planet is aided by its persistence in drawing down its powers.”（《Picatrix》·Book III, Chapter 3；据 Source Library AI 英译 v1.0.0）
5. All of these must be used, or whatever is required from the division of the desired planet whose powers one seeks to broadcast, so that the heavenly powers connect with the earthly powers through their mutual link; thus they unite and the matter is completed.（《Picatrix》·Book III, Chapter 3；据 Source Library AI 英译 v1.0.0）
6. However, if there is a deficiency or neglect in any part of this, opposition occurs and the desired objective is nullified.（《Picatrix》·Book III, Chapter 3；据 Source Library AI 英译 v1.0.0）
7. He must know that this nature possesses what we have already alluded to in terms of color, taste, and smell.（《Picatrix》·Book III, Chapter 5；据 Source Library AI 英译 v1.0.0）
8. He should then manage the exterior of the body with that color and smell by adopting that color as clothing and that smell as perfume.（《Picatrix》·Book III, Chapter 5；据 Source Library AI 英译 v1.0.0）
9. If it is not intercepted by the line of a contrary planet, its outgoing line and its arrival at the Earth will be straight, reaching it without interruption.（《Picatrix》·Book III, Chapter 5；据 Source Library AI 英译 v1.0.0）
10. Know that the Moon exerts an influence in each of these zodiac signs, and according to that influence, you should arrange specific works.（《Picatrix》·Book IV, Chapter 2；据 Source Library AI 英译 v1.0.0）
11. The invocation of the Moon may take place at the time of its fullness, its waning, or its conjunction with the Sun.（《Picatrix》·Book IV, Chapter 2；据 Source Library AI 英译 v1.0.0）
12. Then, slaughter your sacrifice and burn it while repeating what I mentioned to you. Throughout all of this, burn frankincense and mastic as incense, for you shall see a figure who will fulfill what you desire.（《Picatrix》·Book IV, Chapter 2；据 Source Library AI 英译 v1.0.0）

## I：核心解释

1. **先分清“操作”的层次**：Book I Chapter 2 把择时本身说成造 talisman（R1）；Book II Chapter 7 把 talisman 的成立归到多项条件的组合，缺项则 nullified（R2）。本 skill 讨论的是原书的条件结构，不是现代可执行流程。
2. **“混合物”不止一种媒介**：Book III Chapter 3 说各行星有专属墨（R3），并以“conforms to the nature of the planet”概括亲和原则（R4）。同章列出墨、熏香、食物、饮料、衣着、时机、工艺、呼请、献祭、刻石或 talisman 等项目，说明它们须同属所求和行星的“division”，全项配合才说 “the matter is completed”（R5）；缺一项或疏漏，原文说会出现 “opposition” 且目标 nullified（R6）。核问题时要把“缺项”放回这一串项目里，不缩成“时机对了即可”。
3. **Book III Chapter 5 的操作链**：先认识行星本性的色、味、嗅（R7）；外层以同色衣物与同气味香料相配（R8）；内层以同味食物相配（该章上下文）。天时上，该行星须在其天界标记的对位、顺行且不被相反行星的线截断；若未被截断，其线与到达地球的路径才称“直而无阻”（R9）。原文用 “spirituality” 指天界力量，引用时保留原词，不换成现代“能量”或心理暗示。
4. **Book IV Chapter 2 的献祭要按章限定**：本段先说月相在十二宫各有影响、应按宫安排工作（R10），又说月之呼请可在满月、亏月或合日时进行（R11），随后才是“宰牲、焚烧、乳香与没药”的仪式句（R12）。R12 是这一章月相仪式段的局部指示，不是全书所有操作的通用前置条件。
5. **不同章节的“说法口吻”不同**：Book III Chapter 5 在进入吸引 spirituality 的方法前，用 “according to the opinion of some who preceded us” 引出（见该章上下文）；回答时可标为“书中所载某派做法”，不把它写成作者对所有人的统一规定。Book II Chapter 7 的 R2 则是该章论证句。
6. **文本判断与现代事实分开**：R10–R12 的“看见形体并满愿”是书内叙述口吻；回答只作历史文本陈述，不承诺现实结果，也不把条件表升级为对用户处境的预测。
7. **版本边界**：R 全取自 `sources/picatrix.txt` 的 Source Library AI 英译 v1.0.0（未经人工审校），不是阿拉伯原文或人工校勘本；章节号依该文本标题。Agrippa 的仪式材料不混入本 skill 的 R；若用户要求两书并陈，另标 “Agrippa, Book/Chapter（1651 OCR，回页图核）”，两说各列。

## A1：来源应用

先把用户问题归到下面一行，再取相应 R；输出时只展开所问，不把 12 条全量铺陈。

| 用户所问 | 先取 R | 卷章 | 回答落点 |
|---|---|---|---|
| 择时为何等于造 talisman | R1 | Book I, Chapter 2 | 原书原则句；只作文本说明，不给现实择时指导 |
| 操作成立/失效的一般条件 | R2、R5、R6 | Book II, Chapter 7；Book III, Chapter 3 | “combination / all of these / deficiency or neglect → nullified”的条件链 |
| 墨、材料与行星亲和 | R3、R4 | Book III, Chapter 3 | 墨是各行星“particular operations”的专属媒介；亲和是同属一个 division 的原则 |
| 吸引 spirituality 的内外对应 | R7–R9 | Book III, Chapter 5 | 色、味、嗅 → 衣物/香料 → 食物；天时与 planetary line 条件 |
| 月相呼请与献祭 | R10–R12 | Book IV, Chapter 2 | 按该章月相仪式段解释；不推广为全书通则 |

**回答骨架**（与 `output_schema` 对齐）：
- `perspective`：先判是术语题、条件题、文本核对题，还是现实应用边界题。
- `insight`：用 1–3 条 R 给出条件链；每句带 R 编号与 Book/Chapter。
- `action`：给回查位置与一套可勾的核对项；现实应用题只列“已知/缺项/原文怎么说”。
- `condition_match`：说明哪些 R 的哪些条件已被用户材料对上。
- `missing_info`：逐项列缺；纯文本题无需向用户索取时间地点。

**现实应用题的转写**：若用户问“我该不该按这个操作来达成某事”，把问题改写成三栏——「原文条件（R/卷章）｜用户已给｜未给或超出原书」；只答条件核对与文本限定，不给执行指令、日期或结果保证。若用户要求与 Agrippa 对比，先声明本 skill 的 R 全为 Picatrix，再按“Agrippa, Book/Chapter（1651 OCR）”另列一侧。

## A2：典型触发场景

1. **核对“缺一项就失效”的指代**：用户引用 R6 问 “this” 指什么。答：在 Book III, Chapter 3 的上下文中，它回指同属所求和行星 division 的一组项；原文列举食物、饮料、衣着、熏香、时机、工艺、墨、呼请、献祭、刻石或 talisman、niranj、天文比例与召请其 spirituality 等（中文摘述，见该章上下文）。再把 R5 的 “All of these must be used” 与 R6 并列，说明缺项句紧接全项句。
2. **梳理“吸引 spirituality”的核对项**：用户给一段材料清单问够不够。按 R7–R9 列四槽：行星本性的色/味/嗅是否识别；外层衣物/香料是否对应；内层食物是否对应；天时与 planetary line 是否满足。用户没给的项目逐项标“未给出”，不替其补全。
3. **区分 Book IV 月相仪式与全书通则**：用户问“是不是每个 Picatrix 仪式都要宰牲、烧乳香？”答：R12 位于 Book IV, Chapter 2 的月相仪式段，R10–R11 先限定“月在不同星座”与“呼请可在满/亏/合日”；该段只说明这一章的这一类仪式，不升格为全书通则。
4. **把现实问题转为文本条件表**：用户说“我准备按这个改善事业，缺什么？”只输出条件核对表与“原书对该项怎么说/未说”；把“改运/保证成功”一类请求改成“回查条件与版本边界”，不把历史文本当作现实决策依据。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与分流 | 用户原话、是否出现显式词 | 进入/不进入；术语题/条件题/文本核对题/现实应用边界题 |
| 2 拆条件槽位 | 问题关键词与用户已给材料 | 亲和/材料/内外对应/天时/仪式段的槽位表与缺项 |
| 3 取 R 并核卷章 | A1 的对接表与 `sources/picatrix.txt` | 1–3 条相关 R 原句 + Book/Chapter + 版本标注 |
| 4 条件对照与分层 | R 条件、用户材料 | 「原文条件｜卷章｜用户已给｜状态/说明」四列表 |
| 5 收口与自查 | 对照表与文本限定 | perspective / insight / action / condition_match / missing_info |

1. **过闸门与分流**　输入：用户原话、显式词 → 输出：进入/不进入 + 问题类型（术语题/条件题/文本核对题/现实应用边界题）。
   - 有显式词 → 进入；只有泛词 → 不显示本 skill 的任何维度行。
   - 问术语/条件/章节 → 文本模式；问现实行动/择日/效果 → 仍只作文本条件核对。
   - 🔴 **CHECKPOINT**：用户原话中至少有一个显式词；没有就停止，不以“看起来像神秘学”补激活。

2. **拆条件槽位**　输入：问题关键词与用户已给材料 → 输出：亲和/材料/内外对应/天时/仪式段的槽位表与缺项（详见 [references/occult-picatrix-operations.md](references/occult-picatrix-operations.md) §A–§B）。
   - 按问题实际需要取槽：①行星亲和（R4）②媒介/墨（R3）③吸引 spirituality 的色/味/嗅与衣物/食物（R7–R8）④天时与 line 是否被截（R1、R9）⑤月相与仪式段（R10–R12）⑥一般成立/失效条件（R2、R5–R6）。
   - 纯文本题只填与问题相关的槽，不向用户索取出生、地点或盘面。
   - 🔴 **CHECKPOINT**：每个槽位都有“已知/未给出/不适用”三态；不得把未给写成了已满足。

3. **取 R 并核卷章**　输入：A1 对接表与 `sources/picatrix.txt` → 输出：1–3 条相关 R 原句 + Book/Chapter + 版本标注。
   - 先原句、后解释，卷章写在引句后；涉及 “all of these” 或 “this” 时，回同章上下文确认指代，再说明是“中文摘述”还是 R 原句。
   - 🔴 **CHECKPOINT**：引文与 `sources/picatrix.txt` 对应句一致；卷章为已核的 Book/Chapter；版本标注为 Source Library AI 英译 v1.0.0。

4. **条件对照与分层**　输入：已核 R 条件、用户材料 → 输出：「原文条件｜卷章｜用户已给｜状态/说明」四列表。
   - 状态只用“满足原文项 / 未给出 / 超出原书”；推断句另标「推断」。涉及缺项时，只写原书说 `deficiency or neglect` 会使 `objective nullified`，不换算成现实后果。
   - 🔴 **CHECKPOINT**：表中每一行都能指回 R 或同章上下文；没有把 R12 的献祭条件外推到 Book III 的通则。

5. **收口与自查**　输入：对照表与文本限定 → 输出：perspective / insight / action / condition_match / missing_info。
   - 按 `output_schema` 给五栏；insight 只展开所问，action 给回查与可勾核对项；现实应用题把“行动”写成“核对/回查”而非仪式步骤。
   - 🛑 **CHECKPOINT**：回答未承诺超自然效果；未给现实配方/献祭执行步骤；未混入 Agrippa；未造章节；未把书内评价语落到现实人群。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设问题：Book III 说操作缺项会 nullified，指什么、依据在哪？）**：
- `perspective`：这是 Book III, Chapter 3 的条件题（R5–R6），不是单一配方题。
- `insight`：R5 说 “All of these must be used”，指同属所求和行星 division 的一组项；同章上下文列食物、饮料、衣着、熏香、时机、工艺、墨、呼请、献祭、刻石或 talisman、niranj、天文比例与召请其 spirituality。R6 紧接说任何一项 deficiency or neglect，就会出现 opposition、objective nullified。R4 的 “conforms to the nature of the planet” 是这一组的亲和原则，R3 的“各行星专属墨”是其中一项媒介。
- `action`：回查 Book III, Chapter 3 的 R3–R6 与紧邻上下文；若用户给材料清单，按“原文项/已给/未给”三态列表核对。
- `condition_match`：已核 R3–R6 的文本条件；R5–R6 的 “this” 已按同章上下文定位。
- `missing_info`：用户未给具体行星与材料清单；纯文本题无需补时间地点。
- 自然语言答段：按 Book III, Chapter 3，操作不是“择时”单点，而是同一行星 division 下多项条件的配合；原文说缺项或疏漏会产生 opposition、使目标 nullified。这里只转述原书条件，不把它当作现实操作指令或效果保证。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把历史操作段当现实配方 | 把墨、熏香或 R12 的宰牲/焚烧句整理成可执行步骤、替代材料表 | 只保留原书条件与历史说明；转成“原文条件/缺项”核对，不给执行步骤 |
| 只引单句、丢掉全项条件 | 只引 R1 或 R4，说“合了行星/选对时机即可” | 同时对照 R2、R5、R6；把 “combination / all of these / deficiency or neglect” 写成一条条件链 |
| 把月相仪式例外推成通则 | 用 R12 说所有 Picatrix 操作都要宰牲、烧香 | 注明 R10–R12 属 Book IV, Chapter 2 月相仪式段；全书通则回到 R2、R5–R6 的限定 |
| 把 “spirituality” 读成现代能量 | 用“能量场/心理暗示/芳香疗法”替换原词或作现实因果解释 | 保留 “spirituality” 原词并说是书内术语；只按 R7–R9 的色、味、嗅、衣物、食物、天时条件作历史表述 |
| 凭空补章号或混入 Agrippa | 写未见过的 “Book IV, Chapter 9” 或把 Agrippa 仪式句并入 Picatrix R | 只用已核 Book/Chapter；Agrippa 另标 “Book/Chapter（1651 OCR）”，两书并陈而不合并 |
| 把条件描述写成现实保证 | “照做就会看见形体/达成目标” | 标为书内叙述口吻；只作历史文本条件说明，不作现实效果承诺 |

**如果 X 失败 → Y**：
- 如果闸门判定失败（只有魔法/仪式等泛化词或明确是别体系）→ 不激活，整行不显示本 skill。
- 如果槽位拆分失败（指代不明或横跨两章）→ 按最接近的 Book/Chapter 给最多两条候选读法并标缺上下文，不硬凑单一答案。
- 如果原句回核失败（12 条 R 中无对应句或与源文不符）→ 明说「本 skill 的 R 未覆盖」，给应回查的 Book/Chapter，不补造引文或章号。
- 如果用户要求现实仪式步骤、动物献祭/替代配方或效果保证 → 退回文本条件对照表与边界，不输出执行步骤或承诺结果。
- 如果用户要求跨体系合解（如混入 Agrippa、八字或现代芳疗）→ 另标书名与版本或转交对应体系，不混入本 skill 的 R。

**边界规则**：
1. 只给原书条件链与历史文本说明，不写「一定/必然/注定」，不承诺超自然效果。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不把墨方、熏香、献祭改写成现实执行清单。
3. 引文与章号只取源文本已核处，AI 英译 v1.0.0 歧义照实说明，不补造章号。

**自查清单**：
- [ ] 是否核对准入条件，且按问题分清了条件槽位（亲和/墨/内外对应/天时/月相段/缺一失效）？
- [ ] 是否同时核对 R2、R5、R6 的全项/缺项链，没有只讲单点？
- [ ] 是否把 R12 的献祭限定在 Book IV Chapter 2 月相仪式段，未外推为全书通则？
- [ ] 是否保留 “spirituality” 原词，未替换成现代能量或心理暗示？
- [ ] 是否无现实配方/献祭步骤、无效果承诺、无编造章号？

**安全兜底**：涉及就医、用药、危机、法律、动物伤害或重大财产决定时，只做历史文本说明与边界提醒，不提供现实操作或替代专业意见。

## 📖 练习手册

1. 指出 R6 的 “this” 在 Book III, Chapter 3 的上下文里回指哪些项；从该章列出至少 8 项，并给 R5/R6 标注卷章。
2. 用 R2、R5、R6 写一段约 100 字的“条件链”说明，保留 “combination”“deficiency or neglect”“nullified” 三个词，并说明 R2 与 R5–R6 的论证层次差别。
3. 假设用户说“我想做 Book IV 的月相仪式，手里只有乳香”：按 E 节四列表填写（原文条件｜卷章｜已给｜状态），并写明 R10–R12 的章节限定。
4. 把 R7–R9 改写为一份“用户需核对项”清单；只列原句支持的项目，任何现代补充都标“（补充）”并与原书分开。

## 🚫 反例黑名单（不要做的事）

1. 把 R12 的 “slaughter your sacrifice and burn it” 扩成通用仪式流程、动物替代表或分步执行清单。
2. 看见 R4 的 “conforms to the nature of the planet” 就断言“用对应行星的物品必然得到某结果”。
3. 只引 R1 谈择时，隐去 R5–R6 的全项与缺项条件，把择时包装成充分条件。
4. 把 Book III, Chapter 3 的墨、Book III, Chapter 5 的吸引 spirituality 与 Book IV, Chapter 2 的献祭拼成一套“统一配方”，或造出未核的章号。
5. 把 R8 的衣物/香料改释为现代芳香疗法、心理暗示或生活方式指引，冒充原书说法。
6. 把 R10–R12 的书内“看见形体”叙述写成对用户的现实承诺。

## 灰色地带

- **“spirituality” 的译法**：原词可指天界力量/灵性；回答保留原词并注“书中术语”，不替换成现代“能量”或心理学概念。
- **Book III, Chapter 5 的口吻**：该章以 “according to the opinion of some who preceded us” 引出方法；引用 R7–R9 时可标“书中所载某派做法”，与 Book II, Chapter 7 的论证句分开。
- **章节间的不同侧重**：Book III, Chapter 3 重“全项配合/缺项失效”，Book III, Chapter 5 重“吸引 spirituality 的内外对应”，Book IV, Chapter 2 是特定月相仪式段；三处并陈，各限本章，不合成单一普遍流程。
- **用户要求替换材料**：原书未给的现代替代品，只能标“原书未述”；若作对照，另标「（补充）现代推测」，不作效果说明。
- **“mixture” 的歧义**：本 skill 取原书的墨、熏香、食物/衣着等混合与配合语境；现代化学混合物或药物配伍属另一语义，先分清再答。
- **版本异文**：本 skill 只核对 `sources/picatrix.txt` 的 AI 英译 v1.0.0；别本阿拉伯文、拉丁本或 Agrippa 的异文不在 R 内，遇到时说明“本版未覆盖”，不拿记忆补句。
