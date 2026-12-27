---
name: occult-picatrix-talismans
description: 当用户显式请求西方秘学并问及「Picatrix·护符、图像与魔法操作」时使用；依据《Picatrix》中护符、图像、刻象与操作条件的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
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

# Picatrix·护符、图像与魔法操作

**来源**：`sources/picatrix.txt`（《Picatrix》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜全表速查与工作纸：[references/occult-picatrix-talismans.md](references/occult-picatrix-talismans.md)

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用西方秘学讲讲「Picatrix·护符、图像与魔法操作」这条怎么看，原书依据是什么？
- 我在看西方秘学，问题落在「护符、图像、刻象与操作条件」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名西方秘学 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. We have already described to you, O observer, in the preceding treatise regarding the actions of talismans and images, their influences, their proportions, and their pairings, as much as we were able to bestow upon you. We noted that everything formed in the belly of the earth, upon its surface, and in the air above and beyond it, has a form in the celestial sphere904 that resembles its own form, a shape that corresponds to it, and a counterpart that is its likeness. For whenever the Sun reaches a position in the sphere through its perpetual motion, it performs an action different from the one before it; thus its actions are diverse and perpetual. This is due to the changing positions of the wandering planets905 and the fixed stars in their dwellings. Therefore, whenever there is a need to set something in motion...（《Picatrix》·Book III·护符、图像与魔法操作）
2. ...one observes the proper time for it. When its form moves within the celestial sphere907 and aligns with the place where the action is intended to occur, we activate its nature by incorporating something terrestrial or aerial that resembles both natures. From this, a great spiritual movement occurs within the terrestrial object according to the intended purpose. For talismans act through two directions: one is celestial and the other is terrestrial. This is what I have deposited in this treatise regarding the types of magic related to the science of talismans908 in its high and noble status.（《Picatrix》·Book III·护符、图像与魔法操作）
3. Aristotle described, in his book titled The Book of Lamps and Banners, the images of the planets for Alexander when he imparted to him the subtle points of this science. He depicted them as follows: The image of Saturn is that of a black man wrapped in a green cloak with his head covered, holding a sickle in his hand. Jupiter is the image of a man wearing fine garments, seated upon a throne956. Mars is the image of a man riding a lion, holding a long spear in his hand. The Sun is the image of a beardless, handsome youth with a crown on his head and a spear in his hand. Beside him is a figure with a human head and hands—its arms and hands raised—but its body is like that of a horse with four legs957.（《Picatrix》·Book III·护符、图像与魔法操作）
4. Venus is the image of a young woman; in her right hand is a comb and in the other an apple, and her hair is let down loose. Mercury is the image of a naked man riding an eagle, and he is writing. The Moon is the image of a knight riding a rabbit.（《Picatrix》·Book III·护符、图像与魔法操作）
5. These inks are an absolute necessity in the operations of magic and talismans985, as is everything we mentioned before regarding the classification of existing things according to the planets. For this reason, Mercury—the Sage of planetary nature—said: “He who conforms to the nature of the planet is aided by its persistence in drawing down its powers.” He meant using what belongs to the division of its spirituality and that upon which it has poured its powers, including food, drink, clothing, incense, timing, craft, ink, invocation, sacrifice, engraved stones or talismans, niranj986, astronomical proportions, and the summoning of its spirituality. All of these must be used, or whatever is required from the division of the desired planet whose powers one seeks to broadcast, so that the heavenly powers connect with the earthly powers through their mutual link; thus they unite and the matter is completed. However, if there is a deficiency or neglect in any part of this, opposition occurs and the desired objective is nullified.（《Picatrix》·Book III·护符、图像与魔法操作）
6. The reality of the Talisman tilsam: an object inscribed with astrological symbols to exert influence is that its name is its own reverse: it is the Subjugator80. This is because it is made of the essences of subjugation and domination. It acts upon that for which it was composed with an act of overcoming and force, using numerical proportions and celestial secrets placed within specific bodies at favorable times, accompanied by strengthening incenses that attract the spirituality of that talisman.（《Picatrix》·Book III·护符、图像与魔法操作）
7. Among the teachings he deposited in that book, after categorizing gems and stones according to the planets, was this: “O Alexander, whenever you perform a ritual for a planet, make the physical object you are working with suitable for that planet. As for clothing, if you go out to perform a task under a certain Ascendant958, wear the clothes that resemble that sign. Strengthen the ‘Lord of the Ascendant’ as much as you can, and weaken the Seventh House, because the Ascendant represents the seeker959 and the Seventh represents the thing sought.”（《Picatrix》·Book III·护符、图像与魔法操作）
8. The colors of Saturn are all shades of black; if it is made of wool, it is superior. The colors of Jupiter are shades of green; if it is made of silk, it is superior. The colors of Mars are fiery reds; if it is embroidered or variegated silk, it is superior.（《Picatrix》·Book III·护符、图像与魔法操作）
9. And for him960 are the colors green, dark grey, dusty-grey, and yellow. Among tastes, he rules sweetness. Among locations, he rules places of running water, seas, and places where wine is sold. Among gems, he rules glass and its likeness. Among plants, he rules tall trees. Among animals, he rules humans and every creature with an ugly or strange form, such as those spirits described as Jinn or demons.（《Picatrix》·Book III·护符、图像与魔法操作）
10. These qualities are specific to the planets and the zodiac signs, and the need for this knowledge is urgent.（《Picatrix》·Book III·护符、图像与魔法操作）
11. Are these not celestial talismans whose causes are spiritual?（《Picatrix》·Book III·护符、图像与魔法操作）
12. Therefore, the maker of the talisman has a necessary need to know the crooked, the straight, the fixed, the tropical213, the bicorporeal214, the diurnal, and the nocturnal signs. He must recognize the benefic and malefic planets, the purity of the Moon from the “accidents” that afflict it, and know which work of talismans each planet and each sign is suited for. He also has a dire need to watch for the lunar eclipse.（《Picatrix》·Book III·护符、图像与魔法操作）
13. As for our previous statement that the maker of talismans206 needs to be precisely timed regarding the soundness of what he performs, this refers to the readiness of the practitioner. It is the preparation to receive the governed effects that are desired to occur. This kind of preparation exists only within the human character.（《Picatrix》·Book III·护符、图像与魔法操作）
14. Beware with all your effort of the lunar eclipse in works of charity, and of the Moon being “under the sun’s rays” until it is released from the “node”215.（《Picatrix》·Book III·护符、图像与魔法操作）
15. (1) ۞ Talisman for the gathering of a lover with the beloved and the permanence of their affection ۞ You shall make the image of them both in the hour of Jupiter, with the Head [North Node] in the Ascendant. Let the Moon be with Venus, connecting with it or in conjunction with it. The indicator of the Seventh House228 should be connected to the indicator of the Ascendant [the First House] by a Trine or Sextile229 with an “aspect of reception.” Join the two images in an embrace and bury them in the location of the lover. This may also be made for a man who has turned away from his wife and you wish for him to return to her.（《Picatrix》·Book III·护符、图像与魔法操作）
16. (6) ۞ Talisman for the growth of wealth and trade ۞ You shall fashion an image after you have made fortunate the Ascendant, the Tenth House233, its Lord, the Lord of its House, the Moon and its Lord, and the Lord of the Ascendant. You must also make fortunate the Second House234 and its Lord, and make the significator235 of the Second House connected to the significator of the Ascendant by a trine or sextile aspect236 with mutual reception237 between them. You shall make fortunate the Second House and place the Lot of Fortune238 in the Ascendant or the Tenth House, connected to the Lord of the Lot. Let the Lord of the Lot of Wealth look upon the Lot of Wealth itself. Make fortunate the Eleventh House239 and its Lord. Whoever carries this image shall become the wealthiest of God’s creation; everything he attempts in trade or otherwise will be made easy for him, and he shall profit in all his dealings.（《Picatrix》·Book III·护符、图像与魔法操作）
17. (7) ۞ Talisman for obtaining a high administrative office ۞ You shall fashion a talisman after you have made fortunate the Ascendant and the Tenth House and its Lord. Ensure that the malefics240 are absent from the Ascendant and its Lord. Make the Lord of the Eleventh House a benefic planet that looks upon the Ascendant and the Lord of the Ascendant. Make the Lord of the Tenth connected to the Lord of the Ascendant with an aspect of friendship241, such that it receives it with full reception. He for whom this is made should keep this image on his person and deliberately seek out the person from whom the office is requested; for he will not prefer anyone over him in prominence or in his personal counsel.（《Picatrix》·Book III·护符、图像与魔法操作）
18. (9) ۞ Talisman for a servant who wishes to gain the affection of his master ۞ You shall fashion two talismans. One during the hour of a superior planet248, with the Ascendant being a superior sign and the Moon increasing in light and brilliance, and the Head249 with the Ascendant or in one of the cardines. The second during the hour of an inferior planet250, with the Ascendant being the tenth house from the first Ascendant, and the Tail251 in the Ascendant or in one of the cardines. Then, join them together252 and bury them in the location of the person whose affection is sought; for he will return to him completely and fulfill all his needs.（《Picatrix》·Book III·护符、图像与魔法操作）
19. (10) ۞ Talisman for one who loves another in marriage but is prevented from it ۞ Fashion two images. One during the hour of Jupiter253 with Virgo rising, while the Moon is increasing in light and in one of the cardines. The second during the hour of Venus254, with Venus looking upon Jupiter. Let Saturn255 and Mars256 be cadent from the Ascendant. Let the Ascendant be the seventh sign from the first image, and let its significator be connected to the significator of the first Ascendant from its triplicity. Then, join them together and bury them in the seeker’s location.（《Picatrix》·Book III·护符、图像与魔法操作）
20. (11) ۞ Talisman to hinder a man who seeks to marry a woman [against her will or as a second wife] ۞ Fashion one talisman under the Ascendant of Leo and the hour of the Sun, and another under the Ascendant of Cancer and the hour of the Moon, while the Moon is increasing in light, fast in motion, and in aspect. Then, join them and bury them during the hour of Venus; for he shall never marry her.（《Picatrix》·Book III·护符、图像与魔法操作）
21. You shall fashion it during the hour of the Moon258 while she is increasing in light259, free from the influence of the malefics260, and is “void of course”261. You shall bury it in the Tenth House of the city’s Ascendant262, and the face of the image should be directed toward the residence of the leader263.（《Picatrix》·Book III·护符、图像与魔法操作）
22. (12) ❊ Talisman for Releasing a Prisoner ❊（《Picatrix》·Book III·护符、图像与魔法操作）
23. (14) ❊ Talisman for a Governor Whose Subjects Have Rebelled, to Reconcile Them to Him ❊ You shall fashion two talismans: the first during the hour of Jupiter while the Moon is connected to the Sun by a favorable and healthy aspect, free from the malefics. Place the Head of the Dragon267 in the Ascendant or having it “aspect”268 the Ascendant. The second talisman is fashioned during the Ascendant of the fifth house from the first, and during the hour of Venus. Let Venus be with the Head of the Dragon or aspecting it, and the Moon must be free from the malefics. Then, bury them both during a “fixed” Ascendant269 and the hour of Saturn. Indeed, the subjects shall return to him entirely and will love him with the utmost affection.（《Picatrix》·Book III·护符、图像与魔法操作）
24. (15) ❊ Talisman to Keep Someone You Desire in Their Town ❊ You shall fashion a talisman during the Ascendant of his question270, ensuring that Saturn and the North Node are in one of the cardines271 of the Ascendant. Bury it in the center of the city upside down, while the Ascendant is a fixed sign. He shall not leave that city so long as the talisman remains buried.（《Picatrix》·Book III·护符、图像与魔法操作）

## I：核心解释

1. 本 skill 只读《Picatrix》中「Picatrix·护符、图像与魔法操作」所管的主题：护符、图像、刻象与操作条件。
2. R 节的原句是文本陈述或条件：先说明书中在讲什么、适用条件是什么，再谈倾向；不要把每句都读成条件句，也不把文本陈述升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Picatrix 用 Source Library AI 英译 v1.0.0（未经审校）；Agrippa 用 1651 年 OCR 文本；两书并陈，说法不同各标出处。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些文本/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到西方秘学的相关文本/材料，问「Picatrix·护符、图像与魔法操作」在书里到底怎么读。
2. 用户把「Picatrix·护符、图像与魔法操作」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「Picatrix·护符、图像与魔法操作」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 分词题/择时题 | 问题与材料 | 文本题/择时题与缺项 |
| 3 按 R 取条件 | 护符条件问题 | R1 通则/R2 条件/R3–R4 图像/R5 缺一失效/R6 定义/R7 择物材与上升七宫/R8 颜色布料/R9 对应项/R10 必要性/R11 精神原因/R12 星座吉凶月蚀/R13 择时准备/R14 月蚀禁忌/R15 求爱例/R16 财富例/R17 高官例/R18 仆从例/R19 婚姻例/R20 阻碍例/R21–R22 释放囚犯例/R23 总督平叛例/R24 留人于城例 |
| 4 标版本/缺章 | R 句 | Book/篇名/章号缺项提示 |
| 5 收口 | 条件与图像 | 定义/条件/不作制作与择时 |

1. **过闸门**　输入：用户原话 → 输出：是否进入 + 命中的显式触发词。
   - 检查用户是否显式点名 Picatrix/占星魔法/行星护符/魔法方阵/阿格里帕/Agrippa/Three Books of Occult Philosophy/西方秘学；没有 → 整行不显示。
   🔴 **CHECKPOINT**：泛化词（魔法、护符、仪式、图像）单独出现一律不激活。

2. **分词题与择时题**　输入：用户问题 + 已有材料 → 输出：题型归类（通则/图像/全项条件/月蚀禁忌/历史例证/择时边界）+ 缺项清单。
   - 问护符条件、天界形相、择时条件、行星图像 → 直接走第 3 步；涉及具体择时或制作时才把时间、地点与材料列入缺项，不主动给操作流程。
   🔴 **CHECKPOINT**：纯文本题绝不索要时间地点，也不主动输出制作步骤。

3. **按 R1–R24 分组取条件**　输入：问题落点 → 输出：1–4 条对应 R 原句 + 条件要点（完整分组表见 [references/occult-picatrix-talismans.md](references/occult-picatrix-talismans.md) §A–§B）。
   - **护符通则与两向作用**：R1–R2（万物在天球有对应形相、择时与相似物激活、天地两向）、R6（护符定义与构成）、R11（天体护符的精神性原因）。
   - **行星图像与衣色对应**：R3–R4（七行星传统图像描述）、R7–R10（择物材/衣色、强化上升主与削弱七宫、土/木/火布料颜色与多维对应）。
   - **全项配合与月蚀禁忌**：R5（墨与全项对应缺一即失效）、R12–R14（识星座/吉凶/月相、实践者准备、避开月蚀与月亮在日光下）。
   - **历史护符操作例（只作文本例读）**：R15–R24（求爱/财富/高官/仆从/婚姻/阻碍/释放囚犯/总督平叛/留人于城）。
   - 问执行条件时，必须同时指出 R2 的天界/地面两向与 R5 的缺一失效条件，不单讲时间或单讲图像；严禁全量铺陈 24 条。

4. **标注版本与卷次**　输入：选定 R 原句 → 输出：卷次标注（Book III / Book I 对应段）+ 版本边界（Source Library AI 英译 v1.0.0，未经审校）。
   - R1 保留源文省略号，不补写未见句子或章号。

5. **收口与安全核验**　输入：条件对照 + 版本边界 → 输出：结论速览 + 原句依据 + 边界 + 核对清单。
   🛑 **CHECKPOINT**：若用户要求把 R15–R24 改写成现实制作/埋葬/开光步骤、索要现实择时或控制他人的操作 → 立即停在文本例证层，不提供现实制作、择时或效果承诺。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设问题：护符/image（图像）的条件是什么？）**：
- perspective：这是文本条件题，R 只讲护符的择时、两向作用与材料；不提供现实制作步骤。
- insight：R2 说择时后要「act through two directions: one is celestial and the other is terrestrial」；R5 说前文分类与 inks 等材料是「absolute necessity」；只按所问引 R2/R5，不展开 R15–R24 历史操作例。
- action：若问实际制作，说明越界；可回查 Book III 与 Source Library AI 英译 v1.0.0。
- condition_match：已核 R2/R5 的条件；missing_info：具体择时时刻与材料清单未给。
自然语言答段：按 R2，护符要择时并同时有 celestial 与 terrestrial 两向；按 R5，前述分类与 inks 被视为「absolute necessity」。这里只作文本解读，不把 R15–R24 的历史操作例变成现实步骤。
（不补造章号/不保证效果。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把护符当科学技术 | 由 R2 推导可验证的物理效果 | 只作文本条件与历史描述；不作现实保证 |
| 只讲时间不讲两向 | 只给择时表，不说天界形相与地面相似物 | 按 R2 同时列天界/地面两向；缺一就写条件不足 |
| 把图像当操作指令 | 给用户照图像制作/开光步骤 | 只给 R3 的历史图像描述；不提供现实操作 |
| 补造未见的句子/章号 | R 缺章号/未见句处自行补全 | 明说无章号或未见句；只引已有原句 |

**如果 X 失败 → Y**：
- 如果闸门判定失败（只有泛化词或问其他体系）→ 不激活本 skill，整行不显示。
- 如果把护符当科学技术或现实保证 → 退回 R1–R2/R6 的历史定义与条件描述，不做现实效果承诺。
- 如果只讲时间不讲两向与全项条件 → 补齐 R2 的天界/地面两向与 R5 的缺一失效条件，缺项照实标缺。
- 如果用户要求把 R3–R4 图像或 R15–R24 例证转成现实制作/控制他人步骤 → 停在文本层，只给历史描述与边界，不输出执行步骤。
- 如果引文回书核未命中或无章号 → 明说无章号或删去未核句，绝不补造。


**边界规则**：
1. 只给文本条件与历史读法，不写「一定/必然/注定」，不承诺超自然效果。
2. 不替用户做医疗、法律、投资或职业决定；不把配方当现实指令。
3. R 缺章号时，明说缺依据，不补造。
**自查清单**：
- [ ] 是否显式点名 Picatrix/西方秘学？
- [ ] 是否按所问 R 编号核对（只在相关处展开 R1–R24 的通则/条件/避免失效/历史操作例），不把按需作答变成全量铺陈？
- [ ] 是否标出 R1 省略号与无章号？
- [ ] 是否不提供制作/择时操作？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **天地两向与全项链**：用 R2 与 R5 写一段不超过 120 字的护符核心条件说明，必须同时写出「celestial / terrestrial 两向」与「deficiency or neglect → nullified」。
2. **行星图像速查**：依据 R3–R4 整理七行星传统图像对照表（Saturn / Jupiter / Mars / Sun / Venus / Mercury / Moon），并注明这是文中归于亚里士多德《The Book of Lamps and Banners》的描述。
3. **禁忌与准备条件**：依据 R12–R14 列出护符制造者的知识门槛与月蚀禁忌（lunar eclipse / under the sun's rays），并标明这只作文本条件读。
4. **越界退回演练**：用户说「照 R15 或 R16 教我今晚做一个复合/招财护符」，写出 3 句边界回复（说明 R15–R24 是历史文本例证、拒绝输出制作步骤、不承诺结果）。

## 🚫 反例黑名单（不要做的事）

1. 把 R15–R24 的求爱、招财、高官、阻碍婚姻、留人于城等历史例证改写成现实可执行制作或埋葬步骤。
2. 只谈择时或只谈图像，隐去 R2 的天地两向条件与 R5 的缺一失效原则。
3. 把 R3–R4 的行星传统图像当作唯一标准像或现代开光教程，隐去其书内引述来源。
4. 把 R16「shall become the wealthiest」等书内夸饰语当作现实收益或灵验保证。
5. 对纯概念/条件题索要用户出生信息，或凭记忆补造未核章号、补全 R1 省略号后的句子。
6. 混入八字、奇门、现代水晶能量或 Agrippa 方阵而不标书目与版本边界。

## 灰色地带

- **与邻册的分工**：本册覆盖护符总论、七行星传统图像与经典护符例证（R1–R24）；主问 Book I ch.4~5 的宇宙比例蓝图转 `occult-picatrix-talisman-proportions`，主问 Book II ch.10 宝石刻像转 `occult-picatrix-planetary-stones`，主问复合操作与献祭条件链转 `occult-picatrix-operations`。
- **操作例中的控制/阻碍类条目（R20、R24）**：如阻碍婚姻、留人于城等属中世纪历史文本记载，答复时仅作客观文献结构说明，严禁转化为影响他人意愿的现实指导。
- **引述权威**（如 R3 引“Aristotle”、R5 引“Mercury”）：属于中世纪伪托/传统归属，回答时标「文中归于……」，不当作现代校勘确认的亚里士多德原著。
- **R1–R24 跨卷来源**：R 节收录跨 Book I 与 Book III 段落，回答时只标已核卷次与篇名，不凭记忆补造未印章号。
- **版本边界**：AI 英译 v1.0.0 未经人工审校，涉及 `tilsam`、`niranj`、`cardines` 等术语时保留原词并注「据本版英译」，不擅自改写为现代概念。
