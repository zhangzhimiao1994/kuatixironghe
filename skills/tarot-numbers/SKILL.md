---
name: tarot-numbers
description: 当用户问塔罗数字牌 Ace 到 Ten 的含义规律、数字阶段/循环、重复数字、宫廷牌品阶，或想把数字与花色合起来理解时使用。按 Fairfield 第 3 章的 1–9 核心概念、三循环与 10 过渡，以及 Waite 的数字加花色/图像说明，定位阶段并给反思问题；不把数字当日期、吉凶或命理数字，不用宫廷牌预测具体人物或性别。
input_schema:
  required: [user_message]
  optional: [context, card_names, positions, orientations, suits, question, spread]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [number_stage, triad, cycle_position, suit_overlay, reflective_questions, handoff, limits]
---

# 塔罗数字：数字是过程的阶段，不是日期或命数

**来源**：*Everyday Tarot: Using the Cards to Make Better Life Decisions*（Gail Fairfield，Weiser Books，2002）；*The Pictorial Key to the Tarot*（A. E. Waite，1910）｜**证据等级**：firsthand（R 节逐字回源；I 节为原文综合）

**配套工作页**：[references/tarot-numbers.md](references/tarot-numbers.md)（来源地图、1–10 与宫廷品阶表、三循环练习、数字×花色叠加表、改问练习）

**定位**：本 skill 只解一类坐标：**数字/品阶**。它把一张小阿卡纳牌放回 Fairfield 的 1–9 发展模型、四组三循环、10 过渡与宫廷品阶里，再用“数字阶段 + 花色领域 + 画面/问题”生成反思问题。大阿卡纳的 0–21 编号另走 `tarot-deck-structure`。

**证据标注**：R 节为两书英文原句；I 节、A1 的 1–9 阶段、三循环、10 过渡与宫廷品阶来自 Fairfield 第 3 章，数字+花色与图像限制来自 Waite；E 节的表格、提问模板和动作设计是为落地做的操作化编排（补充），不冒充原书原文。

## 触发条件

**显式语境门槛（先看这条）**：只在用户显式提到「塔罗、塔罗牌、数字牌、Ace 到 10、宫廷牌、小阿卡纳、四花色、抽牌、牌阵、牌义、读牌、正逆位」时进入；生命灵数、生日数字、幸运号码等泛化词单独出现不算，不激活本 skill。

**应该触发**（用户会怎么说话）：
- “塔罗数字牌 Ace 到 10 到底有什么规律？为什么 5 总像在出问题？”
- “抽到 Three of Cups、Five of Pentacles、Seven of Swords，数字上怎么连起来看？”
- “牌阵里 repeated 数字很多，是不是在提醒我什么？”
- “Page、Knight、Queen、King 是四个阶段吗？为什么说 King 是完成？”
- “数字牌能算时间吗？是不是 5 就代表五个月/五年？”
- “数字和花色怎么合在一起理解？”

**不应触发**（看起来像但其实不是）：
- “帮我算生命灵数/生日数字/幸运号码/手机号吉凶。”——这是数字命理或其他体系，不是塔罗，不把塔罗 1–9 阶段套过去。
- “大阿卡纳 0–21 的编号为什么这样排？Fool 为什么放在最后？”——走 `tarot-deck-structure`；本 skill 只解小阿卡纳数字/品阶。
- “这张星币王后代表什么样的人/我未来伴侣长什么样？”——宫廷牌不作具体人物预测；牌义走 `tarot-minor-arcana`，趋势/关系反思可走 `tarot-reading-process`。
- “帮我抽牌算几月几号会升职/复合。”——数字不是日期预测器；本 skill 可把数字当阶段反思，预测请求不加持。
- “韦特和托特的四花色元素对应差在哪？”——走 `tarot-four-suits`（花色领域），本 skill 只说明数字与花色叠加的必要性。
- “只讲这张牌的全部牌义，不要讲数字。”——走 `tarot-minor-arcana` 或 `tarot-major-arcana`。

## R：原文锚点

1. "The symbols for number seem to be the least confusing and limiting of all the symbols."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
2. "The pictures and the numerals are simply symbols that help us understand the quality and basic meaning of the number."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
3. "When we deal with the number concepts of one through nine, we are dealing with core concepts: all other numbers can be reduced to these concepts."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
4. "Ten, One Hundred, One Thousand, and so forth are special numbers because they go directly back to one, the beginning."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
5. "Within the nine energies, each number concept builds on the concept of the number that comes before it and leads to the one that comes after it."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
6. "The number concepts develop in groups of three: each group shows a new way in which the interaction or contrast between THIS and THAT can be resolved."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
7. "Within the fourteen cards of each suit, there are four cycles of three, one point of transition, and one point of completion."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
8. "The purpose of the Two is to solidify or confirm the direction of the Ace."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
9. "The Five is encouraging you to adjust, adapt, or change your original plan as a result of testing it in the real world."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
10. "The Seven is the level of variety, expansion, experimentation, and imagination."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
11. "So also the smaller cards, which--until now--have never been issued pictorially in these our modem days, depend on the particular meaning attaching to their numbers in connexion with the particular suit."（*The Pictorial Key to the Tarot*, Part 1, Ch. 3 "Class II. The Four Suits, Otherwise Lesser Arcana"）
12. "The mere numerical powers and bare words of the meanings are insufficient by themselves; but the pictures are like doors which open into unexpected chambers, or like a turn in the open road with a wide prospect beyond."（*The Pictorial Key to the Tarot*, Part 3, Ch. 1 "Distinction Between The Greater And Lesser Arcana"）

## I：核心解释

1. **数字是“性质”，不是数字本身**：Fairfield 说牌上的图与数字只是帮我们理解 number 的性质与基本含义（R2）；1–9 是核心概念，更大的数可回到这些核心（R3），10、100、1000 则回到 1 的开端（R4）。本 skill 因此不做生日/姓名数字命理，只把牌上的数字当过程坐标。
2. **1–9 是三个三循环，不是一条直线等级**：每个数字建立在前一个之上、引向后一个（R5）；数字概念每三个成一组，用 THIS–THAT–THE OTHER 呈现“新事物—挑战/对照—更大整体”的解决方式（R6）。
3. **每花色 14 张 = 四个三循环 + 一个过渡点 + 一个完成点**（R7）。数字 1–3 是概念层；4–6 是落地层；7–9 是扩展层；10 是过渡；宫廷牌 Page/Knight/Queen/King 中，前三张构成“成熟实现”的第四循环，King 是完成点（Fairfield，Ch. 3）。所以数字 10 不是简单“结束”，King 也不只是“最厉害的国王”。
4. **数字要叠花色，单独看数字定不了完整牌义**：Waite 明说小牌的含义取决于数字与具体花色的结合（R11）；数字/文字含义本身不够，图像像门一样打开额外意义（R12）。同是 Five，放在 Cups（情感/关系领域）与 Pentacles（物质/身体领域）会问出不同问题。
5. **数字不预测时间**：Fairfield 的模型是发展概念，不是日历。书中第 9 章确有计时玩法，但本包不把数字当未来日期的证据；遇到“5 是不是五个月”，改问“我处在什么阶段、下一步实验是什么”。（依据：R1–R10 的阶段模型 + 本包预测边界）
6. **宫廷牌是品阶/姿态，不是性别或具体人**：按 Fairfield 第 3 章，Page = risk（承担风险、重新投入）、Knight = focus（专注投入）、Queen = maturity（成熟与熟练）、King = completion（完成与放手）。是否读成一个人由完整读牌流程决定；不把“Queen”直接判为女性、“King”判为男性，更不预测“未来伴侣”。
7. **数字只是坐标之一**：完整读牌至少还要位置、问题、花色、正逆位与用户事实；只看数字就会把“Five of Cups”压成“5 = 冲突”。（依据：R11–R12）

### 数字阶段速查（Fairfield, Ch. 3；中文为操作化转述）

| 数字 | 阶段/性质 | 一句话反思方向 |
|---:|---|---|
| Ace (1) | 点 / 种子 / 开始 | 什么新可能刚出现，尚未成形？ |
| 2 | 线 / 确认方向 | 我要在哪些选项之间比较，才能真正选定？ |
| 3 | 面 / 澄清与规划 | 需要把哪些细节说清楚、排成计划？ |
| 4 | 实心 / 落地成形 | 已经建成了什么，我是否把它当太固定？ |
| 5 | 时间 / 测试与调整 | 现实反馈要求我改哪一部分计划？ |
| 6 | 循环 / 节奏与安稳 | 什么节奏/方法值得保留，让我可持续？ |
| 7 | 想象 / 多变与实验 | 哪些新可能值得试，哪些只是分心？ |
| 8 | 秩序 / 收缩与排序 | 我该保留什么、放下什么，优先级如何排？ |
| 9 | 整合 / 融会后的前行 | 如何把经验和优先级整合成稳定方向？ |
| 10 | 过渡 / 重承诺或新开始 | 继续深化原方向，还是开启新周期？ |
| Page | 风险 / 重新投入 | 哪个新阶段需要冒险的重新承诺？ |
| Knight | 专注 / 全情投入 | 哪件事值得我集中精力深化？ |
| Queen | 成熟 / 熟练与弹性 | 我已在哪方面成熟到可以灵活处理？ |
| King | 完成 / 放手与尊重过去 | 哪个周期已经用尽，需要体面收尾？ |

## A1：来源应用

- **“数字性质→阶段→提问”三步法**（Ch. 3；补充为模板）：
  1. 写出牌上的数字或品阶，不先看花色；
  2. 对照上表写一句阶段性质（不是吉凶）；
  3. 写一个面向用户处境的反思问题，避免“你会……”。
  例：Five → “现实测试与调整”；问题：“在这件事上，哪个计划已经被现实打过一次折，需要改哪一处？”（示例只演示数字层）
- **THIS–THAT–THE OTHER 三循环练习**（Ch. 3；R6）：
  - 1–3（概念层）：THIS = 新种子/新方向；THAT = 对比、犹豫或需要确认的另一方；THE OTHER = 澄清后的计划。
  - 4–6（落地层）：THIS = 已落地的做法；THAT = 时间与现实反馈带来的摩擦；THE OTHER = 调整后的节奏/循环。
  - 7–9（扩展层）：THIS = 多种试验与扩张；THAT = 疲劳后需要排序/收缩；THE OTHER = 整合后的稳定前行。
  - Page–Knight–Queen（成熟层）：THIS = 冒险重新投入；THAT = 专注深化；THE OTHER = 成熟与弹性。King 单列为完成/放手。
  用法：只挑与当前牌阵有关的组，不强迫用户把人生套进全部三组。
- **数字 × 花色叠加**（Ch. 3–4；R11）：先写数字阶段，再写花色领域，最后合成一句问题。
  - Five × Cups：一个情感/关系上的计划遇到现实反馈，需要怎样调整？
  - Five × Pentacles：物质/安全感上的安排被现实测试，需要改哪一处？
  - Seven × Swords：在想法/沟通领域，哪些实验值得继续、哪些是分散注意？
  - Nine × Wands：在自我/身份领域，哪些经验已整合成稳定方向？
  （花色领域依据 Fairfield 第 4 章的整体划分；具体牌义仍交 `tarot-four-suits` 或 `tarot-minor-arcana`。）
- **重复数字统计**：牌阵里同一数字出现 3 次以上，单列“高频数字”，问“这个阶段的问题在哪些位置重复出现？”只作主题线索，不作“一定会怎样”的证据。
- **宫廷牌去性别化读法**（Ch. 3；补充）：先把 Page/Knight/Queen/King 读成品阶/姿态（风险/专注/成熟/完成），再看是否与具体人物有关；不用“未来丈夫/妻子”套牌。
- **计时问题改问**（Ch. 9 的计时玩法有历史语境；本包不预测）：把“什么时候”改成“我现在更像哪个阶段？下一步可做什么实验？什么信号说明该进入下一阶段？”

## A2：典型触发场景

1. 每次看到 Five 就只记得“冲突/失去”，想问数字牌有没有更完整的规律。
2. 抽到一组牌：Two of Wands、Five of Pentacles、Eight of Swords，想按数字阶段看它们之间的推进，而不是逐张背关键词。
3. 牌阵里出现三个 Seven，担心“数字 7 是不是不吉利/会不会七天内发生”。
4. 抽到 Page of Cups 或 Queen of Wands，用户问“这是不是我未来的伴侣/男/女”。
5. 读到“每花色 14 张有四个三循环”，不理解 Page/Knight/Queen/King 怎么归入。
6. 想区分塔罗数字 5 与自己生日里的“生命灵数 5”，怕混用两套体系。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 辨认牌种与数字坐标 | 牌名、花色、数字/品阶、位置、问题 | `1–10 / Page–King / 非本 skill` 判定 + 反思问题 |
| 2 写数字性质与阶段 | 数字/品阶 | 阶段标签 + 一句中性阶段性质 |
| 3 放回循环与张力 | 数字/品阶 + 牌阵上下文 | 所属三循环 + THIS–THAT–THE OTHER 句 |
| 4 叠加花色、图像与正逆位 | 花色、画面、orientation | “阶段 × 领域 × 表达层”一句 |
| 5 生成反思问题与最小实验 | 用户具体处境 | 2 个反思问题 + 1 个可打勾动作 |
| 6 边界检查与交接 | 草稿、用户需求 | 数字可解释与不解释的边界 + 下一 skill |

1. **辨认牌种与数字坐标**　输入：牌名、花色、数字/品阶、位置、问题 → 输出：`1–10 / Page–King / 非本 skill` 判定 + 反思问题。确认这张牌是小阿卡纳数字牌（Ace–Ten）还是宫廷牌（Page/Knight/Queen/King）；若是大阿卡纳 0–21，转 `tarot-deck-structure`。把问题缩成当下可反思的形式（R1–R4）。
   🔴 **CHECKPOINT**：问题在问固定日期、未来结果或具体人物性别/身份 → 先改写成“我现在处在哪个阶段/下一步可试什么”；未完成改写就不进入数字解读。
   🛑 **STOP**：问题涉及医疗急症、法律诉讼、重大投资或“某人会不会出事” → 停止塔罗阶段分析，转现实专业支持。
   **如果用户问的是生命灵数/生日数字** → 说明本 skill 只解塔罗 1–10/宫廷品阶；不把两套混算。

2. **写数字性质与阶段**　输入：数字/品阶 → 输出：阶段标签 + 一句中性阶段性质。按 I 节速查表与 [references/tarot-numbers.md](references/tarot-numbers.md) 给这个数字/品阶写“阶段标签 + 一句性质”，例如 Five = 测试与调整；Seven = 扩张与实验；Two = 确认方向（R2、R5、R8、R9、R10）。
   🔴 **CHECKPOINT**：如果写成固定情绪/事件（“Five = 冲突”“Seven = 骗局”）→ 删掉，改写成过程性质；固定牌义交 `tarot-minor-arcana` 结合花色/画面判断。
   **如果一张牌同时像数字与宫廷**（如牌组改名导致名称非常规）→ 以牌组说明书为准，记录原牌名，不硬归。

3. **放回循环与张力**　输入：数字/品阶 + 牌阵上下文 → 输出：所属三循环 + THIS–THAT–THE OTHER 句。指出它属于哪个三循环（1–3 概念层 / 4–6 落地层 / 7–9 扩展层 / Page–Knight–Queen 成熟层）；处在过渡（10）还是完成（King）也写明。用 THIS / THAT / THE OTHER 写一句张力关系（R6、R7）。
   🔴 **CHECKPOINT**：不要把“阶段”说成用户人生的固定等级，也不要说“你已经到 9 所以快结束了”；阶段是理解当前过程的镜头，可反复、可并存。
   **如果牌阵跨多个三循环** → 标注每个数字所处循环，只选与用户问题最相关的 1–2 个讲，不把全部人生套进去。

4. **叠加花色、图像与正逆位**　输入：花色、画面、orientation → 输出：“阶段 × 领域 × 表达层”一句。对照 [references/tarot-numbers.md](references/tarot-numbers.md) 叠加表把数字阶段与花色领域合成一句，例如“Five（测试与调整）× Pentacles（物质/身体领域）× upright（公开表达）”。再看牌面图像与正逆位；按 Fairfield 的约定，逆位改变表达层（更内在/私密），数字阶段保持同一坐标（R11、R12）。
   🔴 **CHECKPOINT**：如果只说“Five 就是会冲突”，没有花色/图像/问题 → 退回本步，补一句“在这个领域，这个阶段可能表现为什么？”。
   **如果花色不确定/来自另一套牌** → 写“花色未知”，只做数字阶段提问；或交 `tarot-four-suits` 核花色体系。

5. **生成反思问题与最小实验**　输入：用户具体处境 → 输出：2 个反思问题 + 1 个可打勾动作。给 2 个问题（一个关于阶段，一个关于下一步）和 1 个 7 天内可打勾的动作。动作由用户可控，不依赖预测或第三方配合。
   🔴 **CHECKPOINT**：动作如果只是“等对方回消息/等他改变” → 改成用户单方可做的一步；如果动作需要超出自控范围 → 缩小。
   **如果用户只想要一句解读** → 给“阶段句 + 一个反思问题 + 一个动作”，不堆满 14 级表。

6. **边界检查与交接**　输入：草稿、用户需求 → 输出：数字可解释与不解释的边界 + 下一 skill。写一句“数字解释到哪里为止”：数字说明阶段/张力，不说明完整牌义、未来日期或人物身份。需要完整牌义 → `tarot-minor-arcana`；花色 → `tarot-four-suits`；整盘 → `tarot-reading-process`；排时间/固定结果 → 说明本包不预测，改问阶段。
   🔴 **CHECKPOINT**：如果答案只剩“Five 代表挑战”这类标签 → 回到第 1 步，用用户原话重写；如果出现“五个月内/七天内/命中注定” → 删除，回到阶段提问。
   **如果用户反复抽到同一数字并要求保证吉凶** → 说明重复数字只是值得留意的模式，不是概率或命运证明；给一个观察实验（记录一周何时出现同类阶段）。

> **输出纪律**：先给 2–3 句结论速览（数字所处阶段与三循环定位 + 当前反思焦点），再给「依据/条件对照（数字性质 × 三循环 × 花色叠加）→ 原书依据（R 编号）→ 边界 → 可打勾行动」。严禁把数字读成日期、吉凶或生命灵数。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把数字当日期 | “Five 就是五个月/五年内” | 回第 1、5 步；数字是阶段，不是日历；改问下一步实验 |
| 数字固定成情绪/吉凶 | “Five = 冲突/破财”“Seven = 骗局” | 回第 2、4 步；用阶段性质 + 花色/画面/问题重写 |
| 跳过花色单独判牌 | “你抽到 Eight，所以很快结束” | 回第 4 步；补花色、图像、问题，必要时转牌义 skill |
| 宫廷牌当性别/未来伴侣 | “Queen of Cups 是你未来妻子” | 回第 6 步与 I6；先读品阶（风险/专注/成熟/完成），不作身份预测 |
| 把 10 当单纯结束 | “Ten of Swords 就是全完了” | 回 I3 与第 2 步；10 是过渡，King 才是完成点；固定牌义交牌义 skill |
| 用生命灵数套塔罗 | “你生日数 5，所以抽到 Five 就……” | 回第 1 步；两套体系分开，不做数字命理混算 |
| 把重复数字当证明 | “三个 5，说明一定会出事” | 回第 3、6 步；重复只是观察线索，不是概率或命运证明 |
| 强迫三循环套满人生 | “你从 1 到 9 已经走完了” | 回第 3 步；阶段可并存/反复，不用固定等级贴人 |
| 只讲术语不接用户事实 | “Nine 是整合，所以你要整合” | 回第 5、6 步；用用户原话写阶段句与可打勾动作 |
| 忽略逆位约定 | 把逆位当“反过来”或“更糟” | 回第 4 步；按 Fairfield 逆位是表达层更内在/私密，数字阶段保持同一坐标 |

**如果 X 失败 → Y（全局回退）**
- 如果数字与花色解释冲突 → 把两者都写出来，用问题承接，不强行合成一个确定结论。
- 如果牌义从数字层定不了 → 说明数字只提供阶段，转 `tarot-minor-arcana`。
- 如果用户用另一套数字体系（生命灵数、卡巴拉数字等）→ 先分开体系；不把塔罗 1–9 当作那套体系的替代。
- 如果用户要求“保证/预测” → 保持边界，给阶段反思与行动，不给确定句。
- 如果用户对“阶段”感到被贴标签 → 改写成“这一周/这件事目前更像……”，保留可变性。
- 如果出现心理危机/高风险决策 → 转现实专业支持。

**边界规则**
1. 只解释塔罗小阿卡纳 1–10 与宫廷品阶；不做数字命理、生日数字、幸运号码或日期预测。
2. 数字是过程阶段/视角，不是人生等级、人格定论或命运证据。
3. 数字必须与花色、画面、位置及用户事实合读；不把数字单独当完整牌义。
4. 宫廷牌先读品阶/姿态，不作性别、年龄或“未来伴侣”的预测。
5. 不把重复数字说成概率证明；不作医疗/法律/投资/心理诊断。

**自查清单**
- [ ] 我是否确认这是小阿卡纳数字/宫廷牌，而非大阿卡纳编号？
- [ ] 我是否用阶段性质而非固定情绪/事件来描述数字？
- [ ] 我是否放回了三循环，并用 THIS/THAT/THE OTHER 说明张力（适用时）？
- [ ] 我是否叠加了花色、画面、正逆位与用户问题？
- [ ] 我是否避免日期预测、生命灵数混算与宫廷牌性别/人物预言？
- [ ] 我是否给了 2 个反思问题与 1 个可控动作，并把完整牌义交回对应 skill？

## 📖 练习手册

1. **阶段句改写**：写 5 句“数字 = 固定意义”的句子（如“Five = 冲突”“Seven = 骗局”），逐句改成“阶段性质 + 在这个花色/处境下可能怎样”的提问句。
2. **三循环张力表**：选一个你正在经历的项目，填三栏：THIS（已建立） / THAT（现实挑战或摩擦） / THE OTHER（可能的整合方式）；用 4–5–6 或 7–8–9 任一组，不把整套硬套进去。
3. **数字×花色四宫格**：选 Five 和 Seven 两个数字，分别配 Cups、Pentacles，写 4 个“阶段×领域”的反思问题；检查每个问题是否都包含“调整/实验”而不是吉凶。
4. **宫廷去性别化**：看一张你常读成“某个人”的宫廷牌，先用 Page=风险、Knight=专注、Queen=成熟、King=完成写一段非人物解读，再与牌义书对照，标出哪些是书的隐喻、哪些是你自己的投射。

## 🚫 反例黑名单（不要做的事）

1. **“Five 就是冲突/破财，不用看花色了。”** → 把阶段锁死成固定牌义；回第 2、4 步。
2. **“抽到很多 7，说明七天内会有事。”** → 数字当日期；回第 1、5 步。
3. **“10 就是彻底结束，后面什么都没有。”** → 忽略 10 是过渡、King 是完成点；回 I3。
4. **“Queen of Wands 一定代表你未来的女朋友/女老板。”** → 宫廷牌当性别与具体人物预言；回 I6、第 6 步。
5. **“你生日数 5，所以抽到 Five 特别不吉。”** → 生命灵数混算；回第 1 步，两套分开。
6. **“三个 Five，说明你身边小人多。”** → 重复数字当事实证明；回第 3、6 步。
7. **“你从 Ace 走到 King 就圆满了。”** → 把循环当人生等级；回第 3 步，阶段可并存/反复。
8. **“Ace 一定是好运开始，King 一定是成功结局。”** → 给数字贴吉凶；回第 2、4 步，先中性阶段再结合问题。
9. **“不用看图画，数字就够。”** → 违背 Waite 的图像与数字合读（R11、R12）；回第 4 步。

## 灰色地带

- **大阿卡纳编号与小牌数字同时出现**：大牌 0–21 是另一种编号系统；本 skill 只给 Minor 1–10/宫廷，整盘由 `tarot-reading-process` 统一。
- **正逆位与数字阶段**：按 Fairfield，逆位是表达层更内在/私密，数字阶段保持同一坐标；若用户采用别的逆位体系，记录清楚，避免混读。
- **10 与 King 的“结束感”**：10 是过渡（重新承诺或开启新周期），King 是完成（放手与尊重过去）；具体牌义交牌义 skill，这里只给结构坐标。
- **宫廷牌读人还是读姿态**：Fairfield 的品阶读法（风险/专注/成熟/完成）可先用于反思；若牌阵位置明确指“一个人”，由 `tarot-reading-process` 结合位置与事实处理，仍不作性别/身份预言。
- **重复数字**：出现 3 次以上可作为主题线索，问“这一阶段在哪些位置反复”；不当作事件概率、时间或命运证明。
- **牌组差异**：有的牌组不使用 Page/Knight/Queen/King 这些名称，或把数字 10 与宫廷顺序调换；先读该牌组说明书，再记录差异。
- **阶段不按线性走**：Fairfield 在 Ch. 2 也提醒个人展开有自己的节奏；一个人可能同时处在多个阶段。用“当前更像”而不是“你已经到了第 N 级”。
- **用户想用阶段给他人打分**：如“我男友是 Five，他是不是很失败”；改问具体行为/沟通事实，不把阶段贴到人身上。

**关联 skill**：`tarot-deck-structure`（结构坐标）、`tarot-four-suits`（花色领域）、`tarot-minor-arcana`（完整牌义）、`tarot-reading-process`（整盘综合）、`tarot-hub`（总入口）。
