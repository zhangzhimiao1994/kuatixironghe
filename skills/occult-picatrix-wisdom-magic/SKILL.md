---
name: occult-picatrix-wisdom-magic
description: 当用户显式请求西方秘学并问及「Picatrix·智慧的卓越、魔法的本质与天球」时使用；依据《Picatrix》中智慧、魔法本质、天球与宇宙结构的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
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

# Picatrix·智慧的卓越、魔法的本质与天球

**来源**：`sources/picatrix.txt`（《Picatrix》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜全表速查与工作纸：[references/occult-picatrix-wisdom-magic.md](references/occult-picatrix-wisdom-magic.md)

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用西方秘学讲讲「Picatrix·智慧的卓越、魔法的本质与天球」这条怎么看，原书依据是什么？
- 我在看西方秘学，问题落在「智慧、魔法本质、天球与宇宙结构」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名西方秘学 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. In short, Magic is that whose cause is hidden from most minds and whose derivation is difficult to deduce.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
2. Magic is divided into two parts: the theoretical and the practical. The theoretical is the knowledge of the positions of the fixed stars, for their positions are the loci of forms, and how they cast their rays upon the planets, and the configurations of their relationships.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
3. Practical magic consists of understanding the three kingdoms of nature84 and the planetary powers dispersed within them. These are referred to as specific properties85 by those who believe in them, though they may not understand their cause or true nature, nor have they a need to uncover the secrets of the ancients.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
4. Know that whoever makes a choice of timing has effectively created a talisman; this is an essential principle. The finest type of common magic is speech and similar gestures, as indicated by the Prophetic saying83: “Truly, some speech is magic.” Included in this is the statement of Al-Mu’ayyad citing “Plato” in the Book of Chapters: “Just as a friend may become an enemy to you through foul speech, so an enemy is turned into a friend through kind speech.” Is this not a form of magic?（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
5. Everything that has bewitched the intellects and to which souls have submitted—including all speech and actions—carries the sense of wonder, submission, listening, and approval. It is something difficult for the mind to perceive, and its causes are hidden from the misguided. This is because it is a divine power using preceding causes established for its perception; it is a science of obscure perception.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
6. Know, my brother, that some magic is attained89 and some is based on artifice.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
7. for one who encompasses knowledge of magical results is more powerful and possesses a more necessary influence over the world than one who only encompasses the knowledge of industrial or artisanal results.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
8. Know, may God honor you, that wisdom is very noble, and attaining it is an honor and a splendor. Wisdom consists of levels, some of which serve as a ladder to others. The perfect human is the one who encompasses the fruits of wisdom by acquiring it, for he is the one who loves its acquisition.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
9. They defined Philosophy351 rightly when they gave it various definitions, the most noble of which is that it is the preference for wisdom.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
10. Whoever falls short of this rank is not truly counted as a human, even if he is human in form, for he does not look into the reality of his own existence—that he is a Microcosm352 corresponding to the Macrocosm353.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
11. Thus, he is the Microcosm contained within the Macrocosm, harmonizing with it because his form is connected to its forms, and all things within the universe are present within him.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
12. His reality is that he is a complete part possessing a rational, vegetative, and animal soul. He is unique in possessing all three, whereas other animals lack the Rational Soul354.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
13. He shares traits with all animals but differs from them through sciences and clever stratagems.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
14. He is capable of receiving sciences and writing, and is an inventor of crafts.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
15. He invents delicate crafts and wonderful, miraculous Talismans356.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
16. The meaning of “rational” here is the “discerning” faculty, because it is the power that causes the development of crafts, brings the absent to mind through thought, composes images, and envisions what has not been seen. It brings existing things and distant lands into the mind and links what is heard to its own powers and essence. Through it, a person sees in his sleep what will happen in his day.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
17. God has made him the treasurer of His wisdom, the interpreter of His own self and of all His creations, the recipient of His revelation, the vessel of His sciences, and the one who delivers His message.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
18. He is the offspring of the Macrocosm and its copy, gathering its meanings within his own creation and composition. While other creatures are scattered, he unites them, but they do not unite him. He subjects them to his will, but they do not subject him. He mimics their sounds and represents their forms with his hand, describes them with his tongue, and reports on their natures. No other animal is able to change or depart from its natural creation（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
19. Yet man, despite this, can change his voice and his character, manifesting as whatever he wishes and governing himself and others.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
20. He is the possessor of a dense body and a subtle spirit; part of him is subtle and part is dense. Part of him is subtle and living, and part is dense and dead. Half of him is motion and half is stillness. Half of him is engraved and half is blank. Half of him is night and half is day. Half of him is darkness and half is light. Half of him is manifest and half is hidden.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
21. ...the flesh of his body is like the earth, his bones like mountains, his hair like plants, his veins like valleys, and his internal organs like minerals.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
22. His body is composed of nine substances built upon nine circles, one inside the other, with the encompassing sphere surrounding them. These are: flesh, bones, muscle, nerve, marrow, skin, hair, and nails.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
23. Within the structure of the body are twelve openings358, corresponding to the twelve signs of the Zodiac. Just as six of the signs are southern and six are northern, there are six openings on the left side of a human and six on the right side, corresponding exactly in quantity and quality. Furthermore, just as there are seven wandering planets in the heavens by which the decrees of the spheres and all created things are governed（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
24. so too are there seven active forces in the human body, emanating from the human soul, through which the well-being of the body is achieved. Since these planets possess souls, bodies, actions, and spiritualities359 that act upon the manifest world of minerals, animals, and plants, there are likewise found in the human body physical forces that act upon the body to ensure its survival and well-being through the materials of seven other psychic powers: the Retentive, the Attractive, the Digestive, the Expulsive, and the Nutritive360.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
25. He feels shame at what is foul, endures, acts as he wishes, and feels regret. He is composed of both subtle and gross substances（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
26. Just as the moon receives its light from the light of the sun in its twenty-eight mansions, so too does the “speaking faculty”370 receive the meanings of existing things from the “intellectual faculty”371, expressing them through the twenty-eight letters of the alphabet.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
27. Furthermore, just as there are two nodes in the celestial sphere—the Head and the Tail372—which are the two realities of the essence whose actions and influences are manifest, so there are found in the human body two things analogous to them: the corruption of the temperament and its soundness（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
28. Likewise, the soul: if it inclines toward its spiritual world, its actions become sound, it is liberated from the turbidity of nature, and it finds guidance. But if it inclines toward material nature, its actions are disturbed, it distances itself from its First Cause, and it becomes eclipsed, just as the eclipse of the sun and moon occurs at the node of the “Tail.”（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
29. Similarly, from a corrupt temperament come the difficult natural matters and the appearance of ruin, while from a sound temperament comes the soundness of the speaking faculty.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
30. Just as the sun and moon are the two lamps of the celestial sphere, the two eyes are found in the body as its lamps. Through them, the speaking soul perceives the forms of existing things, colors, and visible objects by means of the radiance of the light of the sun and moon; the same applies to all other animals.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
31. And just as within the circle of the celestial sphere and its zodiac signs there are boundaries, faces, and degrees, so too there are found in the joints of the body and the limbs various joints and veins of differing descriptions.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）
32. Just as there emanate from the powers of the Universal Soul374 into the seven planets and the twelve signs of the zodiac spiritual influences that have specific actions belonging to each planet and each sign—and these descend to the world with every moment, hour, minute, and movement of time—so too the soul of the human being has, within the body and its joints, tasks and actions that appear and emerge from it with every one of its movements, every one of its glances, and every one of its breaths.（《Picatrix》·Book I·智慧的卓越、魔法的本质与天球）

## I：核心解释

1. 本 skill 只读《Picatrix》中「Picatrix·智慧的卓越、魔法的本质与天球」所管的主题：智慧、魔法本质、天球与宇宙结构。
2. R 节的原句是文本陈述或条件：先说明书中在讲什么、适用条件是什么，再谈倾向；不要把每句都读成条件句，也不把文本陈述升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Picatrix 用 Source Library AI 英译 v1.0.0（未经审校）；Agrippa 用 1651 年 OCR 文本；两书并陈，说法不同各标出处。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些文本/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到西方秘学的相关文本/材料，问「Picatrix·智慧的卓越、魔法的本质与天球」在书里到底怎么读。
2. 用户把「Picatrix·智慧的卓越、魔法的本质与天球」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「Picatrix·智慧的卓越、魔法的本质与天球」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 分词题/择时题 | 问题与已有材料 | 文本题/择时题与缺项 |
| 3 取原句 | 用户所问 | 对应 R1–R32 句与条件 |
| 4 标版本 | R 句 | Book I/版本边界/缺章提示 |
| 5 收口 | 条件与边界 | 定义/二分/三界/不操作边界 |

1. **过闸门**　输入：用户原话 → 输出：是否进入 + 命中的显式触发词。
   - 检查用户是否显式点名 Picatrix/占星魔法/行星护符/阿格里帕/Agrippa/Three Books of Occult Philosophy/西方秘学；没有 → 整行不显示。
   🔴 **CHECKPOINT**：泛化词（魔法、智慧、天球、神秘学）单独出现一律不激活。

2. **分词题与择时题**　输入：用户问题 + 已有材料 → 输出：题型归类（概念定义/二分/智慧阶梯/小宇宙对应/择时边界）+ 缺项清单。
   - 问魔法本质、理论/实践二分、三界对应、言语或择时即护符、智慧与小宇宙 → 直接走第 3 步；涉及具体行星时刻时才列时间、地点与盘面为缺项。
   🔴 **CHECKPOINT**：纯文本题绝不索要出生信息、时间或地点。

3. **按 R1–R32 分组取原句**　输入：问题落点 → 输出：1–4 条对应 R 原句 + 文本条件（完整分组索引见 [references/occult-picatrix-wisdom-magic.md](references/occult-picatrix-wisdom-magic.md) §A–§B）。
   - **魔法定义与二分**：R1（原因隐微、难以推演）、R2–R3（理论：恒星位置/射线/相位；实践：三界/行星力/具体属性）、R4（择时即造护符、言语亦为魔法）、R5–R7（隐微感知之学、获得/技艺二分、魔法知识高于工艺知识）。
   - **智慧与哲学位阶**：R8–R10（智慧高贵有层级、哲学即对智慧的偏好、不究自身存在者非真人）。
   - **人的小宇宙与理性魂**：R11–R20（小宇宙含大宇宙、理性/植物/动物三魂、理性与技艺/梦预见、神智慧库藏、大宇宙副本、密体/细灵对半）。
   - **人身与天球对应**：R21–R32（身如地山草谷矿、九物质九圈、十二孔对黄道/七力对七星、二十八宿对二十八字母、两交点对气质健全/败坏、日月双灯对双眼、边界/面/度对关节/脉、普遍灵魂对应行动/目光/呼吸）。
   - 用户问哪一组就只展开对应 R 编号，严禁把 32 条全量堆砌。

4. **标明版本与卷次**　输入：选定 R 原句 → 输出：卷次标注（Book I）+ 版本边界（Source Library AI 英译 v1.0.0，未经人工审校）。
   - 源文该段未印章号时明说「Book I，无章号可补」，严禁补造章号。

5. **收口与安全核验**　输入：原句对照 + 版本边界 → 输出：结构化答段 + 核对清单。
   🛑 **CHECKPOINT**：遇到把理论/实践写成善恶二分、把择时即护符当现实选日指令、或涉医疗/心理/投资决策请求 → 立即停在文本定义层，不提供护符制作、择时步骤或现实承诺。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设问题：Picatrix 里「魔法」是什么？）**：
- perspective：这是文本定义题，R 只给原书的魔法/智慧定义，不当作现代舞台魔术或科学结论。
- insight：只引 R1/R2：R1 给魔法与智慧的定位，R2 给理论/实践（知识与操作）的区分，明确不是善恶道德二分；不展开 R10–R32。
- action：按 Book I 与 Source Library AI 英译 v1.0.0 回查 R1/R2；本 skill 不给现实操作。
- condition_match：已核 R1/R2 定义；missing_info：若问章号，原书无章号可补。
自然语言答段：按 R1，魔法是「cause is hidden from most minds」且难以推演者；按 R2，它分为「theoretical」与「practical」两部分，理论部分研究恒星位置、射线与行星关系。这里只给 Picatrix 的文本定义，不把它当作现代科学或舞台魔术，也不推出护符/择时操作。
（不编造章号/现实效果。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 magic 当现代舞台魔术 | 用娱乐魔术解释 Picatrix | 按 R1 的对象与原因隐微来定义；说明这是历史哲学概念 |
| 把理论/实践二分当善恶二分 | 把实践魔法说成黑魔法 | R2 只分知识与操作，不作道德二分 |
| 把「择时即造护符」当现实指令 | 给用户选日时操作护符 | 只作文本陈述；不提供现实择时/制作步骤 |
| 编造章号/审校状态 | 给未见的 Chapter 或说已审校 | 只标 Book I 与篇名；版本按 I 节声明 |
| 把占星魔法当现代科学 | 用物理实验/科学因果解释 Picatrix | 标明这是历史文本；只给书中说法，不给现代事实或效果保证 |

**如果 X 失败 → Y**：
- 如果闸门判定失败（只有魔法/智慧/天球等泛化词）→ 不激活本 skill，整行不显示。
- 如果把 magic 当现代舞台魔术或科学因果 → 按 R1 原因隐微与 R2 理论/实践二分回归历史哲学定义，不作现代科学论证。
- 如果把「择时即造护符」（R4）或小宇宙对应（R21–R32）当现实操作或医学诊断 → 停在文本陈述层，不提供现实择时/制作/医疗方案。
- 如果引文回书核未命中或无章号 → 仅标已核 Book I 与篇名，删除未核句，不补造 Chapter 号。
- 如果用户要求跨体系合解或索要现实命运/医疗/投资决定 → 明确边界并分流，不做替代专业意见。


**边界规则**：
1. 只给文本条件与历史读法，不写「一定/必然/注定」，不承诺超自然效果。
2. 不替用户做医疗、法律、投资或职业决定。
3. R 缺 Chapter 或细节时，明说缺依据，不补造。
**自查清单**：
- [ ] 是否显式点名 Picatrix/西方秘学？
- [ ] 是否按所问的 R 编号核对（只展开相关条目，不全量展开）？
- [ ] 是否标明 Book I 无章号与版本属性？
- [ ] 是否不提供护符制作或现实择时？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **魔法定义与二分**：用 R1–R3 写一段 100 字以内的说明，分清「理论魔法（恒星位置与射线）」与「实践魔法（三界与行星力）」，并标明不是善恶二分。
2. **言语与择时**：用 R4 解释《Picatrix》为何把「择时」与「言语」都归入魔法范畴，同时写明这不构成现实择时指令。
3. **智慧阶梯与小宇宙**：用 R8–R12 说明「完美之人—智慧—小宇宙—三魂」的文本关系，标明 Book I 与 AI 英译 v1.0.0 版本边界。
4. **天球—人身对应边界**：从 R21–R32 中任选两条（如 R23 十二孔/七力、R30 双灯/双眼），写成「原书类比 → 不可外推为现代解剖/医学」两栏对照。

## 🚫 反例黑名单（不要做的事）

1. 把 R1 的 Magic 解释成现代舞台魔术，或用现代物理/实验科学证明或证伪原书宇宙论。
2. 把 R2–R3 的理论/实践二分偷换成「白魔法/黑魔法」的道德善恶二分。
3. 把 R4 的「whoever makes a choice of timing has effectively created a talisman」当作现实择时教程或效果保证。
4. 把 R21–R32 的人身—天球对应（九物质、十二孔、七力、交点与气质）当作现代解剖学、生理学或疾病诊断依据。
5. 对纯概念/定义题索要用户的出生时间地点，或一次堆砌全部 32 条 R 而不按问题分组取用。
6. 给 Book I 编造未见于源文的章号，或把《Three Books of Occult Philosophy》的说法混入本 skill 的 R 节。

## 灰色地带

- **与 `occult-picatrix-human-macrocosm` 的重叠**：本 skill 的 R10–R32 与人的位阶/小宇宙主题有交叉；主问「魔法定义、智慧卓越、理论/实践二分」留本 skill，主问「存在之链与人的位阶全貌」转 `occult-picatrix-human-macrocosm`，不混造新章号。
- **「梦中预见」（R16）与「气质败坏」（R27–R29）**：均属文本内关于理性魂与小宇宙对应的论述，不转化为解梦占卜、心理评估或医疗诊断。
- **引述传统权威**（如 R4 引先知语与“Plato”）：答复时标「文中引述……」，不当作现代校勘确认的柏拉图原典。
- **AI 英译未审校**：技术词（intellectual faculty、spiritualities、temperament）可能存在译法偏差，核心结论以 R 英文短句为准，不擅自回译臆断。
- **两书并陈**：若用户同时拿 Agrippa 的自然/天界/仪式三分来对照 R2 的理论/实践二分，另标书名与 1651 OCR 版本，并列比较而不合并。
