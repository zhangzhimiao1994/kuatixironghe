---
name: occult-agrippa-spirits
description: 当用户显式请求阿格里帕（Agrippa）西方秘学，并问及「灵体等级与召请」——Intelligences/Spirits/Angels 的三类分法、行星智性与行星灵体、善恶灵体的等级与名字、守护灵/Genius、三维持者、灵体印与召请的条件——时使用；依据《Three Books of Occult Philosophy》Book II chap. 22 与 Book III ch 16–32 的原文，给分级表、异名对照、条件与边界。
input_schema:
  required: [user_message]
  optional: [question, spirit_or_planet, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·灵体等级与召请

**来源**：`sources/agrippa-three-books.txt`（Henry Cornelius Agrippa《Three Books of Occult Philosophy》1651 年英译 OCR）｜证据等级：firsthand（R 节原句）/ inference（凡推断均标「推断」）｜速查表与工作纸：[references/occult-agrippa-spirits.md](references/occult-agrippa-spirits.md)

## 触发条件

⛔ **硬闸门（先看这条）**：只有用户显式点名「阿格里帕 / Agrippa / Three Books of Occult Philosophy / 西方秘学」，或直接问本 skill 的主题词（Agrippa 灵体等级、Of Intelligences and Spirits、行星智性/行星灵体、灵体名单与灵体印、三维持者、Agrippa 的召请条件）时才进入；术语问句算显式。泛化词（天使、魔鬼、灵体、通灵、附身、显灵、保护灵、神秘学、魔法）单独出现不算；其他体系（塔罗天使、天使数字、天使疗法、基督教天使论、通灵会）不算。**闸门没过，整行不显示。**

**应该触发**：
- 「请用西方秘学讲讲『Agrippa·灵体等级与召请』这条原书条件，先给依据。」
- 「阿格里帕把 Intelligences、Spirits、Angels 分成几类？各管什么？」
- 「Book III ch 24 里土星之上的天使叫什么？为什么同一章有两个名单？」
- 「Agrippa 的 Genius / 三维持者 / 行星智性名单怎么读？」

**不应触发**：
- 「只报生日，帮我排个盘看看。」——未点名 Agrippa 或西方秘学，属其他体系。
- 「天使数字 111 有什么含义？」「守护天使祈祷文帮我写一段。」——未点名原书，属泛化/其他框架。
- 「我最近总觉得被灵体骚扰，帮我判断是哪一种。」——现实困扰不是文本分类题；本 skill 不激活为诊断。
- 「Agrippa 的行星方阵怎么算？」——主题是数论，交给 `occult-agrippa-numbers` 的闸门判。

**与相邻主题的分界**：本 skill 管灵体的定义、层级、名字、职分、善恶分类、守护灵与「原书怎样说召请的条件」。行星数字方阵属 numbers；图像与印章的具体制作属 images；神名与言语力量属 divine-names。遇到「从方阵画灵体印」这类混合题，只答层级、名字与原书条件，印的制作条件归 images。

## R：原文锚点

说明：以下 12 条是 `sources/agrippa-three-books.txt` 的连续 OCR 原文（只把换行折叠为空格；长 s 印作 f、断行连字符、页眉噪声与替换符照录），引文后的「— Book … chap. …」是该段所在卷章。中文解释一律放在 I 节，不混入引文。另：凡标 Book II, chap. 22（行星表章）的引文，该章标题在本 OCR 正文里缺章号、书末目录又把章号误作 chap. 25；本 skill 按正文前后章序（ch 21→ch 23）与通行章题定作 Book II, chap. 22。

1. AnTntelligence is an intelligible füb- ftance, free fromall grofs and putrifying mafs of a body, im- mortall, infenfible, affifting all, having Influence over all; and the nature of all intelligencies, fpirits:and Angels is the fame. — Book III, chap. 16
2. But of thefe ac- cording to the tradition of the Magicians, there are three kinds, the firft of which they-call faperceleftiall, and minds altogether feparated from a body, and as it were intellectuall - fpheres; worfhipping the one only God, — Book III, chap. 16
3. Thefe are only about God, and rule not the bodies of the world, neither are they fitted for the govern- ment of inferior things.but infufe the light received- fromi God unto the inferior orders,and diftribute every ones daty to all of them; — Book III, chap. 16
4. The Celeftiall intelligences do next follow thefe in the fecond order, which they call worldly Angels;viz. being appointed befides the Divine wor(hip forthe fpheres of the — Book III, chap. 16
5. therefore they have eftablithed twelve Princes of the Angels, which rule the twelve figns of the Zodiack, and thirty fix which may rule the fo many De- cans,and feventy two, which may tule the fo many Dinaries of heaven, and the tongues of men and che Nations, arid. four which may rule the triplicities and Elements, and fcven go- vernors of the whole world, according to the feven planets, and they have given to all of them names, and feals, which they call Characters, and ufed them in théir invocations, 1n- cantations,and carvings, defcribing them in the inftruments of their operations, images, plates; glaffes, rings papers, wax _lightsand fuch like; — Book III, chap. 16
6. Over this are of Divine names fet {uch names as fill up the num- bers with an Intelligency to-what is good, witlra fpirit to what isbad; and out of the fame numbers is drawn the feal, or Character of Satwrn, and of the fpirits thereof, — Book II, chap. 22
7. M Any and divers are the names of good fpirits, and bad : but their proper, and true names, as thofe of the Stars, are known to God alone, who only numbers the multitude of Stars, and calls them all by their names, whereof none can beknown by.us but by divine revelation, and very few are expreffed tous in the facred.writ, — Book III, chap. 24
8. So we recieve from many of the ancient Fathers of the He. brews the names of Angels fet over the planets, and figns ; over Saturn Zaphiel : over fupiter Zadkiel : over Mars Ca maels over the Sun Raphael : over Venus Haniel ; over Mer- cury Michael: over the MoonGabriel. — Book III, chap. 24
9. Now there are fome that do afcribe chem to che. Starsyby names fomewhat differing, faying, that. over Saturn is fet an intelligence called Oriphiel; over Jupiter Zachariel; over Mars Zamael ; over the Sun Michael; over Venus Anael.; over Mercury Raphael ; over the Moon Gabriel. — Book III, chap. 24
10. Here ate fome of the School of the Theologians , who. diftribure the evill fpirits into nine degrees,as contrary CO the nine orders of the Angels; — Book III, chap. 18
11. But thefe ,.and. füch like Symbolical! orattons and hymnes, becaufe they are fignes of Divine vertues, fpirirs did fometimes apply themfelves to humane ufes : not as being compelled by any kind of neceffity, but of their own accord, and by a kind of cuftom did, being overcome by the prayers of them that called on them, — Book III, chap. 32
12. man hath a threefold good Demon, as a proper a_skeeper, or preferver, the one whereofis holy, another of the nativity, and the other of profeffion. — Book III, chap. 22

## I：核心解释

1. **总定义（R1）**：原书把 Intelligence 说成「可理解的实体」，无形体、不会腐坏、不死、不可感、扶助万物、对万物有影响；并说 intelligencies、spirits、Angels「本性相同」。所以「灵体」在原书里是同一本体的不同称呼，不是三套彼此独立的物种。ch 16 又提醒：这里说的 Angels，指按其词义「知、懂、智慧」而言的灵，不是通常所称的魔鬼。
2. **三类层级（R2、R3、R4、R5）**：
   - 第一类「faperceleftiall」，是完全脱离形体的心智，只围着上帝（R2、R3），不治理世界形体，把从上帝领受的光传给下级。
   - 第二类「worldly Angels / Celeftiall intelligences」，掌管诸天与星辰（R4）；按所司星球分 Saturnine、Jovial 等；再往下有十二黄道、三十六 decans、七十二 quinaries/语言与民族、四元素三合、七世界统治者等数目（R5）。
   - 第三类（R 未收，见 Book III, chap. 16）：被派来处置下部之物的天使（原文作 Ministers），Origen 称为看不见的权能；原书说他们引导旅程、临战助人、给朋友带来所愿的成败。
   R5 说这些层级都有名字与印（seals/Characters），人在召请、刻写与仪式器具（images, plates, glasses, rings, papers, wax lights）中使用。这三类不是「上中下三界各有一位」，而是同一阶层里的三级职分。
3. **行星层的三套名字账本（R6、R8、R9）**：
   - **Book III, chap. 24 名单 A（R8）**：Saturn Zaphiel；Jupiter Zadkiel；Mars Camael；Sun Raphael；Venus Haniel；Mercury Michael；Moon Gabriel。
   - **Book III, chap. 24 名单 B（R9）**：同一章紧接着说「有人把名字写得略有不同」：Saturn Oriphiel；Jupiter Zachariel；Mars Zamael；Sun Michael；Venus Anael；Mercury Raphael；Moon Gabriel。
   - **Book II, chap. 22 行星表（R6）**：每张数字表之上另列 divine names、一个向善的 Intelligence 与一个向恶的 spirit，并从表数画出该行星及其灵体的 seal。表下所列的 Saturn 一对是 Agiel（Intelligence）与 Zazel（spirit）；这是与「管土星的天使/智性」不同的第三套名字。Jupiter 表下可见 Johphiel 等名；各表名字见该章原表，转写 OCR 时保留原拼写。
   三套名字不可压成一个答案。用户问「土星之上是谁」时，先反问/自问是哪一层、哪一章、哪张表；答案要列出至少两说并标卷章。
4. **行星灵体的权能范围（R5 之后，ch 24 正文）**：ch 24 说每一位都是「great Prince」，在自己的行星、星座、年、月、日、时、元素与方位上有权力，每人又统辖许多军团；恶灵中也有四位「Kings」分掌四方。这是原书对权能范围的描述，不是本 skill 对现实灵界的确认。
5. **真假名字与来源（R7）**：原书说善灵与恶灵的名字很多，但「proper, and true names」如星辰之名，只有上帝知道，人所得极少、靠启示（R7）；其余名字多从职分、作为而来。ch 24 后面列有 28 个月宿天使、四方天使、四元素天使等；这些名单属于同一章的叙述，不同名单之间不强行统一。
6. **恶灵的九阶（R10）**：原书把「恶灵分九阶、与九阶天使相反」的讲法归给「fome of the School of the Theologians」（R10），不是把它当作无争议定论。Book III, chap. 18 列出的九类是：伪神、说谎之灵、不义的器皿、复仇之灵、迷惑者、空中权能、复仇女神/狂乱之灵、控告者、试探者与诱骗者；每一人身边有一位「evill Genius」，其君为 Mammon（按该章所述）。引用时保留「某一派神学家」的归属。
7. **人的三重守护与善恶伴随（R12 + ch 20、21、22）**：R12 说人有一位「threefold good Demon」——圣洁的（归给理性灵魂，来自上帝，不来自星辰）、生辰的（来自出生星象）、职业的（随职业而变；职业与本性相合时生活更安顺）。ch 20 又说每个人同时分得一位善灵与一位恶灵，二者都寻求与人的灵结合；善灵使人转向光明，恶灵引人转向恶。ch 21 说可从自身本性的倾向与自幼未被污染的直觉辨认自己的 Genii。**这三层是「守护灵」问题的原书骨架。**
8. **「召请」的条件与自限（R11 + ch 31、32）**：R11 说象征性的言辞与颂歌之所以有时被灵体接受，是因为它们是神圣德性的记号；灵体并非被任何必然性强逼，而是「of their own accord」、因祈请而俯就。ch 32 更直接：善灵「by no bonds」被召，只可用神圣之事恳求；恶灵则是靠善灵的帮助与神圣名号等胜过。ch 31 说灵体无形，人给它们的名字与 character 是从它们的名字/作为借来的标记，这些符号不足以强逼它们，只像人向上接近的阶梯。故原书的「召请」是有条件的宗教性祈求，不是「用名字下命令」的技术。
9. **证据等级**：以上都是 1651 年文本的 angelology/demonology 与宗教实践叙述。可核对的是原文、章号、名字表、层级数目；现实中的灵体存在、召请成败、附身诊断都超出文本可核范围。本 skill 只做文本解读与条件分析，不替用户认定「身边是哪种灵」，也不把书里的召请程序包装成效果保证。

## A1：来源应用

先把问题落到「问的是哪一层、哪套名单、哪种说法」，再取原文：

| 用户题型 | 先取哪条 R | 具体应用动作 | 交付物 |
|---|---|---|---|
| 定义与三类层级 | R1、R2、R3、R4、R5；第三类见 ch 16 | 画三层卡片：第一类只向上帝、第二类管天体、第三类办下部之事；每层标职分与章号 | 层级表 + 原文 + 出处 |
| 「谁管某行星」/名字 | R8 与 R9 同时取；行星表取 R6 | 查清问的是「管行星的天使/智性」还是「行星表上的 Intelligence/spirit」；同一章两名单并列；不合并 | 异名对照表 + 各说卷章 |
| 守护灵 / Genius | R12；补 ch 20、21、22 的叙述 | 分圣洁、生辰、职业三层；再补「每人另有恶灵伴随」的 ch 20 说法 | 三层表 + 条件 + 出处 |
| 恶灵九阶 | R10 + ch 18 九类清单 | 把「某一派神学家的分法」放在前面，列九类，不作无争议定论 | 九阶清单 + 归属说明 |
| 召请条件、能否强迫 | R11；补 ch 31、32 | 列条件：非强迫、自愿、祈请、神圣记号、宗教净化；标明这是原书说法 | 条件表 + 证据等级 |
| 用户说「我被某种灵缠上」 | 不取占文断语 | 只说明「原书有这类叙述」，不诊断、不归类；把现实安全与支持放在前头 | 文本说明 + 现实求助路径 |

**示例（假设问题：Agrippa 说土星之上的天使是谁？）**
- perspective：这是名字题，但原书对「土星之上」有三套不同账本，先分清层级再答。
- insight：① Book III, chap. 24 第一份名单：Zaphiel；② 同章第二份名单：Oriphiel（原文自称有人把星辰的名字写得略有不同）；③ Book II, chap. 22 的土星表另列 Agiel 为 Intelligence、Zazel 为 spirit，是从表数画印时的名字。三者层级/用途不同，原书没有把它们合成一位。
- action：把三说并列写出，标各自卷章；问清用户要的是「管土星的天使」还是「土星表的智性/灵体」；若用户只要「一个名字」，说明原书本身给的是多套名单，可先选一套并注明选择。
- condition_match：R8、R9 同章双名单对得上；missing_info：缺「用户所指层级（天使/智性/表上灵体）」。

## A2：典型触发场景

1. **层级题**：用户问「Intelligences、Angels、spirits 是三类吗？」→ 取 R1 说本性相同，再取 R2–R5 说职分三层；把「本体相同、职分分层」作为一句点题。
2. **名单题**：用户问「行星智性的名单」→ 先给 ch 24 名单 A（R8），再给同章名单 B（R9）并说明原书自称有别；补 ch 22 的行星表名字（R6），标清三种来源。
3. **守护灵题**：用户问「Agrippa 的 Genius 是什么？」→ 取 R12 讲三重 good Demon，补 ch 20 的善恶各一、ch 21 的辨识法；不把它直接等同于现代「守护天使」。
4. **恶灵等级题**：用户问「九阶恶灵是哪九种？」→ 取 R10 的归属句，再列 ch 18 九类；说明这是「某一派神学家」的分法，不是 Agrippa 独有的定论。
5. **召请条件题**：用户问「Agrippa 的召请是不是用名字强迫灵体？」→ 取 R11 的「not as being compelled by any kind of neceffity, but of their own accord」；补 ch 31/32 的「不以符号强逼」「善灵以祈请，恶灵靠善灵与神名」；写成「原书的召请观」。
6. **误读纠偏题**：用户引用网上的「Agrippa 召唤咒语模板」→ 对照 R 节与章号，指出哪些词句在本书找不到；把能核的部分标章号，核不到的标「未见于本 OCR 文本」，不补造原文。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入；命中的显式词 |
| 2 定题型与层级 | 问题 | 题型（层级/名字/守护灵/恶灵/召请条件/现实求助）+ 所需卷章 |
| 3 取原文 | 题型 | 1–4 条 R 编号 + 卷章；缺的只给章号线索 |
| 4 建层级或异名表 | R 原文 + 章内名单 | 三层表/三套名字表/九阶表，逐项标归属 |
| 5 写召请条件与自限 | R11 + ch 31、32 | 条件清单 + 「非强迫、非承诺」句 |
| 6 收口 | 以上全部 | perspective / insight / action + condition_match / missing_info |

1. **过闸门**　输入：用户原话 → 输出：是否进入 + 命中的显式词。
   - 确认用户显式点名阿格里帕/Agrippa/Three Books of Occult Philosophy/西方秘学，或直接问本主题词；确认问题落在灵体层级、名单、守护灵、善恶分类或召请条件。
   🔴 **CHECKPOINT**：只有「天使、魔鬼、灵体、通灵、附身、保护灵」这些泛化词吗？是 → 本 skill 整行不显示。
   **如果泛化词单独出现 → 不激活，不输出任何「按阿格里帕」的灵体答复。**

2. **定题型与层级**　输入：用户问题 → 输出：题型六类归属 + 所需卷章（速查见 [references/occult-agrippa-spirits.md](references/occult-agrippa-spirits.md) §A1–§A2）。
   - 把问题归入六类之一；特别先问「问的是天使/智性层，还是行星表上的 Intelligence/spirit，还是人的 Genius」。若用户描述现实中的被骚扰、附身、恐惧或危险，只作文本说明并把现实支持放在前头，不进入灵体分类诊断。
   🛑 **CHECKPOINT**：是否把不同层级的名字混为一谈？是否在给用户「诊断身边的灵」？
   **如果用户描述现实危机或身心安全风险 → 优先引导联系当地紧急支持、医生或可信任的人，文本只作补充；不给灵体归类结论。**

3. **取原文**　输入：题型与层级 → 输出：1–4 条 R1–R12 编号 + 卷章（对照 [references/occult-agrippa-spirits.md](references/occult-agrippa-spirits.md) §B）。
   - 按题型从 R 节选 1–4 条；名字题必须同时检查 R8 与 R9（同章两名单）以及 R6（行星表）；R 节没有的（第三类职分、九阶细目、28 月宿天使等）只给章号线索与该章所述，逐项标明「R 节未收」。不补造名字、词源或章号。
   🔴 **CHECKPOINT**：引文逐字来自 R 节吗？名字拼写是否照 OCR（如 Zaphiel / Oriphiel / Agiel / Zazel）？章号是否写清 Book III / Book II？
   **如果某个名字在 R 节与所查章里都对不上 → 标「未见于本 OCR 文本或本章」，不按记忆补一个「更正确」的名字。**

4. **建表**　输入：已选 R 原文 + 章内名单 → 输出：三层表/三套名字表/九阶表（填写入 [references/occult-agrippa-spirits.md](references/occult-agrippa-spirits.md) §C1）。
   - 层级题画「本体—三类—职分」表（R1–R5 + ch 16 第三类）；名字题画「ch 24 名单 A / ch 24 名单 B / ch 22 行星表」三栏并写「原书自称有别」；恶灵题写九类并把 R10 的「某一派神学家」归属放句首；守护灵题分圣洁/生辰/职业三层（R12）并补 ch 20 的善恶伴随。表内每个断言都带（R#，卷章）或（卷章，R 未收）。
   🔴 **CHECKPOINT**：表里有没有把不同名单悄悄统一成一个名字？有没有把「某一派神学家」写成「Agrippa 确定如此」？
   **如果两说冲突 → 并列两说、各自标章，不替原书调停；如要给唯一答案，只答「原书在此处给的是多套名单」。**

5. **写召请条件与自限**　输入：R11 + ch 31、32 文本 → 输出：召请条件清单 + 「非强迫、非承诺」声明。
   - 照 R11 与 ch 31、32 写四句：①灵体非被必然性强逼，而是自愿俯就；②善灵以神圣之事与祈请被求得；③人给灵体的名字与 character 是从其名字/作为借来的标记，不足以强逼；④恶灵靠善灵与神圣名号等胜过。把这些写成「原书的条件与叙述」，不作可执行仪式模板，不承诺任何感应、对话或效果。
   🔴 **CHECKPOINT**：是否把「召请条件」写成了操作步骤或效果保证？是否暗示用户照做会有结果？
   **如果用户要求一套保证成功的召请操作 → 只给原书章号与本 skill 的条件摘要；把「操作步骤」标为 ch 33 的历史叙述，不包装成可执行方案，不承诺结果。**

6. **收口**　输入：层级/名字表 + 召请条件与自限 → 输出：perspective / insight / action + condition_match / missing_info。
   - 按 output_schema 输出——**perspective** 一句说明题型与卷章；**insight** 2–4 条带（R#，卷章）；**action** 1–3 个可核对动作（查 R8/R9 双名单、补 ch 22 表、核对章号）；**condition_match** 写对上的是哪条条件；**missing_info** 写缺哪一层/哪一套名单/哪些章。最后过自查清单。
   🔴 **CHECKPOINT**：是否只用了 R 节与标注章号？是否给了现实灵体存在的确认、附身诊断、具体应期或效果保证？
   **如果收口处出现「他身边就是某灵」「照此必能召到」或诊断式断言 → 删去，改成「按书中层级，…；现实判断未证；缺项为…」。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 三套名字压成一个 | 说「土星之上是 Zaphiel」而不提 Oriphiel 与行星表的 Agiel/Zazel | 取 R8、R9 与 R6；先分「天阶层/行星表 Intelligence 与 spirit 层」，三说并列 |
| 把 intelligences/spirits/angels 说成三种不同本体 | 造「天使＞智性＞灵体」的物种链 | 回 R1：本性相同；R2–R5 分的是职分与层级 |
| 把「九阶恶灵」当成定论 | 「Agrippa 确证恶灵有九阶，对应九阶天使」 | 回 R10 的「fome of the School of the Theologians」归属；九类清单标 ch 18 |
| 把名字/符印当作强迫灵体的工具 | 「念对名字就能命令它」 | 回 R11 与 ch 31、32：自愿俯就、非必然性；符号是人的标记 |
| 把现代天使学/通灵学混入 | 套天使数字、 ascended masters、塔罗天使 | 只讲本 OCR 文本的层级与名单；其他系统另标，不合成一句 |
| 把文本当作现实诊断 | 「你身边的是某某灵，因为…」 | 现实求助优先；本 skill 只做文本说明，不做灵体诊断 |
| 编造词源/名字/章号 | 给名字编希伯来语词源，或写不存在的 chapter | 只给原书列出的名字与职分；词源从缺，章号只写 R 条与已核章 |
| OCR 名字拼写悄悄规范化 | 把 Zaphiel 改成 Tzaphkiel 还称原句 | 照录 OCR 拼写；现代常见拼法另用「今译/异拼」标注，二者分开 |

**如果 X 失败 → Y**：
- 如果用户只要「一个名字」而原书有多套 → 先说明多套，再按用户指定的层级选一套并标卷章；不造「最正确」的裁决。
- 如果用户把不同章的名字混在一起 → 用三栏表拆开，分别标明 ch 24 名单 A、ch 24 名单 B、ch 22 行星表。
- 如果用户要求证明灵体存在或召请有效 → 只给原书的条件与叙述，标为历史文本；存在性与效果不作确认。
- 如果用户描述现实中的灵异恐惧或附身感 → 现实安全与专业支持优先；只补充原书的文本说法，不诊断。
- 如果引文或名字在本 OCR 里查不到 → 标「未见于本文本」，只给已核章号与可查段落，不补造。
- 如果问题超出本主题（方阵、护符制作、神名音译）→ 标出主题边界与对应章，不硬答。

**边界规则**：
1. 只给原书层级、名字、条件与读法；不确认现实灵体存在，不承诺召请、对话、感应或治疗效果，不作「必定/注定」断言。
2. 现实中的被骚扰感、附身恐惧、身心危机与人身安全风险优先于文本分析；优先引导联系当地紧急支持、医疗或可信任的人，文本只作补充。
3. 缺数据照实列缺；不补名字、词源、章号、引文或原书没有的仪式。
4. 本 skill 做历史文本解读；原书的仪式叙述只作摘要与条件分析，不包装成可执行的成功保证。

**自查清单**：
- [ ] 是否显式点名了 Agrippa/西方秘学或本主题词？
- [ ] 是否先分了本体相同与职分三层（R1–R5）？
- [ ] 名字题是否列了 ch 24 的两份名单与 ch 22 的行星表，并各标卷章？
- [ ] 是否把九阶恶灵归给「某一派神学家」而不是写成定论？
- [ ] 召请条件是否保留了「非强迫、自愿、祈求」与不保证？
- [ ] 现实求助/安全场景是否优先处理，没有做灵体诊断？
- [ ] 是否按 output_schema 给出 perspective/insight/action 与 condition_match/missing_info？

## 📖 练习手册

1. 不看 I 节，画出「本体—三类—职分」三层表，并为每层写一条 R 依据（第三类可写 ch 16 的叙述并标 R 未收）。
2. 写出 Book III, chap. 24 的两套行星名单，并说明 Book II, chap. 22 的行星表名字为什么不可直接填入同一栏；举 Saturn 的 Agiel/Zazel 为例。
3. 用 R11 与 ch 31、32 写四句「原书怎样看召请的条件」，每句都要标出处，并指出哪一句最直接否定了「名字强迫论」。
4. 列出 Book III, chap. 18 的九类恶灵；说明为什么回答时要先写「fome of the School of the Theologians」。
5. 用户说「我总感觉有东西跟着我，Agrippa 说我身边是哪一阶灵体？」写出你的第一步响应（应含现实支持优先、文本范围与缺项）。

**参考要点**：1 → 本体相同（R1），三类为 supercelestial（R2、R3）、celestial intelligences（R4、R5）、ministering（ch 16）；2 → 名单 A 与名单 B 同章并列，ch 22 是另一套「表上 Intelligence/spirit」；3 → 自愿俯就（R11）、善灵以神圣之事求得（ch 32）、符号不足以强逼（ch 31）、恶灵靠善灵与神名胜过（ch 32）；4 → R10 的归属句；5 → 不做灵体诊断，先照顾现实安全与支持，文本只作补充。

## 🚫 反例黑名单（不要做的事）

1. 把 ch 24 的两套名单与 ch 22 行星表的三套名字合成一位「土星大天使」。
2. 把 R1 的「本性相同」读成「天使、智性、灵体三种等级＝三种物种」。
3. 把九阶恶灵写成 Agrippa 的确定教义，去掉「某一派神学家」的归属。
4. 用「念对名字就能强迫灵体」解释 R11，或忽略 ch 31 的「符号不足以强逼」。
5. 把现代天使数字、通灵会、 ascended masters、塔罗天使学混入原书层级。
6. 对用户的现实灵异恐惧、附身感或身心危机做灵体诊断，或暗示「照书召请就能解决」。
7. 给书里没有的词源、名字拼法、章号或咒语原文，冒充原书。
8. 把 OCR 的 Zaphiel/Oriphiel/Agiel 等拼写按现代常见写法统一后仍称原句。

## 灰色地带

- **同章异名**：Book III, chap. 24 自己就给两套行星名单并说「fome that do afcribe ... names fomewhat differing」；Book II, chap. 22 又给行星表的 Intelligence/spirit 名字。三套并列、各标章；不判哪套「真」。
- **两套九阶**：Book III, chap. 17 述 Dionysius 式的九阶天使，chap. 18 又把恶灵分九阶、与九阶天使相反，且把后者归给「某一派神学家」；两套关系在原书里就是并置的，不替它合成一个体系。
- **Genius 的多层**：ch 20 说每人有善灵与恶灵各一；ch 21 说从本性辨认自己的 Genius；ch 22 说有三重 good Demon。并排写清，避免把「Genius」只译成现代「守护天使」。
- **名字与职分**：R7 说真名只有上帝知道，其它名字多从职分/作为而来；ch 31 又说人给灵体的名字与 character 是借来的标记。名字的权威性在原书内部就是有限定的。
- **历史叙述 vs 现实判断**：原书的层级与召请条件是 1651 年文本的宗教宇宙论；可核对的是文字、章号、名单；现实中的灵体存在、附身与召请效果未证。两类可以并排说，不互相冒充。
- **OCR 拼写**：Zaphiel / Oriphiel / Zamael / Agiel / Zazel 等均照 OCR；现代拼法（如 Tzaphkiel）只作「今译/异拼」注，不用现代拼法回写 R。
