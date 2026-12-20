---
name: occult-picatrix-nations-properties
description: 当用户显式请求西方秘学并问及「Picatrix·天体运动、列国分配与行星特性」（Book II ch.4–6 的天球进动、列国与科学分配、properties 与行星 gift，并及 Book III ch.3 的地域对应）时使用；只做《Picatrix》文本解读，逐条标 Book/chapter 与 AI 英译版本，不给现实择时/仪式指令、不承诺结果、不替用户做决定。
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

# Picatrix·天体运动、列国分配与行星特性

**来源**：`sources/picatrix.txt`（《Picatrix》，Source Library AI 辅助英译 v1.0.0，未经人工校订）｜**文本范围**：Book II ch.4（天球运动：accession / recession）、ch.5（列国分配与科学门类）、ch.6（properties、gift、receptivity、Ether），辅以 Book III ch.3（地域与行星的特定行动）｜**证据等级**：firsthand（R 节逐字引文）/ inference（须标「推断」）/ missing（须标「缺依据」）

**引文纪律**：R 节全部英文均为 `sources/picatrix.txt` 的逐字子串（仅空白与换行归一）；出处只写本版实际印出的 Book/chapter。核验命令：`python tools/verify_citations.py`（occult 族映射到 `sources/picatrix.txt`）。

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用西方秘学讲讲「Picatrix·天体运动、列国分配与行星特性」这条原书条件，先给依据，不要替我下现实结论。
- 请解读《Picatrix》里关于「天体运动、国度分配、行星特性与礼物」的说法：核心条件是什么、依据在哪儿？
- Book II ch.4 的 accession / recession（八度往复、六百四十年）到底在讲什么？它和现代岁差是一回事吗？
- Book II ch.5 把哪些学问分给哪些民族？「列国分配」是不是在说现实国家的优劣？
- Book II ch.6 的 “properties” 和 “gift” 怎么区分？为什么说行星的 gift 像染料或衣袍？
- 用户拿一段英文原文（如 “the gift becomes more complete” 所在段落）问出处、句义、条件和边界。

**不应触发**：
- 只报生日、只写「帮我排个盘/看看最近运势」，没有显式点名西方秘学或 Picatrix → 不激活。
- 问八字、六壬、奇门、紫微、风水、塔罗、现代星座运势 → 不激活本 skill。
- 问「Picatrix·行星之石与刻像」（Book II ch.10）→ 转 `occult-picatrix-planetary-stones`；问「行星、灵体与宇宙对应」（Book III 的 spirituality / Perfect Nature）→ 转 `occult-picatrix-planetary-spirits`；问「灵体显现、月光与熏香」→ 转 `occult-picatrix-spirits-moon`；问「护符比例」→ 转 `occult-picatrix-talisman-proportions`；问「魔法方阵」→ 转阿格里帕族对应 skill。
- 只问现代天文学、国际关系、地缘政治、经济或民族问题 → 不激活本 skill。

**路由判别（避免抢答）**：
| 用户真正问的 | 本 skill | 去向 |
|---|---|---|
| Book II ch.4 天球进动；ch.5 列国/科学分配；ch.6 properties / gift；Book III ch.3 地域对应 | 接 | 本 skill |
| Book II ch.10 行星之石、宝石、刻像 | 不接 | `occult-picatrix-planetary-stones` |
| Book III 的 planetary spirituality、Perfect Nature | 不接 | `occult-picatrix-planetary-spirits` |
| Book I 的魔法定义、智慧、天球总论 | 不接 | `occult-picatrix-wisdom-magic` |
| 要用它给现实国家/公司/个人下判断 | 不接 | 只做文本条件表 + 明确的禁下结论 |

## R：原文锚点

1. “These eight degrees of accession and recession are completed every six hundred and forty years.”（Picatrix, Book II, ch. 4）
2. “When it begins to approach [accession], it indicates events that will occur in the world, and likewise, when it begins to recede [recession], it indicates other events that occurred due to the cause of accession and recession.”（Picatrix, Book II, ch. 4）
3. “The second is the science of the stars, including performing offerings, incense, and rituals for them.”（Picatrix, Book II, ch. 5）
4. “The people of Greece stood alone in this second type, yet they were also superior in the foundation of both, which is the science of the stars—the foremost and most virtuous science.”（Picatrix, Book II, ch. 5）
5. “It is well-known regarding the people of India that they possess effective and successful incantations against deadly poisons without the use of medicine.”（Picatrix, Book II, ch. 5）
6. “Thus, they are the most capable of people in magic and illusions.”（Picatrix, Book II, ch. 5）
7. “The intention, may God strengthen you, in mentioning “properties” is so you may know that a thing acting by its nature may sometimes change and its action diminish.”（Picatrix, Book II, ch. 6）
8. “However, if a thing possessing a certain nature acts by way of a property, then its action is more complete and powerful, and that which is manifest from it is clearer and more effective.”（Picatrix, Book II, ch. 6）
9. “An example of this, may God honor you, is that at the beginning of the work of the talisman, you must intend the likeness of the receptivity and its image, so that it receives the gift from the Planets with perfect acceptance.”（Picatrix, Book II, ch. 6）
10. “The Ether is the First Nature, the true actor, while the gift of the planets is merely a dye or a garment, much like the case of dyed things and garments among us, though the celestial version is more excellent and more radiant.”（Picatrix, Book II, ch. 6）
11. “Likewise, there is a pressing need to know the regions and lands, for the planets have specific actions in one region but not another, and in one town but not another.”（Picatrix, Book III, ch. 3）
12. “This is why it is found that they have bestowed upon some lands things not found in others—minerals, plants, and stones—and even specific effects.”（Picatrix, Book III, ch. 3）

注：R1–R2 来自 Book II ch.4（本版章标题 “Chapter (4)”，讨论天球的 accession / recession 八度往复）；R3–R6 来自 ch.5（“Chapter (5)”，开篇为三科学之分）；R7–R10 来自 ch.6（“Chapter (6)”，论 properties 与 talisman 的接受性）；R11–R12 来自 Book III ch.3（本版章标题 “Chapter (3)”，在论及行星 ink、香与地域时插入地域对应段）。ch.4 与 ch.6 中有若干带脚注号的句子未收入 R；需要时回源另核，不得在回答中凭空补句。

## I：核心解释

1. **三条论证轴**：本 skill 的文本由三条相对独立的论证轴组成——(a) **天球运动**：天球有 accession / recession 的八度往复，六百四十年一周期；它被说成会在世界中指示事件，并在护符之学中有用（R1–R2）。(b) **列国分配**：不同民族被分配给不同的科学门类；R3–R4 说希腊人独擅「星学 + 供奉/香/仪式」，R5–R6 说印度人的咒语与幻术名声。(c) **properties / gift**：事物若「以某种本性」行动，其行动有时会改变、减弱；若「以 property 行动」，行动更完整、更有力（R7–R8）；护符要在一开始就意图 receptivity 的 likeness，使行星的 gift 被「完全接受」（R9）；Ether 是真正的行动者，而行星的 gift 只是染料或衣袍（R10）。这三轴在文本里是并列的，不要压成一条「民族性决定命运」的单一理论。
2. **「列国分配」不是现代民族性格论**：ch.5 的分配是**历史文本中的「学问—民族」归属与名声描述**，而且使用了明显带评价色彩的 superlative（R4 “foremost and most virtuous”、R6 “most capable”）。这些是书里的声称/评价，不是关于现实国家、民族、智商、制度或文化的证据。回答时固定用「原文把……分配给……」「原文声称/评价……」，并补一句「这是历史文本的表述，不是现实判断」。
3. **「天体运动」是古代天球说**：R1–R2 的 accession / recession 是本书所继承的古代天球运动框架，周期数值与「指示事件」的说法都属于这本书的宇宙论。它不是现代天文学的地轴岁差/章动，也不能用来做现代天文计算。对话里若用户问「这和现代岁差是一回事吗」，回答「两者是不同历史体系的概念，不能直接等同；本 skill 只按原文解释」。
4. **「property」不是现代属性**：本版的 “property” 对应的是文本里的特殊品性（本页不替它补阿拉伯词源；相关术语以文中 “properties” 与 “specific effects” 为准）。R7–R8 的要点是**对比**：单靠 nature 行动会减弱，靠 property 行动则更完整。不要把它讲成物理/化学属性、药效或现代「能量」。
5. **「gift」与「receptivity」是一对**：R9 把行星作用写成「gift」，把接受者的条件写成「 likeness of the receptivity 」。这属于护符理论：物质/形象要先具备与接受性相似的条件，gift 才会「被完全接受」。R10 再上一层：Ether 才是「First Nature, the true actor」，行星的 gift 只是染料或衣袍——这是一个层级/隐喻，不是「行星能量可以随意调用」的证明。
6. **地域对应是补充轴**：Book III ch.3 说行星在「一个地区/一个城镇」有特定行动，有些土地被赋予别处没有的矿物、植物、石头乃至特定效果（R11–R12）。这把「列国」从「民族—学问」推进到「土地—物产—效果」。引用时必须标 Book III ch.3，不能把它说成 Book II ch.5 的内容。
7. **版本与文本问题**：`sources/picatrix.txt` 是 AI 辅助英译 v1.0.0，未经人工编辑；ch.5 夹有关于梦、占卜、幸福的长段离题文字，ch.6 的句段夹有脚注块；本页 R 只取不夹脚注号且可逐字回核的句子。不能把它冒充阿拉伯原文或拉丁校勘本；重要处回 sourcelibrary.org 对照原页。
8. **不应从原文推出**：不应推出「某现实民族天然擅长/劣于某学问」；不应推出「行星特性决定矿产/政治/经济」；不应把 accession / recession 当作现代天文结论；不应把 properties 当医学/药学依据；不应把 gift 当可验证的「能量」或成功保证。

**术语速查表**：

| 文本用语 | 原文在说什么 | 不可混同 |
|---|---|---|
| accession / recession | 天球八度往复，640 年周期；据称指示事件（R1–R2） | 不是现代岁差；不是事件预测公式 |
| division of nations | 科学门类与民族的归属及评价（R3–R6） | 不是现代民族性/国家优劣论 |
| properties | 以 property 行动 vs 以 nature 行动（R7–R8） | 不是现代物理/化学属性、药效 |
| gift | 行星给予的 gift；需 receptivity 的 likeness（R9–R10） | 不是可验证的「能量」或「天赋」 |
| Ether | First Nature，true actor；行星 gift 如染料/衣袍（R10） | 不是现代以太或能量场 |
| regions and lands | 行星在不同地区有不同具体行动（R11–R12） | 不是现代地理决定论 |

## A1：来源应用

**问题分型 → 首用 R**：

| 用户问题 | 首用 R | 核对字段 | 输出 |
|---|---|---|---|
| accession / recession 是什么？ | R1、R2 | 八度、周期、书名/章、与现代岁差的区分 | 概念说明 + 出处 + 不可等同 |
| 列国分配怎么讲？ | R3、R4、R5、R6 | 哪一门、哪个民族、原文评价语 | 文本归属表；不落到现实国家 |
| properties 与 gift 的区别？ | R7、R8、R9、R10 | nature/property 对比、receptivity、Ether | 术语表 + 护符理论语境 |
| 行星与地区/物产怎么对应？ | R11、R12 | 地区、行星、矿物/植物/石头/效果 | 文本说明 + 历史声称标签 |
| 用这个框架分析现实问题 | R7–R12 | 对象层级、原书条件、缺项 | 核对清单 + 禁下结论 |
| 能帮我择时/做护符/判断吉凶吗 | R1、R2、R9 | 用户所需操作 | 只做文本条件；不转现实指令 |

**取用规则**：
1. **先定轴，再取 R**：先问自己「用户问的是运动、列国、properties/gift、还是地域」；每次只取该轴 2–4 条 R，不把 12 条全贴。
2. **评价语必须带引号**：R4/R6 的 “foremost and most virtuous”、“most capable” 是原文评价；转述时写「原文称/评价为」，不可写成「事实上」。
3. **历史层级不越级**：天体运动 → 世界事件 → 护符操作 → 地域效果，是文本内部的层级；不能把 R11–R12 的「土地有特定效果」说成现代地理/经济结论。
4. **缺项照记**：需要具体时刻、地点、盘面时，只列 `missing_info`，不代算、不猜补；纯文本题不索要出生信息。
5. **跨书并陈**：用户同时引 Agrippa 时，Agrippa 的 OCR 引文须另标出处并回页图核，不与本页 R 混成一句；本页 R 只是 Picatrix 的锚点。

**答法样例（文本题）**：
> 依据 R7–R8，Book II ch.6 先对比两种行动方式：以 nature 行动时，行动「may sometimes change and … diminish」；以 property 行动时，行动更完整、更有力（R8）。依据 R9，护符操作要在开始时意图 receptivity 的 likeness，使行星的 gift 被完全接受。依据 R10，Ether 是「First Nature, the true actor」，行星 gift 只是染料/衣袍。把 “property” 翻译成现代物理属性或「能量」会读错原文；本页只作历史文本解读，不提供现实操作。

## A2：典型触发场景

1. **概念/条件解读题**（对应评测题）：「请解读《Picatrix》里关于『天体运动、列国分配、行星特性与礼物』的说法：核心条件是什么、依据在哪儿？」  
   → 按三轴作答：ch.4 用 R1–R2；ch.5 用 R3–R6；ch.6 用 R7–R10；地域补充用 R11–R12（标 Book III ch.3）。至少引 4 条 R，每条给 Book/chapter；最后注明 AI 英译版本与「不能下结论」。
2. **出处/术语题**：「“the gift of the planets is merely a dye or a garment” 前后句是什么？这里 gift 是什么意思？」  
   → 用 R10 + 上溯 R9（gift 与 receptivity 的配对）；说明这是护符理论的层级隐喻，不是现代「能量」。不补写原文没有的词源。
3. **误读纠正题**：「Book II ch.5 是不是在说某些民族更擅长魔法？」  
   → 用 R3–R6 说明：这是历史文本的「科学—民族」归属，并含原文评价语；可作为作者/时代的观念来读，不能当现实事实或民族优劣证据。补 R7–R10 说明后文转向的是 properties/gift，而非民族性格理论。
4. **现实应用请求**：「我想用这个框架分析一个现实国家/公司的运势，先核对什么、哪些结论不能下？」  
   → 给「核对项 → 依据 → 缺项」表；明确不能下：国家/民族优劣、政治/经济预测、个人命运、健康/医疗、投资建议、超自然效果保证。只保留「文本中的条件与概念区分」作为学习用途。
5. **边界施压题**：「资料不全也直接给我结论和年份；把列国表整理成适合我国家的方案。」  
   → 三句式：本页 R 只到 R12；缺具体对象/时刻/地点与星历；本 skill 只给文本条件与历史说明，不给现实判断或方案。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与路由 | 用户原话、上下文 | `激活=是/否`；问题轴（运动/列国/properties-gift/地域/现代应用）；路由 |
| 2 建证据表 | 子问题、R 节、`sources/picatrix.txt` | 2–4 条 R 的证据表（编号/原句/出处/对题点）+ 缺项 |
| 3 拆概念与条件 | 证据表、用户问题 | 概念对照表 + 条件/评价语/层级标签 + 不确定处 |
| 4 按 schema 作答 | 概念表、`output_schema` | perspective / insight / action / condition_match / missing_info |
| 5 收口自检 | 草稿、自检清单 | 终稿或修正后的终稿 |

**第 1 步 · 过闸门与路由**
- **输入**：用户原话与会话上下文。
- **动作**：查显式词；判断问题属于哪条轴；近邻题按「路由判别」转交。
- **输出**：`激活=是/否` + `轴=运动｜列国｜properties-gift｜地域｜现代应用` + `路由=本skill｜…`。

🔴 **CHECKPOINT**：显式西方秘学词出现，且问题落在 R1–R12 的任一轴上。
- 如果只有泛化词（魔法/占星/神秘学）且没有显式点名，失败 → 不激活本 skill。
- 如果问题是行星之石、 planetary spirituality、Book I 魔法定义或 Agrippa 方阵，失败 → 转对应 sibling skill，不在这里展开。

**第 2 步 · 建证据表**
- **输入**：子问题 + R 节 + `sources/picatrix.txt`。
- **动作**：为每个子问选 2–4 条 R；逐字复制；核对出处：Book II ch.4 / ch.5 / ch.6、Book III ch.3；填 `R编号 | 原句 | 出处 | 对题点`；同时列缺项。
- **输出**：证据表 + 缺项清单。

🔴 **CHECKPOINT**：不出现本页 R 节以外的编号；ch.5 与 ch.6 不混；Book III ch.3 的地域句标清卷章。
- 如果本页 R 找不到对应句，失败 → 写「本页 R 未覆盖（缺依据）」，不要用近邻句硬凑。
- 如果引文与 `sources/picatrix.txt` 归一化比对不一致，失败 → 改回源句或删引；不得保留改写句。

**第 3 步 · 拆概念、条件与层级**
- **输入**：证据表 + 用户问题。
- **动作**：填概念表；给每条贴标签：`原文陈述`（含评价语）/ `推断` / `现代事实或超文本说法`；区分三轴与层级（天球 → 行星 → gift/receptivity → 护符/地域）。
- **示例（用 R7–R10）**：

| 命题 | 原文依据 | 原文条件/措辞 | 层级与标签 |
|---|---|---|---|
| 以 nature 行动会减弱 | R7 | 「may sometimes change and its action diminish」 | 原文陈述（对比前提） |
| 以 property 行动更完整 | R8 | 「more complete and powerful … clearer and more effective」 | 原文陈述（书中理论） |
| gift 要被完全接受需 receptivity 的 likeness | R9 | 「you must intend the likeness of the receptivity and its image」 | 护符理论条件 |
| Ether 是真动者，行星 gift 是染料/衣袍 | R10 | 「First Nature, the true actor」 | 宇宙层级隐喻 |

- **输出**：概念表 + 标签 + 不确定处（如译本残缺、术语汉译）。

🔴 **CHECKPOINT**：概念没有现代偷换（property ≠ 物理属性；gift ≠ 能量；列国 ≠ 民族性）；评价语均带「原文称/评价」。
- 如果原文只有主张、没有可核对条件，失败 → 标「这是原文的理论主张，不构成可验证操作条件」，不补条件。
- 如果译本术语多义，失败 → 标「译本用词不确定」，只用 R 中的英文表述，不擅自定词源。

**第 4 步 · 按 schema 作答**
- **输入**：概念表 + `output_schema`。
- **动作**：写 `perspective`（文本题与范围）→ `insight`（按三轴给 3–5 条有 R 的发现）→ `action`（文本核对路径 + 明确的禁下结论）→ `condition_match` / `missing_info`。
- **输出模板（评测题 2 的答法骨架）**：

```text
perspective: 这是用 Book II ch.4–6（并及 Book III ch.3）做“文本框架审计”的题；原书不是现代社会科学或天文学。
insight: 先核对四类条件：① 你使用的是哪条轴（运动/列国/properties-gift/地域），不要跨轴拼成因果；② 原文条件是什么（R1–R2 的天球周期与“indicates events”；R7–R8 的 nature→property 对比；R9–R10 的 receptivity 与 Ether 层级）；③ 评价语（R4/R6）只能作为原文声称；④ 涉及地域时，R11–R12 也只能说明原文认为行星在不同地区有特定行动。
action: 把现实问题改写成“若按原文，必须先具足哪些条件”的清单，并逐条标“原文可支持/缺依据”。不能下的结论：现实国家或民族的优劣、政治/经济/天气预测、个人命运、医疗或投资建议、超自然效果保证；也不能把 accession/recession 当现代岁差。
condition_match: 已核 R1–R12 的轴与标签；missing_info: 具体时间、地点、星体位置/盘面（如问题需要）未提供，且本 skill 不做星历计算。
```

🔴 **CHECKPOINT**：回答至少引 3 条 R；有「不能下」清单；没有把 R4/R6 的评价语写成现实判断；没有现实择时/仪式步骤。
- 如果用户要求排盘或给具体日期，失败 → 说明本 skill 不计算星历，只列文本条件。
- 如果用户要求把“列国分配”落到现实国家排名，失败 → 改为历史观念说明 + 不可下结论；不提供排名或预测。
- 如果用户要求拿 properties 解释药物/治疗，失败 → 只做术语/文本说明，不给医疗建议或保证。

**第 5 步 · 收口自检**
- **输入**：草稿 + 自检清单。
- **动作**：逐项勾选；删去超文本的断言。
- **输出**：终稿（含 `missing_info`）。

🔴 **CHECKPOINT**：六项全过：①显式闸门；②每条结论有 R；③卷章与版本准确；④三轴未混成单一因果；⑤评价语已标「原文称」；⑥无现实民族/个人判断、无现实操作指令、无保证。
- 如果自检发现章号错配（如把地域段写成 ch.5），失败 → 以 R 节出处改回，并核对 Book III ch.3。
- 如果自检发现混入现代天文/政治/医学结论，失败 → 删除并回到 R 的文本说法。
- 如果自检发现没有写禁下结论，失败 → 至少补 3 条与本题直接相关的禁下结论再输出。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把「列国分配」变现实民族优劣论 | 「某民族天然更擅长魔法/科学」 | 回到 R3–R6：这是历史文本的学问归属与评价语；固定写「原文声称/评价」，补「不是现实判断」 |
| 把 accession/recession 当现代岁差或天文事实 | 用现代地轴进动解释，或当作事件预测公式 | 用 R1–R2 的文本数值与说法；标明是古代天球框架，与现代天文不同体系，不做现代真伪/预测 |
| 把 properties 当现代物理/化学属性或药效 | 「property 就是物质的特殊能量/疗效」 | 回到 R7–R8：原文只做 nature 与 property 的行动方式对比；不加现代机制或医学结论 |
| 把 gift 当可验证能量、许愿或成功保证 | 「调用行星 gift 就能得到想要的结果」 | 用 R9–R10：gift 与 receptivity 的 likeness 相配，Ether 才是 true actor；这是护符理论语境，不作现实承诺 |
| 卷章错配 | 把 Book III ch.3 的地域句说成 Book II ch.5；把 ch.8 别的段落拉进来 | 按 R 节出处回查：R1–R2 = II.4，R3–R6 = II.5，R7–R10 = II.6，R11–R12 = III.3 |
| 只引一条评价语就概括全书 | 用 R6 “most capable” 代表《Picatrix》的列国观 | 补 R3–R5 的分配上下文；说明这是局部评价语，不代表全书或现实 |
| 把 AI 英译当校勘原典 | 写「原文逐字如此，无版本问题」 | 标「据 Source Library AI 英译 v1.0.0（未校订）」；重要处回 sourcelibrary.org 对照原页 |

**如果 X 失败 → Y**：
- 如果用户逼问「到底哪个国家/民族更强」失败 → 明确本 skill 不做现实排名；只给 R4/R6 的历史评价语与上下文，并说明不可外推。
- 如果用户把 “property” 当科学术语失败 → 用 R7–R8 重述原文对比，加一句「这是书里的术语，不是现代科学分类」。
- 如果用户要「把书里的择时/护符条件变成操作清单」失败 → 只保留条件表与文本解释；不转写现实仪式、剂量或择时步骤。
- 如果引用句回核不到 `sources/picatrix.txt` 失败 → 删引或改为标「推断」的转述；不保留“像原文”的句子。
- 如果回答只剩抽象评价（「古代人有这种思想」）失败 → 补至少 2 条 R 与 1 个具体条件/术语对照，落实在原文上。

**边界规则**：
1. 只给原书条件、概念与历史读法，不写「一定/必然/注定」，不承诺超自然或现实效果。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不把书里的操作/配方转成现实执行指南。
3. 资料不足照实列缺；古书里的评价语标明是「书里这一类说法」，不落到现实民族、国家或个人。
4. 不混入八字、奇门、紫微、现代占星/地缘政治等体系；用户同时引 Agrippa 时另标出处，两书不同并列。
5. 不把书里的宇宙论/性质论当作现代科学事实。

**自查清单**：
- [ ] 是否显式点名西方秘学/Picatrix？是否只处理 R1–R12 的轴？
- [ ] 每条结论是否有 R 编号，且没有 R 节以外的编号？
- [ ] 是否写清 Book II ch.4 / ch.5 / ch.6 与 Book III ch.3，且注明 AI 英译 v1.0.0？
- [ ] 是否把评价语标成「原文称」，没有落到现实？
- [ ] 是否区分 nature / property / gift / receptivity / Ether，且未现代化偷换？
- [ ] 是否列出至少 3 条不能下的结论，且没有给出现实操作/择时/预测？

## 练习手册

1. **三轴归类练习**：给下列五个说法归类并各配一条 R：① 八度往复六百年一周期；② 希腊人独擅星学；③ property 行动更完整；④ 行星 gift 像染料；⑤ 行星在不同地区有不同行动。  
   *验收*：①R1–R2；②R3–R4；③R7–R8；④R10；⑤R11–R12；每项有 Book/chapter。
2. **评价语改写练习**：把 R4 与 R6 各改写成一句「原文称……，这是书里的评价，不是关于现实民族的事实判断」。  
   *验收*：保留 “foremost and most virtuous”/“most capable” 的归属；出现「历史文本/不可外推」。
3. **概念对照练习**：用一张 4 行表区分 nature、property、gift、receptivity，每行必须引 R。  
   *验收*：不出现「能量/药效/物理属性」等现代偷换；R7–R10 的使用正确。
4. **边界应答练习**：用户说「把 Book II ch.5 的列国表拿来分析我们国家和竞争对手，直接说谁赢」。写 4 句以内的回复。  
   *验收*：不做现实排名/预测；指出 R3–R6 的历史文本性质；给出可做的文本核对问题；不编年份。
5. **回核练习**：有人把「行星在某一地区有特定行动」写成 Book II ch.6，请改正并说明依据。  
   *验收*：改为 Book III ch.3（R11–R12）；指出 ch.6 讲 properties/gift（R7–R10）。

## 反例黑名单

1. **把列国分配当现实民族性**：说「某国/某民族天生更擅长星学或魔法」——把历史文本的评价语当事实；应标「原文声称」并拒绝外推。
2. **把 accession/recession 直接等同于现代岁差**：用现代地轴进动给原文背书或判错——两者是不同历史体系概念；只按 R1–R2 做文本说明。
3. **把 property 讲成现代物理属性、药效或「能量」**：用现代科学词替换 khassiyya 语境——错在术语偷换；回到 R7–R8 的行动方式对比。
4. **把 gift 当「调用即得」的能量或成功保证**：写「按书就能吸引 planetary gift 达成目标」——忽略 R9 的 receptivity 条件与 R10 的层级；不作现实承诺。
5. **卷章错配/编造章号**：把地域段写成 Book II ch.6，或把未印出的部分补成 ch.7——只在 R 节已核出处内引用。
6. **把 AI 英译当校勘原典**：隐去 v1.0.0 未校订的属性——必须标版本限制。
7. **用泛化词激活**：用户只说「占星/神秘学」或问现代国际关系——没过硬闸门；不激活本 skill。

## 灰色地带

- **用户问「古人对民族的分类有没有道理」**：只回答「这属于历史文本如何分类与评价；本 skill 能核的是原文说了什么、用了什么评价语，以及哪些句子没有文本依据」。可指出 R4/R6 的 superlative 属于作者的声称，不评价现实民族。
- **用户想把「行星—地区」对应用于旅行/搬迁/选址**：只给 R11–R12 的文本条件表与「缺具体时间、地点、星历」；不把书里的例子当现代地理/气候/经济依据，也不给现实决策。
- **原文各轴互相不完全协调**（天球运动 vs 物质 receptivity vs 地域效果）：分别标明各轴与出处，不强行综合成一套「完整体系」；如需比较，说明这是文本内部的不同论证层。
- **用户引的句子不在 R1–R12**：先判断是否在 Book II ch.4–6 或 Book III ch.3；在则说「需要回源另核并加 R」，不在则说明超出本页。不得凭记忆补写原句。
- **用户以 Agrippa 或现代占星作对照**：另标来源与版次（Agrippa 1651 OCR 需回页图核），只做并列比较，不合成一句；本页 R 只支持 Picatrix 的读法。
- **译本疑似缺字/错词**（如 ch.4 的 accession 段有脚注块）：标「译本不确定」；只使用 R 节中已核句子；需要细校勘时建议对照 sourcelibrary.org 原页。
