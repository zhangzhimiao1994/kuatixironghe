---
name: occult-agrippa-correspondences
description: 当用户显式点名 Agrippa/阿格里帕/《Three Books of Occult Philosophy》/西方秘学，并问及万物对应、相似（similitude）、签名（signatures）、存在之链、比例、数—形—符号或 Character 时使用；依《Three Books of Occult Philosophy》Book I–II 的原句说明对应如何成立、有何条件与限度，只做历史文本解读，不承诺效果，不替用户做现实决定。
input_schema:
  required: [user_message]
  optional: [question, correspondence_pair, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·万物对应、比例与符号

**来源**：`sources/agrippa-three-books.txt`（《Three Books of Occult Philosophy》，1651 年英文 OCR 本）｜证据等级：firsthand（原书原话，保留 OCR 形态）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-correspondences.md](references/occult-agrippa-correspondences.md)
**本页范围**：Book I, ch. XV、XVI、XXXIII–XXXV、XXXVII 与 Book II, ch. I–II 中「相似—吸引」「星印／签名」「存在之链」「数—比例—图形」的原文。这里只解释 Agrippa 的类比—层级—比例框架，不把它改写成现代「吸引力法则」、心理学投射或科学因果。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Agrippa、阿格里帕、Three Books of Occult Philosophy、行星护符、魔法方阵」之一时进入；泛化词（对应、能量、共振、宇宙、符号、神秘学、占星）单独出现不算。闸门没过整行不显示。

**应该触发**：
- 用户问「Agrippa 的 correspondences 靠什么成立」「相似之物为何相吸」「签名／Characters 从何而来」。
- 用户问「人为什么是小宇宙」「stones—herbs—animals—heavens—Intelligences 的链怎么排」。
- 用户问 Book I 的 similitude、signatures、Seals and Characters，或 Book II 的 number／proportion／figure 与 symbols 的关系。
- 用户引用一段「万物对应」原文，要求核出处、拆条件、辨与现代相似概念的区别。

**不应触发**：
- 只问「吸引力法则」「显化」「能量共振」「MBTI／九型人格」「原生家庭投射」等现代心理或新年龄话题。
- 没有点名 Agrippa／Three Books／西方秘学的「万物互联」「符号象征」泛论。
- 只问八字五行、中医脏腑、奇门、紫微、塔罗牌义等其它体系。
- 要求按签名／数秘给真人做健康、性格、婚姻或财务判断。

**边界样本**：
- 「Agrippa 说的 similitude 和现代吸引力法则一样吗？」→ 触发：核 R1–R3、R9–R10，分清历史类比与现代概念。
- 「为什么黄道十二宫能对应人体？」→ 若未点名 Agrippa，不触发；若问「Agrippa 书里人为何包含天界和谐」，核 R6、R9–R10。
- 「植物根部的纹路能看出行星符号吗？」→ 若显式问 Agrippa 的 signatures，触发；只述 R4–R6 的文本宣称，不证实或证伪现代植物学。
- 「帮我用生日数字看性格」→ 不触发：现代数秘且无 Agrippa 语境。

## R：原文锚点

1. "Wherefore, he that defires to enter upon this ftudy, muft con- fider, that every thing moves, and turnsitfelf toitslike, and inclinesthac to it felf withall its might, as well in property, viz. Occult vertue, as in quality, viz. Elementary vertue."（《Three Books of Occult Philosophy》·Book I, Chapter XV）
2. "every a- gent, when it hath begun to act; doth not attempt to make a thing inferiour to it felf, but as much as may be, like, and fu- table to it felf."（《Three Books of Occult Philosophy》·Book I, Chapter XV）
3. "that fo great is the power of naturall things, that they not only work upon all things that are neer them, by their Vertue, but alfo befides this, they infufe into them a like power, through which by the fame Vertue they alfo work upon orher things"（《Three Books of Occult Philosophy》·Book I, Chapter XVI）
4. "Every thing therefore hath its Character preffed upon it by itsStar for fome peculiar effect, efpecially by that Star which doth principally govern it: And thefe Chara&ters contain, and retain in them the peculiar na- tures, vertues, and roots of their Stars, and produce the like operations upon other things"（《Three Books of Occult Philosophy》·Book I, Chapter XXXIII）
5. "the Bay-tree, the Lote-tree, the Marygold are Solary Plants,and in their roots, and knots being cut off,fhew the Characters of the Sun"（《Three Books of Occult Philosophy》·Book I, Chapter XXXIII）
6. "which feeing it is the compleateft image of the whole uni- verfe, containing in it felf the whole heavenly harmony, will without all doubt abundantly afford us the Seals, and Cha- racters of all the Stars, and Celeftiall influencies"（《Three Books of Occult Philosophy》·Book I, Chapter XXXIII）
7. "under aharmony like to theharmony, which did infufe a certain vertue into the matter."（《Three Books of Occult Philosophy》·Book I, Chapter XXXIV）
8. "there tsa twofold vertue in commixtion,one,viz, which was firft planted in its parts, and is Celeftiall, the o- ther is obtained by a certain, and artificial! mixtion of things mixt amongft themfelves, and of the mixtions of them accor- ding to certain proportions, füch as agree with the heaven undera certain Conftellation"（《Three Books of Occult Philosophy》·Book I, Chapter XXXV）
9. "For (tones, and Metals have a correfpondency with Hearbs, Hearbs with Animals, Animals with the Heavens, the Hea- vens with Intelligencies; and thofe with divine Properties, and attributes"（《Three Books of Occult Philosophy》·Book I, Chapter XXXVII）
10. "For this is the band, and continuity of nature, that all fuperiour vertue doth flow through every inferiour with a long, and continued feries,dif- perfing its rayes evento the very laft things"（《Three Books of Occult Philosophy》·Book I, Chapter XXXVII）
11. "all done, and governed by number,weight, meaftre, harmony, motion,and light."（《Three Books of Occult Philosophy》·Book II, Chapter I）
12. "Harmony alfo, and voices have their power by, and confift of numbers, and their proportions, and the proportion a- rifing from numbers, do by lines, and” points make Char- ra&ers, and figures"（《Three Books of Occult Philosophy》·Book II, Chapter II）

> 版本说明：R 文保留 1651 年 OCR 的长 s（多作 f）、断行与误字，不静默改写成现代英语；Book I 的章号按 OCR 篇题与序列，Book II 章号按篇题。重要断句回页图或他版核对。

## I：核心解释

1. **对应不是空泛比喻，而是「相似—趋向—传递」的层级链（R1–R3）**：R1 先说万物各「turns it self to its like」，不论在隐秘品德还是元素性质；R2 说每个行动者都力图把受动者变得「like, and suitable to it self」；R3 进一步说自然物不仅作用于邻近者，还会把「like power」传给它者（如此者及彼者）。这三句给本页的对应论骨架：相似是趋同与传递的条件，不是现代「同频吸引」的口号。
2. **星印与签名（R4–R6）**：R4 说每物由主星压上 Character，这些 Characters 保留星的性质、品德与根，并能对其它物产生相似作用；R5 以 Solary plants（Bay、Lote、Marygold）根与节被切断时显「Characters of the Sun」为例；R6 把人的自然说成「whole universe 的 compleatest image」，含「whole heavenly harmony」，因而能提供万星的 Seals and Characters。读法上要把「签名」理解为 Agrippa 的星—物—形相似链，不是现代「看图识性格」的固定符号字典。
3. **条件与合宜性（R4、R7–R8）**：R7 说事物的德性要在「like harmony」下才会被引发，如「which did infuse a certain vertue into the matter」；R8 把混合物的德性分为二：原先分植于各部分的天界德性，以及按「certain proportions、agree with the heaven under a certain Constellation」混合而得者。故对应有「质料合宜 + 比例合宜 + 天时合宜」的文本条件，不应见到相似就直接宣布结果。
4. **存在之链与中介（R9–R10）**：R9 列出「Stones 与 Metals 对应 Hearbs，Hearbs 对应 Animals，Animals 对应 Heavens，Heavens 对应 Intelligencies，Intelligences 对应 divine Properties、attributes」；R10 说这链是「band and continuity of nature」，上德流经下物「with a long, and continued series」，直至最末。它是 Agrippa 的宇宙层级论，不是现代生态学、因果链或心理象征表。
5. **数—比例—图形—Character（R11–R12）**：R11 说万物与事「are done, and governed by number, weight, measure, harmony, motion, and light」；R12 说声音与和声的力量也来自数与比例，而「proportion arising from numbers」通过点与线形成 Characters and figures。于是符号层并非任意联想，在文本内部是「数→比例→线／点→图形／Character」的下降链；这仍属历史宇宙论，不作数学证明或现实功效保证。
6. **不混淆层次**：类似（similitude）、星印（Character）、层级对应（chain）、数形比例（proportion）四层要分开引 R；同一物可同时落在多层，但不应把四层压成一句「万物都有能量」。现代数学、符号学、心理学可作对照，须标「现代对照」，不冒充 Agrippa 原意。

## A1：来源应用

- **拆问题**：把用户问法拆为——（1）关系两端：什么与什么对应？（2）成立依据：similitude、星印、层级、比例中的哪一层？（3）条件：合宜质料、天时、Constellation、比例是否提到？（4）问法：文本释义、现代比较、真人判断、操作要求。
- **对应表**：
  | 用户所问 | 先核 R | 可答 | 留缺或越界标注 |
  |---|---|---|---|
  | 相似为何相吸 | R1–R3 | 万物趋向其 like；行动者使受动者 similar；德性可传递 | 勿写成现代物理吸引或「显化」保证 |
  | 签名／Characters 从何来 | R4–R6 | 主星压印 Character；Solary plants 例；人含天界和谐故能显万星之印 | 不自造签名图库；不把 plant 图纹当现代诊断 |
  | 人为何是小宇宙 | R6、R9–R10 | 人是 universe 的 complete image；链从 stones 到 divine attributes | 不扩展到 MBTI、人格类型或医疗判断 |
  | 比例／数／符号 | R7–R8、R11–R12 | 合宜 harmony、比例混合、numbers→proportions→characters and figures | 不把它当现代数秘预测 |
  | 现代「吸引力法则」比较 | R1–R3 + 现代对照 | 指出结构相似处与根本差异（宇宙论／层级／条件） | 不把二者等同，不替用户选择信念 |
- **回书核**：凡称「书里」，标 Book I 或 Book II 与章次；OCR 字形与断句保留，重要处回页图。
- **最小输出**：对应的两端 + 所属层次 + 原文条件 + R 引文 + 缺项 + 历史边界。用户只问「签名」时，不把整条存在之链全部展开，避免堆砌。

## A2：典型触发场景

1. **定义题**：「Agrippa 的 correspondences 到底靠什么成立？」→ 取 R1–R3、R4、R9–R10、R11–R12，给「相似趋同→星印→存在之链→数形比例」四层骨架，避免只说「万物有联系」。
2. **自然例证题**：「为什么他说 Bay-tree、Lote-tree、Marygold 是 Solary plants？」→ 取 R5–R6：原文说这些植物的根与节显出太阳 Characters；人作为整全形象更能承载万星印。说明这是文本例证，不是现代植物学结论。
3. **小宇宙题**：「Agrippa 为什么说人包含整个天界的和谐？」→ 取 R6、R9–R10：人为「whole universe 的 compleatest image」，含 heavenly harmony；存在之链从下界到 divine attributes 连续。不要延伸为心理类型或命运判断。
4. **现代比较题**：「这和吸引力法则／共振有什么关系？」→ 先分别定义：Agrippa 是 1651 年层级宇宙论，讲 like 的趋向、星印与合宜条件；现代 New Age「吸引力法则」是另套通俗心理学／显化话语。可说结构上有「like attracts like」相似句，但 R2–R3、R7–R8 的条件与层级不应省略；不作「其实一样」的合并。
5. **符号操作请求**：「帮我按签名给这个人选配偶／看健康」→ 保留文本解释，指出 R6、R9–R10 只给普遍层级，不足以对具体人下判断；不生成个人诊断、婚配或投资结论。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与归类 | 用户原话 | 进入与否；相似／签名／链／比例／现代比较 |
| 2 拆对应两端 | 问题中的 A 与 B | 对应关系的形式：likeness、imprint、chain、proportion |
| 3 取 R 并核条件 | 关系类型、材料 | 对应 R 编号；合宜质料／天时／比例条件 |
| 4 分层与隔离现代判断 | R 与用户说法 | 「书里说法」与「现代对照／现实判断」分栏 |
| 5 组织回答 | 层级、R 引文、缺项 | perspective／insight／action／condition_match／missing_info |
| 6 收口自检 | 草稿 | 引文、章次、条件、边界全过或返工 |

1. **过闸门并归类**　输入：用户原话 → 输出：进入与否 + 问法归类（相似/签名/存在之链/数形比例/现代比较/个人判断）。
   - 确认用户显式点名 Agrippa／阿格里帕／Three Books／西方秘学；再判问法所属类别。
   🔴 **CHECKPOINT 1**：没有 Agrippa 语境的「共振／吸引力法则／能量」泛论不触发；闸门未过整行不显示。
   - 如果闸门失败 → 不激活本 skill，也不把泛「对应」话题强拉进来。
   - 如果问题属于其它体系（八字五行、塔罗牌义）→ 不进入本页，交回原体系。

2. **拆对应两端并定层次**　输入：问题中的对象 A 与 B → 输出：对应关系形式与所属四层之一（对照 [references/occult-agrippa-correspondences.md](references/occult-agrippa-correspondences.md) §A）。
   - 明确「什么对什么」——如 stones↔herbs、man↔universe、number↔figure；再判定成立依据是哪一层，避免只贴标签。
   🔴 **CHECKPOINT 2**：两端缺失或对象不明时，先列缺项，不凭「万物对应」补出关系。
   - 如果用户问的是单颗物（如 Marygold）→ 先查 R5 与该项对应的 R 句，再决定是否旁及层级。
   - 如果用户把现代对象（如「吸引力法则」）混入 → 先标为现代对照，另立一栏。

3. **取 R 并核条件**　输入：关系类型 + 用户材料 → 输出：对应 R1–R12 编号 + 原文条件表（填写入 [references/occult-agrippa-correspondences.md](references/occult-agrippa-correspondences.md) §C1）。
   - 按 A1 表取 R1–R12；凡涉「签名」「传递」「混合」「比例」「图形」，分别核原文条件：like harmony（R7）、合宜质料、certain proportions、under a certain Constellation（R8）。
   🔴 **CHECKPOINT 3**：不得把 R7–R8 的条件句删去只留「万物互相吸引」；条件未提即标缺。
   - 如果原文只有例证没有规则 → 标「例证，非普遍规则」。
   - 如果 R 节无对应物 → 明说本页未覆盖，不补造对应表。

4. **分层并隔离现代判断**　输入：R 原文 + 用户现代类比或现实诉求 → 输出：「书里说法（firsthand）」与「现代对照/边界」分栏结果。
   - 把「Agrippa 的文本陈述」放一栏，把「现代科学／心理学／个人判断」另放一栏；不得把哲学史陈述写成实验结论，也不给具体人做健康、婚姻、性格或财务判断。
   🛑 **CHECKPOINT 4**：不得用「能量」「频率」「高维」等现代词替换 Agrippa 的 virtue、harmony、Character、Intelligence 而不注明是翻译性类比；遇到真人诊断、命运或操作请求必须停在文本边界。
   - 如果用户要真人诊断或命运预测 → 只说明文本层级与限度，转回边界，不作个人裁决。
   - 如果用户要操作步骤 → 只述原书条件，不给出现实操作流程或效果承诺。

5. **组织回答**　输入：层级拆解 + R 引文 + 缺项 → 输出：perspective／insight／action／condition_match／missing_info。
   - 按「定位—对应两端—所属层次—R 引文与条件—缺项—边界」输出；`condition_match` 只列已核 R 与该句条件，`missing_info` 列 OCR、章次、用户材料缺口。
   🔴 **CHECKPOINT 5**：同一问题涉及多层时，逐层标 R，不把多个 R 混成一句伪引文。
   - 如果草稿出现 R 节之外的编号 → 删去或补核。

6. **收口自检**　输入：草稿 → 输出：通过自检的终稿（或回退返工）。
   - 对照 B 节失败表与自查清单，确认无「万物都对应」式泛化、无现代概念冒充、无个人判断。
   🔴 **CHECKPOINT 6**：三项必过——对应两端与层次清楚、条件随引文出现、现代对照已分栏。
   - 如果任一失败 → 回第 2 或第 4 步重写后再答。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**如果 X 失败 → Y（本页执行中的通用回退）**：
- 如果 X = 闸门未过 失败 → Y = 整行不显示，不进入本 skill。
- 如果 X = 对应两端或层次不清 失败 → Y = 列缺项，标「本页 R 未覆盖」，不补造对应。
- 如果 X = 用户把现代概念当原意 失败 → Y = 分栏对照，先还原 1651 语境，再作现代比较。
- 如果 X = 用户要真人诊断、命运或操作 失败 → Y = 只答文本层级与条件，不作个人结论。

**完整输出样例（假设问题：Agrippa 的万物对应靠什么成立？）**：
- perspective：这是 Book I 的对应论总纲题；按 1651 OCR 文本读，分「相似—星印—存在之链—数形比例」四层，不把它当现代科学或吸引力法则。
- insight：R1–R3 给「like 趋向 like」及 power 的传递；R4–R6 给星压印于物的 Character，并以 Solary plants 与「人含天界和谐」为例；R9–R10 给 stones→herbs→animals→heavens→Intelligences→divine attributes 的连续链；R11–R12 给 number／proportion 经点线成 Characters and figures。
- action：回查 Book I, ch. XV、XVI、XXXIII–XXXV、XXXVII 与 Book II, ch. I–II；若问现实操作或真人判断，只作历史说明。
- condition_match：已核 R1–R6、R9–R12；条件项见 R7–R8 的 like harmony、certain proportions、certain Constellation。
- missing_info：OCR 的断行与误字保留；若问具体某物的对应，需给出该物并逐项查 R 是否列出。
自然语言答段：Agrippa 的对应不是一句「万物有联系」：先用「like 趋向 like」说明相似与传递（R1–R3），再用星印／Character 说明物如何带星性（R4–R6），然后用 stones—herbs—animals—heavens—Intelligences 的链说明层级（R9–R10），最后以 number、proportion、line、figure 说明符号层（R11–R12）。这是 1651 年文本的宇宙论—象征论，不是现代物理或心理学结论。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把对应说成现代科学因果 | 「量子共振」「频率匹配」式解释，丢原文层级 | 回到 R1–R3、R9–R10 的文本措辞，标「历史宇宙论」 |
| 只抓「万物相连」一句，删去条件 | 引 R1 就推出任何事都自动对应 | 补 R2–R3、R7–R8 的条件：合宜 harmony、比例、Constellation |
| 把签名当固定图库／人格测试 | 「这种叶脉=这种性格」 | 只述 R4–R6 的星印例证；不扩展为现代诊断，不造对应表 |
| 把存在之链当物理因果链 | 「石头决定植物，植物决定人」 | 按 R9–R10 说层级与流注（eminence→inferior），标明这是形而上学图式 |
| 把数形比例当数秘预测 | 用生日数算事件吉凶 | 回到 R11–R12 的「number→proportion→figures」，只作符号论说明 |
| 多本书或现代概念混引 | 把 Picatrix、卡巴拉、New Age 拼成同一句 | 各标出处；现代概念放「现代对照」栏 |

**如果 X 失败 → Y**：
- 如果闸门未过 → 整行不显示，不激活本 skill。
- 如果缺对应两端或原书未列该物 → 列缺项并标「本页 R 未覆盖」，不补造对应。
- 如果用户把现代心理学／科学当原意 → 分栏对照，指出差异，不合并成一句。
- 如果用户要求个人诊断、命运或操作 → 只答文本层级与条件，不作个人结论。
- 如果引文 OCR 可疑 → 保留原形并标「需页图复核」，不重写后冒充原句。

**边界规则**：
1. 只作 1651 年文本的对应论解释；避免「一定／必然／科学证明」式表述，不作现实效果保证。
2. 不替用户做医疗、心理、法律、投资、婚恋或职业决定；涉及现实照护时交由合格专业人士处理。
3. 原文没列的对应、符号、物项与章号不补造；现代比较须明确标为「现代对照」。

**自查清单**：
- [ ] 是否显式点名 Agrippa／Three Books／西方秘学？
- [ ] 是否先讲清「对应两端 + 所属层次」，而非只给泛泛「万物相连」？
- [ ] 是否随引文保留 R7–R8 的合宜条件，而没有只摘 R1？
- [ ] 是否把现代科学／心理学判断与原文分栏？
- [ ] 是否标明 Book／章次与 OCR 边界？

## 📖 练习手册

1. **四层骨架**：不看原文，用 R1–R3、R4–R6、R9–R10、R11–R12 画出「相似—星印—存在之链—数形比例」四层，并在每层旁写一句「这一层不是什么」。
2. **条件补全**：有人只引「every thing moves, and turns it self to its like」来证明「想什么就来什么」。请补上 R2–R3 与 R7–R8 的条件，并说明缺失会造成何种误读。
3. **例证辨类**：R5 的 Bay-tree／Lote-tree／Marygold 是普遍规则还是例证？写出判断依据，并说明它支持 R4 的哪一点。
4. **现代对照**：用 150 字说明 Agrippa 的 similitude 与「吸引力法则」在宇宙论、条件、行动者三个方面的差异；不得把二者说成同一套。
5. **改错题**：下面一句有何问题——「Agrippa 说万物都有能量，所以符号可以随便联想。」请用 R9–R12 改写。

## 🚫 反例黑名单（不要做的事）

1. 把 correspondences 简化成「万物有联系／万物皆能量」，不引任何 R 或删掉层级条件。
2. 把「like attracts like」直接等同于现代吸引力法则、量子共振或心理学投射。
3. 自造「行星签名对照表」或把 R4–R6 的文本例证扩成现代人格、健康、婚配诊断。
4. 把存在之链说成物理因果或进化阶段，或用它给现实事件排序。
5. 只引 R1、R11 等半句，隐去 R7–R8 的合宜条件与 R12 的比例—图形链。
6. 把 Picatrix、卡巴拉、现代数秘或塔罗体系混入同一句而不标出处。

## 灰色地带

- **「like」的多层含义**：R1 同时提 occult virtue 与 elementary quality，R2 说行动者使受动者 similar；可并存「品德相似」「性质相似」「形式相似」，本页逐层标，不压成单义。
- **星印与自然纹样**：R5 说植物根节显出太阳 Characters，这是 1651 年文本的例证；可说明其象征逻辑，不把它当现代植物形态学结论。
- **人的小宇宙**：R6 说人含 heavenly harmony，R9–R10 说层级链条；可说明「人可承载万星之印」的文本理由，不推出对具体人的性格或命运判断。
- **数量比例与符号**：R12 的「proportion → lines and points → Characters and figures」在文本内部是形式下降链；具体到某个符形是否出自 Agrippa，仍须回到该章图版或他版，不凭比例推造。
- **多书并陈**：若用户要求比较 Picatrix、卡巴拉或现代符号学，各列原文与出处；说法不同就并列，不合成一句。
