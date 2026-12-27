---
name: occult-agrippa-occult-virtues
description: 当用户显式点名「Agrippa／阿格里帕／Three Books of Occult Philosophy」并问及自然事物的隐藏力量、occult virtues／occult qualities（隐秘属性是什么、从哪来、如何传给草药石头动物与词句、为何强弱不一、为何失灵、人如何得知）时使用；按 Book I ch.10–16、34 逐条给英文原句与卷章，区分书里说法与现代事实，不承诺超验效果、不替用户做决定。
input_schema:
  required: [user_message]
  optional: [question, target_object_or_chapter, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·自然事物的隐藏力量

**来源**：`sources/agrippa-three-books.txt`（1651 年英文 OCR 版《Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-occult-virtues.md](references/occult-agrippa-occult-virtues.md)｜关联：`skills/occult-agrippa-magic-foundations/SKILL.md`、`skills/occult-hub/SKILL.md`

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Agrippa、阿格里帕、Three Books of Occult Philosophy、De occulta philosophia、occult virtues／occult qualities、自然事物的隐藏力量」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学、能量、显化）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 「Agrippa 说 occult virtues 不是元素性质，那它从哪里来？请引 Book I 原文和章号。」
- 「为什么同一种草药有的强有的弱？Book I ch.11／ch.14 怎么解释？」
- 「磁石吸铁在 Agrippa 那里算元素性质还是 occult virtue？」
- 「'learned by Divine Oracles only' 这句在 Book I 哪一章？前后文条件是什么？」
- 术语核对：「Agrippa 的 occult quality 和 occult virtue 是不是一回事？」

**不应触发**：
- 只出现「魔法、占星、神秘学、能量、显化」等泛化词，没有点名 Agrippa 或原书 → 不激活本 skill。
- 问八字、六壬、奇门、紫微、风水、塔罗、现代占星盘 → 转对应技能，不借 Agrippa 作答。
- 要现实施法、护符制作、择时开运、草药剂量或疗效承诺 → 本 skill 只做文本解读；按现实诉求分流。
- 只报生日／时间地点、没有问及原书文本 → 不激活；本 skill 不排盘。

## R：原文锚点

1. "And they are called occult qualities, becaufe their Caufes lie hid,and mansintellec cannot in any way reach, and find them out."（《Three Books of Occult Philosophy》 · Book I, ch. 10 · Of the occult Vertues of things）
2. "Now thefe Vertues do not errin their actings, but by accident, viz. by reafon of the impurity, or inequality of the matter"（《Three Books of Occult Philosophy》 · Book I, ch. 11 · How Occult Vertues are infused into the severall kinds of things）
3. "for all Celeftial influencies may be hindred by the indifpofition,and infufficiency of che matter"（《Three Books of Occult Philosophy》 · Book I, ch. 11 · How Occult Vertues are infused into the severall kinds of things）
4. "The Form therefore, and Vertue of things comes firft from the Idea’s, then from the ruling, and governing. Intelli- gencies, then from the afpedts of the Heavens difpofing, and laítly from the tempers of the Elements difpofed;"（《Three Books of Occult Philosophy》 · Book I, ch. 13 · Whence the Occult Vertues of things proceed）
5. "And every vertue of Hearbs,Stones; Metals, Animals, Words and Speeches, and all things that are of God; is placed there."（《Three Books of Occult Philosophy》 · Book I, ch. 13 · Whence the Occult Vertues of things proceed）
6. "And the reafons of thefe operations can by no rationall difcourfe; no Magick, or occult,or profound Science whatfoever be found out, or underftood, but are to be learn- ed, and inquired into by Divine Oracles only."（《Three Books of Occult Philosophy》 · Book I, ch. 13 · Whence the Occult Vertues of things proceed）
7. "For asthe powers of our foul are communicated to the members of che body by the fptrit,fo alfo the Vertue of the Soul of the World is diffufed through all things by che quinteflence"（《Three Books of Occult Philosophy》 · Book I, ch. 14 · Of the Spirit of the World）
8. "By this fpirit therefore every occult property is convey- ed into Hearbs, Stones, Metals, and Animals, through the Sun, Moon, Planets, and through Stars higher then the Planets"（《Three Books of Occult Philosophy》 · Book I, ch. 14 · Of the Spirit of the World）
9. "thefe things, in which this fpirit is lefs drowned in abody,and lefs checked by matter, do more powerfully, and perfectly act, and alfo more readily generate their like : for in it are all generative,& feminary Vertues."（《Three Books of Occult Philosophy》 · Book I, ch. 14 · Of the Spirit of the World）
10. "the occult properties in things are not from the nature of the Elements; but infufed from above, hid from our fenfes , and fearce at laft known by our reafon, which indeed come from the Life, and the Spirit of the World, through the rayes of the Stars: and can no otherwife but by-experience, and conjeGture be enquired into by us."（《Three Books of Occult Philosophy》 · Book I, ch. 15 · How we must find out, and examine the Vertues of things by way of similitude）
11. "fo great is the power of naturall things, that they not only work upon all things that are neer them, by their Vertue, but alfo befides this, they infufe into them a like power, through which by the fame Vertue they alfo work upon orher things, as we fee in the Loadítone"（《Three Books of Occult Philosophy》 · Book I, ch. 16 · How the operations of severall Vertues pass from one thing into another）
12. "So thou fhalt draw afingular gift fromthe Sun through the beams thereof, being feafonably received to- gether, and through the fpirit of the world."（《Three Books of Occult Philosophy》 · Book I, ch. 34 · How by Naturall things, and their vertues we may draw forth, and attract the influences, and vertues of Celestiall bodies）
— 核验：以上 12 条英文引文均已按「空白折叠、忽略大小写」与仓库 `tools/verify_citations.py` 的拉丁字母数字归一法核为 `sources/agrippa-three-books.txt` 的子串；OCR 原拼写保留，Book／chapter 以原书 ToC 为准。

## I：核心解释

1. **对象**：本 skill 只处理《Three Books of Occult Philosophy》Book I 里「occult virtues／occult qualities」这条概念链：它是什么、被谁注入、经由什么中介传到石头／草药／动物／词句、什么条件下强或弱、人如何认识它。使用 R1–R12，不扩到 Book II 的图像、行星方阵或 Book III 的祝圣。
2. **不是元素性质**：R10 明确说 occult properties「not from the nature of the Elements; but infufed from above」，并说它们来自 Life 与 Spirit of the World、经星辰的光线而来、由经验与猜测探知；R1 则给名称由来：它们被称为 occult qualities，因为这些原因「lie hid」，人的 intellect 够不到、找不出。
3. **来源链**：R4 给四层顺序——Idea’s → ruling and governing Intelligencies → aspects of the Heavens → tempers of the Elements disposed；R5 说草药、石头、金属、动物、词句的德性都置于「那里」（原型的／理念的世界）；R7 以世界灵魂（Soul of the World）比人身灵魂，R8 说世界之灵（spirit）把 occult property 经太阳、月亮、行星与更高的星送入万物。
4. **条件与失灵**：R2 说这些德性本身不犯错，偏差来自物质的杂质或不均（by reason of the impurity, or inequality of the matter）；R3 说天体影响会被物质的「indisposition and insufficiency」阻挡；R9 说世界之灵越少被身体淹没、越少被物质牵制，作用越强；R12 给「适时接收」的条件（seasonably received together，并经世界之灵）。
5. **传递与放大**：R11 以磁石为例：自然物不只作用于邻近物，还把同类力量注入它们，再由它们作用到别物；R12 把这一逻辑落在「从太阳吸引礼物」上——同类相应、适时、经世界之灵。
6. **认识论位置**：R6 说这些作用的原因「can by no rationall difcourfe; no Magick, or occult,or profound Science whatfoever be found out, or underftood」，只能「by Divine Oracles only」；R10 说它们隐匿于感官，极难由理性得知，只能靠 experience 与 conjecture 探询。这是 1651 年文本自己的知识论立场，不是现代实验科学的结论；引用时要标成「书里说」。
7. **版本与读法**：底本为 1651 年英文 OCR（长 s 常被识别为 f，例如 `fome`、`fuch`；`Idea’s` 等拼写原样保留）。Book／章节号以原书目录（ToC）为准；重要处对照扫描页图。Picatrix 的对应说法只在用户点名 Picatrix 时另引，两书并陈、各标出处。

## A1：来源应用

**问题→章节→R 对照**：

| 用户问的 | 先查 | 必引 R | 读法要点 |
|---|---|---|---|
| 什么叫 occult virtues／qualities | Book I ch.10 | R1, R10 | 非元素性质、来自上界；得名于原因隐藏、intellect 够不到 |
| 为什么同一物种内强弱不一 | Book I ch.11, ch.14 | R2, R3, R9 | 物质杂质／不均／不充分；灵越少被身体淹没越强 |
| 德性从哪来、怎么传 | Book I ch.13–14 | R4–R8 | Ideas→Intelligences→Heavens→Elements；世界灵魂／世界之灵 |
| 人怎么知道它 | Book I ch.13, ch.15 | R6, R10 | 书里说靠 Divine Oracles 或经验／猜测；不是现代实验结论 |
| 自然物如何互相传递德性、如何从太阳吸引 | Book I ch.16, ch.34 | R11, R12 | 同类相应、适时、经世界之灵；磁石传德性例 |

- 先给英文原句（R 编号 + Book／chapter），再做中文释义；释义后标「释义（非原文）」，不把中文改写当原文。
- 只回答被问的那一段：问到 ch.10 就引 R1，不把 R2–R12 全倒出来；问到来源链才展开 R4–R8。
- 用户给的草药／石头／词句等具体物，先问「你要核对原书哪条条件」；原书未给出该物的具体说法时写「R 未载」，不补造属性表。
- 用户只给泛化词或只报生辰／时间地点 → 回到触发闸门，不激活本 skill。

## A2：典型触发场景

1. **定义核对**：「Agrippa 说的 occult quality 是不是我们说的超自然力量？Book I ch.10 原文怎么写？」→ 引 R1、R10，说明是 17 世纪自然哲学分类，不当作现代超自然主张。
2. **条件／失灵**：「为什么书里说同样的草药效力有强有弱？」→ 引 R2、R3、R9，列「物质杂质／不均／不充分→影响被阻挡」条件表。
3. **来源链**：「Agrippa 认为石头和词句的隐秘德性是谁放进去的？」→ 引 R4、R5、R7、R8，画四层链条并标出每一步只在书里成立。
4. **具体例子**：「磁石吸铁是元素性质吗？书里还拿什么举例？」→ 引 R10、R11：R10 说隐秘属性非元素性质；R11 以磁石为例，说自然物可把同类力量注入近旁之物；不扩写实际使用法。
5. **文本误读**：「'learned by Divine Oracles only' 是不是说科学无用？」→ 引 R6、R10，解释这是文本的知识论立场，不把它升级为对科学的判断。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门、定型 | 用户原话 | 进入／不进入；问题类型：定义／来源链／强弱条件／传递／文本误读；一句复述 |
| 2 定位卷章取句 | 问题类型 | Book I 章节 + 2–4 条对应 R 编号；原句与缺项 |
| 3 拆条件链 | R 句 | 条件表：源头→中介→条件→结果→失灵点（每行带 R 编号） |
| 4 分界与证据标注 | 条件表 | 「书里说法」与「现代事实」分栏；firsthand／inference 标记；版本注 |
| 5 收口 | 以上 | perspective／insight／action + condition_match／missing_info；一条可核对动作 |

1. **过闸门并复述问题**　输入：用户原话 → 输出：进入/不进入 + 问题五类归属 + 一句中文复述。
   - 操作：判断用户是否显式点名 Agrippa／阿格里帕／原书／occult virtues 等；把问题归入五类之一；用一句中文复述（例如「你要核的是 ch.10 对 occult quality 的定义，不是要现实施法」）。
   - 🔴 **CHECKPOINT**：仅出现泛化词（魔法、占星、能量）→ 不激活本 skill，整行不显示。
   - 如果用户只要现实施法／疗效／剂量／择时开运 → 停在文本解读，把诉求与相关现实专业意见分开；不给现实操作步骤。
   - 如果问题是其他体系（八字、塔罗、现代占星） → 交对应技能；不用 Agrippa 的话术硬套。
   - 如果闸门判定失败 → 不激活本 skill，整行不显示；如果问题属其他体系 → 转对应技能，不用本 skill 硬套。

2. **定位 Book／Chapter 并取原句**　输入：问题类型 → 输出：Book I 章节 + 2–4 条对应 R 编号与原句/缺项（速查见 [references/occult-agrippa-occult-virtues.md](references/occult-agrippa-occult-virtues.md) §A–§B）。
   - 操作：用 A1 对照表落章；从本 skill 的 R 节取 2–4 条最贴近的句子；把英文原句放在前面，中文释义放后面并标「释义」。
   - 🔴 **CHECKPOINT**：每条英文引文必须能在 `sources/agrippa-three-books.txt` 规范化后找到；Book／chapter 与本 skill 的 R 节标注一致；OCR 拼写（`fome`、`celeftiall` 等）原样保留。
   - 如果某条引文找不到或与卷章对不上 → 不在回答中使用该条；回源文件按 Book／chapter 重新取句；缺章号就写「原书目录未给出，仅到 Book」。
   - 如果用户问的细节 R 节没有覆盖（如具体草药的属性表） → 写「本 skill 的 R 节未载」；不凭常识补条目。
   - 如果引文核对失败 → 弃用该条，回源文件按 Book／chapter 重取；缺章号就标「原书目录未给出」。

3. **拆「源头—中介—条件—结果—失灵」条件表**　输入：已选 R 句 → 输出：带 R 编号的五环节条件表（对照 [references/occult-agrippa-occult-virtues.md](references/occult-agrippa-occult-virtues.md) §C1）。
   - 操作：把所引 R 句拆成表：

     | 环节 | 书里说法 | R |
     |---|---|---|
     | 源头 | Ideas → Intelligences → Heavens → Elements | R4 |
     | 中介 | Soul of the World／spirit of the World | R7, R8 |
     | 条件 | 物质纯净、灵少被身体淹没、适时接收 | R2, R3, R9, R12 |
     | 结果 | occult property 进入草药／石头／动物／词句并作用 | R5, R8, R11 |
     | 失灵／限度 | 物质杂质／不均／不足；原因只由 Divine Oracles 或经验／猜测得知 | R2, R3, R6, R10 |

   - 🔴 **CHECKPOINT**：表里每一行至少有一个 R 编号；出现原句没有的现代因果词（能量场、频率、量子）→ 删掉并改为「书里说法」。
   - 如果用户把「隐秘」理解成「尚未被科学发现的物理力」 → 说明这是 17 世纪文本的分类语，不承认它是已验证的现代物理主张；结论里标成 inference 并给文本依据。
   - 如果 R 句之间有表面冲突（如 R6 说只能靠神谕 vs R10 说靠经验／猜测） → 两条都保留，标「同一 Book I 内两种认识路径并存，不强行合并」；请用户选择要看哪一条语境。
   - 如果条件表的 R 支撑核对失败 → 删掉无 R 依据的现代因果词并改为「书里说法」；如果两条 R 句互相冲突 → 并列呈现，不强行合并。

4. **分界：书里说法 vs 现代事实**　输入：条件表 + 用户现实诉求 → 输出：「书里说法（firsthand）」与「现代核验（inference）」分栏 + 版本注。
   - 操作：把输出写成两栏／两段：`书里说法（firsthand）` 只放 R 句与贴近原意的释义；`现代核验（inference）` 只放可检验的问题（例如「同种植物个体效力差异在现代药理学中属于哪类研究问题」），并明说「本 skill 不作验证」。
   - 🛑 **CHECKPOINT**：不把 occult virtues 写成已证实的自然规律；不承诺疗效、开运、护符效果；不替用户做医疗／投资／婚育／职业决定。
   - 如果用户拿「书里说」来支持现实医疗／投资决定 → 只保留文本说明，将具体现实问题交由合格专业人士与可检验证据处理；给一条核对动作（回读 R2／R3 并写一句「这只是文本条件」）。
   - 如果用户要求「你写个能用的配方／咒语」 → 停留在文本条件与出处；把可执行内容落成「读原句—核条件—列缺项」三步，不给现实配方或操作步骤。
   - 如果「书里说法／现代事实」分界检查失败 → 分栏并只保留文本条件；如果用户把文本当作现实医疗／法律／投资依据 → 交合格专业人士与可检验证据。

5. **收口成答**　输入：条件表 + 分栏结果 → 输出：perspective／insight／action + condition_match／missing_info 与可打勾核对动作。
   - 输出固定四块：`perspective`（这是什么题、边界）／`insight`（R 编号与原句要点）／`action`（一条可核对动作：读哪章哪条 R、核对什么词）／`condition_match`＋`missing_info`（哪些条件满足、哪些缺）。
   - 🔴 **CHECKPOINT**：`action` 必须是可勾的文本核对动作，不用「去做仪式／佩戴／服用」；`missing_info` 只列真正影响读法的缺项（如用户要某具体物而 R 未载）。
   - 如果用户只给时间地点、没有给问题 → `missing_info` 写「问题未给（要核对 Book／Chapter／R？）」；不索要出生盘。
   - 如果是纯术语题 → 直接引定义句 + 出处 + 版本注即可，不硬塞条件表。
   - 如果收口核对失败 → 回退到第 2 步补引或删去无 R 编号的句子；如果用户继续追问操作步骤 → 只给文本核对 action。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**输出样例（假设问：Agrippa 的 occult virtues 是什么？）**：
- perspective：定义题，范围限 Book I ch.10–15 的文本读法，不当作现代科学或超自然效果承诺。
- insight：引 R1：它们被称为 occult qualities，因为原因「lie hid」、人的 intellect 够不到；引 R10：它们「not from the nature of the Elements; but infufed from above」，经 Spirit of the World 与星辰光线而来，由经验与猜测探知；引 R6：这些作用的原因「can by no rationall difcourfe; no Magick, or occult,or profound Science whatfoever be found out, or underftood」，书里说须「by Divine Oracles only」学得。
- action：回读 `sources/agrippa-three-books.txt` Book I ch.10、ch.15 的 R1、R6、R10；把「元素性质／隐秘德性」两类在笔记里分开。
- condition_match：已对上定义句与认识论句；missing_info：若继续问「怎么操作」，该问题在本 skill 的文本解读之外，需要另找相应文本或现实专业意见。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 occult virtue 当元素性质 | 说「磁石吸铁也是热干冷湿的配比」 | 回 R10：它不是 from the nature of the Elements；R1 给「occult qualities」得名于原因隐藏；两类分栏 |
| 把「隐秘」当现代未解物理力 | 用「量子能量场」「频率共振」解释 R1–R12 | 标成 17 世纪文本分类；不承认已验证；现代可检验问题另列并标 inference |
| 把「Divine Oracles only」升级为反科学结论 | 写「科学永远研究不了这些」 | 引 R6 全文语境（1651 年知识论立场）+ R10 的经验／猜测；只说明书里怎么说 |
| 补造具体物的属性表／配方 | 给某草药剂量、佩戴法、择时表 | 写「R 节未载」；只给章节定位与读法；现实使用交用户与合格专业意见 |
| 把 Book II 图像／Book III 祝圣或 Picatrix 的词句混进来 | 「Agrippa 说行星图像可吸引德性」却引成 Book I | 按 Book／chapter 重取；两书／两卷各引各的；两说并陈不调停 |
| 把 OCR 拼写改顺后当原文 | 把 `celeftiall` 写成 `celestial`、把 `fome` 写成 `some` 后标成原句 | 保留 OCR 原拼写；用规范化子串核对；重要处回页图核 |
| 拿 R2／R3 的「条件」当现实保证 | 「按条件做就一定有效」 | 只复述书里条件句；不用「一定／必然」；条件不足时列缺项 |

**如果 X 失败 → Y**：
- 如果把 occult virtue 当元素性质 → 回 R10、R1，把两类分开，重写 insight。
- 如果把「隐秘」当现代物理力或疗效 → 删掉现代词，标为文本分类；不承诺超验效果。
- 如果引文在源文件对不上／卷章不明 → 不用该引文；按 Book／chapter 重取；缺章号就标「原书目录未给出」。
- 如果用户要现实施法／剂量／疗效 → 只做文本解读；把「读哪章哪条 R」作为 action，现实决定交专业人士。
- 如果 R 节覆盖不到用户的具体物 → 写「本 skill 的 R 节未载」；列可查的 Book I 相关章，不补造。

**边界规则**：
1. 只给原书条件与读法，不用「一定／必然／注定」作结，不承诺超验效果。
2. 不替用户做医疗、法律、投资、婚育或职业决定；用户要现实行动时，只把文本条件交清，不替其拍板。
3. 数据不足照实列缺；古书中的评价语／断语标明「书里这一类说法」，不落到具体人身上。
4. 版本边界：Agrippa 用 1651 年英文 OCR 文本；重要处回扫描页图核；Picatrix 用 Source Library AI 英译 v1.0.0（未经审校），两书并陈、各标出处。

**自查清单**：
- [ ] 用户是否显式点名 Agrippa／阿格里帕／原书／occult virtues？
- [ ] 是否只引所问章节相关的 R，且带 R 编号 + Book／chapter？
- [ ] 是否把「书里说法」与「现代事实」分开？
- [ ] 是否保住 OCR 原拼写、没有补造配方或具体物属性？

## 📖 练习手册

1. **定义核对**：先写「occult virtue 在 Agrippa 那里不是什么／是什么／从哪来」三行；再对照 R1、R4、R10，每行补一个 R 编号。
2. **条件链填空**：用 R4／R7／R8 填「源头 → 中介 → 传递」三格，再用 R2／R3／R9／R12 补「条件」一格；然后标出哪一格会失灵。
3. **引文核验**：取 R5 或 R11，回 `sources/agrippa-three-books.txt` 找到所在行，抄下前后各一行；把规范化后的英文子串与 R 句比对，记录是否一致。
4. **误读改写**：把「Agrippa 证明草药有隐秘能量，现代科学即将验证」改成三句：书里怎么说、原文哪条 R、现代事实为何需要另证。
5. **缺项练习**：假设用户问「某某草药是不是火星属性」，写出 missing_info 与可查章节；不补造答案。

## 🚫 反例黑名单（不要做的事）

1. 把 R10 的「not from the nature of the Elements」改写成「元素之外的神秘能量」，再加现代物理／量子词。
2. 用 R12 的「从太阳吸引礼物」推出「晒太阳／择时就能获得能力」的现实承诺。
3. 把 R6 的「by Divine Oracles only」当作科学结论，替用户否定可检验研究。
4. 为具体草药／宝石编造剂量、佩戴法、疗效、属性表，或把 R 节没写的操作说成「Agrippa 说」。
5. 把 Book II 图像章、Book III 祝圣章或 Picatrix 的词句混进 Book I 的 occult virtues 答案而不标出处。
6. 把 OCR 的 `celeftiall`、`fome`、`conjeGture` 顺手改成现代拼写后再称「原句」。
7. 只报时间地点或只出现「魔法、神秘学」等泛化词，也把本 skill 的整段模板搬出来。

## 灰色地带

- **R6 与 R10 的认识路径不同**：一条说只能由 Divine Oracles 得知，一条说靠经验与猜测；同一 Book I 内并存，两说都呈现、各带 R 编号，不替原书合并成一条方法论。
- **Book I 与 Book II／III 的侧重点不同**：Book I 讲自然德性的来源与条件，Book II 转入图像、封印、行星时；用户问到跨卷内容时按卷分述，各引各的，不把 Book II 的操作读回 Book I 的定义句。
- **用户请「照书做」**：只把书里的条件整理成核对表，并标明「这是文本条件，不是现实操作验收」；现实决定交用户与合格专业意见。
- **用户拿它比较现代科学**：可并陈「书里说法」与「现代研究问题」两栏，现代栏只列可检验问题与证据要求，不用古书或 R 句替代证据。
- **译本／拼写差异**：用户的译本或现代英译与 1651 OCR 用词不同（如 celestial／celestiall、some／fome），说明版本差异；以底本为准，不把现代译法混作原句。
- **用户只给部分材料**：先区分「纯文本题」与「要落到具体物的题」；前者直接引 R，后者列缺项（具体物名、要核对的主题、期望的章节范围），不因缺项停下整段解读。
