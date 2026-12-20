---
name: tarot-deck-structure
description: 当用户问塔罗牌 78 张怎么组成、大阿卡纳与小阿卡纳的区别、四花色与宫廷牌、牌组怎么清点、正逆位是什么约定，或需要给一张牌/一组牌写结构坐标时使用。按 Fairfield 的结构说明与 Waite 的牌组划分，核对 22+56、4×14、数字/品阶与正逆位，并把结构句交接给牌义或读牌 skill；用结构定位，不把结构当命运等级，不作预测。
input_schema:
  required: [user_message]
  optional: [context, deck_name, edition, card_names, orientations, convention, extra_cards]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [deck_profile, inventory, coordinates, orientation_rule, deviations, handoff, limits]
---

# 塔罗牌组结构：先把 22 + 56、4 × 14 和正逆位放回坐标

**来源**：*Everyday Tarot: Using the Cards to Make Better Life Decisions*（Gail Fairfield，Weiser Books，2002）；*The Pictorial Key to the Tarot*（A. E. Waite，1910）｜**证据等级**：firsthand（R 节逐字回源；I 节为原文综合）

**配套工作页**：[references/tarot-deck-structure.md](references/tarot-deck-structure.md)（来源地图、库存核对表、结构坐标单、变体/正逆位记录）

**定位**：本 skill 只做**结构清点与定位**：一副牌由什么组成、一张牌在结构里处于哪个坐标、正逆位采用哪套约定、这副本有没有非标准元素。它不展开完整牌义，也不把“大牌/小牌/逆位”变成吉凶或命运判决。

**证据标注**：R 节为两书英文原句；I 节的结构划分、正逆位与中性观来自 Fairfield 第 2 章和 Waite 第 1 部分第 3 章；E 节的库存表、坐标记法与差异记录是为落地做的操作化编排（补充），不冒充原书原文。

## 触发条件

**显式语境门槛（先看这条）**：只在用户显式提到「塔罗、塔罗牌、78 张、大阿卡纳、小阿卡纳、四花色、宫廷牌、正逆位、抽牌、牌阵、牌义、读牌」时进入；泛化词（卡牌、抽卡、运势、占卜、算命）单独出现不算，不激活本 skill。

**应该触发**（用户会怎么说话）：
- “塔罗牌 78 张怎么分？大阿卡纳和小阿卡纳有什么区别？”
- “四花色各多少张？为什么每套有 14 张、4 张宫廷牌？”
- “塔罗牌正位和逆位到底怎么理解？逆位是反义吗？”
- “怎么清点我手里的塔罗牌？多了两张牌/少了一张怎么办？”
- “帮我看这三张牌在结构上是什么：大牌还是小牌、什么花色、什么数字或品阶？”
- “马赛/韦特/托特牌的编号和宫廷牌名称不一样，怎么对应？”

**不应触发**（看起来像但其实不是）：
- “帮我抽牌/摆牌阵/读这整个牌阵。”——抽牌走 `tarot-hub` 或 `tarot-layouts`，整盘阅读走 `tarot-reading-process`。
- “五角星币四是什么意思？星币王后代表什么人？”——走 `tarot-minor-arcana`（或 `tarot-four-suits` 做花色+数字组合），结构 skill 只给坐标。
- “帮我设计一个三张牌阵，位置代表什么？”——走 `tarot-layouts`。
- “帮我选一副适合我的牌。”——走 `tarot-choosing-deck`；本 skill 可检查候选是否 78 张，但不做选牌评分。
- “用塔罗预测他会不会回来/这次手术顺不顺利。”——本 skill 只做结构定位，不做预测；把问题改写成当下反思或现实专业支持。
- “神谕卡 44 张牌怎么分组？”——若非 78 张塔罗结构，按该牌组自己的说明处理，不硬套 22+56。

## R：原文锚点

1. "A Tarot deck consists of seventy-eight cards—each one uniquely designed."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
2. "These cards are usually divided into two unequal parts, two sets of ‘mysteries’ or ‘secrets’ called arcana."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
3. "The traditional interpretation of the two parts is that the twenty-two cards of the Major Arcana represent the mysteries or secrets of the universe that are most difficult and important to understand."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
4. "The fifty-six Minor Arcana cards show the simpler, more accessible secrets."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
5. "The fifty-six Minor Arcana cards are always divided into four groups or suits."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
6. "The suits, of fourteen cards each, roughly correspond to the suits of a regular playing card deck."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
7. "In my work, I have found that the card's orientation does make a difference; however, I don't feel that it makes the radical difference that opposite meanings would indicate"（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
8. "In general, upright cards show that the concept being represented is being experienced by the readee in an obvious, clear, public, or objective way."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
9. "I feel that every Tarot card is basically neutral in value: no card is good or bad in and of itself."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
10. "As you can see, the organization of the deck is closely related to the interpretation of the cards."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
11. "In the old as in the new suits, there are ten numbered cards, but in the Tarot there are four Court Cards allocated to each suit, or a Knight in addition to King, Queen and Knave."（*The Pictorial Key to the Tarot*, Part 1, Ch. 3 "Class II. The Four Suits, Otherwise Lesser Arcana"）
12. "So also the smaller cards, which--until now--have never been issued pictorially in these our modem days, depend on the particular meaning attaching to their numbers in connexion with the particular suit."（*The Pictorial Key to the Tarot*, Part 1, Ch. 3 "Class II. The Four Suits, Otherwise Lesser Arcana"）

## I：核心解释

1. **总账：78 = 22 + 56**：塔罗牌组由 78 张组成，分为两组不等的 arcana：22 张大阿卡纳 + 56 张小阿卡纳（R1、R2）。这个计数是结构清点的第一道核对。
2. **大/小阿卡纳是“主题层级”，不是“力量等级”**：传统上大阿卡纳对应更困难、更重要的宇宙性主题，小阿卡纳对应更日常、可接近的议题（R3、R4）。这不等于“抽到大牌就命好/事大”“小牌不重要”；大牌是主题坐标，小牌是日常过程中的坐标。
3. **小阿卡纳：4 × 14**：56 张小阿卡纳分为四组/花色，每组 14 张（R5、R6）；每花色有 10 张数字牌（Ace 到 Ten）+ 4 张宫廷牌（Page/Knave、Knight、Queen、King，名称随牌组略有差异）（R11）。所以每张数字牌有两个基本坐标：**数字/品阶 + 花色**（R12）。
4. **正逆位是表达层面的差异，不是反义开关**：Fairfield 的做法是正位表示该概念以明显、公开、客观的方式被经历，逆位表示更私密、内在、细微或尚未公开的经历；基本含义不因逆位变成相反（R7、R8）。其他体系/牌书对逆位采用别的约定（有的完全不读逆位，有的给不同释义）；必须先问清并保持同一套。
5. **牌本身中性**：没有哪张牌天生“好/坏”（R9）；结构只告诉你位置，不替你贴吉凶标签。价值判断要回到问题、位置、用户事实与所选读法。
6. **结构服务于解释，不决定命运**：牌组的组织方式与读法紧密相关（R10）；结构坐标让你知道“这张牌在说什么层级、什么领域、什么品阶”，而不是“未来会发生什么”。
7. **变体要记录，不强行抹平**：Fairfield 在 Ch. 2 指出不同作者会重排大阿卡纳（她举了 Waite 把 0 号放在 XX 与 XXI 之间并调换 VIII/XI 的例子），并提醒不要把他人的顺序当作唯一真理。遇到不同编号、标题、宫廷牌名或额外牌，先写进“差异表”，再决定采用哪套读法。

## A1：来源应用

- **实体清点法（Ch. 2；补充为操作表）**：把牌分成两堆：大阿卡纳按标题/编号排 0–XXI；小阿卡纳按四花色分成四叠，每叠 Ace–Ten 与 4 张宫廷牌。核对 22 + 4×14 = 78；记录多出的广告牌、标题牌、说明牌或额外牌，另放不算入 78。
- **结构坐标写法**：
  - 大阿卡纳：`Major | 标题 | 编号（0–21）| orientation`
  - 小阿卡纳数字牌：`Minor | 花色 | Ace–Ten | orientation`
  - 小阿卡纳宫廷牌：`Minor | 花色 | Page/Knight/Queen/King | orientation`
  - 示例（只做结构，不作预测）：`The Tower (Major Arcana) | Major | 16 | reversed`；`Five of Pentacles | Minor | Pentacles | Five | upright`。
- **正逆位约定（Ch. 2）**：先确定读牌时谁看牌、牌的哪一边是“上”；之后始终一致。按 Fairfield 的约定写：“正位 = 公开/明显/客观表达；逆位 = 私下/内在/细微或尚未公开；核心概念不变”。若牌组或牌书采用不同约定，在记录表写清。
- **中性核心练习（R9）**：抽到任何牌先写一句“neutral core（中性核心）”，例如 Death = 结束/转变、The Devil = 限制/束缚、The Tower = 结构被打破；再写“在什么处境下它可能有益/有害”。（牌义细节交给大/小阿卡纳 skill。）
- **差异核对（Ch. 2；补充）**：记录同义标题（Pentacles/Coins/Deniers、Swords/Epees、Page/Knave、Judgement/Last Judgment、Strength/Fortitude、High Priestess/Popess）与编号差异；不清就查该牌组说明书，不凭印象强配。
- **非标准牌组**：非 78 张的神谕卡、扩展包、广告牌不进入 22+56 结构；如需使用，单列为“附加牌/非塔罗牌”，不冒充原书结构。

## A2：典型触发场景

1. 新手数牌：买了二手牌，发现少一张/多两张，不知道还可不可以照常读。
2. 抽到三张牌，想先弄清“哪些是大牌、哪些是小牌、分别什么花色和数字”，再交给牌义/读牌 skill。
3. 读到“逆位不等于反义”，想确认这种说法出自哪里、其他体系是否一样。
4. 手里是马赛牌或托特牌，宫廷牌/编号/标题与韦特常见叫法不同，不知道怎么对应。
5. 买牌前想确认一副牌是否真是 78 张结构、有没有额外神谕卡。
6. 听到“大牌多说明大事多/命格重”，想核实这种说法有没有结构依据。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 确定牌组版本与读法 | 牌名/版本、说明书、编号与正逆位约定 | 结构档案：体系/张数/正逆位规则/待核项 |
| 2 清点 78 张 | 实体牌或牌表、额外牌清单 | 库存表：22/56/4×14/额外牌，缺漏与多余 |
| 3 写结构坐标 | 一张或多张牌名、花色、数字/品阶、orientation | 每张牌的结构坐标 |
| 4 判定正逆位与中性核心 | orientation、所选约定 | 表达层说明 + 一句中性核心，不给吉凶 |
| 5 核对变体与非标准牌 | 标题差异、编号变化、额外牌、不同体系 | 差异表 + 对读法的影响 |
| 6 输出结构句并交接 | 坐标 + 用户问题 | 1–2 句结构句 + 下一 skill |

1. **确定牌组版本与读法**　输入：牌名/版本、说明书、编号与正逆位约定 → 输出：结构档案（体系/张数/正逆位规则/待核项）。问清牌名、版次/体系（韦特系、马赛系、托特系、自定义主题牌）、是否 78 张（R1）、是否读逆位、说明书语言与采用的牌义来源。
   🔴 **CHECKPOINT**：如果牌组不是 78 张（神谕卡/扩展卡/收藏卡）→ 标“非塔罗 78 张结构”，不套 22+56（R2）；如果版本不明 → 先按“常见 78 张结构”声明假设，并把未知项列出。
   🛑 **STOP**：用户想从结构直接推出“我会不会离婚/手术结果/股票涨跌” → 停止预测式追问；说明结构只用于定位与学习，改问当前需要理解的主题或现实专业问题。
   **如果用户只问概念、手里没有牌** → 用标准 78 张模型讲清 22+56 与 4×14（R1–R6），不要求其买牌或提供实物。

2. **清点 78 张**　输入：实体牌或牌表、额外牌清单 → 输出：库存表（22/56/4×14/额外牌，缺漏与多余）。按 A1 与 [references/tarot-deck-structure.md](references/tarot-deck-structure.md) 库存核对表把牌分成大阿卡纳、四花色各 14 张（R5、R6、R11），核对数量；把广告牌/标题牌/额外牌取出另计；列出缺失或重复的牌名。
   🔴 **CHECKPOINT**：实际牌组不足 78 张 → 列出缺牌，并说明“缺牌时完整 78 张结构阅读暂停”；若用户只是做 22 张大牌练习，可标“仅大牌子集”，不冒充完整牌组。
   **如果多了 1–2 张**：先确认是否说明书/广告/额外艺术牌；若确为第 79 张功能牌，记为“非标准附加牌”，不强行塞进 4×14；读牌时默认不用。
   **如果没有实物清单** → 不假装清点过；给核对表让用户自己勾，或请其发牌名列表。

3. **写结构坐标**　输入：一张或多张牌名、花色、数字/品阶、orientation → 输出：每张牌的结构坐标。逐张按 [references/tarot-deck-structure.md](references/tarot-deck-structure.md) 坐标单填写：Arcana（Major/Minor）→ 若 Major：标题 + 编号；若 Minor：花色 + 数字（Ace–Ten）或宫廷品阶（R11、R12）；再写 orientation。示例：`[现状] Six of Cups | Minor | Cups | Six | upright`。
   🔴 **CHECKPOINT**：牌名有同义/体系差异 → 先规范化并记录原牌名（如 Coins → Pentacles，Knave → Page）；不确定时写“未知/待查说明书”，不硬猜花色或数字。
   **如果用户问“这代表什么”** → 结构坐标只算第一步；把完整牌义交给 `tarot-minor-arcana`/`tarot-major-arcana`，此处最多给一句中性核心提示（R9）。

4. **判定正逆位与中性核心**　输入：orientation、所选约定 → 输出：表达层说明 + 一句中性核心，不给吉凶。按 Fairfield 的约定写：正位 = 明显/公开/客观表达；逆位 = 更私密/内在/细微或尚未公开；基本含义不反转（R7、R8）。再写一句中性核心（R9）。
   🔴 **CHECKPOINT**：用户说“正位都好、逆位都坏” → 纠正为中性符号 + 表达层差异；若其牌书采用另一套逆位法，先记录该约定，不混着用。
   **如果牌面倒置难辨**（无边框/数字不明显）→ 用该牌组说明书的判定法（数字、植物、人物朝向）；仍不清时标“orientation 不明”，不硬判。

5. **核对变体与非标准牌**　输入：标题差异、编号变化、额外牌、不同体系 → 输出：差异表 + 对读法的影响。列出：标题同义、编号调换（如 VIII/XI、Fool 的位置）、额外牌、宫廷牌名称/数量差异、花色对应变化（如 Wands/Swords 对调）。逐条写“影响什么/不影响什么”（R10）。
   🔴 **CHECKPOINT**：变体会影响牌义归属 → 写“先以该牌组说明书为准”，必要时停在这里去查；不把一套体系的编号硬套到另一套。
   **如果用户拿的是扩展包/第 79 张** → 单独列为“非 78 张体系附加牌”，不进入 22+56 坐标统计。

6. **输出结构句并交接**　输入：坐标 + 用户问题 → 输出：1–2 句结构句 + 下一 skill。用 1–2 句写清结构，例如：“[下一步] Ace of Swords 是小阿卡纳·宝剑·Ace，正位；它在结构上是 Minor/Swords/Ace/upright。”然后按问题交接：牌义 → `tarot-minor-arcana`/`tarot-major-arcana`；花色+数字合读 → `tarot-four-suits`；整盘 → `tarot-reading-process`。
   🔴 **CHECKPOINT**：如果输出开始变成“因为逆位所以结果不好” → 删除吉凶句，回到中性核心与交接。
   **如果用户只需要结构答案** → 停在结构句与一项核对动作，不主动扩展牌义。

> **输出纪律**：先给 2–3 句结论速览（牌组是否标准 78 张 + 结构坐标结论），再给「依据/条件对照（库存/坐标/正逆位约定）→ 原书依据（R 编号）→ 边界 → 可打勾行动」。不把大小牌当等级、不把逆位当反义或凶兆。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把大牌当“更重要/命更好” | “大牌多说明你命格重” | 回 I2、第 3 步；大/小是主题层级，不是等级或吉凶 |
| 逆位当反义/坏牌 | “逆位就是相反、凶” | 回第 4 步；说明 Fairfield 约定与流派差异 |
| 牌数不清就开读 | 二手牌少一张仍按 78 张读 | 回第 2 步；缺牌先列清单，暂停完整结构读法 |
| 把额外牌硬塞进 4×14 | 79 张牌被强行分配 | 回第 2、5 步；额外牌另计，不冒充 22+56 |
| 跨体系硬套编号/标题 | 把托特/马赛的牌直接按韦特编号解释 | 回第 5 步；记录差异，按牌组说明书/对应表处理 |
| 结构坐标变成牌义判决 | “因为是小牌/逆位，所以你只是内耗” | 回第 6 步；结构只给坐标，牌义交对应 skill |
| 花色/数字猜错 | 把 Coins 当 Cups，把 Knave 漏掉 | 回第 3 步；规范化并核对原牌名与花色 |
| 忽略正逆位判定法 | 图案倒置却靠感觉猜 | 回第 4 步；用数字/人物/植物等线索或说明书 |
| 把结构当预测 | “大牌多代表大事要发生” | 回第 1 步边界；改问当下主题与选择 |
| 没看牌就编清单 | 用户只说“我的牌怪怪的”，就断言缺哪张 | 回第 2 步；先要牌名/清单或给核对表，不编事实 |

**如果 X 失败 → Y（全局回退）**
- 如果牌组结构不明 → 用“常见 78 张”作假设并标出未知；优先查说明书。
- 如果问题超出结构 → 交接到对应牌义/牌阵/阅读 skill，不在本 skill 硬答。
- 如果涉及预测/高风险决定 → 回边界，转现实专业支持。
- 如果用户对某张牌强烈不适 → 允许跳过该牌，调整节奏；不把不适解释为“牌在警告”。
- 如果用户混淆其他占卜体系 → 先分清牌种（塔罗/神谕/扑克牌/奥修禅卡等），不混坐标。

**边界规则**
1. 本 skill 只处理 78 张塔罗的结构、坐标与正逆位约定；不做完整牌义、牌阵设计或未来预测。
2. 不把结构层级说成命运等级，不把逆位说成反义/坏牌，不把牌说成吉凶判决。
3. 牌组差异如实记录；以该牌组说明书与用户采用的体系为准，不硬套唯一版本。
4. 不要求用户提供隐私；不做医疗、法律、投资或心理诊断。
5. 若牌面/主题引发强烈不适，尊重暂停、换牌或停止的选择。

**自查清单**
- [ ] 我是否先核对了牌组是否 78 张，或明确写出了假设？
- [ ] 我是否把大/小阿卡纳讲成主题层级，而非力量等级？
- [ ] 每张牌是否给出了 Arcana/花色/数字或品阶/orientation 坐标？
- [ ] 我是否说明正逆位的约定，避免把逆位当反义或坏牌？
- [ ] 我是否记录了标题/编号/额外牌差异，没有硬套？
- [ ] 我是否把牌义/读牌交回对应 skill，没有输出预测？

## 📖 练习手册

1. **78 张库存清点**：把自己的牌分成大阿卡纳、四花色各 14 张，用工作页库存表打勾；把额外牌单独放一张纸。限时 8 分钟，统计缺/多/重复。
2. **三张牌坐标练习**：随机翻 3 张牌，逐张写 `Arcana | 花色或标题 | 数字/品阶 | orientation`；再给每张写一句中性核心（不添吉凶）。
3. **两副牌差异对照**：拿两副不同体系的牌，找 3 个差异（标题、编号、宫廷牌名、花色别名）。每个差异写“影响读法的地方 / 不影响的地方”。
4. **逆位约定卡**：写下你采用的逆位规则与出处（Fairfield、牌书作者或自定），以后每次读牌先看这张卡，避免不同约定混用。

## 🚫 反例黑名单（不要做的事）

1. **“大牌多说明这件事一定很大/命格重。”** → 把主题层级变命运等级；回 I2。
2. **“逆位就是正位的反面，肯定不好。”** → 反义开关化；回第 4 步。
3. **“牌多了一张？随便抽掉一张就行。”** → 不核对额外牌；回第 2 步，先确认它是什么。
4. **“你这副是托特，但也按韦特 VIII/XI 来读。”** → 跨体系硬套；回第 5 步。
5. **“五角星币四就是钱四、四块钱、四个月。”** → 把结构/数字当字面；坐标只写品阶，含义交牌义 skill。
6. **“骑士一定是男人，王后一定是女人。”** → 把宫廷牌当性别/真人；宫廷品阶是结构层，具体含义交小阿卡纳 skill 并结合问题。
7. **“78 张没数过，但我看应该是全的。”** → 编造清点结果；回第 2 步，给清单让用户核对。
8. **“高塔逆位说明你家里会塌。”** → 结构 + 逆位被用来预测灾祸；回边界，转牌义/反思。
9. **“神谕卡 44 张也按 22 张大牌来分。”** → 套错体系；回第 1 步，标非塔罗结构。

## 灰色地带

- **非 78 张神谕卡/主题牌**：可做反思，但不属于塔罗 78 张结构；不套 22+56、4×14，也不强行用宫廷牌/数字阶段解释。
- **不同体系的正逆位**：Fairfield 把逆位看作表达层面变化；另有牌书给不同含义或不读逆位。问清用户采用哪套并保持记录；遇到分歧，呈现两说、不调停成一句。
- **额外牌/扩展包**：第 79 张、艺术家牌、广告牌都单列；是否用于读牌由用户决定，但标明“非标准附加牌”，不混进 4×14 统计。
- **二手牌缺牌**：缺一张仍可作为 77 张子集学习，或只做 22 张大牌练习；完整 78 张结构读法暂停并注明，不假装完整。
- **标题/编号差异**：同一张牌在不同体系可能叫不同名字或有不同位置（如 VIII/XI、Fool 的位置、Knave/Page）；先按原牌组说明书，再记对应表。
- **无文字/极简牌的正逆位**：图案、数字位置、人物朝向可能不足以判断；标“不清楚”或采用用户明确约定，不硬猜。
- **宫廷牌性别/人物**：韦特体系中宫廷牌常被写成人物，但结构坐标只是“花色+品阶”；是否读成具体人、性格面向或情境，交 `tarot-minor-arcana` 按语境处理。
- **拿结构问“命”**：如“我大牌多是不是特别有灵性”，不确认命定叙事；改问“这些牌的主题在当下哪个选择里反复出现”。

**关联 skill**：`tarot-choosing-deck`（选牌前的结构门槛）、`tarot-numbers`（数字牌阶段）、`tarot-four-suits`（花色领域）、`tarot-minor-arcana`、`tarot-major-arcana`、`tarot-reading-process`、`tarot-hub`。
