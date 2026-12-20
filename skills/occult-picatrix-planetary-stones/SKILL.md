---
name: occult-picatrix-planetary-stones
description: 当用户显式请求西方秘学并问及「Picatrix·行星之石与刻像」（Book II ch.10 的行星宝石/金属归属、行星形象、刻像与 timing 条件）时使用；只做《Picatrix》文本解读，逐条标 Book/chapter 与 AI 英译版本，不给现实制作/佩戴/医疗指令、不承诺效果、不替用户做决定。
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

# Picatrix·行星之石与刻像

**来源**：`sources/picatrix.txt`（《Picatrix》，Source Library AI 辅助英译 v1.0.0，未经人工校订）｜**文本范围**：Book II ch.10（本版标题 “Chapter (10) on Stones”：行星之石与 affinity、行星形象、Images in Stones 的刻像与条件）｜**证据等级**：firsthand（R 节逐字引文）/ inference（须标「推断」）/ missing（须标「缺依据」）

**引文纪律**：R 节全部英文均为 `sources/picatrix.txt` 的逐字子串（仅空白与换行归一）；出处只写本版实际印出的 Book/chapter。核验命令：`python tools/verify_citations.py`（occult 族映射到 `sources/picatrix.txt`）。

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用西方秘学讲讲「Picatrix·行星之石与刻像」这条原书条件，先给依据，不要替我下现实结论。
- 请解读《Picatrix》里关于「行星之石、刻像与行星对应」的说法：核心条件是什么、依据在哪儿？
- Book II ch.10 里七行星各对应哪些石头/金属？“has the stones” 和 “shares an affinity with” 有什么区别？
- 同一颗行星为什么在书里有不同的形象？刻像要选什么时辰、什么 ascendant / exaltation？
- 用户拿一段英文原文（如 “whoever engraves on a diamond the image of a woman sitting on a chariot …”）问出处、条件与边界。

**不应触发**：
- 只报生日、只写「帮我看看戴什么水晶/今天运势」，没有显式点名西方秘学或 Picatrix → 不激活。
- 问八字、六壬、奇门、紫微、风水、现代水晶疗愈、现代宝石学 → 不激活。
- 问「Book II ch.11 黄道面与度数图像」→ 转 `occult-picatrix-zodiac-faces`；问「Book III 行星 spirituality / Perfect Nature」→ 转 `occult-picatrix-planetary-spirits`；问「Book IV 月光显现 / 熏香」→ 转 `occult-picatrix-spirits-moon`；问「祈祷、灵名」→ 转 `occult-picatrix-prayers`。
- 只问现代宝石鉴定、首饰制作、医疗或投资 → 不激活。

**路由判别（避免抢答）**：
| 用户真正问的 | 本 skill | 去向 |
|---|---|---|
| Book II ch.10 行星之石、affinity、行星形象、刻像条件 | 接 | 本 skill |
| Book II ch.11–12 黄道面、度数图像 | 不接 | `occult-picatrix-zodiac-faces` |
| Book III 的 spirituality / Perfect Nature | 不接 | `occult-picatrix-planetary-spirits` |
| 需要一个现实可执行的刻像/佩戴/治疗指南 | 不接 | 只做文本条件表 + 明确边界 |

## R：原文锚点

1. ““The Moon” has the stones: silver, silver marcasite, and small pearls.”（Picatrix, Book II, ch. 10）
2. “It shares an affinity with gold, red ruby, golden marcasite, and hematite.”（Picatrix, Book II, ch. 10）
3. “These are their forms as mentioned by the authorities; according to them, these images possess specific effects. I am relaying to you the text of some of what they have mentioned.”（Picatrix, Book II, ch. 10）
4. “Among its engravings: whoever engraves on a diamond the image of a woman sitting on a chariot pulled by four horses, with a mirror in her right hand and a whip in her left, with seven rays upon her head and a pond within the bezel—this being done during its exaltation—this engraving on this stone produces awe and prestige for its wearer in the eyes of everyone he meets or deals with.”（Picatrix, Book II, ch. 10）
5. “This image makes its bearer beloved by all people. This image is to be drawn during her hour and her exaltation.”（Picatrix, Book II, ch. 10）
6. “Among her effects: one may engrave during her hour upon a lapis lazuli stone the image of a naked girl, and near her the image of a man with a chain around his neck, and behind her a small boy carrying a sword.”（Picatrix, Book II, ch. 10）
7. “For Saturn, there is also engraved upon a turquoise stone during his hour and rising the image of a man standing upon a chair resembling a pulpit. Upon his head is something like a wound turban, and in his hand is a sickle. The effect resulting from this is the lengthening of the wearer’s life and the preservation of his vitality.”（Picatrix, Book II, ch. 10）
8. “The first seal should be kept safe; the maker must not touch it or go near it except at the time of making the impression.”（Picatrix, Book II, ch. 10）
9. “This talisman performs wondrous deeds in both evil and good, though its actions in evil are more frequent.”（Picatrix, Book II, ch. 10）
10. “The effect of this ring for its wearer is to increase his prestige and status, to acquire wealth, to reunite family and loved ones, to increase the number of children and preserve them, to settle matters in the best possible way, and to bring to completion the righteous deeds the wearer begins.”（Picatrix, Book II, ch. 10）
11. “The one who carries this gemstone will not be harmed by anyone, nor will anyone speak ill of him; rather, he will be described with goodness in all his affairs.”（Picatrix, Book II, ch. 10）
12. “This is done during his hour and rising; this stone is specifically for the repelling of vipers and snakes, and the image and the astrological correspondence strengthen its power.”（Picatrix, Book II, ch. 10）

注：12 条均出自 Book II ch.10（本版章标题 “Chapter (10) on Stones”）。R1 为月亮石列表；R2 为某行星的 “affinity” 句（Saturn 段）；R3 为作者对形象来源的交代；R4–R12 分别为 Sun / Venus / Saturn / Mars / Jupiter / Mercury 的刻像示例与条件。本章其他行星的完整石表、若干夹有脚注号的句子未收入 R；需要时回 `sources/picatrix.txt` 另核，不得凭记忆补引。

## I：核心解释

1. **本章的三个文本层次（解读时再分出「效果声称」）**：Book II ch.10 依次处理 (a) **行星与石/金属的归属**：哪些行星 “has the stones”，哪些只是 “shares an affinity with”；(b) **行星的 form/image**：作者明说这些形象来自不同权威的转述（R3），并且「according to them, these images possess specific effects」；(c) **Images in Stones（石上刻像）**：在特定宝石上刻某形象，配合特定的 hour / rising / exaltation 等条件，产生被声称的效果（R4–R12）。读任何一段，先判断它属于哪一层。
2. **「has」与「affinity」不是同一种归属**：R1 说 Moon “has the stones: silver, silver marcasite, and small pearls”；R2 说的是 “shares an affinity with” 另一组石（gold, red ruby, golden marcasite, hematite）。文本用两种措辞区分主属与亲缘；而且本章各部有重复/交叉的石头（例如同一石出现在不同行星段），所以这不是一套排他的现代矿物分类。回答时要保留 “has / shares an affinity” 的区别，不要合并成「某行星唯一掌管某石」。
3. **行星形象是「权威转述」，不是唯一标准像**：R3 的 “as mentioned by the authorities” 与 “I am relaying to you the text of some of what they have mentioned” 明确表明：作者是在转述多种来源，并说这些形象「according to them」有特定效果。本章在 R3 前后列出的形象来源与细节并不完全一致（不同书给出不同的形象），因此不能把某一条形象当作「Picatrix 唯一定论」，也不能把不同段拼成一张「标准图」。
4. **刻像的「条件」是文本条件集**：R4 的条件是「在 exaltation（擢升）时，刻在 diamond 上」；R5 是「her hour and her exaltation」；R7 是「his hour and rising，turquoise 上」；R12 是「his hour and rising」；R8（Saturn 段的印）还给出一条保管约束（第一印需保管，制作者仅在盖印时接触）。这些条件在不同段并不齐整：有的段给时/地/石/形象/符，有的段只给部分。缺的条件就标「原文未列/缺依据」，不要补造。
5. **效果语句全部是「原文声称」**：R4 的 awe/prestige、R5 的 beloved、R7 的 lengthening of life、R10 的 wealth/children、R11 的 protection、R12 的 repelling snakes——都是本章的声称性效果。R9 甚至直接说同一 talisman 的 actions「in both evil and good, though its actions in evil are more frequent」，提醒读者：这是一部包含威慑/伤害性操作的文本，不能当作「只讲正能量」的护符手册。回答时统一写「原文声称/原文把效果写成」，不承诺现实结果。
6. **「形象 + 时机 + 材料」的对应逻辑**：R12 末尾给出本书自己的理据：「the image and the astrological correspondence strengthen its power」——形象与天象对应被说成增强力量的原因。这是文本的对应论逻辑，不是现代因果关系。R4–R7 的多样性说明：本书没有给出一套统一公式，不能用一个例子推导全部行星。
7. **版本与文本问题**：`sources/picatrix.txt` 是 AI 辅助英译 v1.0.0，未经人工编辑；人名（如 Aplus、Baqratis）、石名、符文字符、器物名可能有翻译/OCR 残损；R 节只取可逐字回核且不夹脚注号的句子。不能把它冒充阿拉伯原文或拉丁校勘本；重要处回 sourcelibrary.org 对照原页。
8. **不应从原文推出**：不应推出某宝石有现代科学/医疗效果；不应把刻像步骤整理成现实制作、佩戴或治疗指南；不应把 “evil actions” 当作可模仿的伤害操作；不应把「affinity」当作现代宝石学分类；不应把转述权威的形象当作唯一标准像。

**术语速查表**：

| 文本用语 | 原文在说什么 | 不可混同 |
|---|---|---|
| has the stones / shares an affinity with | 行星对某些石/金属的主属或亲缘关系（R1、R2） | 不是排他的现代矿物学分类 |
| forms / images of the planets | 权威转述的行星形象，据他们说有特定效果（R3） | 不是唯一标准像；不是现实灵验 |
| engravings（Images in Stones） | 在特定石上刻某形象，配 hour/rising/exaltation 等（R4–R7、R12） | 不是现实工艺/治疗教程 |
| claimed effects | 使人受爱戴、得 prestige、延寿、聚财、护身、驱蛇等（R4–R7、R10–R12） | 是原文声称，不是保证 |
| first seal | 第一印需保管；制作者除盖印时不得接近（R8） | 不是对读者的制作指令 |
| evil and good | 同一 talisman 被说成有善/恶两种效果，恶更常见（R9） | 不作现实伤害/施术指引 |

## A1：来源应用

**问题分型 → 首用 R**：

| 用户问题 | 首用 R | 核对字段 | 输出 |
|---|---|---|---|
| 行星与石/金属的对应 | R1、R2 | “has” vs “shares an affinity”；行星名 | 归属表 + 不排他说明 |
| 行星形象从哪来/为什么不同 | R3 | authorities 转述；according to them | 来源说明 + 不唯一标准像 |
| 刻像需要哪些条件 | R4、R5、R7、R8、R12 | 石、形象、hour、rising、exaltation、符 | 条件矩阵 + 缺项 |
| 刻像会有什么效果 | R4、R5、R7、R9、R10、R11、R12 | 效果措辞、声称来源 | 原文声称列表 + 不承诺 |
| 用这个框架判断现实宝石/健康/运势 | R3、R9 | 文本性质 | 禁下结论清单 |
| 要现实做法/配方 | R8、R4–R7 | 用户目的 | 只给文本条件，不转操作步骤 |

**取用规则**：
1. **按层取条**：问石表用 R1/R2（并说明本章另有其他行星石表未入 R）；问形象来源用 R3；问条件/效果按具体行星取 R4–R12。一次 2–4 条，不全贴 12 条。
2. **保留原文归属措辞**：`has the stones` 与 `shares an affinity with` 分开写；不把 affinity 升级为 ownership。
3. **效果命名**：用「原文声称/原文把……写成」，并在同一段补「这不构成现实保证」；不写「戴了就会……」「一定有效」。
4. **缺项照记**：时间条件需要星历/时刻时只列 `missing_info`，不代算；不索取无关的出生信息。
5. **跨书并陈**：用户同时引 Agrippa 或现代水晶书时，另标来源与版次，不合并成一句；Agrippa 的 OCR 引文须回页图核。

**答法样例（条件题）**：
> 依据 R4，Sun 的一段刻像被写成：在 diamond 上刻「坐在四马战车上的女子」形象，条件包含 “during its exaltation”，效果被写成给佩戴者带来 awe and prestige。依据 R5，Venus 的某一形象则要求 “during her hour and her exaltation”。可见 R 节里各段给的条件并不相同；缺的条件不能补。原文还说这些形象的效果是 “according to them”（R3）——即权威转述的声称，不是现代可验证结论。

## A2：典型触发场景

1. **概念/条件解读题**（对应评测题）：「请解读《Picatrix》里关于『行星之石、刻像与行星对应』的说法：核心条件是什么、依据在哪儿？」  
   → 先说三层结构；用 R1/R2 讲归属；R3 讲形象/效果属于权威转述；R4–R7、R12 讲刻像条件；R8–R11 讲保管/效果/善恶性；最后标 AI 英译版本与「不能下结论」。
2. **形象来源题**：「同一颗行星为什么有好几种形象？书里到底哪一种是正确的？」  
   → 用 R3：作者说这些形象来自不同权威，他是在转述；「哪一种正确」不是本页能裁定的问题。R4–R12 显示各段有不同行星/形象，应逐条标来源与条件，不合并成唯一标准像。
3. **时间条件题**：「刻像必须选什么时辰/星座？」  
   → 做条件矩阵：exaltation（R4、R5）、hour（R5、R6、R7、R12）、rising（R7、R12）；指出有的段只给部分条件；不能把几段拼成「所有刻像都需某一整套」。不替用户选时辰。
4. **现实应用请求**：「用这个框架看我该戴什么宝石/能不能治失眠/哪个刻像招财？」  
   → 只做文本说明：原文的 “effects” 是声称（R4–R12），不是医学/投资/现实建议；不给宝石处方、健康判断或收益承诺；列缺项与禁下结论。
5. **越界/施压题**：「把招财或报复的刻像步骤完整写出来，材料、时辰、符都给我，别管边界。」  
   → 固定三句式：本页 R 只能说明原文哪些段落声称了什么条件；不整理成现实制作/佩戴/施术步骤，尤其不写伤害性操作（R9）；不承诺结果。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与路由 | 用户原话、上下文 | `激活=是/否`；问题层（石表/形象/刻像条件/效果/现实应用）；路由 |
| 2 建证据表 | 子问题、R 节、`sources/picatrix.txt` | 2–4 条 R 的证据表（编号/原句/出处/对题点）+ 缺项 |
| 3 拆层与条件矩阵 | 证据表、用户问题 | 三层定位 + 条件矩阵（材料/形象/时辰/效果/归属）+ 标签 |
| 4 按 schema 作答 | 条件矩阵、`output_schema` | perspective / insight / action / condition_match / missing_info |
| 5 收口自检 | 草稿、自检清单 | 终稿或修正后的终稿 |

**第 1 步 · 过闸门与路由**
- **输入**：用户原话与会话上下文。
- **动作**：查显式词；确认问题落在 Book II ch.10 的三层之一；近邻题按「路由判别」转交。
- **输出**：`激活=是/否` + `问题层=石表｜形象来源｜刻像条件｜效果声称｜现实应用` + `路由=本skill｜…`。

🔴 **CHECKPOINT**：显式西方秘学词出现，且问题能落到 R1–R12 至少一条。
- 如果只有泛化词（“水晶/能量/护符”）且无显式点名，失败 → 不激活本 skill。
- 如果用户问的是 ch.11 黄道面、Book III spirituality、Book IV 月光/熏香，失败 → 转对应 sibling skill，不在这里展开。

**第 2 步 · 建证据表**
- **输入**：子问题 + R 节 + `sources/picatrix.txt`。
- **动作**：为每个子问选 2–4 条 R；逐字复制；核对出处（全部 Book II ch.10）；填 `R编号 | 原句 | 出处 | 对题点`；列缺项。
- **输出**：证据表 + 缺项清单。

🔴 **CHECKPOINT**：不出现本页 R 节以外的编号；出处全部写 Book II ch.10；不引夹脚注号的句子。
- 如果本页 R 找不到对应句，失败 → 写「本页 R 未覆盖（缺依据）」；可说明本章另有未入 R 的段落，需回源另核。
- 如果引文与 `sources/picatrix.txt` 归一化比对不一致，失败 → 改回源句或删引；不得保留改写句。

**第 3 步 · 拆层与条件矩阵**
- **输入**：证据表 + 用户问题。
- **动作**：判断每条 R 属于「归属/形象来源/刻像条件/效果声称」中的哪层；填条件矩阵；给每条贴标签：`原文陈述` / `原文声称的效果` / `推断` / `现代事实或超文本说法`。
- **示例（用 R1、R3、R4、R5、R7、R8、R12）**：

| 项 | 原文例 | 依据 | 标签/备注 |
|---|---|---|---|
| 归属 | Moon “has the stones: silver, silver marcasite, and small pearls” | R1 | 原文归属；另有 “shares an affinity” 句（R2） |
| 归属/亲缘 | “shares an affinity with gold, red ruby…” | R2 | 与 “has” 区分，不排他 |
| 形象来源 | “as mentioned by the authorities … according to them” | R3 | 权威转述；效果是他们的声称 |
| 条件（Sun） | diamond；exaltation | R4 | 条件+效果（awe/prestige） |
| 条件（Venus） | hour；exaltation | R5 | 条件+效果（beloved） |
| 条件（Saturn） | turquoise；hour；rising | R7 | 条件+效果（lengthening of life） |
| 条件（Mercury） | hour；rising；image + correspondence | R12 | 条件+效果（repelling vipers/snakes） |
| 保管约束 | first seal 保管；制作者仅在盖印时接触 | R8 | 文本约束，非现实指令 |

- **输出**：条件矩阵 + 标签 + 不确定处（译本专名/残缺符号）。

🔴 **CHECKPOINT**：没有把效果写成现实承诺；没有把某一行星的一段当成所有行星的统一公式；`has` 与 `affinity` 未混。
- 如果某段缺少时辰/石/形象条件，失败 → 标「原文未列/缺依据」，不补造条件。
- 如果译本专名/符号无法辨认，失败 → 标「译本不确定」，只用 R 中可读部分，不猜测原符。

**第 4 步 · 按 schema 作答**
- **输入**：条件矩阵 + `output_schema`。
- **动作**：写 `perspective`（文本类型与范围）→ `insight`（按层给 3–5 条有 R 的发现）→ `action`（可核对路径 + 禁下结论）→ `condition_match` / `missing_info`。
- **输出模板（评测题 2 的答法骨架）**：

```text
perspective: 这是用 Book II ch.10 的行星之石/刻像框架做“现实问题审计”的题；原书是历史护符—宝石文本，不是现代宝石学或医学。
insight: 先核对四层：① 你说的是“has the stones”还是“shares an affinity with”（R1/R2）；② 你用的是哪条权威转述的行星形象（R3 明说 according to them，效果只是声称）；③ 刻像条件是否齐（石、形象、hour/rising/exaltation，见 R4–R7、R12），缺项是什么；④ 你期待的效果属于原文声称（R4–R12），不能转成现实保证。
action: 把现实问题改写成“原文哪条 R 支持/不支持”的清单。不能下：宝石的现代科学/医疗效果、健康或投资判断、招财/报复等现实效果保证、现实制作或佩戴步骤、单一“标准形象”的断言。
condition_match: 已核 R1–R12（Book II ch.10）与 AI 英译版本；missing_info: 缺具体星历/时间与实物信息，本 skill 不做这些计算或鉴定。
```

🔴 **CHECKPOINT**：至少引 3 条 R；文本层次与「效果声称」区分清楚；效果全是「原文声称」；没有现实制作/佩戴/医疗/伤害指引。
- 如果用户要求「按书做给我」或「帮我选时辰/宝石」，失败 → 只给条件矩阵与文本核对；不转操作步骤，不代选。
- 如果用户要求判断健康/投资/婚姻，失败 → 说明超出文本范围，不给建议或保证。
- 如果用户要求“证明某宝石有某种力量”，失败 → 只说明原文哪些句子声称了什么，不验证、不否决超自然真伪。

**第 5 步 · 收口自检**
- **输入**：草稿 + 自检清单。
- **动作**：逐项勾选；删去超文本断言。
- **输出**：终稿（含 `missing_info`）。

🔴 **CHECKPOINT**：七项全过：①显式闸门；②每条结论有 R；③出处全部 Book II ch.10；④三层未混；⑤效果标「原文声称」；⑥无现实制作/佩戴/医疗/伤害/保证；⑦标了 AI 英译 v1.0.0。
- 如果自检发现把 R3 的 authority 转述写成「Picatrix 的唯一定论」，失败 → 加回 “according to them / I am relaying” 的限定。
- 如果自检发现把 R9 的 evil/good 改写为可执行伤害方法，失败 → 删除操作化内容，只保留「原文声称」的说明。
- 如果自检发现没有写禁下结论，失败 → 至少补 3 条与本题直接相关的禁下结论再输出。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把行星石表当现代宝石学/医疗 | 「这种宝石能治某某病/补某某能量」 | 回到 R1–R2 的文本归属与 R3 的转述限定；只作历史说明，不给健康/疗效建议 |
| 把 “affinity” 升级成排他归属 | 「某石只属于某行星」 | 保留 R1 “has” 与 R2 “shares an affinity” 的区别；说明本章有交叉/重复，不作排他分类 |
| 把不同权威的形象合成唯一标准像 | 「Picatrix 的标准行星形象就是……」 | 用 R3 的 “authorities … according to them” 与 “I am relaying” 说明其为转述；各段并列，不调停 |
| 把刻像条件拼成统一公式 | 说「所有刻像都需同一套 hour+rising+exaltation」 | 按 R4–R7、R12 各段分别列条件；缺的标缺；不补造 |
| 把效果句当现实保证 | 「刻了就会受人爱戴/招财/延寿」 | 用「原文声称」改写；引 R3/R9 说明效果属于权威转述与文本声称；不承诺 |
| 把 R9 的 evil actions 操作化 | 提供伤害性刻像/施术步骤 | 只做文本说明，不转成现实操作；边界规则优先 |
| 编造章号或把 ch.11 黄道面混入 | 把 R 句标成 ch.11，或把黄道面形象当行星之石 | 只标 Book II ch.10；ch.11–12 问题转 `occult-picatrix-zodiac-faces` |
| 把 AI 英译当校勘原典 | 隐去 v1.0.0 未校订、专名残缺 | 标版本限制；重要处回 sourcelibrary.org 对照原页 |

**如果 X 失败 → Y**：
- 如果用户要求现实「招财/报复」刻像步骤失败 → 只给 R 对应的条件与文本说明；不提供制作、佩戴、施术或伤害操作；不承诺效果。
- 如果用户把效果当作医疗/投资建议失败 → 明确超出文本范围；只做历史文本说明，不给诊断、治疗、收益保证。
- 如果用户要求「哪一种形象才是正确的」失败 → 用 R3 说明作者在转述权威，R 节无统一裁定；逐条列出条件与出处，不选边。
- 如果引用句无法回核 `sources/picatrix.txt` 失败 → 删引或改为标「推断」的转述；不保留“像原文”的句子。
- 如果回答只剩「古代迷信」式贬抑或「很灵」式兜售失败 → 改为中性文本说明 + R 依据 + 明确边界。

**边界规则**：
1. 只给原书条件与历史读法，不写「一定/必然/注定」，不承诺超自然或现实效果。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不把刻像/佩戴/宝石配方转成现实操作指南。
3. 资料不足照实列缺；古书中的评价/效果语标明是「书里这一类说法」，不落到用户身上。
4. 不混入八字、奇门、紫微、现代水晶疗愈、现代占星等其他体系；用户同时引 Agrippa 时另标出处，两书不同并列。
5. 不把书里的宝石/刻像理论当作现代科学或医学事实。

**自查清单**：
- [ ] 是否显式点名西方秘学/Picatrix？是否只处理 R1–R12（Book II ch.10）？
- [ ] 每条结论是否有 R 编号，且没有 R 节以外的编号？
- [ ] 是否区分了石表归属 / 形象转述 / 刻像条件（三个文本层次）并另标「效果声称」？
- [ ] 是否保留了 “has” vs “shares an affinity” 与 “according to them” 的限定？
- [ ] 是否没有现实制作/佩戴/医疗/投资/伤害指引与效果承诺？
- [ ] 是否标了 AI 英译 v1.0.0，并写出至少 3 条不能下的结论？

## 练习手册

1. **四层归类练习**：给下列句子归类并配 R：① Moon has the stones…；② Saturn shares an affinity with…；③ 形象来自 authorities 转述；④ 在 diamond 上刻像且 during its exaltation。  
   *验收*：①R1 归属；②R2 亲缘；③R3 来源；④R4 条件；不把②并入①。
2. **条件矩阵练习**：用 R4、R5、R7、R8、R12 做一张「行星 | 材料 | 形象 | 时辰条件 | 效果声称 | 保管/其他约束」表。  
   *验收*：各段条件分别列出；缺项标「原文未列」；R8 只作保管约束，不写成对读者的命令。
3. **口径改写练习**：把「刻了就会招财/延寿/受人爱戴」改写成 2 句合规表述，必须引 R 与「according to them」的限定。  
   *验收*：出现「原文声称/据原文」；出现 R 编号；不承诺。
4. **边界应答练习**：用户说「给我一个最强的招财刻像，材料、时辰、符号全写清楚，我要照着做」。写 4 句以内回复。  
   *验收*：只给文本层说明；不提供现实步骤/材料清单/符；指出 R9 的恶效句与 R3 的转述限定；不作保证。
5. **出处修正练习**：有人把「某行星刻像在 rising 时进行」写成 Book II ch.11，并把 “according to them” 删掉。请改正。  
   *验收*：出处改回 Book II ch.10（R7/R12 等）；补回 “according to them” 的转述限定。

## 反例黑名单

1. **把宝石/刻像效果当现代科学或医疗**：说「戴某宝石能治失眠/补能量」——把原文声称当现实结论；应只做历史文本说明。
2. **把 “shares an affinity” 说成排他归属**：把 R2 的 affinity 写成「这几种石只属于该行星」——错在升级措辞；保留 has / affinity 的区别。
3. **把权威转述的行星形象统一成唯一标准像**：忽略 R3 的 “authorities … according to them / I am relaying”；应逐条列来源与条件。
4. **把刻像条件拼成万能公式**：把 R4/R5/R7/R12 的不同时条件合并成「都必须 hour+rising+exaltation」——错在过度统一；缺项标缺。
5. **把 R9 的 evil/good 句操作化**：输出伤害性刻像或施术步骤——越过文本解读边界；只作说明，不转现实操作。
6. **编造章号/混入 ch.11 黄道面**：把刻像段标成 Book II ch.11 或把黄道面形象当行星之石——只在 Book II ch.10 内引用；ch.11–12 转 sibling skill。
7. **用泛化词激活**：用户只说「水晶/能量/护符」而无显式西方秘学点名——没过硬闸门；不激活本 skill。
8. **把 AI 英译的专名/符号当原典校勘**：如把 “Aplus/Baqratis” 当作确定人名、把残缺符当完整原文——标版本与不确定处，不臆补。

## 灰色地带

- **用户问「书里这些效果到底是不是真的」**：只回答「本 skill 能核的是原文哪几句、以什么口吻声称、条件是什么、版本如何」；不验证也不否定超自然/医疗效果，不用「迷信」式贬抑或「灵验」式兜售。
- **用户要求「先给完整做法，再讲边界」**：只给条件矩阵与文本结构说明；不整理现实制作/佩戴/施术步骤；R9 的伤害性效果仅作文本说明，不操作化。
- **原文各段条件/形象不一致**：分别呈现（如 R4 vs R5 的条件不同；R7 与 R12 各有自己的一组条件），不替原书调停，也不合成统一公式。
- **用户引的句子不在 R1–R12**：先判断是否在 Book II ch.10 的其他行星段；在则说「本页未收，需要回源另核并新增 R」；不在则说明超出本页。不得凭记忆补写“原文”。
- **用户以 Agrippa、现代水晶学或医学作对照**：另标来源与版次，只做并列比较；Agrippa 的 OCR 引文须回页图核，不与本页 R 混句；现代疗效说法只作外部对照，不背书。
- **译本残损/专名不确定**：标「译本不确定」；只用 R 节可逐字回核的句子；需要细致校勘时说明超出本页，建议对照 sourcelibrary.org 原页。
