---
name: occult-picatrix-zodiac-faces
description: 当用户显式点名 Picatrix（《Picatrix》）、占星魔法、行星护符、魔法方阵、阿格里帕/Agrippa、Three Books of Occult Philosophy 或西方秘学，并问到 Picatrix 的黄道十二面（faces/decans，每面 10 度）、度数图像（images of the degrees）或印度学派十度面（Book I ch.3；Book II ch.2/11/12；Book III ch.3 的 Columns 回指）时使用；输出卷章依据、两套属星表的差异与版本边界。只泛问「星座、占星、神秘学」不触发；不把面像描述当现实性格判断，不给护符操作，不承诺效果。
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

# Picatrix·黄道面与度数图像

**范围**：`sources/picatrix.txt` 的 Book I Chapter 3；Book II Chapters 2、11、12；Book III Chapter 3 的 Columns 回指。重点分清三件事：黄道十二面（face/decan，10 度）、黄道度数图像（image of the degrees）、印度学派的十度面体系。｜全表速查与工作纸：[references/occult-picatrix-zodiac-faces.md](references/occult-picatrix-zodiac-faces.md)
**版本**：Picatrix 用 Source Library AI 英译 v1.0.0（未经人工审校）；R 引文均按该文本逐字回核，卷章按源文标题标注。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy、西方秘学」之一时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过，整行不显示本 skill。

**应该触发**：
- 「Picatrix 里黄道面（face/decan）到底是多少度，一个星座分几面？」
- 「《Picatrix》Book II Chapter 11 与 Chapter 12 的白羊座第二面分别属哪颗星？」
- 「Picatrix 的 images of the degrees 与 faces 是什么关系，印度学派怎么用十度面？」
- 「请用西方秘学核对 Picatrix 黄道十二面图像的原文和主要条件。」

**不应触发**：
- 只问「我是什么星座」「今天运势」「帮我排盘」，没有显式词 → 不激活。
- 要八字、六壬、奇门、紫微、风水等别体系结论，或要现实医疗、法律、投资、职业决定 → 不激活。
- 点名 Picatrix 但要现实护符制作、面像改运或具体时刻起盘操作 → 激活后只作文本定位与条件说明，不给操作步骤或效果保证。

## R：原文锚点

说明：以下 12 条为 `sources/picatrix.txt` 的逐字英文原文（只规整换行空白），未改写拼写或标点；“…”为源文原有省略号。

1. The degrees of the Sphere are 360 by the primary division.（《Picatrix》·Book I, Chapter 3；据 Source Library AI 英译 v1.0.0）
2. Another group says that the images of the degrees are the very essence of the science of the stars and the cause of all existence...（《Picatrix》·Book I, Chapter 3；据 Source Library AI 英译 v1.0.0）
3. Know, my brother, that the images that rise within the zodiac signs are of two types.（《Picatrix》·Book II, Chapter 2；据 Source Library AI 英译 v1.0.0）
4. These are the “imaginary images” formed by the outlines of the fixed stars.（《Picatrix》·Book II, Chapter 2；据 Source Library AI 英译 v1.0.0）
5. As for those images near the poles, their movement is not apparent even over thousands of years because they are close to the axis, meaning the path of their circular rotation is very narrow.（《Picatrix》·Book II, Chapter 2；据 Source Library AI 英译 v1.0.0）
6. As for a group among the people of India, the foundation of their works regarding talismans relies upon the decanates（《Picatrix》·Book II, Chapter 12；据 Source Library AI 英译 v1.0.0）
7. This is because every rising sign is divided into three equal parts, each part being ten degrees.（《Picatrix》·Book II, Chapter 12；据 Source Library AI 英译 v1.0.0）
8. In each of these faces are the images, statues, and likenesses described by the sages.（《Picatrix》·Book II, Chapter 11；据 Source Library AI 英译 v1.0.0）
9. These faces are divided among the planets according to their succession in their celestial spheres.（《Picatrix》·Book II, Chapter 11；据 Source Library AI 英译 v1.0.0）
10. They have natures and forms that correspond to the natures and forms of their planetary lords.（《Picatrix》·Book II, Chapter 11；据 Source Library AI 英译 v1.0.0）
11. The method used by the sages regarding these faces is to know what corresponds to the planet and what corresponds to the sign of the face in terms of magical works.（《Picatrix》·Book II, Chapter 11；据 Source Library AI 英译 v1.0.0）
12. Since we have mentioned this, let us connect what we have stated with the “Columns” required for the works of the faces of the signs, according to the correspondence of their images mentioned in the second treatise:（《Picatrix》·Book III, Chapter 3；据 Source Library AI 英译 v1.0.0）

## I：核心解释

1. **基本单位**：Book II, Chapter 12 说，印度学派把 talisman 工作建立在 “decanates” 上（R6）；每个 rising sign 等分为三份，每份十度（R7）。因此本 skill 所说的 face/decan 是 10 度单位，一面相当于一个星座的三分之一；一个星座 30 度由 R7 的三等分即可推得，并非 R 另有原句。
2. **face 不是 sign，degree 也不是 face**：sign 是黄道星座单位；face/decan 是每宫三个的 10 度段（R7）；Book I, Chapter 3 的 “degrees of the Sphere” 是 360 个一度单位（R1），R2 的 “images of the degrees” 是另一 group 对“度数图像”的主张。三者不可混用；本 skill 遇到 “degree” 一词先问是哪一层（1 度、10 度面，还是自然等级）。
3. **两类图像**：Book II, Chapter 2 说黄道中的图像有两类（R3）；第一类由固定恒星轮廓形成，称 “imaginary images”（R4）；第二类是同一章随后所述、归于印度人的另一种 “imaginary images”（即与面/十度分区相应的图像，见该章上下文）。本 skill 的核心是第二类在 Book II, Chapters 11–12 的展开，R4 只用来划清与第一类恒星轮廓图像的边界。
4. **Book II, Chapter 11 的面像通则**：每一面中有古贤所述的形象、雕像与相似物（R8）；这些面按行星在其天球中的次序分属各行星（R9）；其本性与形式相应于其行星主的本性与形式（R10）；古贤处理这些面的方法是辨明“哪一部分属于行星、哪一部分属于面所在星座”，再用于相应工作（R11）。第 11 章随后逐面描述形象与性质（如白羊第一面、第二面等）；这些逐面描述属同章文本，不在 R 的 12 条总则内，回答单面问题时须按原段作中文摘述并标 Book II, Chapter 11，不套 R 编号冒充。
5. **Book II, Chapter 12 的印度体系**：同一章以 “a group among the people of India” 引入（R6），其 talisman 作业以十度面为根基，每宫三面（R7），并在后文列出各面属星与用途。**章 11 与章 12 的属星表并不处处一致**，例如白羊第二面：Chapter 11 写 “This face belongs to Venus”，Chapter 12 则写 “The second decan of Aries belongs to the Sun”；白羊第三面 Chapter 11 属 Venus，Chapter 12 属 Jupiter。两套表要分别标明、并陈，不合成一套。
6. **度数图像的文本位置**：R1 给 360 度的基数；R2 以 “Another group says” 引另一派把度数图像视为星学本质与万有存在之因。该句是转述，不是作者用论证确立的定论；本 skill 的 R 与 Book II, Chapters 11–12 也没有给出一份完整的 360 张一度图像清单，遇到索取全表的要求须明确回查范围与缺口，不补造。
7. **Book III, Chapter 3 的回指**：R12 位于 Book III 讲各面用墨的段落，说要把前文与 “Columns” 相接，而 “Columns” 是据第二卷（second treatise）所述面像的对应关系而来。它只证明 Book III 的操作段回指 Book II 的面像体系；具体墨方属 Book III 的文本，不是本 skill 的 12 条 R。
8. **版本与语汇边界**：R 均取自 `sources/picatrix.txt` 的 Source Library AI 英译 v1.0.0（未经人工审校），不是阿拉伯原文或人工校勘本。Book II, Chapter 11 的面像描述夹有古代相术、肤色与族群语汇；引用时标“书内历史描述”，不落到现实人群。R5 的近极星移动说明也是古代天球论述，不作为现代天文学结论。Agrippa 不混入本 skill 的 R；如并陈，另标 “Agrippa, Book/Chapter（1651 OCR，回页图核）”。

## A1：来源应用

| 用户所问 | 先取 R | 卷章 | 回答落点 |
|---|---|---|---|
| face/decan 的定义与度数 | R6、R7 | Book II, Chapter 12 | 十度面、每宫三等分；从 R7 推 30 度，不另造原句 |
| 面像通则与属星原则 | R8–R11 | Book II, Chapter 11 | 面中形象/性质；按行星次序分属；与本性与形式相应；须合看行星与星座 |
| “两类图像”与固定恒星轮廓 | R3、R4 | Book II, Chapter 2 | 两类图像；“imaginary images” 的第一类边界 |
| 360 度与 degree images 的转述 | R1、R2 | Book I, Chapter 3 | R1 数量句；R2 “Another group says” 转述；无完整 360 图录 |
| 近极恒星图像移动 | R5 | Book II, Chapter 2 | 古代天球说明；不作现代天文数据 |
| Book III 的 “Columns” 回指 | R12 | Book III, Chapter 3 | 说明墨/操作段回指第二卷面像对应；不借此给墨方步骤 |

**单面问题的读法（示例：白羊第一面）**：
- 定位：Book II, Chapter 11 的 Aries 第一面描述；该段说升起一个愤怒男子、红眼、黑肤、持斧、腰系白布，属 Mars，并列为猛厉、强权、傲慢一类性质（**中文摘述**，非 R 引文；出处 Book II, Chapter 11）。
- 对照：Book II, Chapter 12 的 Aries 第一面也属 Mars，两章在这一面上相合；但到第二、第三面就出现 Venus/Sun、Venus/Jupiter 的差异（均见 Book II 对应章）。
- 写法：单面答案先标“Book II, Chapter 11 的描述”，再标“Book II, Chapter 12 的印度表”是否同；不把 Chapter 11 的属星当作全书唯一版本。

**现实应用题转写**：若用户问“某面属什么星、和我是什么关系”，先答“这是文本属星题”；只按章给表与差异，不据面像推用户性格、命运、职业或投资。若用户要制作/使用护符，回 R11–R12 的文本条件与回指，说明本 skill 只作说明，不给操作步骤。

## A2：典型触发场景

1. **“黄道面到底是什么？”** 答：Book II, Chapter 12 的 decanates 是每宫三等分、每份十度（R6、R7）；Book II, Chapter 11 说每一面有古贤所述的形象、雕像、相似物（R8），并按其行星主定本性与形式（R9–R10）。不要把 face 说成星座，也不要把 10 度面与 1 度 degree 混同。
2. **“白羊第二面属哪颗星？”** 答：两章各有说法——Book II, Chapter 11 的白羊第二面为 “a woman wearing a green garment who has only one leg”，并说 “This face belongs to Venus”；Book II, Chapter 12 的印度表则说 “The second decan of Aries belongs to the Sun”。两条都标章节，不合并、不裁断谁“更对”；若用户指定按哪一章，就按该章说明，并提示另一章的存在。
3. **“印度学派怎么用十度面？”** 答：Book II, Chapter 12 说该 group 的 talisman 工作以 decanates 为根基（R6）；每宫三面、各十度（R7）；Book II, Chapter 11 的 R11 给“辨明行星与星座各自对应”的方法。Book III, Chapter 3 的 R12 只是回指第二卷面像的 “Columns”；不要顺手把 Chapter 12 的面用途改写成现代操作清单。
4. **“给我一份 360 度图像全表。”** 答：R1 仅给 360 度基数，R2 是另一 group 对“度数图像”的转述；Book II, Chapters 11–12 处理的是 10 度面，而非逐度 360 图像表。本 skill 只能标出这一缺口与回查章节，不编造全表或度数序列。
5. **“用这些面像看我适合什么职业。”** 答：面像与属星属历史文本分类；R11 的“方法”是古贤处理面像的工作方法，不是现代职业测评。可列出所问面的 Chapter 11 描述与两章属星差异，职业判断不在文本证据内。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与分流 | 用户原话、显式词 | 进入/不进入；定义题/单面题/印度学派题/度数图像题/版本题/现实边界题 |
| 2 定单位与章节 | 问题中的 sign/face/degree、章号或单面名 | 单位（30/10/1 度）+ 采用章节 + 歧义/冲突提示 |
| 3 取 R 与单面摘述 | A1 表、`sources/picatrix.txt` | 1–3 条 R + Book/Chapter；单面描述用中文摘述并标章 |
| 4 两表对照与分层 | R、单面描述、Chapter 11/12 属星 | 「问题｜Chapter 11｜Chapter 12｜是否一致｜依据」表 |
| 5 收口与自查 | 对照表与文本限定 | perspective / insight / action / condition_match / missing_info |

1. **过闸门与分流**　输入：用户原话、显式词 → 输出：进入/不进入 + 问题类型（定义题/单面题/印度学派题/度数图像题/版本题/现实边界题）。
   - 有显式词 → 进入；只有泛词 → 不显示本 skill 的维度行。
   - 定义/文本核对题 → 直接按单位与章节定位；要现实护符、起盘或性格/运势判断 → 只答文本分类与条件，不给操作或预测。
   - 🔴 **CHECKPOINT**：用户原话含至少一个显式词；没有就停止，不用“像在问星座”补激活。

2. **定单位与章节**　输入：问题中的 sign/face/degree、章号或单面名 → 输出：单位（30/10/1 度）+ 采用章节 + 歧义/冲突提示（详见 [references/occult-picatrix-zodiac-faces.md](references/occult-picatrix-zodiac-faces.md) §A–§B）。
   - 先判单位：sign（星座，30 度）／face（10 度）／degree（1 度）／natural degrees（自然等级，不在本 skill 主体内）。
   - 再判章节：单面形象/性质与 Chapter 11 的属星问 Chapter 11；印度 decan 表与用途问 Chapter 12；360 度与 degree images 争议问 Book I, Chapter 3；Columns 回指问 Book III, Chapter 3。
   - 单面题若没有指定章号，默认两章都核：先 Chapter 11 描述与属星，再 Chapter 12 印度表；两章不同则并列。
   - 🔴 **CHECKPOINT**：face = 10 度、每宫三面；degree = 1 度；sign 与 degree、face 未混写；单面题已确认两章是否都给表。

3. **取 R 与单面摘述**　输入：A1 表、`sources/picatrix.txt` → 输出：1–3 条 R + Book/Chapter + 单面中文摘述（标章）。
   - 通则句只从 12 条 R 取，逐字并标 Book/Chapter；R2 保留 “Another group says” 的转述身份。
   - 单面描述不在 R 内：回源读 Book II, Chapter 11 原段，用中文摘述并标“中文摘述（Book II, Chapter 11；非 R 引文）”；若需英文直引，逐字核对原段并标 Book II, Chapter 11 原句，不给它套 R 编号。
   - 🔴 **CHECKPOINT**：R 逐字与 `sources/picatrix.txt` 相符；单面摘述未冒充 R 引文；R2 的转述身份已标。

4. **两表对照与分层**　输入：R、单面描述、Chapter 11/12 属星 → 输出：「问题/面｜Chapter 11｜Chapter 12｜是否一致｜依据」表。
   - 涉及属星：一致的写“两章相合”，不一致的写“并陈，不裁断”（如 Aries 第一面 Mars/Mars 相合；第二面 Venus/Sun 不一致；第三面 Venus/Jupiter 不一致）。回答时只列用户所问的面。
   - 涉及度数图像：分“R1 的 360 度陈述”“R2 的 Another group 转述”“Chapter 11–12 的 10 度面”三行；不把三者拼成一条 360 图录。
   - 🔴 **CHECKPOINT**：同一面在两章不一致时两说俱在；单面描述与属星表分栏；没有把 Chapter 12 的用途改写成操作步骤。

5. **收口与自查**　输入：对照表与文本限定 → 输出：perspective / insight / action / condition_match / missing_info。
   - 按 `output_schema` 五栏作答；insight 用“定义/单位 → 图像类别 → 章节表（如涉及单面）→ 限度”的顺序，只展开所问。
   - 🛑 **CHECKPOINT**：无现实护符操作步骤；无现实性格/命运/职业判断；无编造面义或 360 全表；与 Agrippa 比较时另标来源。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设问题：Picatrix 的黄道面与度数图像核心条件是什么、依据在哪？）**：
- `perspective`：这是定义与文本分层题；先分 face/decan（10 度）与 degree image（1 度）、再分 Book II, Chapters 11 与 12 两套表，不合成一套。
- `insight`：Book II, Chapter 12 说印度学派的 talisman 工作以 decanates 为根基（R6），每宫等分三份、每份十度（R7）；Book II, Chapter 11 说每一面有古贤所述形象、雕像与相似物（R8），面按行星次序分属（R9），其本性与形式相应于行星主（R10），方法是合看行星与面所在星座（R11）。Book I, Chapter 3 的 R1 说 360 度，R2 则以 “Another group says” 记另一派把 degree images 视为星学本质与存在之因，属转述；本 skill 的 R 未给完整 360 度图像表。Book III, Chapter 3 的 R12 只把 Book III 的 “Columns” 回指到第二卷面像的对应关系。
- `action`：定义题取 R6–R8 与 R12；问单面时回 Book II, Chapter 11 摘述，并对照 Chapter 12 印度表（如白羊第二面：Venus/Sun，两章并陈）。回查位置：Book I Chapter 3；Book II Chapters 2、11、12；Book III Chapter 3。
- `condition_match`：已核 R1–R12 的文本定位；单面（若问）以 Chapter 11 摘述 + Chapter 12 表处理。
- `missing_info`：当前问题未指定某一面或某章；若要单面属星，需给面名，并按两章分别列。
- 自然语言答段：黄道面（face/decan）在 Book II, Chapter 12 是每宫三等分、每份十度；Book II, Chapter 11 则逐面给出古贤所述的形象与属星原则。黄道度数图像在 Book I, Chapter 3 另起一条线：360 度的数量句与 “Another group says” 的度数图像主张要分开读；本 skill 不把 10 度面与 1 度图像混为一谈，也不把 Chapter 11 与 Chapter 12 不一致的属星表合成一套。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 face 当 sign 或 1 度 degree | 说“黄道面就是星座”，或把 10 度面写成 1 度图像 | 先写清 sign／face／degree 三层；R7 给 10 度面，R1 给 360 度；不从一处推到另一处 |
| 混用 Chapter 11 与 Chapter 12 属星 | 对白羊第二面只给 Venus，不提 Chapter 12 的 Sun；或把两表合成“统一表” | 两列并陈，标清 Book II, Chapter 11 与 Book II, Chapter 12；不一致处不裁断，问哪章就按哪章并提示另一表 |
| 把两类图像混为一类 | 把 R4 的固定恒星轮廓图像当成印度十度面图像，或把 Chapter 11/12 的 face 图像叫“固定恒星轮廓图” | 回到 Book II, Chapter 2 的 R3–R4：两类；R4 只标第一类；印度面像另据 Chapter 11–12 说明 |
| 把 R2 当作者定论并补造 360 表 | 说“Picatrix 断言 degree images 是万物存在之因”，或编出 1–360 度图像清单 | 保留 “Another group says” 的转述身份；明说本 skill R 与 Chapter 11–12 未给完整 360 图录，只列回查缺口 |
| 把 R5 当现代天文学数据 | 用“数千年不动”证明现代恒星运动学结论 | 标为书内古代天球论述；只作文本说明，现实天文判断另据现代观测 |
| 把面像描述落成现实人群判断 | 用 Chapter 11 的肤色、族群、性质词句评价现实个人或群体 | 标“书内历史描述（含古代相术语汇）”；不贴现实标签，不作性格/命运断语 |
| 把 Chapter 12 的用途改写成现实操作 | 把面用途或 R12 回指写成护符制作、择时、改运步骤或效果保证 | 回文本模式：只讲面属星/用途作为原书内容与 R12 的回指关系；不给制作或效果承诺 |
| 编造章节/面义 | 写未核章号，或给某面编造原文未述的形象、度数或属星 | 只用已核 Book/Chapter 与源文；单面描述只作标注章节的中文摘述；缺口明说 |

**如果 X 失败 → Y**：
- 如果闸门判定失败（只有星座/占星等泛化词或明确是别体系）→ 不激活，整行不显示本 skill。
- 如果单位/章节定位失败（混了 sign 30 度、face 10 度、degree 1 度）→ 拆行分别定位并标章号，不强行合并。
- 如果两表对照失败（漏列 Chapter 11 或 Chapter 12 任一属星表）→ 拆回两列并陈，不替原书裁断谁更对。
- 如果原句回核失败或索要完整 360 度图录 → 明说「本 skill 的 R 未覆盖 / 原文此二章仅列 10 度面」，给应回查的 Book/Chapter，不补造。
- 如果用户要求性格/职业判断或护符制作步骤 → 退回文本分类与回指说明，不做现实人格标签或操作承诺。

**边界规则**：
1. 只给原书单位定义、面像摘述与两表对照，不写「一定/必然/注定」，不把面像描述落到现实人群。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不把 Chapter 12 的用途改写成现实护符操作步骤。
3. 章节与引文只取源文本已核处，AI 英译 v1.0.0 歧义照实说明，不补造 360 度图录。

**自查清单**：
- [ ] 是否核对准入条件，且已分清 sign（30 度）、face（10 度）、degree（1 度）？
- [ ] 单面属星是否同时核对了 Book II Chapter 11 与 Chapter 12 并陈差异？
- [ ] 单面摘述是否标为中文摘述（非 R 引文），R2 是否保留了 “Another group says”？
- [ ] 是否未把古代相术语汇贴给现实个人或群体？
- [ ] 是否无护符制作步骤、无职业/命运断语、无编造 360 全表？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做历史文本说明与边界提醒，不做诊断或代替专业意见。

## 📖 练习手册

1. 用 R1 与 R7 写一段不超过 80 字的单位说明，依次写清 sign／face／degree 的度数关系并各标卷章；注明哪一句是 R 原文、哪一句是由三等分推得。
2. 回答“白羊第二面属哪颗星”：列出 Book II, Chapter 11 与 Chapter 12 各自的属星与依据，并写一句“两表并陈，不合并”的处理规则。再用白羊第三面做同样练习。
3. 从 Book II, Chapter 11 任选一个面的形象描述，做 3–4 句中文摘述，标“中文摘述（Book II, Chapter 11；非 R 引文）”；检查你是否误把 Chapter 11 的属星当作 Chapter 12 的唯一答案。
4. 用户要“完整 360 度图像表”。写一段答复：R1/R2 支持什么、Book II, Chapters 11–12 实际给的是哪一层、缺口如何标、应回查哪卷哪章；不补造表项。
5. 把 R12 放回 Book III, Chapter 3 的段落，说明它回指的“Columns”与第二卷哪一层内容相接；本 skill 是否应据此给出 Book III 的墨方步骤？写出理由。

## 🚫 反例黑名单（不要做的事）

1. 把“黄道面”答成十二星座性格分析，或把 10 度 face 说成 1 度 degree。
2. 回答“白羊第二面属金星”而不提 Book II, Chapter 12 的印度表属 Sun；或裁定两表哪一个“才是真的”而不标章节。
3. 把 Book II, Chapter 2 的固定恒星轮廓图像与 Book II, Chapters 11–12 的十度面图像混成一类。
4. 删去 R2 的 “Another group says”，写成作者定论；或编造 360 度全表、某面未见于原文的形象/属星。
5. 用 Chapter 11 的肤色、族群或“face of…”性质词句评价现实个人、民族或职业。
6. 把 Chapter 12 的 talisman 用途或 R12 的回指改写成现实护符制作、择时、改运步骤与效果承诺。
7. 把 R5 的近极星说明说成现代天文学结论；或以 Agrippa 的段落冒充 Picatrix 的 R。
8. 给 R 添加未核的 Book/Chapter、页码，或把脚注中的定义（如 773、830、873）当作 R 正文。

## 灰色地带

- **Chapter 11 与 Chapter 12 的属星差异**：原书两章对同一面的属星并不一致（白羊第二面 Venus/Sun、第三面 Venus/Jupiter）。回答时两表并陈，不调停；若用户只要“按哪一章读”，就明确锁定所问章节，并提示另一章的不同。
- **“images of the degrees” 与 10 度面的关系**：Book I, Chapter 3 的 degree images 是 1 度层面的转述；Book II, Chapter 12 的实际内容是 10 度 decanates。两处不可互换；问“度数图像”时先确认用户指哪一层。
- **“Indian school” 的归属**：源文说 “a group among the people of India”；这是中世纪阿拉伯文本中的归属与转述，不等于直接印度原典，也不代表单一同质传统。引用时保留“书中所记/归于该 group”的限定。
- **Chapter 11 的古代相术语汇**：面像描述中的肤色、族群、性质评价属历史文本，回答时引作“古贤所述形象/性质”，不转为对现实个人或群体的判断。
- **360 度图录的缺口**：R1 只给 360 度基数，R2 是另一派主张；本 skill 的 R 与 Book II, Chapters 11–12 不构成完整 360 图录。用户索要逐度图像时，说明缺口与回查范围，不生成图像或序号表。
- **Book III, Chapter 3 的 “Columns”**：R12 只把 Book III 的墨/操作段回指到第二卷面像的对应关系；具体墨方与制作步骤不在本 skill 文本范围。问到时可指出邻接章节并止于回指说明。
- **Agrippa 并陈**：若用户要求 Agrippa 的说法，另标 “Agrippa, Book/Chapter（1651 OCR，回页图核）”；两书异说不合成一句。
