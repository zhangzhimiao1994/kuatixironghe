---
name: occult-agrippa-images
description: 当用户显式请求阿格里帕（Agrippa）西方秘学，并问及「图像、护符与天体美德」——Images/Seals/Characters、黄道与面像、行星图像（土星、木星、太阳等）、图像何时被说成有功效、赋灵（vivified）条款与材料/时刻条件——时使用；依据《Three Books of Occult Philosophy》Book I ch 33 与 Book II ch 22、35–52 的原文，给配方拆读、条件表、证据等级与边界。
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

# Agrippa·图像、护符与天体美德

**来源**：`sources/agrippa-three-books.txt`（Henry Cornelius Agrippa《Three Books of Occult Philosophy》1651 年英译 OCR）｜证据等级：firsthand（R 节原句）/ inference（凡推断均标「推断」）｜速查表与工作纸：[references/occult-agrippa-images.md](references/occult-agrippa-images.md)

## 触发条件

⛔ **硬闸门（先看这条）**：只有用户显式点名「阿格里帕 / Agrippa / Three Books of Occult Philosophy / 西方秘学」，或直接问本 skill 的主题词（Agrippa 图像、Images of the Stars、行星图像、黄道图像/面像、Seals and Characters of Natural things、图像赋灵/天体美德）时才进入；术语问句算显式。泛化词（护符、符咒、招财符、魔法图、封印、能量物品、神秘学、魔法）单独出现不算；其他体系（Picatrix 护符、符箓、塔罗、水晶、能量疗愈）不算。**闸门没过，整行不显示。**

**应该触发**：
- 「请用西方秘学讲讲『Agrippa·图像、护符与天体美德』这条原书条件，先给依据。」
- 「Agrippa 为什么说人工图像也能得到天体美德？在哪一章？」
- 「木星图像 / 太阳图像 / 黄道面像在原书里长什么样、要什么时刻和材料？」
- 「什么是 Seals and Characters of Natural things？和行星表、灵体印是什么关系？」

**不应触发**：
- 「只报生日，帮我排个盘看看。」——未点名 Agrippa 或西方秘学。
- 「帮我设计一个招财护符 / 写一道符箓。」——未点名原书，属泛化或东方符箓。
- 「最近能量低，买什么水晶能开运？」——其他框架。
- 「Agrippa 的灵体等级怎么排？」——主题是灵体，留给 `occult-agrippa-spirits` 的闸门判。

**与相邻主题的分界**：本 skill 管图像/印章/字符的文本与条件拆读。行星方阵的数值与算术属 numbers；图像上写的神圣名号属 divine-names；灵体的等级与名字属 spirits（但 ch 22 的表、ch 16 的灵体印会与本主题交界，交界处只谈图像/条件，名字清单交回 spirits）。混合题拆开答，不把别题结论塞进图像题。

## R：原文锚点

说明：以下 12 条是 `sources/agrippa-three-books.txt` 的连续 OCR 原文（只把换行折叠为空格；长 s 印作 f、断行连字符、页眉噪声与替换符照录），引文后的「— Book … chap. …」是该段所在卷章。中文解释一律放在 I 节，不混入引文。另：凡标 Book II, chap. 22（行星表章）的引文，该章标题在本 OCR 正文里缺章号、书末目录又把章号误作 chap. 25；本 skill 按正文前后章序（ch 21→ch 23）与通行章题定作 Book II, chap. 22。

1. Every thing therefore hath its Character preffed upon it by itsStar for fome peculiar effect, efpecially by that Star which doth principally govern it: — Book I, chap. 33
2. And thefe Chara&ters contain, and retain in them the peculiar na- tures, vertues, and roots of their Stars, and produce the like operations upon other things;on which they are reflected, and ftir up, and help the influencies of their Stars, whether they be Planets,or fixed-Stars, and figures, and Celeftiall fignes,viz. as oft as they fhall be made in a fit matter, and intheir due, and accuftomed times. — Book I, chap. 33
3. Which ancient wife men confidering, fuch as laboured much in the finding out of the occult prcperties of things, did fet down in writing the images of the Stars, their figures, Seals, Marks, Characters, fuch as nature her felf did defcribe by the rayes of the Stars, in thefe infertour bodies, fome in ftones,fome in Plants, and joynts,and knots of boughs, and fome in divers members of Animals. — Book I, chap. 33
4. O great is theexterit, power and efficacy of the Celeftiall bodies, that noc only naturall things, but alfo artificiall when they are rightly expofed to thofe above, do prefently ) fuffer by that moft potent agent, and obtain a wonderfull life, which oftentimes gives them an admirable Celeftiall vertue; — Book II, chap. 35
5. inferior things do obey the Celeftials , and not only fi them, but alfo even their Images ; — Book II, chap. 35
6. Therefore it is faid, that in the firft face of e4ries, afcendeth the image ofa black man, ftanding and doathed ina white garment, girdled about, of a great body, with reddifh eyes, and great ftrength, and like one that is angry; and this image fignifieth and caufeth boldnefs, forti- cude, laftinefs, and (hamelefnefs ; — Book II, chap. 37
7. in the hour of Fupiter, Jnpiter being in his exaltation fortunately afcending,in a clear and white ftone; — Book II, chap. 39
8. They report that this Image rendreth men invincible, and honorable, and helps to bring their bufineffes to. a good end,and to drive away vain drcams; — Book II, chap. 41
9. they made it in.a Balanite {tone or aRubip, at che hour of the Sun, when it in his exaltation fortunately afcendeth ; — Book II, chap. 41
10. that fach images work nothing, unlefs they be fo vivified that either anaturall, or Celeftiall, or Heroicall, or animáfticall, or lemoniacall, or angelicall vertue be ià them, or affiftant to But who can giveafoul to an image, or make a ftone to live, or mettal, or wood, or wax? and who can raife out of ftones children unto &Zirabam ? — Book II, chap. 50
11. Now the true Characters of the heavensis the writing of Auzels, which amongft the Hebrews iscalled the writing ALalachim, by which all chings are defcribed and fignified in the Heaven for every knowing man to read. — Book II, chap. 51
12. For materiall numbers, and figures can do nothing in the myfteries of hid things, bue reprefentatively by formal! numbers, and. figures, as they are governed, and informed by intelligencies, and divine numerations, — Book II, chap. 22

## I：核心解释

1. **「图像」指什么（R3、R1）**：原书里的 Images 有几层——星辰的像（celestial images）、自然物上由星光照出的印/字符（Seals, Marks, Characters）、人按这些像或按自己意图制作的图像（人工 Images）。R3 说古代研究隐秘属性的人把星辰的像、图形、印、记号、characters 写下来，这些本是自然用星芒在石、植物、枝节、动物肢体上「画」出的；R1 说万物都从所支配它的星那里接受一个 Seal/Character，作为那颗星或和谐的记号。人工图像之所以有话题，是因为它被放在这条「天体—自然物—图像」的对应链里，而不是因为它本身是活物。
2. **天体美德如何进入人工物（R4、R5、R2）**：ch 35 开头说天体的效力之大，连人造物只要「rightly expofed」于其上，也会受那最有力的施动者影响，获得一种「wonderfull life」与天体德性（R4）；并引 Ptolemy 说下界之物服从天体，连天体的「Images」也服从（R5）。R2 则给出自然物上 characters 的条件：它们保有星辰的本性、德性与根，能在「fit matter」（合宜材料）与「due, and accuftomed times」（合宜且惯常的时刻）被制成时起作用。R1–R5 是原书的因果/对应论陈述；可核对的是它说了什么、在哪些章、设了哪些条件，不是「做了就一定有效」。
3. **条件链：材料—图形—时刻—暴露—赋灵**：把书里的图像配方拆开，通常有五槽：
   - **时刻**：行星时、行星在其「exaltation」且「fortunately afcending」等（R7、R9 是 Jupiter 与 Sun 的例子）；
   - **材料**：与工作相合的石、金属、蜡等（R7 的 clear white stone；R9 的 Balanite 或 ruby；ch 35 说若能选到合宜材料，效果更强）；
   - **图形**：人、兽、天体或「按心之所欲」的像（ch 37 的面像、ch 38–44 的行星图、ch 50 的意愿像；R6 是白羊第一面像的例子）；
   - **条件/程序**：正确暴露于天体、合适的星座/时刻、可能的铭文与祈请（R4、R2、R7、R9）；
   - **赋灵/生效条款**：R10 是硬条款——「that fach images work nothing, unlefs they be fo vivified…」；书中自问「谁能为图像给一个灵魂？」。
   缺哪一槽就标哪一槽，不替原书补齐。
4. **赋灵（vivification）条款（R10）**：ch 50 末尾说，图像若要起作用，须有自然的、天体的、英雄的、animastic、daimonic 或天使的德性在它们里面或辅助它们；接着反问「谁能为图像给一个灵魂，或使石、木、蜡活起来？谁能从石头中给亚伯拉罕兴起子孙？」后文说只有那「超越天使进程、到达原型本身」的人能作其合作者。**这是原书自己的自限与神学门槛**：图像不是按机械配方必然生效的装置。回答「图像有没有用」时，R10 必须出现，不可只抄前面的应许。
5. **material vs formal（R12）**：行星表章的这句是理解护符/印章的关键——「物质性的数与图形在隐秘之事上什么也做不了，只能表象性地」（representatively），真正治理并赋予它们形式的是 intelligences 与 divine numerations。这与 R10 的赋灵条款互相呼应：原书把效力归给形式/灵性/神圣 numerations，不归给纸、石、墨本身。
6. **Characters/Seals 的来源（R11、R12）**：R11 说真正的天体 Characters 是「the writing of Auzels」（OCR 的 Angels，即通常说的 Malachim），是天上的记号，供有知识的人读取；这与人工按地占图形或按物像相似性画出的 characters（ch 51、52）不是同一权威层级。ch 51 说几何/地占图形可被画成 characters；ch 52 说从物像相似性来的 characters 原文作 images ill dearticulated（大意为「支离的图像」），与原书图示/心之所欲相应。回答「这个印是真的吗」要区分：天上写法、由行星表数推出的印（ch 22）、由地占/象形推演的字符、以及现代人自造的「符」。
7. **行星图像的例子（R6、R7、R8、R9）**：
   - **白羊第一面像（R6）**：黑肤男子、白衣束腰、红眼、力壮似怒；原书说此像「signifieth and causeth」胆量、勇力、放荡、无耻。这是面像（faces）系统的例子（ch 37），不是行星图。
   - **木星图（R7）**：在木星时、木星于其 exaltation 且「fortunately afcending」，取清白石；ch 39 的图形是戴冠者、着藏红花色衣、骑鹰或龙、右手持矛。书里另有在 crystal 等材料上、以不同图形求宗教生活/荣耀/ Fortune 的木星像，应是不同配方，不混成一张。
   - **太阳图（R8、R9）**：ch 41 记载该像使人「invincible, and honorable」、事情得好结局、驱走虚梦、对热病与瘟疫有效；材料是 Balanite 石或 ruby，在太阳时、太阳于 exaltation 且「fortunately afcending」时制作。另有在 diamond、其他图形（王冠、手执镜/盾）的太阳像。原文用「They report」引出效果，引用时保留这层归属。
8. **效果声称的证据等级**：原书用了「signifieth and causeth」「rendreth men invincible」等强势表述，并说它帮助人的事务得到好结局；这些是 1651 年文本对图像功效的声称与转述。可核对的是文字、章号、材料/时刻/图形的对应与赋灵条款；现代实验证据、医疗疗效与超自然效果都不在文本可证范围。健康、疾病与瘟疫类表述只作历史转述，现实决定交回专业意见。
9. **版本与 OCR**：本 skill 只用这份 1651 年英译 OCR；长 s 作 f、断行连字符、页眉页脚混入正文、� 替换符是源文本现状。章号据正文标题与书末章节表；若引现代译本/校勘本，章号或拼写不同时并列两说、各标版本。

## A1：来源应用

先把问题落到「问的是成因、某一张配方、某类图像、字符来源，还是赋灵/是否有用」，再按表拆读：

| 用户题型 | 先取哪条 R | 具体应用动作 | 交付物 |
|---|---|---|---|
| 图像为什么被说有力量 | R1、R2、R3、R4、R5、R11、R12 | 用「天体→自然印→人工图像→形式/赋灵」四段链画图；每段标章 | 成因链 + 原文 + 出处 |
| 读一段具体配方（时刻/材料/图形） | R7、R9、R6、R2 | 填五槽：天体时刻 / 材料 / 图形 / 程序 / 赋灵；缺项照列 | 配方拆读表 + 缺项 |
| 「刻了/戴了有没有用」 | R10、R12、R4 | 先给强表述原文，再给 R10 的 vivified 条款与 R12 的 material/formal 区分 | 两栏：书中声称 / 原书自限 |
| 黄道图、面像、行星图、月宿图 | ch 36–44、ch 46–47；例 R6、R7、R8、R9 | 先定系统（zodiac / faces / planets / mansions / fixed stars），给章号与一例，不把不同系统混在一起 | 类型卡 + 章号 + 例 |
| Seals / Characters 的来源 | R11、R12；ch 51、52 | 区分「天上写法（R11）」「表数推出的印（ch 22）」「地占/象形推演的字符（ch 51–52）」 | 来源对照表 |
| 「照做一个招财/治病/害人护符」 | R10、R12、R8、R9 | 只拆书内配方与条件，标效果为「书中声称」；不把书内毁害类配方落地为针对具体人的操作 | 文本拆读 + 证据等级 + 边界 |

**示例（假设问题：Agrippa 的木星图像要什么条件？）**
- perspective：这是 Book II, chap. 39 的图像配方拆读，不是效果验证。
- insight：R7 给的核心条件是「木星时、木星在 exaltation 且 fortunately afcending、清白石」；ch 39 的图形是戴冠者、着藏红花色衣、骑鹰或龙、右手持矛；同章另有在 crystal 等材料上、图形与所求不同的木星像，应分开。R2 还要求合适材料与合宜时刻；R10 则说图像须被 vivified，否则「work nothing」，R12 说物质图形只表象性地起作用。
- action：按五槽表列出：时刻（R7）、材料（R7/ch 39）、图形（ch 39）、程序条件（R2、ch 35 的 right exposure）、赋灵条款（R10）；把「encreafeth felicity, riches, honor…」写作「ch 39 的书中声称」；缺项（具体出生盘、行星时计算、材料出处）照列。
- condition_match：R7 的时/位/石三条件齐全；missing_info：若用户问某日某时的可行盘，需补时间、地点与行星时盘；若要完整图形，需回查 ch 39 的图版（OCR 文本无图）。

## A2：典型触发场景

1. **成因题**：用户问「人工图像为什么能得到天体美德？」→ 取 R4、R5、R2，再用 R10、R12 补原书自限；说明这是书内因果论。
2. **配方拆读题**：用户贴来一段「在某某时、用某某石、刻某某像」的文字，问是不是 Agrippa 的 → 先定位章（ch 35–44、ch 50–52），用五槽表拆；找不到的句子标「未见于本 OCR 文本」。
3. **图像分类题**：用户问「黄道图像、面像、行星图像、Behenian 恒星图像有什么区别？」→ 分别给 ch 36、ch 37、ch 38–44、ch 46、ch 47 的范围与一例（R6 可作面像例），不把 12 黄道图与 36 面像混为同一套。
4. **赋灵/有效性题**：用户说「Agrippa 说图像能治病/招财，我也做一个」→ 先引 R10 的 vivified 条款与 R12 的 material/formal 区分；疾病类效果只作「ch 41 的书中声称」，现实医疗决定交回专业意见。
5. **字符来源题**：用户问「这个 seal 是不是真的 Agrippa 印？」→ 让他给章号或出处；区分 R11 的天上写法、ch 22 的表数印、ch 51–52 的地占/象形字符；本 OCR 的图版缺失时明说「文本有名称/说明，图样需查原书图版」。
6. **混合题**：用户问「行星方阵上的数字和印章怎么一起用？」→ 数字与方阵算术部分交回 numbers；本 skill 只拆图像/印章/赋灵条件；灵体名字交回 spirits 或 divine-names。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入；命中的显式词 |
| 2 定位题型与系统 | 问题 | 题型（成因/配方/分类/字符/赋灵/实操请求）+ 所属系统与章 |
| 3 取原文 | 题型 | 1–4 条 R 编号 + 章号；缺的只给章号线索 |
| 4 五槽拆读 | R 原文 + 章内说明 | 时刻 / 材料 / 图形 / 程序 / 赋灵 五槽表；效果声称单列 |
| 5 赋灵与证据分级 | R10、R12、R4、R8 | 书中声称 / 原书自限 / 现代证据状态 三栏 |
| 6 收口 | 以上全部 | perspective / insight / action + condition_match / missing_info |

1. **过闸门**　输入：用户原话 → 输出：是否进入 + 命中的显式词。
   - 确认用户显式点名阿格里帕/Agrippa/Three Books of Occult Philosophy/西方秘学，或直接问本主题词；确认问题落在图像、印章、字符、天体美德或赋灵条款。
   🔴 **CHECKPOINT**：只有「护符、符咒、招财、能量、封印、魔法图」这类泛化词吗？是 → 本 skill 整行不显示。
   **如果泛化词单独出现 → 不激活，不输出任何「按阿格里帕」的图像答复。**

2. **定题型与系统**　输入：用户问题 → 输出：题型六类归属 + 所属图像系统与章号（速查见 [references/occult-agrippa-images.md](references/occult-agrippa-images.md) §A）。
   - 归入六类之一；再定系统：自然印/字符（Book I ch 33）、黄道图（ch 36）、面像（ch 37）、行星图（ch 38–44）、意愿像（ch 50）、天体字符（ch 51）、象形字符（ch 52）、行星表的印（ch 22）。若用户的目标是具体现实中的招财、治病、报复等，把任务限定为「拆读原书条件与声称」，并标明不落地为个人操作。
   🔴 **CHECKPOINT**：用户问的是哪一套系统？是否把 12 黄道图、36 面像、行星图、恒星图混在一起？
   **如果用户要求针对具体人制作毁害/控制类图像 → 只作文本拆读，说明原书确有此类记载但不给对象化操作；可给「原书章节 + 条件表 + 证据等级」。**

3. **取原文**　输入：题型与系统 → 输出：1–4 条 R1–R12 编号 + 卷章（对照 [references/occult-agrippa-images.md](references/occult-agrippa-images.md) §B）。
   - 按题型选 1–4 条 R；具体图的完整图形/材料若 R 未收，只给章号与该章的叙述，并标「R 节未收」。效果词句照 R 的「They report / signifieth and causeth」保留归属，不合成为「Agrippa proved」。
   🔴 **CHECKPOINT**：引文是否逐字来自 R 节？章号是否与 R 条一致？图样是否声称来自本 OCR 文本（文本无图版，图样须标「需图版」）？
   **如果某句或某图在本 OCR 中查不到 → 标「未见于本 OCR 文本」，给可核章号，不按记忆补图、补句、补章号。**

4. **五槽拆读**　输入：已选 R 原文 + 章内说明 → 输出：五槽拆读表 + 单列效果声称（填写入 [references/occult-agrippa-images.md](references/occult-agrippa-images.md) §C1）。
   - 把配方写成五栏表（时刻/材料/图形/程序/赋灵），每格填「有（R#/章）」或「缺（书中未给/本 OCR 未载）」；效果声称另起一栏，写成「ch X 记载的声称」。R6 的效果词（boldness、fortitude、lasciviousness、shamelessness）与 R8 的 invincible、驱虚梦、对热病/瘟疫有效，都只放「声称」栏。
   🔴 **CHECKPOINT**：有没有把「声称」写进「条件」栏或「已证」栏？有没有把不同章的 Jupiter/Sun 配方混成一张？
   **如果五槽中有缺槽 → 照实列缺，不凭现代魔法书补材料、时刻或图形；缺槽正是回答的一部分。**

5. **赋灵与证据分级**　输入：五槽表 + R10/R12/R4/R8 → 输出：「书中声称 / 原书自限 / 现代证据状态」三栏。
   - 任何「有没有用」的问题都必须先给 R10（vivified 条款）与 R12（material/formal 区分），再给 R4/R5 的强表述；最后写证据等级：文本可核（字句/章号/条件对照）、算术可核（若涉及方阵数）、效果未证（超自然/医疗/现实结果）。疾病、瘟疫、热病类内容标为 ch 41 文本声称，现代医疗决定交回合格专业人士。
   🛑 **CHECKPOINT**：回答里是否出现「一定有效/科学证明/保证发财治病」？是否漏了 R10 或 R12？
   **如果回答开始承诺效果或给医疗处方 → 改成「书中声称 + 原书自限 + 证据未证」三栏，现实健康问题另给专业求助路径。**

6. **收口**　输入：五槽表 + 三栏证据分级 → 输出：perspective / insight / action + condition_match / missing_info。
   - 按 output_schema 输出——**perspective** 一句说明题型与卷章；**insight** 2–4 条带（R#，卷章）；**action** 1–3 个可核对动作（查章、补齐五槽缺项、核对图版/版本）；**condition_match** 写哪条条件对上；**missing_info** 写缺哪槽或哪一版图样。最后过自查清单。
   🔴 **CHECKPOINT**：是否只用了 R 节与标注章号？是否给了书内效果声称当现实结论？是否把文本拆读写成了个人实操承诺？
   **如果收口处出现「照此做就能…」或把历史声称当现代事实 → 删去，改成「按书中条件，…；赋灵条款为…；现实效果未证；缺项为…」。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把「They report」当定论 | 「Agrippa 证实太阳图能治瘟疫」 | 效果只放「书中声称」栏；保留 They report/signifieth 的归属 |
| 漏掉赋灵条款 | 只引 R4、R8 的应许，不提 R10 | 任何图像有效性回答都补 R10 的「work nothing, unlefs… vivified」条款与 R12 的 material/formal 区分 |
| 把物质图形当自动因 | 「数字、刻痕、墨本身有能量」 | 回 R12：物质数与图形只 representatively；治理它们的是 intelligences 与 divine numerations |
| 把不同系统混成一张配方 | 把黄道面像的图形套进行星图，或把 ch 39 两个 Jupiter 配方合一张 | 先用第 2 步定系统；一图一表，各标章 |
| 用现代魔法/能量学补缺槽 | 书中没写材料，就补「水晶/精油/月光」 | 缺槽照列；现代补充一律标「非原书」或不用 |
| 把图像/印章当医疗或发财保证 | 「戴了必发财、必治热病」 | 效果标为历史声称；医疗与财务决定交回专业意见，不给保证 |
| 伪制图样/字符 | 声称「这就是 Agrippa 的原图」而无图版根据 | 本 OCR 无图版时只给章号与文字描述，标「图样需查原书图版」 |
| 把个人化毁害操作当答案 | 给某人做「使其受苦/受害」的图像步骤 | 只做原书文本拆读与条件分析，不给对象化操作 |
| OCR 拼写/章号乱标 | 把 f 改成 s、把 ch 35 写成 Book III | 照录 OCR；章号只写已核的 Book/chapter |

**如果 X 失败 → Y**：
- 如果用户用一句话要求「给个有效护符配方」→ 先问是文本拆读还是现实制作；现实制作超出本 skill 的文本范围，只给原书章节、五槽表与自限条款。
- 如果引文/图样对不上本 OCR → 标「未见于本 OCR 文本」，只给章号与需要回查的图版，不补造。
- 如果用户把效果声称当作事实 → 用 R10 与 R12 拉回：书中自己设了赋灵/形式条件，效果未证。
- 如果用户把不同章配方混在一起 → 用系统/章号拆开，分别列五槽，不合成为一张。
- 如果涉及疾病、瘟疫、身心危机 → 只转述书中声称并标历史语域；现实医疗与安全支持优先。
- 如果用户要求针对具体人的伤害/控制 → 只做文本拆读，列原书条件与证据等级，不给对象化操作。

**边界规则**：
1. 只给原书文本条件、配方拆读、算术/字句可核部分；不承诺图像、印章、护符的效果，不作「一定/必然/科学证明」的断言。
2. 不把书内配方包装成个人实操或商业产品；涉及医疗、心理、财务、法律与人身安全时，现实的专业意见优先于文本。
3. 缺数据照实列缺；不补图样、材料、时刻、章号、引文或原书没有的字符。
4. 历史文本的毁害/控制类记载只作学术拆读，不给针对具体对象的操作方案。

**自查清单**：
- [ ] 是否显式点名了 Agrippa/西方秘学或本主题词？
- [ ] 是否先定了系统（自然印/黄道/面像/行星/意愿像/字符/表印）与章号？
- [ ] 五槽表是否每格都标了「有（R#/章）」或「缺」？
- [ ] 是否把效果声称与原书自限（R10、R12）分栏？
- [ ] 是否避免把书内声称写成现实结论或医疗/财务保证？
- [ ] 是否按 output_schema 给出 perspective/insight/action 与 condition_match/missing_info？

## 📖 练习手册

1. 不看 I 节，画出「天体美德→自然印→人工图像→赋灵/形式」的成因链，每段写一条 R 依据。
2. 用五槽表拆读 R7 的 Jupiter 条件：时刻、材料、图形、程序、赋灵各写「有/缺」，并说明 ch 39 的图形为什么不在 R7 里。
3. 用 R10 与 R12 写一段纠偏，回应「Agrippa 的太阳图已被证明能治瘟疫」。
4. 区分 R11 的「天上写法」、ch 22 的「表数印」、ch 51–52 的「地占/象形字符」：各写一句来源与权威层级。
5. 用户要求「给我做一个招财且报复情敌的图」：写出你的第一步响应（应含闸门、系统定位、文本拆读范围与不落地为对象化操作）。

**参考要点**：1 → R3/R1 → R4/R5 → R2 → R10/R12；2 → 时刻：木星时、exaltation、fortunately ascending（R7）；材料：clear white stone（R7）；图形：见 ch 39，不在 R7；程序：right exposure/fit matter（R2、R4）；赋灵：R10；3 → 「They report」是书中声称，R10 要求 vivified，R12 说物质图形只表象性，现代医疗不由此成立；4 → R11 为天上写法，ch 22 由行星表数推出，ch 51–52 由地占/象形推演；5 → 闸门过（Agrippa 主题），但只做文本拆读：列原书条件、效果声称与缺项，不给对象化伤害操作。

## 🚫 反例黑名单（不要做的事）

1. 把 R4、R8 的强表述摘出来当「已证事实」，跳过 R10 的 vivified 条款。
2. 把 R12 的 material numbers/figures 说成「数字和图形本身有能量」。
3. 把 ch 39 的两个 Jupiter 图像混成一个，或把行星图的图形套进黄道面像（R6）。
4. 为缺失的材料/时刻/图形补上现代魔法书的做法，还称是 Agrippa。
5. 本 OCR 无图版却声称给出「原图」，或把 OCR 的字符噪声当原字符。
6. 把太阳图/木星图说成能保证治病、发财、避险；健康与财务决定交给专业意见。
7. 把针对具体人的毁害/控制类图像做成操作步骤或「仪式服务」。
8. 把 R11 的「Angels 的写法」与任何现代自造 seal 混为一谈，或给自造 seal 编来源。

## 灰色地带

- **两类图像**：ch 35–44 的图像多按天体图像/面像制作；ch 50 又说另一种图像不按天体图形，只按「worker 心之所欲」的形状。两类在同一部书里都出现；回答时要标明是哪一类，不合成一类。
- **赋灵的门槛**：R10 先反问「谁能为图像给一个灵魂？」，后文又说到达原型、与神合作者能行一切（ch 50 末）；这是原书的张力，保留反问与后文，不把赋灵简化成一条机械操作。
- **同一行星的多套配方**：Jupiter 有白石、crystal 等不同材料与不同图形，用途也不同；Sun 有 Balanite/ruby 与 diamond、不同图形（R7、R9 与 ch 39、ch 41 的其余段落）。各配方独立，不合并成一个「标准版」。
- **Characters 的权威层级**：R11 的天上写法、ch 22 的表数印、ch 51–52 的地占/象形字符，来源与权威不同；原书没有给它们同一等级，回答时分明。
- **历史声称 vs 现代证据**：书内效果词很强（invincible、驱瘟疫、带来荣耀），但可核的只有文字、章号和条件；现代疗效与超自然效果未证。两者并排写，不互相冒充。
- **OCR 与图版**：本 OCR 只有文字，缺图版；字符/图形的精确形状需回查原书页图或其他版本。拼写差异照录，不用现代写法回填 R。
