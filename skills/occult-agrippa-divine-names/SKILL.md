---
name: occult-agrippa-divine-names
description: 当用户显式请求阿格里帕（Agrippa）西方秘学，并问及「神圣名号与言语的力量」——一神多名、十主名/ten Sefirot、四字神名 Tetragrammaton、七十二字母名 Schemhamphores、行星表上的 divine names、名与言的德性及其使用条件——时使用；依据《Three Books of Occult Philosophy》Book II ch 22、69–70 与 Book III ch 10–12、25 的原文，给名号层次、出处、条件与边界。
input_schema:
  required: [user_message]
  optional: [question, name_or_ledger, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·神圣名号与言语的力量

**来源**：`sources/agrippa-three-books.txt`（Henry Cornelius Agrippa《Three Books of Occult Philosophy》1651 年英译 OCR）｜证据等级：firsthand（R 节原句）/ inference（凡推断均标「推断」）｜速查表与工作纸：[references/occult-agrippa-divine-names.md](references/occult-agrippa-divine-names.md)

## 触发条件

⛔ **硬闸门（先看这条）**：只有用户显式点名「阿格里帕 / Agrippa / Three Books of Occult Philosophy / 西方秘学」，或直接问本 skill 的主题词（Agrippa divine names、Agrippa 神圣名号、十主名/ten names、四字神名 Tetragrammaton、七十二字母名 Schemhamphores、行星表上的 divine names、Agrippa 的言语力量）时才进入；术语问句算显式。泛化词（神名、上帝的名字、祈祷、真言、咒语、言灵、加持、神秘学、魔法）单独出现不算；其他体系（现代卡巴拉、Reiki、佛教真言、道家讳字、肯定语）不算。**闸门没过，整行不显示。**

**应该触发**：
- 「请用西方秘学讲讲『Agrippa·神圣名号与言语的力量』这条原书条件，先给依据。」
- 「Agrippa 为什么说神只有一个本质却有十个主名 / 72 个名字？」
- 「《Three Books of Occult Philosophy》里 Tetragrammaton 是什么？Schemhamphores 怎么来的？」
- 「Agrippa 说言语和名称有力量，条件是什么？」

**不应触发**：
- 「只报生日，帮我排个盘看看。」——未点名 Agrippa 或西方秘学。
- 「用希伯来字母算我的名字数值 / 卡巴拉生命树怎么修行？」——其他体系或现代卡巴拉，没有点名原书。
- 「帮我写一段肯定语 / 真言 / 祝福语。」——其他框架的文本创作。
- 「Agrippa 的灵体等级怎么排？」——主题是灵体名单，交给 `occult-agrippa-spirits`。

**与相邻主题的分界**：本 skill 管「神名、名的层次、名与言的效力条件、言语/名称文本」。行星表的数字与方阵算术属 numbers；图像与护符的制作条件属 images（行星表上的 divine names 是交界：名字归本 skill，表的数值归 numbers，印章制作归 images）；灵体名单与召请条件属 spirits。混合题拆开答。

## R：原文锚点

说明：以下 12 条是 `sources/agrippa-three-books.txt` 的连续 OCR 原文（只把换行折叠为空格；长 s 印作 f、断行连字符、页眉噪声与替换符照录），引文后的「— Book … chap. …」是该段所在卷章。中文解释一律放在 I 节，不混入引文。另：凡标 Book II, chap. 22（行星表章）的引文，该章标题在本 OCR 正文里缺章号、书末目录又把章号误作 chap. 25；本 skill 按正文前后章序（ch 21→ch 23）与通行章题定作 Book II, chap. 22。

1. OD himfelf though he be only one in Effence, yet hath diverfe names, which expound not his diverfe Efences or. Dieties, but certain proprieties flowing from him , — Book III, chap. 11
2. Whereas there ts but one God and one power, yet he is named by diverfe names. — Book III, chap. 10
3. from acertain text of E-codws,derive feventy two names,both ofthe Angels and of God, which they call the name of feven- ty two letters, and Schembamphores, that is, the expofitory; — Book III, chap. 11
4. the true name of God is known neither to men nor to An- gels, but to God alone, — Book III, chap. 11
5. Origen not inferior to^ the famoufe(t Philofophers, doth maintain again{t Cel/us, that there doch ly hid wonderfull vertue in certain Divine names , and in the book of Fadges the Lord faith, my name which is Pele N?3, fignifieth with us, a workerof miracles; or caufing wonders; — Book III, chap. 11
6. who have ears purged by faith, and by moft pure converfation and invocation ofthe divine names are made the habitation of God,and capable of chefe divine influences; — Book III, chap. 11
7. who- foever therefore ufeth rightly thefe wordsor names of God with that purity of mind, inthat manner and order, as they were delivered, (hall both. obtain and. do.many wonderfull things, as we read.of Adedea. — Book III, chap. 11
8. proper names of things are very neceffary in Magicall operations, almoft all men teftifie : — Book II, chap. 70
9. But when both fignifications meet in any voice or name, which are put upon them by the faid harmony or men, then that name is witha double vertue,v;z. naturall, and arbitrary, made moft. efficati- ous to act, as oft as it hall be uttered in due place, and time, and feriovfly with an intenfion exercifed upon the matter rightly difpofed, and that can naturally be acted upon by it. — Book II, chap. 70
10. Words therefore are the fitteft medium betwixt the fpeaker and the hearer,carrying with them nor on- ly the conception of the mind, buc alfo the vertue of the fpeaker with a certain efficacy unto the hearers, — Book II, chap. 69
11. T-Bere are alfo otler facred names of good, and evil Spi- rits deputed to each offices, of much greater efficacy chen -the former, whichthe Hebrew Mecubals draw forth out of facred wtit, according to that art which they teach concer- ning them ; as alfo certain names of God are drawn forth out of certain places: — Book III, chap. 25
12. moft high Creator and firft caufe,although he ruleth and difpofeth all things, yet diftribureth the care of ex- ecutionto diverfe Minifters, both good, and bad, — Book III, chap. 12

## I：核心解释

1. **一神多名，但只有一个本质（R1、R2）**：R1 说上帝在本质（Essence）上只有一个，却有多个名字；这些名字并不表示多个本质或神格，而是从他流出的某些「proprieties」——他借此如经管道般把恩惠与恩赐分给受造物。R2 更简：只有一个上帝、一个权能，却用多个名字称呼。所以「神名很多」在原书里不是多神论，而是「一本质—多属性/多作为」的语言结构。回答时先把这条摆出来，免得把 10 个、72 个名字误读成 10 个或 72 个神。同一结构的另一面见 R12（Book III, chap. 12）：至高造物者虽然治理万物，却把执行分给不同的善、恶使者，神名的影响也经这些中间层级下传到下界。
2. **名号不是一张平表，而是几套不同层级的账本**：
   - **十主名 / 十 numerations（Book III, chap. 10）**：ch 10 说神圣的「emanations」被希伯来人称为 numerations，有十 Sefiroth，并配十个最神圣的名字；R 节未逐条抄十名，回答时标 ch 10，不凭记忆开列。
   - **七十二字母名 / Schembamphores（R3、R11）**：R3 说希伯来 Mecubals 从《出埃及记》某段经文推出 72 个名字，兼指天使与上帝，称为「feventy two letters」的名字与 Schembamphores（意为 expofitory，即 expository）。ch 25 说，另有按各职务分配、从经文抽出的善/恶灵名字，效力比前述名字更大；同章还说从《出埃及记》三节经文抽出 72 个三音节的天使名，各带上帝的大名，并配 Ziruph 表与字母置换表。
   - **四字神名 / Tetragrammaton（R4 及其上下文）**：ch 11 说真名只有上帝知道（R4），又特别把 Tetragrammaton 称为圣名，指造物者的本质（substance），没有别的存在与之同分；它与「从作为借来的名字」不同。**本 OCR 没有给出可恢复的读音/元音点**，回答发音问题时要明说这点。
   - **从圣经按方法抽出的名字（R11、ch 11）**：notarikon（取首字母/末字母）、gematria（等数换名）、temurah（字母置换）等被 ch 11 用来从经文抽名；这些方法依赖希伯来字母，而本 OCR 的希伯来字形多已损坏，**不足以据此给出精确的数值或拼写**。
   - **行星表上的 divine names（Book II, chap. 22）**：每张行星方阵的表上另列 divine names，配一个向善的 Intelligence 与一个向恶的 spirit；名字按表数「填满数字」。它们与 ch 24 的「管行星的天使名」、ch 25 的「职能天使名」不是同一账本。
   - **天使/灵体的名（ch 24、25；R11）**：多从职务、作为、经文抽出；与本 skill 的「神名」主题相邻，但名单与召请条件归 spirits。
   同一个问题若只问「Agrippa 的神名有几个」，答案是「看哪套账本」：十主名、72 字母名、Tetragrammaton、行星表名与天使名各属不同层级；不要加总成一个数。
3. **名与言为什么被说有力量（R5、R8、R9、R10）**：
   - R5 引 Origen 说某些 divine names 中有隐藏的德性，并以「Pele」意为「行奇事者」为例；这是「名实相应」的语文-神学论证。
   - R10 说言语是言者与听者之间最合适的媒介，带着言者的概念，也带着言者的一种效能（virtue）到听者那里。
   - R8 说事物的 proper names 在魔法操作中「very neceffary」；ch 70 进一步说名字是事物的「raycs」（OCR 拼写，即 rays），保存所指事物的本质/力量，如「living Images」。
   - R9 给出条件化的机制：当「天体和谐所加」与「人所加」两种 signification 在同一个声音/名字里相遇时，这个名字有双重德性（natural 与 arbitrary），在**合宜的地点、时间、郑重而带意图地诵出，并且作用于被正确安排、自然上能受其作用的事项**时，最为有效。
   - R9 的「when both…」「as oft as…」是条件句；R10 的「言语携带言者效能」也是原书的传播论，不是现代语用学结论。
4. **「用名」的条件（R6、R7、R9 + ch 11、12）**：原书并未把神名写成自动生效的按钮。R6 说：要有「ears purged by faith」、最纯的言行与对 divine names 的 invocation，人才成为上帝的居所、能承受这些神圣影响。R7 说：凡按所交付的方式与次序、以纯净的心「ufeth rightly」这些话语/神名的人，会获致并做出许多「wonderfull things」。R9 再补地点、时间、郑重、意图、matter 合宜。ch 11 还说：名字的力不是作为「words」本身，而是来自运行在信者心中的隐秘神圣力量；ch 12 把「在圣灵里、以纯净的心与热切的灵来呼求」列为条件，并说把 Jesus 当作普通人的名字、随便称呼并不等于行奇迹。把这些条件逐条列出，才是原书的使用论。
5. **言语与名称的层次（R8、R10）**：R10 说「词」是传达概念与言者效能的媒介；ch 69 还区分内在 word（心中的概念）与 uttered word（带声音、口腔与舌的言词）。R8 说 proper names 在魔法操作中极必要；ch 70 说名字从自然/天体影响而来，与「人以约定强加的名字」不同；R9 说当二者重叠时力量加倍。**不要把「词有力量」直接等同于现代正面肯定语**：原书的「名」绑定事物的本质、天体的和谐、语言与仪式条件。
6. **语言与文字（ch 11 的上下文）**：ch 11 说这些名字的隐秘难判，且「in any other language except the Hebrew」难以被理解与传授；Origen、Zoroaster、Porphyry、Plato 等被引来支持「保留原语言/原字符、不随意翻译或更改」。这是原书的立场；回答时标明它是文本观点，不是对所有语言有效性的经验结论。本 OCR 的希伯来字多已乱码（例如 R5 的「Pele N?3」），**精确拼写、元音与数值需回查希伯来原字/校勘本，不从 OCR 噪声反推**。
7. **证据等级**：以上是 1651 年文本的神学-语言-仪式论述。可核对的是：原文、章号、名号的层级、条件清单、语言立场；未证的是：诵名能行奇迹、名字本身的超自然效力、按某方法算出「正确」数值或发音。健康、危机、财务等现实决定不按文本下判。
8. **版本与 OCR**：本 skill 只用这份 1651 年英译 OCR；长 s 作 f、断行连字符、页眉噪声与 � 替换符照录。章号据正文标题与书末章节表；希伯来字、数字与星名在 OCR 中多有损坏，凡不确定的只标「OCR 此处不可辨/需校勘本」，不补造。

## A1：来源应用

先把问题落到「问的是哪一套名号、哪一条条件、还是发音/拼写/数值」，再按表取原文：

| 用户题型 | 先取哪条 R | 具体应用动作 | 交付物 |
|---|---|---|---|
| 一神为何多名 | R1、R2 | 解释「本质 vs proprieties/作为」，不把多名读成多神 | 原句 + 中译 + 卷章 |
| 某个名号是什么 | R3、R4、R11；十主名取 ch 10，行星表名取 ch 22 | 先确认是哪一层：十主名 / 72 字母名 / Tetragrammaton / 行星表名 / 天使名；给章号与书内说法，不合并层级 | 名号定位卡 + 章号 |
| 「念名/言语有力量吗」 | R5、R6、R7、R10；条件补 R9 | 列条件：信、净化、按交付的方式与次序、地点/时间、郑重与意图、对象合宜；原文的强表述放「书中声称」栏 | 条件表 + 声称/证据分栏 |
| 某个名的发音/拼写/数值 | R4（真名只有上帝知道）+ ch 11；R11（从经文抽名的方法） | 说明本 OCR 无可恢复的元音/拼写；不反推 gematria；提供需回查的希伯来字形/校勘本清单 | 缺项说明 + 查法 |
| 翻译/用别的语言有效吗 | ch 11 的语言立场；R10（言语如何被理解为媒介） | 把「希伯来原语/原字符」列为原书观点；不当作跨语言经验定律 | 文本立场 + 边界 |
| 「照这个神名做仪式/行奇迹」 | R6、R7、R9；ch 11、12 | 只做条件拆读与历史文本说明；把书内操作留作 ch 11/12 的叙述，不包装为个人效果保证 | 条件结论 + 证据等级 + 边界 |

**示例（假设问题：Tetragrammaton 到底怎么读？）**
- perspective：这是名号—发音题，原书在本 OCR 里给的是神学定位，不是一份可复原的读音表。
- insight：R4（ch 11）说真名只有上帝知道（「but to God alone」），人或天使都不知道；同章把 Tetragrammaton 称为圣名，指造物者的本质，其他名字多从作为而来；ch 11 还主张这些名字应保留原语言与字符、不随意翻译或更改。**本 OCR 没有元音点或可靠音译，不足以据它给出「正确读法」。**
- action：把「读法」拆成三问——（a）原书是否给出读音（本 OCR：没有）；（b）原书对语言/字符的立场（ch 11）；（c）要复原需哪些材料（希伯来原字、带元音点的校勘本、版本校勘）。每一问标已核/缺项。
- condition_match：R4 的「but to God alone」这一句对得上；missing_info：缺可核的希伯来字形、元音点与校勘本。

## A2：典型触发场景

1. **名号结构题**：用户问「Agrippa 的神名是十个还是七十二个？」→ 取 R3（72 名）与 ch 10 的十主名；说明两套并存、层级不同，不加总。
2. **一神多名题**：用户问「多个神名是不是多神论？」→ 取 R1、R2：一名本质，多名是 proprieties/作为；用原句回。
3. **效力条件题**：用户说「Agrippa 说神名能行奇迹，我念就可以吗？」→ 取 R5、R6、R7、R9、R10，逐条列条件；把 R7 的「wonderfull things」标为书中声称；不签效果。
4. **发音/拼写题**：用户拿网上的「Tetragrammaton 正确发音 / 72 名拼写表」来核 → 取 R4 与 ch 11；说明本 OCR 有无字形/音点；对网上表格只核「是否见于本 OCR/与此处同名」，不凭记忆背书。
5. **行星表名题**：用户问「行星方阵上的 divine names 是哪来的？」→ 引 Book II, chap. 22：每张表上的 divine names 按表数填满；表数算术归 numbers，表上的名号归本 skill；不把行星表名与 ch 24 的天使名合一。
6. **语言/翻译题**：用户问「把神名译成中文还灵吗？」→ ch 11 的希伯来原语立场 + ch 11 对翻译的警告；标为原书观点；同时说明本 OCR 损坏，精确字形比较缺依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入；命中的显式词 |
| 2 定名号层级与题型 | 问题 | 题型（一神多名/十名/72名/Tetragrammaton/行星表名/言语条件/发音拼写）+ 卷章 |
| 3 取原文 | 题型 | 1–4 条 R 编号 + 卷章；R 未收的只给章号线索 |
| 4 建名号定位表 | R 原文 + 章内说明 | 名称 / 来源 / 层级 / 书内机制 / 条件 / 证据状态 |
| 5 拆条件与语言边界 | R6、R7、R9、R10 + ch 11、12 | 条件清单 + 「书中声称/未证」分栏 + 语言立场 |
| 6 收口 | 以上全部 | perspective / insight / action + condition_match / missing_info |

1. **过闸门**　输入：用户原话 → 输出：是否进入 + 命中的显式词。
   - 确认用户显式点名阿格里帕/Agrippa/Three Books of Occult Philosophy/西方秘学，或直接问本主题词；确认问题落在神名层级、名的来源、言与名的效力条件、发音/拼写/翻译之一。
   🔴 **CHECKPOINT**：只有「神名、祈祷、真言、咒语、肯定语、能量」这类泛化词吗？是 → 本 skill 整行不显示。
   **如果泛化词单独出现 → 不激活，不输出任何「按阿格里帕」的神名答复。**

2. **定名号层级与题型**　输入：用户问题 → 输出：所属名号账本与题型归属（速查见 [references/occult-agrippa-divine-names.md](references/occult-agrippa-divine-names.md) §A）。
   - 先问「你说的是哪一套」：十主名/ten numerations（ch 10）、72 字母名/Schembamphores（ch 11、25）、Tetragrammaton（ch 11）、由经文抽出的名字（ch 11、25）、行星表上的 divine names（Book II ch 22）、天使/灵体名（ch 24、25，归 spirits）。再定题型：定义、来源、发音/拼写、效力条件、翻译、实操请求。
   🔴 **CHECKPOINT**：是否把不同层级的名字当成同一张名单？是否把天使名当成神名？是否把现代卡巴拉的名称直接回填给 1651 年文本？
   **如果用户把多套名单混在一起 → 先画层级表拆开；各套名字各标章号，不作合并。**

3. **取原文**　输入：名号层级与题型 → 输出：1–4 条 R1–R12 编号 + 卷章（对照 [references/occult-agrippa-divine-names.md](references/occult-agrippa-divine-names.md) §B）。
   - 按题型选 1–4 条 R；R 未收的（十主名逐条、行星表名、ch 11 的抽名法细节、ch 25 的 72 名表）只给章号与该章的实际说明，并标「R 节未收」。不补造英文句、不补造希伯来拼写、不补造数值。书内出现的希伯来 OCR 乱码（如 R5 的「Pele N?3」）照录并标「OCR 此处不可辨」。
   🔴 **CHECKPOINT**：引文是否逐字来自 R 节？章号是否与 R 条一致？有没有把 OCR 乱码当成正确的希伯来文或数字？
   **如果某个名字/数值在本 OCR 里读不清 → 标「不可辨/需校勘本」，给可核章号与查法，不猜补。**

4. **建名号定位表**　输入：已选 R 原文 + 章内说明 → 输出：名号定位与条件核对表（填写入 [references/occult-agrippa-divine-names.md](references/occult-agrippa-divine-names.md) §C1）。
   - 每套名字列一行：名称 → 来源（经文/章号）→ 层级（神名/天使名/行星表名/言语）→ 书内机制（从作为、从经文方法、按表数填满）→ 条件 → 证据状态 → R#。至少区分：十主名、72 字母名、Tetragrammaton、行星表名、天使名。把 R3 的「Schembamphores」与 ch 25 的「72 名由三节经文抽出、各带 God 的大名」接上；把 R4 的「真名只有上帝知道」与 ch 11 的「Tetragrammaton 指本质」并排写，标出张力。
   🔴 **CHECKPOINT**：表里有没有把「十」「72」「四字」「行星表上的名」混成一栏？有没有把「真名只有上帝知道」抹掉？
   **如果两说在同一章里张力未解 → 两说并列、各标章；如要给结论，只说「原书在此处并存两说」，不替它调停。**

5. **拆条件与语言边界**　输入：R6/R7/R9/R10 + ch 11–12 条件 → 输出：条件清单 + 「书中声称/原书条件/未证」三栏 + 语言立场。
   - 把 R6、R7、R9 的条件拆成清单：信（ears purged by faith）、言行纯净、按所交付的方式与次序、合宜的地点/时间、郑重与意图、对象与 matter 合宜；再把 R10 的「言语携带言者效能」与 ch 11 的「力量来自运行在信者心中的神圣力量，不来自词本身」并排。语言问题按 ch 11 的立场标为「原书观点」：保留原语/原字符；本 OCR 希伯来字形损坏处标缺。最后分三栏：书中声称（R5、R7 的「wonderfull things」）、原书条件（R6、R7、R9）、证据未证（现代效力/超自然结果）。
   🛑 **CHECKPOINT**：是否把「念对名字就行」写成原书立场？是否漏了 R6、R7、R9 的条件或 ch 11 的「不来自词本身」？
   **如果用户要求「念哪一句/用哪个名就能保证成功」→ 改成「书中把效力归给神圣力量与使用条件；具体操作见 ch 11/12 的文本，本 skill 不给效果保证」。**

6. **收口**　输入：定位表 + 条件与语言边界 → 输出：perspective / insight / action + condition_match / missing_info。
   - 按 output_schema 输出——**perspective** 一句说明题型与卷章；**insight** 2–4 条带（R#，卷章）；**action** 1–3 个可核对动作（查章、核希伯来字形/校勘本、列缺项）；**condition_match** 写对上哪条条件；**missing_info** 写缺哪一层/哪一种字形/哪一版。最后过自查清单。
   🔴 **CHECKPOINT**：是否只用了 R 节与标注章号？是否给了具体发音/拼写/数值却无 OCR 依据？是否给了效果保证或把书内声称当事实？
   **如果收口处出现「照着念必然…」或把 OCR 噪声写成希伯来原文 → 删去，改成「按书中条件，…；本 OCR 无该字形/读音；现实效果未证」。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把多套名单合成一张平表 | 「Agrippa 有 10 个神名，加上 72 个，共 82 个」 | 按 ch 10、ch 11、ch 25、Book II ch 22 分层列开；说明各套层级与计数不可相加 |
| 把一神多名读成多神 | 「十个名字就是十位神」 | 回 R1、R2：一本质，多名是 proprieties/作为，不是多个神格 |
| 把「神名有力量」当自动按钮 | 「念对名字就一定行奇迹」 | 回 R6、R7、R9：信、纯净、方式次序、时地、意图、matter 条件；书中声称与未证分栏 |
| 漏掉「真名只有上帝知道」 | 给 Tetragrammaton 一个「正确读音」并称来自 Agrippa | 回 R4 与 ch 11；本 OCR 无元音/可靠音译；给缺项与查法 |
| 把天使名当神名 | 把 72 天使名或行星表灵体名与上帝的名混为一谈 | 按 ch 24、25 与 Book II ch 22 分层；神名/天使名/表上 Intelligence、spirit 分别标 |
| 从 OCR 乱码反推希伯来文/数值 | 把「Pele N?3」当准确拼写，或算 gematria 得数值 | 标「OCR 此处不可辨」；gematria/notarikon 只描述方法，具体数值需希伯来校勘本另核 |
| 把「希伯来语才有效」说成跨语言定律 | 「中文翻译一定没用」 | 标为 ch 11 的原书立场；与 OCR 限制分开，不上升为经验结论 |
| 把 ch 11 的「名字不来自词本身」删掉 | 只引 R7 的「wonderfull things」当机械公式 | 回 ch 11 上下文：力量来自运行在信者心中的神圣力量；条件与归属一起引 |
| 混入现代卡巴拉/肯定语/Reiki | 用现代术语替换 Agrippa 的神名论 | 分层标「原书」与「用户框架」；不合成一套 |
| 章号/书名错配 | 把 Book III ch 11 写成 Book II ch 11 | 以 R 条尾与正文标题为准；R 未收的只标已核章号 |

**如果 X 失败 → Y**：
- 如果用户要一个「完整神名清单」→ 先说明这涉及多套层级，给层级表与各套章号；不把不同来源合成一张「权威总表」。
- 如果用户要精确发音/拼写 → 标本 OCR 的缺项，给需回查的希伯来原字/校勘本；不凭 OCR 噪声或记忆补一个读法。
- 如果用户把强表述当事实 → 用 R6、R7、R9 与 ch 11 的「不来自词本身」拉回条件与证据等级。
- 如果用户要求保证成功的祈念/仪式 → 只给原书条件与章号，把「操作」留在 ch 11/12 的叙述层面，不签效果。
- 如果用户把现代卡巴拉、肯定语、真言混入 → 分层标「原书」与「用户框架」，不合成一套。
- 如果文本/字形有冲突 → 两说并列、各标版本与章号，不替原书调停。

**边界规则**：
1. 只给原书的名号层级、来源、条件与文本读法；不作「一定/必然/科学证明」的断言，不承诺诵名、仪式或神名的超自然效果。
2. 不把 1651 年文本的希伯来/神学立场当作对现代语言或宗教的普遍裁决；涉及真实宗教实践时尊重其语境，不替用户做信仰或医疗、财务决定。
3. 缺数据照实列缺；不补造英文引文、希伯来拼写、元音、数值、章号或原书没有的名字。
4. 健康、危机与现实重大决定优先交给合格的现实支持与专业意见；文本只作历史解读。

**自查清单**：
- [ ] 是否显式点名了 Agrippa/西方秘学或本主题词？
- [ ] 是否先分了十主名 / 72 名 / Tetragrammaton / 行星表名 / 天使名的层级？
- [ ] 是否保留 R1、R2 的「一本质多属性」，没读成多神？
- [ ] 是否保留 R4 的「真名只有上帝知道」与 ch 11 的希伯来语立场？
- [ ] 是否把 R5、R7 的强表述与原书条件、未证证据分栏？
- [ ] 是否没有从 OCR 乱码反推希伯来拼写/数值？
- [ ] 是否按 output_schema 给出 perspective/insight/action 与 condition_match/missing_info？

## 📖 练习手册

1. 不看 I 节，用 R1、R2 写一段话，解释「一神多名」为什么不等于多神。
2. 做一张名号定位表，至少五行：十主名、72 字母名、Tetragrammaton、行星表 divine names、天使名；每行写来源章号与层级。
3. 从 R6、R7、R9 与 ch 11、12 列出五条「用名」的条件，并指出哪一条最直接否定了「名字自动生效」。
4. 用 R4 与 ch 11 解释：为什么本 OCR 不足以给 Tetragrammaton 一个「正确读法」？还缺什么材料？
5. 把「Agrippa 说念神名就行奇迹」改写成带条件、带归属、带证据等级的版本。
6. 若用户把现代卡巴拉的生命树应用与 Agrippa 的十 numerations 混在一起，写出你的第一步分层响应。

**参考要点**：1 → 本质一个，多名是 proprieties/作为，不是多个神格；2 → 十主名 ch 10、72 名 R3 与 ch 25、Tetragrammaton R4/ch 11、行星表名 Book II ch 22、天使名 ch 24/25；3 → 信、纯净、方式次序、时地、郑重意图、matter；ch 11 的「不来自词本身」与 ch 12 的「在圣灵里、纯净的心、热切的灵」最直接否定自动论；4 → 真名只有上帝知道，OCR 无元音/可靠字形，需希伯来原字与校勘本；5 → 「按书中条件，…；书中声称，未证」；6 → 先并排列出两套框架，各标来源，不合成。

## 🚫 反例黑名单（不要做的事）

1. 把十主名、72 字母名、Tetragrammaton、行星表名、天使名合成一张「Agrippa 神名总表」。
2. 把一神多名解释成多神，或把「名字」说成可操控上帝的技术。
3. 忽略 R4 的「真名只有上帝知道」，给 Tetragrammaton 编一个「正确读音」并称来自原书。
4. 从 OCR 乱码反推希伯来拼写、元音点或 gematria 数值，还标成原书数据。
5. 只引 R5、R7 的「wonderfull things」，删去 R6、R7、R9 的条件与 ch 11 的「不来自词本身」。
6. 把 ch 11 的希伯来语立场说成跨语言的经验定律，或反过来把它抹掉只说「心诚则灵」。
7. 把现代卡巴拉、肯定语、Reiki、道家讳字与 Agrippa 的神名论混成一套。
8. 把书内神名/仪式的效果写成现实保证，或替用户做信仰、医疗、财务决定。

## 灰色地带

- **计数与层级**：ch 10 有十 numerations/十主名；ch 11 说 Dionysius 数出 45 个上帝与基督的名，希伯来 Mecubals 从经文得 72 名；ch 25 再述 72 名与 Ziruph 表。这些数字各有其对象与来源，层级不同，不可相加；遇到「到底几个」先问是哪一套账本。
- **真名不可知 vs 名字被启示**：R4 说真名只有上帝知道；同一章又说许多名从作为而来、有些由启示或经文抽出。可解为「本质的真名」与「显现/作为的名字」之别；这是解释，若文本张力未解，就并列并说明。
- **希伯来语立场**：ch 11 说这些名字在别的语言中难以理解与传授，并引古人主张保留原语/原字符；这是原书的神学-语言立场。它与「任何语言都可指称神」的现代观点之间有张力，回答时各标立场，不替一方裁决。
- **OCR 的希伯来字**：R5 的「Pele N?3」、ch 11 与 ch 25 的希伯来字串在 OCR 里多已损坏；字形、数值与逐字对应的抽取（notarikon/gematria/temurah）需回查校勘本。本 skill 只描述方法与章号，不给「精确值」。
- **行星表名 vs 天使名**：Book II ch 22 的 divine names 与 ch 24/25 的天使名都出现在「行星/天使」语境里，但来源与用途不同（表数填名 vs 从经文/职务抽名）；并列、不混合。
- **历史声称 vs 现代证据**：书中说神名能行奇迹、能作信者的居所；可核的是文本、层级与条件，现实效力未证。两类并排写，不互相冒充。
