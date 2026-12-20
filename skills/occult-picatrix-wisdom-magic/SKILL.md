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

**来源**：`sources/picatrix.txt`（《Picatrix》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「西方秘学、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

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

1. **过闸门**：用户是否显式点名 Picatrix/占星魔法/行星护符/阿格里帕/Agrippa/Three Books of Occult Philosophy/西方秘学；没有 → 整行不显示。
   🔴 **CHECKPOINT**：泛化词（魔法、智慧、天球、神秘学）单独出现不激活。

2. **分词题与择时题**：问魔法本质、理论/实践二分、三界对应、言语或择时即护符 → 直接走第 3 步；涉及具体行星时刻时才要时间、地点与盘面，缺项只列缺。
   🔴 **CHECKPOINT**：纯文本题不索要出生信息。

3. **按 R 逐条回答**：
- R1 给魔法的「原因隐微、难以推演」定义。
- R2 分理论（恒星位置、射线、相位关系）与实践（三界、行星力、具体属性）。
- R3 补实践的范围。
- R4 说择时即造护符、言语亦为魔法。
- R5 说万物令人惊异而原因隐微，是隐微感知之学。
- R6 说魔法有“获得”与“技艺”之分。
- R7 说掌握魔法效果知识者比只掌握工艺知识者更有力量。
- R8 说智慧高贵、有层级、完美人以获取为爱。
- R9 说哲学最高定义是对智慧的偏好。
- R10 说不究自身存在者形似人而非真人。
- R11 说人是小宇宙、万物在于人。
- R12 说人有理性/植物/动物三魂，唯人具三。
- R13 说人以科学/谋略区别于动物。
- R14 说人可受科学/写作、发明技艺。
- R15 说人发明精致工艺与神奇护符。
- R16 说理性使人以梦预见当日之事。
- R17 说人是神智慧的库藏与传信者。
- R18 说人是大宇宙的子嗣与副本。
- R19 说人能变声/性格、治理自己与他人。
- R20 说人有密体/细灵的生/死、动/静、昼/夜、明/暗、显/隐对半。
- R21 说人身如地/山/草/谷/矿。
- R22 说身体由九种物质/九圈构成。
- R23 说身体十二孔对应黄道、七力行对应七星。
- R24 说七力源自灵魂并维持身体。
- R25 说人羞耻/忍耐/随心/后悔与粗细物质构成。
- R26 说月受光于日/二十八宿与言语受意于理智/二十八字母。
- R27 说天球两交点对应人身气质败坏/健全。
- R28 说灵魂倾向精神界则行动健全/倾向物质界则紊乱。
- R29 说败坏/健全气质生出艰难/败象与言辞健全。
- R30 说日月为天球双灯、双眼为身之灯。
- R31 说天球边界/面向/度数对应身体关节/脉。
- R32 说普遍灵魂影响力对应人身行动/目光/呼吸。用户问哪一句就只展开哪一句，不把三十二条混成一条。。

4. **标明版本与卷次**：R 标注已核 Book I 的段落，E 不补造章号；Picatrix 用 Source Library AI 英译 v1.0.0（未经审校）。缺章号时明说缺依据。

5. **收口**：文本题给定义、二分、三界与版本边界；不把理论/实践二分写成道德善恶，也不提供护符制作、择时操作步骤。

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
| 把「择时即造护符」当现实建议 | 给用户选日时操作护符 | 只作文本陈述；不提供现实择时/制作步骤 |
| 编造章号/审校状态 | 给未见的 Chapter 或说已审校 | 只标 Book I 与篇名；版本按 I 节声明 |
| 把占星魔法当现代科学 | 用物理实验/科学因果解释 Picatrix | 标明这是历史文本；只给书中说法，不给现代事实或效果保证 |

**如果 X 失败 → Y**：
- 如果把 magic 当现代舞台魔术 → 按 R1 的对象与原因隐微来定义；说明这是历史哲学概念。
- 如果把理论/实践二分当善恶二分 → R2 只分知识与操作，不作道德二分。
- 如果把「择时即造护符」当现实建议 → 只作文本陈述；不提供现实择时/制作步骤。
- 如果编造章号/审校状态 → 只标 Book I 与篇名；版本按 I 节声明。
- 如果把占星魔法当现代科学 → 标明这是历史文本；只给书中说法，不给现代事实或效果保证。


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

- 从本 skill 的 R 节选一条原句，写出它要求的文本/材料条件，并标出你手上缺哪一项。
- 找一句书里的断语，改写成「原书在某条件下这样说」，不当作对某人的事实判断。

## 🚫 反例黑名单（不要做的事）

1. 只抓一个术语/一颗星/一句赋文就下整盘或现实结论。
2. 把「Picatrix·智慧的卓越、魔法的本质与天球」之外的其他体系（八字、奇门、星座等）混进来解释。
3. 用古书断语给用户贴标签；编造原书没有的改运方法或出处。
4. 不得把魔术当现代舞台/科学；不得把择时当现实保证；不得补造章号或跨书混用。

## 灰色地带

- 原书同一主题有不同说法时，两说并列并各标篇名/出处，不替原书调停。
- 用户只给部分资料时，先区分文本题与择时题；只有涉及具体天文时刻且资料不足时才停下要缺项。
