---
name: occult-picatrix-talisman-proportions
description: 当用户显式点名「Picatrix／占星魔法／行星护符／西方秘学」并问及「Picatrix·造像的比例与天界主题」时使用；依据 sources/picatrix.txt 的 Book I 第4–5章核对宇宙比例（celestial proportions）、选时条件、材料接受性与造像实例，只给原书读法、条件表、缺项与版本边界，不承诺结果、不替用户做决定。泛泛的魔法、仪式、星座问题与未点名西方秘学的排盘请求不触发。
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

# Picatrix·造像的比例与天界主题

**来源**：`sources/picatrix.txt`（《Picatrix》/ Ghāyat al-Ḥakīm，Source Library AI 英译 v1.0.0，未经人工审校）｜证据等级：firsthand（R 节原书原话）/ inference（本 skill 的推断，正文标明）｜全表速查与工作纸：[references/occult-picatrix-talisman-proportions.md](references/occult-picatrix-talisman-proportions.md)

**本册范围**：Book I, ch. 4（On universal proportions and celestial subjects for the construction of talismans）与 Book I, ch. 5（On examples of proportions for placing talismans required for their construction）。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」之一时进入；术语问句算显式。若只说「西方秘学」但同时点名本 skill 的主题或卷章，可进入。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 用户直接问《Picatrix》Book I 第4–5章：宇宙比例（celestial proportions）、天界配置、造像为何要有比例、Book I 第5章实例的条件。
- 用户问「没有比例的护符像没有灵魂的尸体」「天界配置如何决定造像效果」「Book I 第4章为何要求懂天文计算」这类文本解释。
- 用户已给出时间、地点或盘面，要求逐条核对 Book I 第4–5章所写的选时/配置条件（只做文本条件核对，不做现实择时承诺）。
- 用户问本册与其他册的边界，例如「比例问题和行星石头、行星灵、择时操作分别归哪册」。

**不应触发**：
- 只说「最近水逆/星座/神秘学/我想转运」，没有点名 Picatrix 或本主题 → 不进入。
- 只问具体行星掌管的石头/金属/植物 → 走 `occult-picatrix-planetary-stones` 或 `occult-picatrix-substances`。
- 只问行星护符的总览、行星灵、月亮二十八宿 → 分别走 `occult-picatrix-talismans`、`occult-picatrix-planetary-spirits`、`occult-picatrix-spirits-moon`。
- 只问阿格里帕的对应表或护符理论 → 走对应 `occult-agrippa-*` 册；不借用本册的 Book I 引文替它作答。

**边界判定**：用户一句话里混问两个主题时，先判主问题是否落在「Book I 第4–5章的 celestial proportions 与造像实例」。是，则本册回答该部分并给一行转交说明；否，则不进入本册，直接按邻册处理。用户要求实际择时、制作、开运或预测结果时，停在文本条件层。

## R：原文锚点

> 版本说明：以下只录 `sources/picatrix.txt` 可逐字回查的英文原句。Book I, ch. 4 / ch. 5 的章号据源文本标题；原书为四论本，不对不存在的章号补造。

1. “I will provide you here with the principles of these celestial proportions, upon which you may build, serving as the astronomical blueprint for talismanic work.”（《Picatrix》·Book I, ch. 4）
2. “These proportions are what broadcast and manifest the effects of the talismans.”（《Picatrix》·Book I, ch. 4）
3. “The practitioner of talismans must be knowledgeable in astronomical calculations and proportions”（《Picatrix》·Book I, ch. 4）
4. “do not perform any work until the Moon is in the specific degree that corresponds to that work.”（《Picatrix》·Book I, ch. 4）
5. “This type of readiness is required for the materials from which talismans are made, as not every material is capable of accepting just any random action.”（《Picatrix》·Book I, ch. 4）
6. “Know that if your work is by day, you should place the Moon in the Ascendant, and let the Ascendant be one of the diurnal zodiac signs.”（《Picatrix》·Book I, ch. 4）
7. “If the Ascendant is straight-rising but a malefic planet looks upon it or is present within it, that will corrupt the work and make it difficult.”（《Picatrix》·Book I, ch. 4）
8. “The most sublime science of the stars is the science of talismans.”（《Picatrix》·Book I, ch. 5）
9. “He claimed that there is no life in a body without a soul, meaning by this talismans made without the intended proportions, which are therefore unable to receive the spiritual emanations of the planets; thus, they are like dead bodies with no soul.”（《Picatrix》·Book I, ch. 5）
10. “When the spiritualities of the spheres are received through their placement and construction according to the true celestial proportions that match the desired goal, they become like living bodies that perform wondrous deeds.”（《Picatrix》·Book I, ch. 5）
11. “You shall make the image of them both in the hour of Jupiter, with the Head [North Node] in the Ascendant.”（《Picatrix》·Book I, ch. 5）
12. “Among its conditions is to remain hidden from people and their sight, and from the rising of the sun and its light.”（《Picatrix》·Book I, ch. 5）

## I：核心解释

1. **文本定位**：Book I, ch. 4 先立「celestial proportions 是造像术的基础」，随后列选时、月位、材料接受性、昼夜上升点与吉凶星等条件；Book I, ch. 5 用多则造像实例说明这些比例怎样落到具体图像与配置上。两章是「原则 → 例证」关系，不能拿一则实例倒推全书只有一条规则。
2. **proportions 不等于画面尺寸**：R1–R3 把 ratios 放在天文计算与造像效果之间；源文译注把 `al-nisab` 释为天体之间的几何与和谐关系（译注，不是 R 引文）。所以回答时先讲「天体配置/关系及其与造像的对应」，再说明它不只是图案长宽比例。
3. **条件分层**：R3 管知识门槛，R4 管月亮位置，R5 管材料接受性，R6–R7 管昼夜与上升点受吉凶星影响；这些是不同层级的条件。原文没有说每个实例都同时满足全部条件，也没有给出一套跨实例通用的「满分清单」。缺哪一条要写成「原句只列到 X / 此项原句未说」，不替原书补齐。
4. **「死尸/活体」是书内类比**（R8–R10）：Thabit ibn Qurra 把「没有预定比例的造像」比作无灵魂的肉体；作者接着把「按真正比例接受诸天灵性」比作活体。它表达的是该书因果模型中的「接受性/对应性」，不能当作现代生理学、物理学结论，也不能拿来承诺现实效果。
5. **实例只作实例读**（R11）：在 Jupiter 时、北交点于上升点造像，只是 Book I, ch. 5 爱情实例的开头；同一实例后文还列了月亮、七宫/一宫与埋葬地点等条件。回答时如只引用 R11，须明说「这是实例片段，不是完整操作单」。
6. **隐藏条件**（R12）：原文把「避开人眼与日出之光」列为条件之一；这是文本内部的仪式保密/纯洁条件，不是现代行为指令。用户要求实际规避或操作时，只解释其在书中的位置与作用。
7. **版本与证据边界**：Book I, ch. 4–5 的章号依据源文本目录与标题；本册只据 `sources/picatrix.txt` 的 AI 英译，不声称核对过阿拉伯文原本或拉丁本。源文提及拉丁本会调整造像次序并加入阿拉伯本没有的图像；遇到这类差异，并列说明，不合成一句。

## A1：来源应用

先判问题类型，再固定取 R 组：

| 用户问题落点 | 取用 R | 必答内容 | 不许推出 |
|---|---|---|---|
| 「celestial proportions 是什么/是否只是画图比例」 | R1–R3 | 原文的天文蓝图定位＋是否仅为图形比例的澄清 | 现代几何学定义、现实效力证明 |
| 「Book I, ch. 4 有哪些条件」 | R3–R7 | 按知识/月位/材料/昼夜/吉凶分层列条件 | 原书未写的统一清单、具体应期 |
| 「为何说无比例像死尸」 | R8–R10 | 灵魂/活体类比与「接受诸天灵性」的语境 | 把类比当事实因果、保证效果 |
| 「Book I, ch. 5 某条实例怎么读」 | R11（必要时 R10、R12） | 实例片段＋后续条件未全引的说明 | 把片段当完整仪式步骤 |
| 「隐藏条件怎么理解」 | R12 | 文本内部条件＋边界 | 现代规避指导、保证成功 |

应用规则：
- 每个实质判断后标 `（R#，Book I, ch. #）`；推断句写 `【解释】`，无原文支持写 `【缺项】`。
- 用户给出现实盘面/时间时，只填「文本条件核对表」：`条件 | 原句 | 用户材料 | 判定（已给/缺/原文未说）`；不把判定写成「所以必成/必败」。

## A2：典型触发场景

1. **概念澄清**：「《Picatrix》Book I 第4章的 celestial proportions 是不是画符的长宽比例？」→ 用 R1–R3 说明它在原文中是天体配置与造像的对应关系，不止画面尺寸；补一句译注对 `al-nisab` 的解释。
2. **类比解释**：「为什么没有比例的护符像没有灵魂的尸体？」→ 用 R8–R10 逐句解释 body/soul 类比及「接收行星流射」的书内因果模型，标明这是文本说法，不作现实保证。
3. **条件核对**：「Book I 第4章说日间盘要把月亮放上升点，那如果上升点被凶星照着呢？」→ 用 R4、R6、R7 分条回答：月位前提＋日间上升点＋凶星入/照上升点会使工作 corrupt/difficult；缺项写「原文未给具体应期」。
4. **实例摘录**：「Book I 第5章 Jupiter 时造像那段，能不能直接照做？」→ 只做历史文本复述，引 R11 并说明它只是实例开头；不输出可操作仪式步骤或效果承诺。
5. **跨册边界**：「我想问造像比例和行星石头，怎么分？」→ 本册只答 Book I 第4–5章的比例/条件；石头部分转 `occult-picatrix-planetary-stones`。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 进入/不进入；进入时记录显式触发词 |
| 2 定位问题与选 R | 问题、已有引文/卷章、材料 | 问题类型＋对应 R 编号＋所需/缺失字段 |
| 3 回书核句 | 候选 R 句 | 逐字原句＋已核 Book/章号（或缺章说明） |
| 4 抽条件与分界 | 已核 R 句＋用户情境 | 条件核对表＋缺项＋误读排除＋现实操作分界 |
| 5 生成输出 | 前四步产物 | perspective / insight / action / condition_match / missing_info |

1. **过闸门（输入：用户原话 → 输出：进入或不进入）**：核对是否出现显式触发词，并判断主问题是 Book I 第4–5章的比例/条件，而不是邻册主题。
   🔴 **CHECKPOINT·闸门**：只出现泛化词（魔法、仪式、占星、星座、神秘学）而无显式触发词 → 不进入本 skill，整行不显示；若同时点名其他体系，按用户实际体系转交。
   如果闸门未过 → 不生成分析，也不输出「本轮不激活」字样。

2. **定位问题并选 R（输入：问题＋已有材料 → 输出：问题类型＋R 组＋缺项字段）**：把问题归入五类：① 概念定义（R1–R3）；② ch. 4 条件（R3–R7）；③ 死尸/活体类比（R8–R10）；④ ch. 5 实例（R11，按需 R10/R12）；⑤ 版本/隐藏条件（R12＋版本说明），详见 [references/occult-picatrix-talisman-proportions.md](references/occult-picatrix-talisman-proportions.md) §A–§B。纯文本题不索要出生信息；只有用户要求核盘且问题确需盘面时，才把 `time_and_place` 列为所需字段。
   🔴 **CHECKPOINT·来源**：对应 R 组找不到直接原句时，先查 `sources/picatrix.txt` 的 `proportion` / `Book I` 段落；仍无 → 写「本册/所选章节无对应原句」，不拿邻章句子硬凑。
   如果该问题实际落在行星石头/行星灵/月亮宿/阿格里帕 → 转对应 skill，本册不抢答。

3. **回书核句（输入：候选 R 句 → 输出：逐字引文＋卷章）**：把引文按 `sources/picatrix.txt` 原文逐字校对（空白归一后可作子串匹配为准）；章节只写源文本目录或标题中实际出现的 `Book I, ch. 4` / `ch. 5`。
   🔴 **CHECKPOINT·引文**：发现多字、少字、脚注数字混入、或把解释写进引号 → 立即缩到可核的完整子串或删除该条；不得「顺手改通顺」。无法确认章号 → 只标 `Book I`，并写「章号未显示」。
   如果核对失败且替换后仍无原句 → 该条 R 不进答案，改列缺项。

4. **抽取条件并做分界（输入：已核 R 句＋用户情境 → 输出：条件表＋边界）**：输出固定表 `条件 | 原句(R#) | 用户材料 | 判定`，判定只用「已给 / 缺 / 原文未说」；再检查用户是否从「解释文本」滑到「替我择时/做护符/断结果」。
   🔴 **CHECKPOINT·现实操作**：出现「帮我选日时、教我做、保证有效、断某年应期」→ 停在此处并向用户确认只保留文本解读；未确认则只输出文本解读与边界，不提供现实操作步骤或保证。
   如果用户提供了具体时间地点并明确要核盘 → 只按 R3–R7 列文本条件并标「缺哪项」；缺字段就列缺，不替用户假设盘面。

5. **生成结构化输出（输入：前四步 → 输出：output_schema 五项）**：`perspective` 写文本定位/问题类型；`insight` 给 1–3 条原句依据＋解释；`action` 给 2–3 个可完成的核对动作（只限文本层）；`condition_match` 写匹配/不匹配的 R；`missing_info` 写缺字段、缺章或原书未说。
   🛑 **CHECKPOINT·交付**：自检五问：① 是否显式触发？② 每句原文是否可回查？③ 是否分清原书陈述、解释、缺项？④ 是否出现现实保证/具体应期/操作步骤？⑤ 是否误造章号或跨册混引？任一项失败 → 回对应步骤修正后再输出。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设问题：Book I, ch. 4 说的 celestial proportions 只是画图的尺寸比例吗？）**：
- perspective：这是 Book I, ch. 4 的概念解释题；原书把 proportions 放在造像术 foundation 的位置，不是单纯图形尺寸题。
- insight：R1 说这些原理是造像工作的 astronomical blueprint；R2 说这些比例使造像效果得以 broadcast and manifest；R3 又要求实践者懂天文计算和 proportions。由此读，celestial proportions 至少包括天体配置/关系与造像的对应，不能压成画面长宽比。
- action：① 回查 R1–R3 的 Book I, ch. 4 原文；② 若继续问「具体条件」，再按 R4–R7 列月位、材料、昼夜与上升点；③ 需要实际盘面时，先说明只做文本条件核对并索要时间地点。
- condition_match：已匹配 R1–R3；未把 R4–R7 的选时条件混进定义题。
- missing_info：若用户还问「这对我某件事是否有效」，属于现实效果问题，原书文本不提供可核保证；若问章号，本册只据源文本的 Book I, ch. 4。
- （边界：只给文本读法，不给实际造像/择时步骤，不承诺超自然效果。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 proportions 压成画面尺寸 | 回答「就是画符时长宽比例」；完全不提天体配置、天文计算、月位 | 回到 R1–R3，先给「天文蓝图/天界配置」层，再提译注的几何和谐含义 |
| 把 ch. 5 实例当完整配方 | 只引 R11 就告诉用户「Jupiter 时造像即可」 | 标明 R11 是实例片段；回 R10 说明接受性条件，回 R12 说明隐藏条件；不补造步骤 |
| 把「死尸/活体」当事实因果 | 写「所以没比例就一定无效/必有灾」 | 改写成「书内类比/书内因果模型」；引 R8–R10 后加文本边界 |
| 编造章号或嫁接章名 | 给出「Book I, ch. 6/9」；把 Book II 的图像章算进本册 | 只保留源文本实际标题中的 Book I, ch. 4/5；不知道就只标 Book I |
| 忽略条件层级 | 把 R6 日间规则、R5 材料规则说成人人必做或互相替代 | 用条件表拆层；每层标 R 号与「原文未说」项 |
| 把隐藏条件当现实指导 | 教用户「要在日出前、无人看见时操作」 | 只解释 R12 在原文中的位置；现实操作请求停在文本层 |
| 文本题乱索要出生/盘面 | 用户只问定义，却先要求报出生年月日时 | 纯文本题用 R 组即可；仅当用户明确要核盘才列 `time_and_place` 字段，缺则列缺 |
| 拉丁本/阿拉伯本混为一句 | 用拉丁本次序改 R11 的实例顺序而不标版本 | 按 `sources/picatrix.txt` 为主；源文注明的版本差异单独说明，不替两本调停 |

**如果 X 失败 → Y**：
- 如果闸门未过（仅有泛化词）→ 不进入、整行不显示本 skill，按用户实际点名体系转交。
- 如果找不到对应 R 原句或引文回书核未命中 → 回 `sources/picatrix.txt` 检索或缩到可核子串；仍无则写「所选章节无对应原句」，不造引文。
- 如果章号无法确认 → 只标 `Book I` 并注「章号未显示」，不补造 ch. 6/7/9。
- 如果用户从文本解释转向实际择时、造像、预测或索要确定年份 → 停住并列缺项，只输出文本条件表与边界，不承诺结果。
- 如果用户混入八字、六壬、塔罗或阿格里帕等其他体系 → 本册只答 Book I 第4–5章部分，其余转对应 skill，不合并结论。

**边界规则**：
1. 只给原书条件与文本解释，不写「一定/必然/注定/有效」，不给具体应期或现实保证。
2. 不替用户做医疗、法律、投资、职业或婚恋决定；不把书内配方改写成现实操作。
3. 引文只取 R 节已核英文原句；缺章号/缺原句明说，不补造。

**自查清单**：
- [ ] 是否核对准入条件，且主问题属于 Book I 第4–5章？
- [ ] 是否至少有一条 R 原句 + Book/ch.，且引文可回查？
- [ ] 是否把定义、条件、实例、类比和缺项分开？
- [ ] 是否停在文本层，没有现实择时/造像步骤或效果承诺？
- [ ] 是否避免编造章号、跨册混引与把实例当普遍规则？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做历史文本解释与边界说明，不做诊断、不给替代专业意见。

## 📖 练习手册

1. 用 R1–R3 写一段不超过 120 字的定义，必须同时出现「天文计算与比例」和「不只是画面尺寸」；末尾标出 R 号与 Book/ch.。
2. 给定情境「日间操作；月亮在上升点；上升点为直升星座；火星在上升点」，按 R4、R6、R7 列条件核对表，并写出哪一项在原文中对应 `corrupt the work`。
3. 解释 R8–R10：用「身体/灵魂」与「接受诸天灵性」两个关键词各写一句，最后加一句「这是书内类比，不是经验证明」。
4. 检查这条假引文：「The practitioner of talismans must know geometry.」（Book I, ch. 4）——指出它为何不能作为 R 引文，并替换成 R3 的原文。
5. 用户说「我不懂占星，但想按 Book I 第5章马上做个爱情护符」，写 3 句回复：引哪条 R、说明缺什么、边界在哪。

## 🚫 反例黑名单（不要做的事）

1. 把 celestial proportions 简化成「图案长宽比/对称美学」，不引 R1–R3。
2. 用「没有比例就必然无效/必遭反噬」做现实结论，违背 R8–R10 的书内类比性质。
3. 只引 R11 的 Jupiter 时片段就拼出一套完整仪式，隐瞒同一实例的后续条件。
4. 给 Book I 第4–5章编造不存在的 ch. 6/7/9，或把 Book II 的章名安到 Book I。
5. 用现代物理实验、医学或「量子/能量」话术替原书背书或证伪。
6. 用户只说「最近想转运」且未点名 Picatrix/本主题，仍强行激活并给护符指导。
7. 把源文 AI 英译当校勘本，或把拉丁本额外图像与阿拉伯本并列却不标版本。

## 灰色地带

- **proportions 是否包括几何比例**：R1–R3 支持「天文计算与造像对应」；源文译注把 `al-nisab` 释为天体间几何/和谐关系。回答时先给 R 层，再标「译注」层，不把译注当原句。
- **一个实例是否代表全部条件**：Book I, ch. 5 每则实例列出的条件组合不同。处理规则：只对所问实例引其明列条件；其他条件写「本实例未列，不能反推不需要」。
- **「隐藏条件」的现代含义**：R12 是书内仪式条件，不是隐私或安全指导。用户问现代实践时，只解释原文位置并停在文本层。
- **章号缺失/版本差异**：源文本的章号以实际标题为准；拉丁本调整造像次序、加入阿拉伯本没有的图像（源文注）。遇到差异并列，不裁定哪本「更真」。
- **AI 英译的不确定性**：technical terms 与仪式动词可能有译误；回答核心结论时用已核短句，遇歧义写「此英译如此，需回阿拉伯/拉丁本核」，不补造原典。
- **与其他册重叠**：同一问题若同时涉及比例与行星石头/祈祷，本册只答比例与 Book I 第4–5章条件；其余明确转交，不拼成跨册混合结论。
