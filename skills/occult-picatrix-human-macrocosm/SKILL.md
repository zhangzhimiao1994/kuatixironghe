---
name: occult-picatrix-human-macrocosm
description: 当用户显式请求西方秘学并问及「Picatrix·人的位阶、万物起源与存在之链」时使用；依据《Picatrix》中人的位阶、大宇宙对应、万物起源的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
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

# Picatrix·人的位阶、万物起源与存在之链

**来源**：`sources/picatrix.txt`（《Picatrix》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「西方秘学、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用西方秘学讲讲「Picatrix·人的位阶、万物起源与存在之链」这条怎么看，原书依据是什么？
- 我在看西方秘学，问题落在「人的位阶、大宇宙对应、万物起源」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名西方秘学 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. So come and listen, and be guided: First is the Principle, then the Element, then the Simple Element Istiqlas: from the Greek “stoicheion,” meaning a fundamental component or primary element, then the Matter Hyle: the formless “stuff” of the universe, then the Form, then the Nature, then the Body, then the Growing Thing, then the Animal, then the Human, then the Man, then Zayd the Clothed, then **Zayd the Known**.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
2. Likewise, human wills and desires are connected to the First Wills and Desires, and the effects of the cosmos flow through them, even if this is not apparent to the “partial”384 human.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
3. Thus, he is the Microcosm contained within the Macrocosm, harmonizing with it because his form is connected to its forms, and all things within the universe are present within him.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
4. God has made him the treasurer of His wisdom, the interpreter of His own self and of all His creations, the recipient of His revelation, the vessel of His sciences, and the one who delivers His message. He is the offspring of the Macrocosm and its copy, gathering its meanings within his own creation and composition. While other creatures are scattered, he unites them, but they do not unite him. He subjects them to his will, but they do not subject him. He mimics their sounds and represents their forms with his hand, describes them with his tongue, and reports on their natures. No other animal is able to change or depart from its natural creation, nor can it mimic the voice of another; thus, the rooster does not go beyond its crowing, nor the dog its barking, nor the lion its roaring. Yet man, despite this, can change his voice and his character, manifesting as whatever he wishes and governing himself and others.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
5. Wisdom consists of levels, some of which serve as a ladder to others. The perfect human is the one who encompasses the fruits of wisdom by acquiring it, for he is the one who loves its acquisition. They defined Philosophy351 rightly when they gave it various definitions, the most noble of which is that it is the preference for wisdom.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
6. ...the flesh of his body is like the earth, his bones like mountains, his hair like plants, his veins like valleys, and his internal organs like minerals.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
7. His body is composed of nine substances built upon nine circles, one inside the other, with the encompassing sphere surrounding them. These are: flesh, bones, muscle, nerve, marrow, skin, hair, and nails. Thus, the marrow is inside the bones, and its function is to preserve strength and to soften the dryness of the bones. The function of the bones is to hold the flesh and provide it stability. The function of the muscles is to bind the joints and move the limbs. The function of the flesh is to fill the gaps of the body and protect the bones so they do not separate or break. The function of the veins is to collect blood and facilitate its flow to the extremities of the body. The function of the blood is to hold heat, regulate life, balance the temperament357, and generate movement. The function of the skin is to encompass the entire body and its contents like a wall around it. The function of the nails is to support the tips of the limbs, clutching and binding them so they do not fray or break.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
8. Within the structure of the body are twelve openings358, corresponding to the twelve signs of the Zodiac. Just as six of the signs are southern and six are northern, there are six openings on the left side of a human and six on the right side, corresponding exactly in quantity and quality. Furthermore, just as there are seven wandering planets in the heavens by which the decrees of the spheres and all created things are governed—and through which the order of all existences is maintained—so too are there seven active forces in the human body, emanating from the human soul, through which the well-being of the body is achieved. Since these planets possess souls, bodies, actions, and spiritualities359 that act upon the manifest world of minerals, animals, and plants, there are likewise found in the human body physical forces that act upon the body to ensure its survival and well-being through the materials of seven other psychic powers: the Retentive, the Attractive, the Digestive, the Expulsive, and the Nutritive360.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
9. His reality is that he is a complete part possessing a rational, vegetative, and animal soul. He is unique in possessing all three, whereas other animals lack the Rational Soul354. The meaning of “rational” here is the “discerning” faculty, because it is the power that causes the development of crafts, brings the absent to mind through thought, composes images, and envisions what has not been seen. It brings existing things and distant lands into the mind and links what is heard to its own powers and essence. Through it, a person sees in his sleep what will happen in his day.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
10. He shares traits with all animals but differs from them through sciences and clever stratagems. He possesses six directions of movement; the bones of his spine and thighs move in a straight line. He dies by nature but lives by accident355. He has fingers and palms, a rounded head, nails, and a distinctive gait. He is capable of receiving sciences and writing, and is an inventor of crafts. He mimics animals, but they do not mimic him. He is a laughing and crying creature, using crying as an expression of grief.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
11. Within him is a divine power and a capacity for civic governance.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
12. He preserves the forms of sciences and transcends all physical sensations.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
13. his body is his statue, and his soul is its inhabitant. He is upright in form, capable of distinguishing what harms him from what benefits him. He acts with intention when he plans, moves with purpose, and exercises theoretical and intellectual restraint.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
14. He is the possessor of a dense body and a subtle spirit; part of him is subtle and part is dense. Part of him is subtle and living, and part is dense and dead. Half of him is motion and half is stillness. Half of him is engraved and half is blank. Half of him is night and half is day. Half of him is darkness and half is light. Half of him is manifest and half is hidden.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
15. The meaning of “rational” here is the “discerning” faculty, because it is the power that causes the development of crafts, brings the absent to mind through thought, composes images, and envisions what has not been seen. It brings existing things and distant lands into the mind and links what is heard to its own powers and essence. Through it, a person sees in his sleep what will happen in his day.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
16. He feels shame at what is foul, endures, acts as he wishes, and feels regret. He is composed of both subtle and gross substances（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
17. Therefore, he has become balanced through movement, which is the spirit of life. He recognizes the heat of fire through the potential fire within him, and he recognizes the coldness of water through the coldness within him, and likewise for the other elements（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
18. Furthermore, his head is like the celestial sphere in its form, its roundness, and the gathering of subtle lights within it: sight, hearing, smell, taste, and speech. His two eyes are like the two luminaries363, his nostrils are like the two winds, and his ears are like the East and the West. His front is like the day, his back is like the night, his walking is like the movement of the stars, his sitting is like their stationary positions, his retreating is like their descent, and his death is like their combustion.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
19. His internal organs are seven, like the seven wandering planets. In his head are seven bones, as the number of the seven days. In his back are twenty-four vertebrae, following the number of the hours of the day and night. He has twenty-eight joints, following the number of the lunar mansions and the letters of the alphabet. In his belly, the intestines correspond to the number of days of the crescent moons. He contains three hundred and sixty pulsing veins364 and an equal number of still veins365, corresponding to the days and nights of the year and the degrees of the celestial sphere. He contains temperaments equal to the number of the seasons of the year.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
20. Thus, his eyes are the spies of the Rational Faculty—which is like the King—and his ears are his informants. The tongue is his translator, the heart is the registry of his knowledge, the stomach is his treasury and the pot of the body. The liver is his steward366, and the gallbladder is his patience367 so that his flesh does not putrefy; it is the salt of the body and its medicine. The lungs are his fan, the hands are his chamberlains, and the feet are his mount.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
21. seven spiritual powers that correspond to the spiritual natures of the seven planets. These are the sensory faculties, through which the perfection of man and the completion of his actions are achieved, just as the seven planets provide the beauty of the celestial sphere, its stability, and the equilibrium and order of the world.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
22. These are the faculties of sight, hearing, smell, taste, touch, speech, and reason. The five senses resemble the five planets, and two of these faculties resemble the sun and the moon.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
23. Just as the moon receives its light from the light of the sun in its twenty-eight mansions, so too does the “speaking faculty”370 receive the meanings of existing things from the “intellectual faculty”371, expressing them through the twenty-eight letters of the alphabet.（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）
24. Furthermore, just as there are two nodes in the celestial sphere—the Head and the Tail372—which are the two realities of the essence whose actions and influences are manifest, so there are found in the human body two things analogous to them: the corruption of the temperament and its soundness（《Picatrix》·Picatrix·人的位阶、万物起源与存在之链）

## I：核心解释

1. 本 skill 只读《Picatrix》中「Picatrix·人的位阶、万物起源与存在之链」所管的主题：人的位阶、大宇宙对应、万物起源。
2. R 节的原句是文本陈述或条件：先说明书中在讲什么、适用条件是什么，再谈倾向；不要把每句都读成条件句，也不把文本陈述升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Picatrix 用 Source Library AI 英译 v1.0.0（未经审校）；Agrippa 用 1651 年 OCR 文本；两书并陈，说法不同各标出处。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些文本/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到西方秘学的相关文本/材料，问「Picatrix·人的位阶、万物起源与存在之链」在书里到底怎么读。
2. 用户把「Picatrix·人的位阶、万物起源与存在之链」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「Picatrix·人的位阶、万物起源与存在之链」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 分词题/术语题 | 问题 | 文本题/术语题 |
| 3 按原句分层 | 人的位阶问题 | R1–R24 的层级与对应 |
| 4 区分文本与现实 | 层级结果 | 文本宇宙论/现代分界/缺项 |
| 5 收口 | 条件与边界 | 定义/层级/篇名/不作现实指令 |

1. **过闸门**：用户是否显式点名 西方秘学/Picatrix/占星魔法/行星护符/阿格里帕/Agrippa/Three Books of Occult Philosophy；没有 → 整行不显示，连未激活提示不写。
   🔴 **CHECKPOINT**：泛化词（魔法、仪式、神秘学、占星）单独出现不激活。

2. **分词题与术语题**：只在问「人的位阶、万物起源、小宇宙/大宇宙对应」的文本含义 → 直接走第 3 步；本 skill 只做文本解读，若涉及择时、护符制作或现实操作，说明越界并转 occult-hub，不索要盘面。
   🔴 **CHECKPOINT**：纯文本题不索要生日、时间、坐标。

3. **按原句分层**：
- 先引 R1 的「Principle→Element→…→Body」存在之链，再引 R2 的人之意志与宇宙第一意志的连结，R3 的「人是小宇宙、含大宇宙」。
- R4 可补充智慧库藏、大宇宙副本细节。
- R5 说明智慧有阶、完美的人以智慧为爱。
- R6 说明人身各部分对应大地、山岳、草木、河谷与矿物。
- R7 说明身体九物质/九圈与各组织功能。
- R8 说明十二孔对应黄道、七力行对应七行星。
- R9 说明人具理性/植物/动物三重灵魂及梦中预见。
- R10 说明人与动物共有的特征、科学与技艺、哭笑等。
- R11 说明人内有神力与治理能力。
- R12 说明人保存科学之形、超越感官。
- R13 说明身体如像、灵魂居之、能辨利害并有理智节制。
- R14 说明人身/灵、生/死、动/静、昼/夜、明/暗、显/隐的对半。
- R15 说明理性/技艺/梦预知之能。
- R16 说明羞耻/忍耐/随心/后悔与粗细物质构成。
- R17 说明运动是生命之灵、人体能识火热水冷。
- R18 说明头如天球、眼如日月、耳如东西等。
- R19 说明内脏七/头骨七/椎二十四/关节二十八/脉三百六十。
- R20 说明五官脏腑的官职比喻。
- R21 说明七精神力量/感官能力对应七行星。
- R22 说明五感像五星、言语/理性像日月。
- R23 说明月受光于日/二十八宿与言语受意于理智/二十八字母。
- R24 说明天球两交点对应人身气质败坏/健全。没有对应 R 句时明说缺依据。。

4. **区分文本与现实**：说明这些是 Picatrix 的宇宙论与人类学陈述，不把「大宇宙影响人」当作现代科学事实；涉及历史文本时标明 Picatrix 为 Source Library AI 英译 v1.0.0（未经审校）。R 缺 Book/Chapter 时给 Book I 与篇名，不补造章号。

5. **收口**：文本题给定义、层级、条件与篇名；现实行动题只给文本边界，不做改运/召唤/超自然操作。

**完整输出样例（假设问题：Picatrix 里人的位阶与存在之链怎么读？）**：
- perspective：这是文本宇宙论题，按 R1–R3 读存在之链、意志连接与小宇宙关系，不当作现代科学事实。
- insight：R1 的链条从 Principle → Element → Simple Element → Matter Hyle → Form → Nature → Body → Growing Thing → Animal → Human → Man → Zayd the Clothed → Zayd the Known 逐级下行；R2 说人的意志与第一意志相连，宇宙效果经其流动；R3 说人为大宇宙中的小宇宙，因形式相连而万物在人身中。只按所问展开 R1–R3，不全量铺陈。
- action：如问现实因果或宇宙论真伪，说明这只是 Picatrix 文本；可回查 Book I 与 Source Library AI 英译 v1.0.0。
- condition_match：已核 R1/R2/R3 的位阶/意志/小宇宙句；missing_info：若问具体章号，原书无章号可补。
自然语言答段：据《Picatrix》Book I（Source Library AI 英译 v1.0.0），R1 说「First is the Principle」并逐级到「Zayd the Known」；R2 说「human wills and desires are connected to the First Wills and Desires」；R3 说人是「the Microcosm contained within the Macrocosm」。这只是 Picatrix 的文本宇宙论，不作现代科学事实或现实因果。
（不把文本宇宙论当科学事实、不推到现代因果。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把文本宇宙论当科学事实 | 宣称「人必然受星辰决定」 | 标明这是书里的说法；与现代科学分开，不给因果保证 |
| 把「小宇宙」说成肉体等同宇宙 | 把对应关系写成解剖/物理同一 | 只用 R3 的「form connected to forms」与万物在人之内 |
| 缺步骤直接跳到结论 | 不列存在之链就断言人的位阶 | 先按 R1 列 Principle/Element/…/Body，再谈人的位置 |
| 编造章号或版本属性 | 给未见过的 Book/Chapter，或把 AI 英译当审校本 | 只标已核 Book I/篇名；版本按 I 节声明 |

**如果 X 失败 → Y**：
- 如果把文本宇宙论当科学事实 → 标明这是书里的说法；与现代科学分开，不给因果保证。
- 如果把「小宇宙」说成肉体等同宇宙 → 只用 R3 的「form connected to forms」与万物在人之内。
- 如果缺步骤直接跳到结论 → 先按 R1 列 Principle/Element/…/Body，再谈人的位置。
- 如果编造章号或版本属性 → 只标已核 Book I/篇名；版本按 I 节声明。


**边界规则**：
1. 只给原书条件与文本读法，不写「一定/必然/注定」，不承诺超自然效果。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不把书中操作当现实指令。
3. R 节缺 Book/Chapter、缺章号时，明说缺依据，不补造。
**自查清单**：
- [ ] 是否显式点名 Picatrix/西方秘学？
- [ ] 是否按所问的 R 编号核对（只在相关处展开存在之链/意志/小宇宙及 R4–R24），不把按需作答变成全量铺陈？
- [ ] 是否把文本宇宙论与现代科学分开？
- [ ] 是否标缺细节、不补造章号？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

- 从本 skill 的 R 节选一条原句，写出它要求的文本/材料条件，并标出你手上缺哪一项。
- 找一句书里的断语，改写成「原书在某条件下这样说」，不当作对某人的事实判断。

## 🚫 反例黑名单（不要做的事）

1. 只抓一个术语/一颗星/一句赋文就下整盘或现实结论。
2. 把「Picatrix·人的位阶、万物起源与存在之链」之外的其他体系（八字、奇门、星座等）混进来解释。
3. 用古书断语给用户贴标签；编造原书没有的改运方法或出处。
4. 不得颠倒存在之链的顺序，不得把文本宇宙论当现代科学事实，不得补造章号。

## 灰色地带

- 原书同一主题有不同说法时，两说并列并各标篇名/出处，不替原书调停。
- 用户只给部分资料时，先区分文本题与术语题；本 skill 只做文本，涉及具体择时转 occult-hub。
