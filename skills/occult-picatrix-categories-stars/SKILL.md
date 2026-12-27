---
name: occult-picatrix-categories-stars
description: 当用户显式点名 Picatrix（《Picatrix》）、占星魔法、行星护符、魔法方阵、阿格里帕/Agrippa、Three Books of Occult Philosophy 或西方秘学，并问到 Picatrix 的范畴（Categories）、自然等级（degrees of natures）、固定恒星合相与恒星图像（Book I ch.3；Book II ch.1/2/7–9/12）时使用；输出卷章依据、条件对照与版本边界。只泛问「星座、魔法、占星、神秘学」不触发；不把恒星图像当现实因果，不承诺效果，不替用户作决定。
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

# Picatrix·范畴、自然等级与恒星合相

**范围**：`sources/picatrix.txt` 的 Book I Chapter 3；Book II Chapters 1、2、7、8、9、12。核心是三个彼此不同、不可混成一条因果链的论层：talisman 的范畴条件、自然的等级链、固定恒星合相所成图像。｜全表速查与工作纸：[references/occult-picatrix-categories-stars.md](references/occult-picatrix-categories-stars.md)
**版本**：Picatrix 用 Source Library AI 英译 v1.0.0（未经人工审校）；R 引文均按该文本逐字回核，卷章按源文标题标注。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy、西方秘学」之一时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过，整行不显示本 skill。

**应该触发**：
- 「Picatrix 的 Category 是指现代分类，还是亚里士多德式的范畴？」
- 「Book II 的 degrees of natures 和星座度数图像是不是一回事？」
- 「请核对 Book II Chapter 9 关于 fixed stars 合相图像的原文与卷章。」
- 「用西方秘学讲讲 Picatrix 里范畴、自然等级与恒星合相三者的关系。」

**不应触发**：
- 只报生日、只说「帮我看看星座/运势/神秘学」，没有显式词 → 不激活。
- 要八字、六壬、奇门、紫微、风水等别体系结论，或要现实医疗、法律、投资、职业决定 → 不激活。
- 点名 Picatrix 但要现实改运、择日、恒星期预测或效果保证 → 激活后只作文本条件解读，不落现实承诺。

## R：原文锚点

说明：以下 12 条为 `sources/picatrix.txt` 的逐字英文原文（只规整换行空白），未改写拼写或标点；“…”为源文原有省略号。

1. The images in the world of composition are submissive to celestial images.（《Picatrix》·Book II, Chapter 1；据 Source Library AI 英译 v1.0.0）
2. The words of the sages testify by consensus that the stars possess powers according to their natural habits.（《Picatrix》·Book II, Chapter 1；据 Source Library AI 英译 v1.0.0）
3. The degrees of the Sphere are 360 by the primary division.（《Picatrix》·Book I, Chapter 3；据 Source Library AI 英译 v1.0.0）
4. Another group says that the images of the degrees are the very essence of the science of the stars and the cause of all existence...（《Picatrix》·Book I, Chapter 3；据 Source Library AI 英译 v1.0.0）
5. Know, my brother, that the images that rise within the zodiac signs are of two types. The first consists of the images and their forty-eight parts that exist in the celestial sphere.（《Picatrix》·Book II, Chapter 2；据 Source Library AI 英译 v1.0.0）
6. These are the “imaginary images” formed by the outlines of the fixed stars.（《Picatrix》·Book II, Chapter 2；据 Source Library AI 英译 v1.0.0）
7. For it is by the combination of these things that the talisman exists, and by their absence, the talisman is nullified.（《Picatrix》·Book II, Chapter 7；据 Source Library AI 英译 v1.0.0）
8. All of these divisions are required and most urgently needed for the knowledge of the work of talismans.（《Picatrix》·Book II, Chapter 7；据 Source Library AI 英译 v1.0.0）
9. I say that Heat, Cold, Moisture, and Dryness precede Fire, Air, Water, and Earth in many ways that are evident through both reasoning and the senses.（《Picatrix》·Book II, Chapter 8；据 Source Library AI 英译 v1.0.0）
10. One should consider the plant to be like the human in the refinement of its natures, and the stone to be like the animal.（《Picatrix》·Book II, Chapter 8；据 Source Library AI 英译 v1.0.0）
11. We say that among those images that we had previously mentioned and alluded to—those arising from the conjunctions of the fixed stars—there are some whose efficacy is universally agreed upon and whose influence is known to be sound.（《Picatrix》·Book II, Chapter 9；据 Source Library AI 英译 v1.0.0）
12. Their leader claimed that the attraction of the powers of the planets is only achieved through sincerity of thought; for the higher powers are the forms of the lower powers, and the lower forms are like their materials.（《Picatrix》·Book II, Chapter 12；据 Source Library AI 英译 v1.0.0）

## I：核心解释

1. **“范畴”一词先排除现代误读**：Book II Chapter 7 讲的是 talisman 成立所涉的亚里士多德式范畴与条件（similarity、relation、quantity、position、quality 等，见该章上下文），并非现代学科分类、星座分类或人群分类。R7 的 “these things” 在该段回指行星作用、材料之石、时间、地点与安置方式；“combination” 指这些项的组合，缺项则 talisman nullified。R8 的 “all of these divisions” 回指该章前文 Quantity 的连续/离散诸分项（线、面、体、时间、地点、言语、数），R8 说这些分项都是 talisman 工作所需。
2. **两个“degree”要分开**：Book II Chapter 8 的 “degrees of natures” 指自然力量的层级——R9 说热、冷、湿、干先于火、气、水、土；R10 给植物/人、石头/动物的精细度类比。Book I Chapter 3 的 “degrees of the Sphere” 才是黄道 360 度（R3），R4 的 “images of the degrees” 是另一 group 对度数图像的看法。两者不是同一对象。
3. **Book II Chapter 1 是全书前提，不是现代科学结论**：R1 是作者引用 Ptolemy《The Fruit》的句子；R2 是作者对“sages 共识”的陈述——星体按 “natural habits” 有力量。该章由此推出 talisman 制作者在星体占据相应图像时绘制。回答时应说“原书以此为前提”，不当作现代天文学或物理学的证明。
4. **Book II Chapter 2 区分两类图像**：R5 说黄道中所升起的图像有两类，第一类是天球中 48 部分的图像；R6 称以固定恒星轮廓构成的 “imaginary images”。同章随后说还有印度人所称的另一类“imaginary images”（即十度面图像，见该章上下文）。本 skill 只取 “两类型/固定恒星轮廓”这一层，不把两类的名单混在一起。
5. **自然等级的文本内容**：Book II Chapter 8 把简单性质、第一与第二组合、四元素、个体物逐层排列，并以人的精细度类比植物、以动物类比石头；R9–R10 是这层论证的两个锚点。该章的目标是说明药物、食物等力量等级与复合，不是现代药理或营养学。
6. **固定恒星合相图像**：Book II Chapter 9 说，前述图像中那些 “arising from the conjunctions of the fixed stars” 的，有一些被说成效力得到普遍同意、影响“known to be sound”（R11）。这是原书内部的评价语（“some”只是部分），随后该章给若干图像例；不要改写成“所有固定恒星合相都有效”，也不要直接把 “conjunctions” 套成现代占星的“行星合相”。
7. **Book II Chapter 12 的转述层**：R12 以 “Their leader claimed” 引出，属于对印度学派领袖说法的转述；“higher powers are the forms of the lower powers” 是所转述的形而上学命题，不是作者用事实论证的结论。它与 R9–R10 的等级论相邻，但引用时要标“转述”。
8. **版本边界**：R 全取自 `sources/picatrix.txt` 的 Source Library AI 英译 v1.0.0（未经人工审校），不是阿拉伯原文或人工校勘本；卷章依该文本标题。Agrippa 的对应论述不混入本 skill 的 R；若并陈，另标 “Agrippa, Book/Chapter（1651 OCR，回页图核）”。

## A1：来源应用

| 用户所问 | 先取 R | 卷章 | 回答落点 |
|---|---|---|---|
| 天上图像与地上图像的总纲 | R1、R2 | Book II, Chapter 1 | 标明 R1 是引 Ptolemy、R2 是作者对 sages 共识的陈述；只是原书前提 |
| 黄道度数及其“图像”争议 | R3、R4 | Book I, Chapter 3 | R3 的 360 度；R4 以 “Another group says” 标记为转述，不作作者定论 |
| 两类图像、固定恒星轮廓图像 | R5、R6 | Book II, Chapter 2 | 第一类 48 部分；第二类 “imaginary images”；不混入其他章 |
| “范畴”与 talisman 的成立条件 | R7、R8 | Book II, Chapter 7 | combination / absence → nullified；Quantity 诸分项为必需 |
| 自然等级 | R9、R10 | Book II, Chapter 8 | 四性质先于四元素；植物-人、石头-动物的精细度类比 |
| 固定恒星合相图像 | R11 | Book II, Chapter 9 | “some” 的效力评价；不扩大为全部或现实因果 |
| 上界形式/下界材料 | R12 | Book II, Chapter 12 | 标注 “Their leader claimed” 的转述层，只作旁证 |

**读法顺序（答题时照此组织）**：
1. 先给问句归类：总纲前提 / 范畴条件 / 自然等级 / 恒星合相图像 / 版本核对 / 现实应用边界。
2. 只取对应 R，不为凑数把其余 R 全列。
3. 给每条 R 标“文本性质”：作者陈述、引述他人、转述某派、条件句、操作例。至少区分 R1、R4、R12 三处非作者直接断言。
4. 最后单列“现代外推限度”：原书前提、精确性质或“效力”评价，均不当作现代经验科学的证据。

**现实应用题转写**：若用户想用这套框架分析现实问题，把答案写成三栏——「原书条件（R/卷章）｜用户已知｜缺项或超出原书」，并明确：R11 只给书内评价语，不转为对现实事件、行业或个人的预测或排序。

## A2：典型触发场景

1. **“Category 是不是星座分类？”** 答：不是现代分类。先给 R7–R8，说明 Book II Chapter 7 把 similarity、relation、quantity、position、quality 等范畴用于 talisman 的成立条件；再指出 `degrees of natures`（Book II Chapter 8）与 `images of the degrees`（Book I Chapter 3）也不是同一“degree”。这样可一次纠正三个常见误读。
2. **“恒星合相图像和自然等级是什么关系？”** 答：分属不同章、不同论层。R9–R10 是 Book II Chapter 8 的自然等级；R11 是 Book II Chapter 9 对固定恒星合相图像内 “some” 的评价；R12 是 Chapter 12 对某派“上界形式/下界材料”的转述。原书未把三者写成一条因果链，回答时并列说明，勿拼成“自然等级 → 恒星合相 → 必然结果”。
3. **“R4 那句是不是 Picatrix 的作者定论？”** 答：R4 以 “Another group says” 开头，是同章对另一派立场的转述；R3 的 360 度是陈述句。应把 R3（数量陈述）与 R4（他人观点）分开，加上“同时章内还提出过其他看法”的上下文（见该章前文），不把 R4 单独升格为全书主张。
4. **“我用它分析一个现实选择，需要先核对什么、哪些结论不该下？”** 答：先判问句是否属于四层之一；再列 R 与缺项；最后说明原书的“效力/影响”语句是历史文本内的评价，不进入现代科学有效性、个人命运或职业/投资决策的判断。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与分流 | 用户原话、显式词 | 进入/不进入；问题类型（前提/范畴/等级/恒星合相/版本/现实边界） |
| 2 判定论层与关键词 | 问题中的 category、degree、fixed stars、images 等 | 论层标签 + 可能歧义提示（尤其两个 degree） |
| 3 取 R 并标文本性质 | A1 对接表与 `sources/picatrix.txt` | 1–3 条 R + Book/Chapter + 引述/转述/陈述标签 |
| 4 分层对照与外推限定 | R、用户问题与材料 | 「原书命题｜文本性质｜卷章｜可外推范围」表 |
| 5 收口与自查 | 分层表 | perspective / insight / action / condition_match / missing_info |

1. **过闸门与分流**　输入：用户原话、显式词 → 输出：进入/不进入 + 问题类型（前提/范畴/等级/恒星合相/版本/现实边界）。
   - 有显式词 → 进入；只有泛词 → 不显示本 skill 的维度行。
   - 术语/文本核对题 → 直接审文本；要现实预测或重大决定 → 只作原文条件与外推限度说明。
   - 🔴 **CHECKPOINT**：用户原话含至少一个显式词；没有就停止，不用“看起来像占星”补激活。

2. **判定论层与关键词**　输入：问题中的 category、degree、fixed stars、images 等 → 输出：论层标签 + 歧义提示（详见 [references/occult-picatrix-categories-stars.md](references/occult-picatrix-categories-stars.md) §A–§B）。
   - 遇到 “category”→ 取 Book II Chapter 7 的范畴条件，不取现代分类；遇到 “degrees of natures”→ Chapter 8；遇到 “degrees of the Sphere/images of the degrees”→ Book I Chapter 3；遇到 “fixed stars”→ Chapter 2/9；遇到 “higher/lower forms”→ Chapter 12。
   - 同一句里混两个论层（如“自然等级决定恒星图像效力”）→ 拆成两行，各自取 R，并标“原书未在此二章建立该因果”。
   - 🔴 **CHECKPOINT**：两个 degree 已分开；category 未写成现代分类；固定恒星未与行星混同。

3. **取 R 并标文本性质**　输入：A1 对接表与 `sources/picatrix.txt` → 输出：1–3 条 R + Book/Chapter + 引述/转述/陈述标签。
   - 每条 R 后标卷章与性质：R1 = 作者引 Ptolemy；R2 = 作者述 sages 共识；R3/R5–R11 = 作者陈述或论证，其中 R11 为“some”的有限评价；R4 = “Another group says”转述；R12 = “Their leader claimed”转述。
   - 解释 R7 的 “these things” 或 R8 的 “all of these divisions” 时，回同章上下文列出指代，并标为“同章上下文说明”，不冒充 R 原句。
   - 🔴 **CHECKPOINT**：引文逐字与 `sources/picatrix.txt` 相符；卷章已核；R1/R4/R12 的引述或转述身份已标出。

4. **分层对照与外推限定**　输入：已核 R、用户问题与材料 → 输出：「原书命题｜文本性质｜卷章｜可外推范围」表。
   - 可外推范围一栏只写“历史文本内说明/只作文本前提”，不作现实预测；对 R11 保留 “some”；对 R12 保留 “Their leader claimed”；对 R9–R10 标为自然等级论证；对 R7–R8 标为条件论证。
   - 🔴 **CHECKPOINT**：没有把 R2 的 “natural habits” 当现代科学定律；没有把 R11 扩大为全部恒星图像；没有把 R12 当作者结论。

5. **收口与自查**　输入：分层表 → 输出：perspective / insight / action / condition_match / missing_info。
   - 按 `output_schema` 五栏作答；insight 按论层分段（前提 / 范畴条件 / 自然等级 / 恒星合相），每段 1–2 条 R 即可。
   - 🛑 **CHECKPOINT**：引文 12 条范围内按需取用；无编造章节；无现代科学/命运/医疗/投资承诺；与 Agrippa 比较时另标来源。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设问题：范畴、自然等级与恒星合相三者怎么串起来？）**：
- `perspective`：这是概念分层题；三者在 Book II 的第 7、8、9 章各属不同论层，原书没有把它们写成单一因果链。
- `insight`：Book II, Chapter 1 先立总纲（R1 引 Ptolemy、R2 述 sages 共识）；Chapter 7 用 R7–R8 说 talisman 的成立靠多项条件的 combination，缺项则 nullified，其中 “all of these divisions” 指该章 Quantity 的诸分项；Chapter 8 用 R9–R10 给自然等级（四性质先于四元素；植物/石头按精细度类比）。Chapter 9 的 R11 说固定恒星合相所成图像中 “some” 被说成效力公认、影响 sound；Chapter 12 的 R12 是 “Their leader claimed” 的转述，只作旁证。
- `action`：回查 Book II Chapters 1、7、8、9；若要引 R12，标明转述层。不要将“自然等级”与“恒星图像”合成必然因果。
- `condition_match`：已核 R1/R2（总纲）、R7–R8（范畴条件）、R9–R10（等级）、R11（有限评价）、R12（转述）。
- `missing_info`：用户若指具体某张图像或某颗星，需给出图像名或原文句；本问题未给，暂按论层作答。
- 自然语言答段：这三层在原书里应分开读：范畴层讨论 talisman 成立所需的组合条件；自然等级层讨论四性质、四元素与万物精细度的阶梯；恒星合相层则是对某些固定恒星图像的有限评价。R12 是转述而非作者论证。这里只整理原书的说法，不把它当作现代科学结论或现实预测。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 category 当现代分类 | 答成十二星座分类、人群分类或现代学术 taxonomy | 回到 Book II, Chapter 7 的 R7–R8：问的是 talisman 成立条件；把 category 限定为亚里士多德式范畴 |
| 两个 degree 混同 | 把 “degrees of natures” 解成黄道 360 度，或把 R3/R4 当作自然等级 | 分开标注：自然等级 = Book II, Chapter 8；黄道度数 = Book I, Chapter 3 |
| 把前提当科学定理 | 用 R1–R2 证明“星体按自然习性有力量”是现代事实 | 改写为“原书引 Ptolemy 与 sages 共识作为前提”；只作文本说明，不冒充经验科学 |
| 把转述当作者定论 | 把 R4 的 “Another group says” 说成 Picatrix 作者断言；把 R12 的 “Their leader claimed” 说成作者论证 | 保留原引述词，标“转述”；并说明同章还有别的立场或该句系某派领袖之说 |
| 把 R11 扩大化 | 说“所有固定恒星合相图像都有效/更持久”，或套用现代占星“合相”定义 | 保留 “some” 与 “those arising from the conjunctions of the fixed stars” 的范围；不把 R11 未说的“更持久”等归给它 |
| 从自然等级推现实功效 | 把 R9–R10 当现代药理、营养学证据或给个人/行业排序 | 标为原书自然哲学论证；只作历史文本说明，现实经验判断另需证据 |
| 编造章节或把注释当原文 | 写未核的 Chapter 号，或把脚注编号、校勘行并入 R 引文 | 只用已核 Book/Chapter 与逐字原句；需解释的脚注另标“校勘注”，不混入 R |

**如果 X 失败 → Y**：
- 如果闸门判定失败（只有泛化词或明确是别体系）→ 不激活，整行不显示本 skill。
- 如果论层判定失败（混了两个 degree 或 category 与现代分类）→ 拆成两行分别取 R 并标原书未建因果，不强行合并。
- 如果原句回核失败（12 条 R 中无对应句或与源文不符）→ 明说「本 skill 的 R 未覆盖」，给应回查的 Book/Chapter，不补造引文或章号。
- 如果外推限定失败（用户要求现实有效性、命运、医疗、职业或投资判断）→ 退回文本层，重写为原书历史命题与缺项，不做现实决策。
- 如果用户同时引用 Agrippa 或其他体系 → 另标书名与版本，两说并陈，不混入本 skill 的 R。

**边界规则**：
1. 只给原书命题、文本性质与历史读法，不写「一定/必然/注定」，不把书内前提当现代科学定律。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不把自然等级当药理/营养学依据。
3. 引文与章号只取源文本已核处，AI 英译 v1.0.0 歧义照实说明，不补造。

**自查清单**：
- [ ] 是否核对准入条件，且已分清前提、范畴条件、自然等级、恒星合相四个论层？
- [ ] 两个 degree（自然等级 vs 黄道 360 度）是否已分开？
- [ ] R1（引 Ptolemy）、R4（Another group says）、R12（Their leader claimed）的引述/转述身份是否已标出？
- [ ] R11 是否保留了 “some” 限定，未扩大成全部恒星或现实保证？
- [ ] 是否无现实预测、无医疗/职业建议、无编造章号？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做历史文本说明与边界提醒，不做诊断或代替专业意见。

## 📖 练习手册

1. 根据 R7 与 Book II, Chapter 7 的上下文，列出 “these things” 至少包含哪几项，并说明 R8 的 “all of these divisions” 回指什么；为两条 R 标卷章。
2. R4 与 R12 都带引述/转述动词。把两条分别改写成“本书转述……”的句式，并解释改写后证据力度发生了什么变化。
3. 用 R3、R4、R9、R10 做一张对照表，分别归入“黄道度数图像”与“自然等级”两列；写出一个常见混读及其纠正句。
4. 有用户说：“R11 证明固定恒星护符比行星护符更持久。”核对 R11 是否支持 “更持久”；若不支持，指出 R11 实际只说了什么范围，并给出应在原书其他位置另查的理由。

## 🚫 反例黑名单（不要做的事）

1. 把“范畴”答成现代学科分类、十二星座分类或对现实人群的分类。
2. 把 R4 的 “Another group says” 删掉，写成“Picatrix 断言 degree images 是万物存在之因”。
3. 用 R12 的 “higher powers are the forms of the lower powers” 声称它已被现代物理证明，或据此给现实职业、身份排序。
4. 把 R11 的 “conjunctions of the fixed stars” 直接套成现代占星“行星合相”，或把 “some” 扩大成“所有”。
5. 把 R9–R10 当现代营养学/药物学证据，或据此给饮食、用药方案。
6. 为凑解释给 R 加未核的章号、页码，或把 614/615/634 这类脚注号当作正文引文。
7. 把 Book II Chapter 8 的 “degrees of natures” 与 Book I Chapter 3 的 “degrees of the Sphere” 混为同一对象。

## 灰色地带

- **“categories” 的多义**：本书只取 Book II, Chapter 7 的亚里士多德式范畴用法；若用户明确在问现代分类学，须先说明语义不同，勿把现代 taxonomy 读进原文。
- **声音归属（引述链）**：R1 是作者引 Ptolemy；R2 是作者述 sages 共识；R4 与 R12 是转述他人。答复时保留各层归属，不统一说成“Picatrix 作者认为”。
- **“degree” 的多义**：`degrees of natures`（自然力量层级）与 `degrees of the Sphere`（黄道 360 度）、`images of the degrees`（度数图像）分属不同章；同一句出现两个 degree 时，先拆词再取 R。
- **“fixed stars” 的范围**：R11 限定在固定恒星合相所成图像，并只说其中 “some”；若用户问行星或恒星-行星混合，需另找原书段落，勿把 R11 当通用结论。
- **R12 的学派语境**：该句在 Book II, Chapter 12 的印度学派叙述中，以 “Their leader claimed” 引入；可作为比较材料，不当作作者已证的普遍真理。
- **版本异文**：只核 `sources/picatrix.txt` 的 AI 英译 v1.0.0；别本阿拉伯文、拉丁本或 Agrippa 的异文不在 R 内，遇到时说明“本版未覆盖”，不据记忆补引文或章号。
- **现实应用题**：可以按 R 列“前提/范畴/等级/恒星图像”四层与缺项，但不把原书前提、评价语或自然等级链转换成现实结果预测或个人决策依据。
