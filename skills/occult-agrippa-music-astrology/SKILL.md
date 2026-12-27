---
name: occult-agrippa-music-astrology
description: 当用户显式点名「Agrippa／阿格里帕／Three Books of Occult Philosophy」并问及音乐与天体的和谐、声音的力量、行星音调、celestial opportunity 与 planetary hours（天体时机／行星时）、以及人造物如何获得天体德性时使用；按 Book II ch.24–26、34–35 给英文原句与卷章，区分书里说法与现代声学／天文学，不承诺效果、不替用户做决定。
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

# Agrippa·音乐、天象与行星力量

**来源**：`sources/agrippa-three-books.txt`（1651 年英文 OCR 版《Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-music-astrology.md](references/occult-agrippa-music-astrology.md)｜关联：`skills/occult-agrippa-numbers/SKILL.md`、`skills/occult-agrippa-images/SKILL.md`、`skills/occult-hub/SKILL.md`

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Agrippa、阿格里帕、Three Books of Occult Philosophy、De occulta philosophia、Agrippa 的音乐／harmony／planetary hours／行星时」时进入；术语问句算显式。泛化词（魔法、音乐、占星、星座、神秘学、能量）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 「Agrippa 为什么说音乐会吸引天体影响？引 Book II ch.24 原文。」
- 「'if with Pythagoras and Plato we thought…' 这个前提在论证里起什么作用？」
- 「行星时怎么分配？第一小时给谁？给原文。」
- 「木星的 Consorts 是什么风格？书里对其他行星也这么写了吗？」
- 「'fit foundations' 指什么？是不是现代的音准／调性标准？」
- 「Images 和 Seals 怎么获得天体德性？和择时有什么关系？」

**不应触发**：
- 只出现「音乐、占星、神秘学、能量」等泛化词，没有点名 Agrippa 或原书 → 不激活本 skill。
- 问八字、六壬、奇门、紫微、风水、塔罗或现代音乐治疗 → 转对应技能，不借 Agrippa 作答。
- 要现实择时开运、排个人星盘、作曲处方、音乐治疗或疗效承诺 → 本 skill 只做文本解读；按现实诉求分流。
- 只报生日／时间地点、没有问及原书文本 → 不激活；本 skill 不排盘。

## R：原文锚点

1. "for itis a moft powerful imaginer of all things, which whilft ic follows opportunely the Celeftial bodies, doth wonderfully allure the Celeftial influence, and doth change the affections, intentions, geftures, motions, a@ions and difpofitions of all the hearers, and doth quietly allure them to its own properties"（《Three Books of Occult Philosophy》 · Book II, ch. 24 · Of Musicall Harmony, of the force and power thereof）
2. "fo great is the power of Mufick, that it appeafeth the minde, raifeth the fpirit, ftirreth up fouldiers to fight, and refrelheth the weary, calls back them that are. defperate, refrefherh travellers."（《Three Books of Occult Philosophy》 · Book II, ch. 24 · Of Musicall Harmony, of the force and power thereof）
3. "Sometimes they did ftirup dull fpirits by familiar founds; fometimes they did reftrain wanton, furious, angry fpiritsby more grave tones."（《Three Books of Occult Philosophy》 · Book II, ch. 24 · Of Musicall Harmony, of the force and power thereof）
4. "we fhall not deny, that there isin Sounds a vertue to receive the heavenly gifts ; if with Pythagoras and Plato. we thought the heavens to confift by an Harmonial compofition, and to rule and caufe all things by Harmonia! Inftrument"（《Three Books of Occult Philosophy》 · Book II, ch. 25 · Of Sound, and Harmony, and whence their wonderfulness in operation）
5. "it is neceffary that all Conforts pro- ceed from fit foundations, both in (tringed inftruments, in Pipes, and vocall fingings, if you would have them agree well together"（《Three Books of Occult Philosophy》 · Book II, ch. 25 · Of Sound, and Harmony, and whence their wonderfulness in operation）
6. "To conclude, All Mufick con- fifteth in voice, in found, and hearing : found without Air can- not be Audible"（《Three Books of Occult Philosophy》 · Book II, ch. 25 · Of Sound, and Harmony, and whence their wonderfulness in operation）
7. "yet Jupiter hath grave, conftant, fixed, fweet, merry, and pleafant Conforts"（《Three Books of Occult Philosophy》 · Book II, ch. 26 · Concerning the agreement of them with the Celestial bodies, and what harmony and sound is correspondent of every Star）
8. "from hence there are not any fongs, founds, or .muficatl inftruments more powerfull in moving mans affe&ions, or introducing magicall impreffions, then thofe which are compofed of numbers, meafures,and pro- ‘portions,after the example of the Heavens."（《Three Books of Occult Philosophy》 · Book II, ch. 26 · Concerning the agreement of them with the Celestial bodies, and what harmony and sound is correspondent of every Star）
9. "Moreover there are fome who find out the harmony of the Heavens by their diftance one from another."（《Three Books of Occult Philosophy》 · Book II, ch. 26 · Concerning the agreement of them with the Celestial bodies, and what harmony and sound is correspondent of every Star）
10. "Hofoever will work according to the Celeftiall op» portunity, ought to obferve both or one of them, namely the motion of the Stars, ortheir times ; I fay their motions, when they.are in their dignities or dejeétions, either effential or accidentall ; buc I call their times,dayes and hours diftributed to their Dominions."（《Three Books of Occult Philosophy》 · Book II, ch. 34 · Of the true motion of the heavenly bodies to be observed in the eighth sphere, and of the ground of Planetary hours）
11. "giving alwayes the firft hour of the day to the Lord of that day; then to every one by order"（《Three Books of Occult Philosophy》 · Book II, ch. 34 · Of the true motion of the heavenly bodies to be observed in the eighth sphere, and of the ground of Planetary hours）
12. "and obtain a wonderfull life, which oftentimes gives them an admirable Celeftiall vertue"（《Three Books of Occult Philosophy》 · Book II, ch. 35 · How some artificiall things as Images, Seals, and such like, may obtain some vertue from the Celestial bodies）
— 核验：以上 12 条英文引文均已按「空白折叠、忽略大小写」与仓库 `tools/verify_citations.py` 的拉丁字母数字归一法核为 `sources/agrippa-three-books.txt` 的子串；OCR 原拼写保留，Book／chapter 以原书 ToC 为准。

## I：核心解释

1. **范围**：本 skill 只读 Book II ch.24–26（音乐／声音／天体和谐）、ch.34（celestial opportunity 与 planetary hours）、ch.35（人造物如何得天体德性）；不扩到 Book I 的自然德性来源或 Book III 的仪式。
2. **音乐为什么在书里有力量**：R1 说 Harmony「is not destitute of the gifts of the Stars」，当它「follows opportunely the Celestial bodies」时会「wonderfully allure the Celestial influence」，并改变听者的 affections、intentions、gestures、motions、actions、dispositions；R2 给「appeaseth the mind, raiseth the spirit…」等一串声称效果；R3 说古人用 sounds「stir up dull spirits」或「restrain wanton, furious, angry spirits」。这些是书里的因果—效果声称，引用时要标「书里说」。
3. **宇宙论前提（条件句）**：R4 的句式是「we shall not deny… **if** with Pythagoras and Plato we thought the heavens to consist by an Harmonial composition, and to rule and cause all things by Harmonial Instrument」；也就是说，「声音能接收 heavenly gifts」的论证以毕达哥拉斯—柏拉图式的天体和谐论为前提。R9 又说有人用天体之间的距离推「harmony of the Heavens」；R8 说依天体比例制成的 numbers／measures／proportions 最有力量移动情感、导入 magical impressions。读法上把 R4／R8／R9 都放在这个前提之下，不当作现代声学结论。
4. **音乐的条件与边界**：R5 说「all Consorts」须「proceed from fit foundations」才能相和；R6 说 All Musick 由 voice、sound、hearing 构成，sound 没有 Air 就听不见；R7 只给 Jupiter 的 Consorts 描述（grave, constant, fixed, sweet, merry, pleasant）——这是一条行星音调的具体文本例，不推成「所有行星都如此」。
5. **天象与时机**：R10 说按 Celestial opportunity 工作的人须观察两件事之一或两者：星体的运动（在 dignities 或 dejections，essential 或 accidental）或它们的时间（dayes and hours distributed to their Dominions）；R11 说一天的第一小时归当日之主（Lord of that day），其余「by order」；R12 说人造物（Images, Seals 等，见章题）若适时暴露于天体，可「obtain a wonderfull life… admirable Celestiall vertue」。
6. **文本地位与分界**：「天体影响」「planetary hours」是 17 世纪占星—自然哲学框架；现代声学用频率、谐波、心理声学解释音乐效果，现代天文学不采用行星时。回答时两栏并列：书里说法（firsthand，带 R）／现代事实与可检验问题（inference，须另证）。不承诺音乐治病、改运或择时有效。
7. **版本边界**：1651 年英文 OCR；`Mufick`、`Muficall`、`conftant`、`dejeétions` 等保留原拼写；Book II 章节号按原书 ToC；R4 从可核的「we shall not deny」起引，不补造它前面的 OCR 残字。

## A1：来源应用

**问题→卷章→R 对照**：

| 用户问的 | 先查 | 必引 R | 读法要点 |
|---|---|---|---|
| 音乐／和谐为何能影响人、与星体有何关系 | Book II ch.24 | R1–R3 | Harmony 随天体「opportunely」而 allure 影响；改变听者情感；古人以 sound 调心 |
| 声音为何能接收天体礼物、天体和谐论的前提 | Book II ch.25 | R4–R6 | R4 的 if 前提；R5 的 fit foundations；R6 的 voice／sound／hearing 与 Air |
| 行星音调／天体和谐如何推、天体距离比例 | Book II ch.26 | R7–R9 | R7 只述 Jupiter；R8 按天体比例；R9 由天体距离推 |
| 何时行动（Celestial opportunity、行星时） | Book II ch.34 | R10–R11 | 观察星体运动或时间；第一小时归当日之主，其余按序 |
| 人造物／图像如何得天体德性 | Book II ch.35 | R12 | 适时暴露于天体；获得「wonderfull life」与天体 vertue |

- 先确认问的是「书里论证／条件」还是「给我选时间／编曲／治疗」；本 skill 只做前者。
- R4 的条件句必须整句引；只引「heavens… Harmonial composition」而省掉 if，就会变成无条件事实。
- 问「木星是什么音调」只引 R7；问其他行星（Saturn／Mars／Moon 等）说明本 skill 的 R 节只收 Jupiter 这一句，需回 ch.26 另行取原句核（不凭印象扩表）。
- 问「行星时怎么算」：R10–R11 只给原则（观察 motion／times；第一小时归当日之主，然后按序）；具体计算属于排盘，本 skill 只作文本说明。
- 不把现代音乐治疗／心理声学实验当作对 R1／R2 的验证或反驳；分栏处理。
- Picatrix 的音乐／行星内容只在点名时另引，不混。

## A2：典型触发场景

1. **音乐之力**：「Agrippa 为什么说音乐会吸引天体影响？引 Book II ch.24 原文。」→ R1、R2、R3；标「书里说」；补 R4 的前提。
2. **论证前提**：「'if with Pythagoras and Plato we thought…' 这个前提在论证里起什么作用？」→ R4 整句；说明条件句结构。
3. **行星时**：「行星时怎么分配？第一小时给谁？给原文。」→ R10、R11；只给文本原则，不排盘、不算具体时刻。
4. **行星音调**：「木星的 Consorts 是什么风格？书里对其他行星也这么写了吗？」→ R7 只述 Jupiter；其他行星说明 R 节未收，需回 ch.26 另取原句。
5. **fit foundations**：「'fit foundations' 指什么？是不是现代的音准／调性标准？」→ R5、R6；说明书里的「foundations」是声音／乐器相和的条件，不是现代音准标准；需要现代解释时标 inference。
6. **图像与择时**：「Images 和 Seals 怎么获得天体德性？和择时有什么关系？」→ R12 + R10；人造物适时暴露于天体；不展开制作步骤，相关章为 Book II ch.35（图像制作细节另有技能）。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门、判题型 | 用户原话 | 进入／不进入；题型：音乐之力／天体和谐前提／行星音调／择时与行星时／人造物得天体德性；一句复述 |
| 2 定位卷章取句 | 题型 | Book II Chapter + R 编号（2–4 条）；前提句是否整句 |
| 3 列「主张—前提—条件—依据」表 | R 句 | 表：主张 → 前提（如 R4 的 if）→ 必要条件（R5／R6／R10）→ 结果声称（R1／R2／R8／R12）→ R |
| 4 分界与去操作化 | 表 | 书里说法 vs 现代声学／天文学；不把音乐／择时转成治疗、改运、排盘指令 |
| 5 收口 | 以上 | perspective／insight／action + condition_match／missing_info；一条文本核对动作 |

1. **过闸门并判题型**　输入：用户原话 → 输出：进入/不进入 + 题型五类归属 + 一句中文复述。
   - 操作：确认显式点名 Agrippa／原书；归入五类；一句复述（例如「你要核的是 ch.25 的条件句与 ch.24 的音乐之力，不是让我给你选时辰」）。
   - 🔴 **CHECKPOINT**：仅出现泛化词 → 不激活本 skill，整行不显示；闸门没过时不显示。
   - 如果用户要个人择时／排盘／「今晚几点做什么」 → 只给文本原则与 R 句；具体排盘与择时交相应星盘工具／技能；不承诺结果。
   - 如果用户要音乐治疗／疗效 → 只述文本声称；健康问题交合格医疗专业人士；不把 R1／R2 当处方依据。
   - 如果问题是其他体系 → 转对应技能。
   - 如果闸门判定失败 → 不激活本 skill，整行不显示；如果问题属其他体系 → 转对应技能。

2. **定位卷章并取原句**　输入：题型归属 → 输出：Book II 卷章 + 2–4 条对应 R 编号与原句（速查见 [references/occult-agrippa-music-astrology.md](references/occult-agrippa-music-astrology.md) §A–§B）。
   - 操作：用 A1 表落章；取 2–4 条 R 句；英文原句在前，中文释义在后并标「释义」。
   - 🔴 **CHECKPOINT**：每条引文都能在 `sources/agrippa-three-books.txt` 规范化后找到；Book／chapter 与 R 节一致；R4 含「if」前提整句；R7 只归 Jupiter；OCR 原拼写保留。
   - 如果引文找不到或卷章对不上 → 不在回答中使用该条；回源文件重取；缺章号就写「原书目录未给出」。
   - 如果用户问的行星音调／比例细节 R 节未收 → 写「本 skill 的 R 节未收此句」；回 ch.26 另取原句并核；不凭记忆补表。
   - 如果引文核对失败 → 弃用该条，回源按 Book／chapter 重取；如果 R4 被拆开引用 → 回退补成含 if 的整句。

3. **列「主张—前提—条件—依据」表**　输入：已选 R 句 → 输出：带 R 编号的主张/前提/条件/结果对照表（填写入 [references/occult-agrippa-music-astrology.md](references/occult-agrippa-music-astrology.md) §C1）。
   - 操作：把所引 R 句拆成表，参考：

     | 主张 | 前提 | 必要条件 | 书里声称的结果 | R |
     |---|---|---|---|---|
     | Harmony 吸引天体影响并改变听者 | 适时跟随天体（opportunely） | 依 Celestial bodies 的时机 | 听者的 affections、intentions、gestures、motions、actions、dispositions 被改变 | R1 |
     | 音乐有强大力量 | 无（经验性罗列＋古例） | 无 | appease the mind、raise the spirit、stir soldiers、refresh the weary 等 | R2 |
     | sound 可调心 | 古人用 sound 的实践 | 以 familiar sounds／grave tones 区分 | stir up dull spirits／restrain wanton、furious、angry spirits | R3 |
     | 声音可接收 heavenly gifts | **if** heavens 是 Harmonial composition／Instrument | 前提成立 | 书里由此推出 sound 的接收力 | R4 |
     | Consorts 相和 | 无 | 从 fit foundations 出发 | 才能相和 | R5 |
     | 音乐由 voice、sound、hearing 构成 | 无 | sound 需 Air 才可听 | 音乐成立的条件 | R6 |
     | Jupiter 的 Consorts 风格 | 无 | 无 | grave、constant、fixed、sweet、merry、pleasant | R7 |
     | 依天体比例的乐曲最有力量 | 天体是「example」 | numbers、measures、proportions | 最能移动情感、导入 magical impressions | R8 |
     | 天体和谐可由距离推 | 无 | 以天体彼此距离推 | 书里的一种推导 | R9 |
     | 按 Celestial opportunity 工作 | 无 | 观察星体运动或时间（dignities／dejections；dayes／hours） | 按天体时机行事 | R10 |
     | 行星时分配 | 无 | 第一小时归当日之主，然后按序 | 时间归属 | R11 |
     | 人造物得天体德性 | 无 | 适时暴露于天体 | 获得「wonderfull life」与天体 vertue | R12 |

   - 🔴 **CHECKPOINT**：每行有 R 编号；R4 的「if」必须留在「前提」栏；「can／may」的效果不用「必然」的写法；不把现代频率／赫兹词塞进书里主张。
   - 如果用户把 R4 当无条件事实 → 回原句指出「if with Pythagoras and Plato…」；说明这是书里论证的前提，不是现代天文学结论。
   - 如果用户要「行星—音阶/调式对照表」 → 本 skill 的 R 节未收；回 ch.26 逐句取原句并核；不凭记忆写表。
   - 如果用户问「音乐能治什么病」 → 只述 R2 的文本声称并标「书里说」；不列适应证、剂量、疗程；健康问题交合格医疗专业人士。
   - 如果条件表核对失败 → 回退补全 R4 的 if 前提；如果出现 R 节未收的行星表 → 删除并写「R 节未载」。

4. **分界与去操作化**　输入：条件对照表 + 用户现实诉求 → 输出：「书里说法（firsthand）」与「现代读者注（inference）」分栏结果。
   - 操作：两栏：`书里说法（firsthand）` 只放 R 句与贴近原意的释义；`现代读者注（inference）` 说明现代声学／天文学不使用这套「天体影响」与 planetary hours，相关主张需要独立证据。
   - 🛑 **CHECKPOINT**：不把 R10–R11 变成个人择时指令；不把 R12 变成制作护符／图像的步骤；不替用户做医疗、法律、投资、婚育或职业决定。
   - 如果用户问「这些在现代还成立吗」 → 把书里主张与现代表述并排；现代栏另给证据标准；不用 R 句充任科学证据。
   - 如果用户要「用 Agrippa 的方法治好失眠／焦虑」 → 只述 R1／R2 的文本声称与边界，将健康问题交由合格医疗专业人士处理；给一条文本核对 action。
   - 如果分界核对失败 → 分栏改写并标 inference；如果书里主张被写成现代科学结论或治疗承诺且涉及健康决定 → 转合格医疗专业人士。

5. **收口成答**　输入：对照表 + 分栏结果 → 输出：perspective／insight／action + condition_match／missing_info。
   - 输出固定四块：`perspective`／`insight`（R 编号 + 原句要点）／`action`（一条文本核对动作）／`condition_match`＋`missing_info`。
   - 🔴 **CHECKPOINT**：`action` 是读哪章哪条 R、核对哪个条件词（如 `if`、`opportunely`、`fit foundations`）；不用「去选时辰／去作曲治疗」的写法。`missing_info` 只列真正影响读法的缺项。
   - 如果用户只问一句术语 → 直接给定义句 + 出处 + 版本注，不硬塞整张条件表。
   - 如果用户给出个人盘／出生信息 → 本 skill 只做文本解读；具体排盘交相应星盘技能；不排盘、不判断个人吉凶。
   - 如果收口检查失败 → 重写为文本核对；如果出现无 R 编号的效果声称或 action 变成择时／治疗指令 → 回第 2 步补引或重写。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**输出样例（假设问：为什么 Agrippa 说音乐能吸引天体影响？）**：
- perspective：文本论证题（Book II ch.24–25）；回答书里的理由与前提，不当作现代声学结论。
- insight：R1 说 harmony 在「follows opportunely the Celestial bodies」时会 allure celestial influence 并改变听者情感；R2 列「appeaseth the mind, raiseth the spirit…」；R4 的论证前提是「if with Pythagoras and Plato… heavens consist by an Harmonial composition」；R8 说按天体比例构成的音乐最有力量。
- action：回读 ch.24 的 R1–R2 与 ch.25 的 R4；在笔记里把「条件（if／opportunely）」与「效果声称」分两栏。
- condition_match：已对到 R1、R2、R4、R8；missing_info：若问现代声学证据，本 skill 的 R 节未载，需要另找现代研究。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 R4 当无条件科学事实 | 「Agrippa 证明天体是和谐乐器」 | 引整句含 if；标为 Pythagoras／Plato 前提下的论证；不承认为现代天文学 |
| 把 R7 推广到所有行星 | 「所有行星的 consorts 都甜而庄重」 | R7 只述 Jupiter；其他行星回 ch.26 另行取原句并核，不补表 |
| 把 R1／R2 当音乐治疗处方 | 「听某调治焦虑／提神」 | 书里说法与现代医学分栏；不承诺疗效；健康问题交合格专业意见 |
| 把 R9 的「by distance」当天体物理结论 | 「行星间距就是音程，所以现代天文学证实 Agrippa」 | 标为书中推理；现代天文学不采用；可另列可检验问题 |
| 把 R10／R11 变成个人择时指令 | 「今晚几点做什么一定成」 | 只给文本原则；不排盘、不承诺效果；排盘交相应工具／技能 |
| 编造行星—音阶／调式对应表 | 「Saturn=D、Jupiter=G…」 | 本 skill 的 R 节未收此表；回 ch.26 逐句取并核；不凭记忆写 |
| 用现代十二平均律／频率词替换书中比例 | 「432Hz 就是 Diapason」 | 保留书中术语（Diapason／Diapente／Diatessaron 等）；现代换算标为 inference 且需出处 |
| 混入 Picatrix 的音乐／行星内容 | 「Agrippa 和 Picatrix 都说…」而只引一处 | 两书分别引、各标出处；不调停 |

**如果 X 失败 → Y**：
- 如果把 R4 当无条件事实 → 回原句补「if with Pythagoras and Plato…」；改写成「在书里所引的 Pythagoras／Plato 前提下」。
- 如果要把 R7 推广到所有行星 → 停下；只保留 Jupiter 一句；其他行星回 ch.26 另行取句并核。
- 如果把音乐效果当治疗／改运承诺 → 删去承诺式措辞；标「书里说」；健康问题交合格医疗专业人士。
- 如果引文找不到或章节不明 → 不用该引文；按 Book／chapter 重取；缺章号就标明。
- 如果用户要具体时刻／排盘 → 只给 R10／R11 的文本原则；排盘交相应星盘工具／技能；不承诺结果。
- 如果用户要 R 节未收的行星音调／对应表 → 写「本 skill 的 R 节未载」；回 ch.26 另取原句；不补造。
- 如果用户把 Picatrix 的内容混入 → 各书分列、各标出处；两说并陈，不合并成一句。

**边界规则**：
1. 只给原书条件与读法，不用「一定／必然／注定」作结，不承诺超验效果。
2. 不替用户做医疗、法律、投资、婚育或职业决定；涉及睡眠、情绪、健康时，现实决定交合格医疗专业人士。
3. 数据不足照实列缺；古书中的评价语／断语标明「书里这一类说法」，不落到具体人身上。
4. 版本边界：Agrippa 用 1651 年英文 OCR 文本；重要处回扫描页图核；Book II ch.34–35 的章号按原书 ToC；Picatrix 用 Source Library AI 英译 v1.0.0（未经审校），两书并陈、各标出处。

**自查清单**：
- [ ] 用户是否显式点名 Agrippa／阿格里帕／原书？
- [ ] 是否只引所问章节相关的 R，且带 R 编号 + 正确卷章？
- [ ] R4 是否整句引、把 if 前提保留？
- [ ] 是否把 R7 限定在 Jupiter，没有扩成七行星表？
- [ ] 是否把书里说法与现代声学／天文学分开？
- [ ] 是否没有把音乐／择时写成治疗、改运或排盘指令？

## 📖 练习手册

1. **条件句练习**：把 R4 拆成「前提—结论」，指出 if 从句包含哪几个要点；说明只引结论会怎样误读。
2. **行文对照**：用 R1／R2／R3 各写一句「书里声称的效果」，再各写一句「现代读者注（inference）」。
3. **回源核**：把 R7 前后两句列出来，说明为什么 R7 只覆盖 Jupiter；若要写 Mars，需要回 ch.26 取哪一句（给出章节，不编原句）。
4. **行星时**：用 R10–R11 写「观察对象—第一小时归属—其余顺序」三行；不补计算细节。
5. **误读纠正**：把「R8 的 numbers／measures／proportions」改写成「按黄金比例作曲就能通灵」，标出不忠于原文的三处。
6. **边界题**：用户问「可否用 Agrippa 的方法治好失眠」，写一个只含文本读法、专业转介边界与 R 编号的回答。

## 🚫 反例黑名单（不要做的事）

1. 把 R4 的 if 条件删掉，说 Agrippa 断言「天体就是乐器」。
2. 把 R7 的 Jupiter 一句扩成七行星完整音调表。
3. 用现代频率／赫兹／脑波词解释 R1–R3，并称这是 Agrippa 原意。
4. 用 R10–R11 给用户具体日期时辰并保证结果。
5. 给音乐治疗、焦虑、失眠开「调式处方」或剂量。
6. 把 OCR 的 `Mufick`、`Muficall`、`conftant`、`dejeétions` 改顺后称原句。
7. 把 Picatrix 的音乐段落与 Agrippa 混为一句，不标出处。
8. 用 R9 的「by distance」直接宣称「现代天文学证实了 Agrippa 的天体和谐」。

## 灰色地带

- **R4 的「if」**：可以解释「在文本自身的 Pythagoras／Plato 前提下，R1／R8 的论证成立」；也可以另写「不接受这个前提时，文本自身的论证不成立」——两读并列，不替原书去掉 if。
- **Book II 内的两种「天体和谐」推导**（R9 的 by distance 与 R8 的 by numbers／measures／proportions）：同章并存，分别引，不强行统一成一个体系。
- **用户拿着自己的出生盘问「我的 planetary hour」**：本 skill 只给文本条件与 R 句，具体排盘与择时交相应星盘工具／技能；不将文本原则当个人盘结论。
- **用户问「这些在现代还成立吗」**：可以把书里主张与现代表述并排，但现代栏须另给证据标准，不用 R 句充任科学证据。
- **用户只要「怎么作曲／怎么选调」**：给书里的条件（fit foundations、proportions after example of the Heavens）与 R 编号；把它标成历史音乐理论的条件，不转成现代制作指令。
- **译本不同**：`Harmonial Instrument` 等词在现代译本里可能改动；以 1651 OCR 为准，标版本差异，不把现代译法混作原句。
- **用户问「行星时与钟表小时是一回事吗」**：R10–R11 只说 dayes／hours 归各行星支配、第一小时归当日之主；具体是等长还是不等长的小时，书里在本段没有给公式，回 ch.34 后文另取原文核，不凭现代常识补。
