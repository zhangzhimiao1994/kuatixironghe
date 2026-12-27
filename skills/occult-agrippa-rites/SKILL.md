---
name: occult-agrippa-rites
description: 当用户显式点名「Agrippa／阿格里帕／Three Books of Occult Philosophy」并问及仪式、器皿、献祭与净化（Book III 的洁净、预备、祝圣、圣水与香、献祭、圣物，及 Book I ch.43 的 suffumigations）时使用；按原书给英文原句与卷章，区分书里说法与现代事实，把仪式内容留在文本解读层面，不承诺效果、不替用户做决定。
input_schema:
  required: [user_message]
  optional: [question, rite_or_object, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·仪式、器皿、献祭与净化

**来源**：`sources/agrippa-three-books.txt`（1651 年英文 OCR 版《Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-rites.md](references/occult-agrippa-rites.md)｜关联：`skills/occult-agrippa-religion/SKILL.md`、`skills/occult-agrippa-divine-names/SKILL.md`、`skills/occult-hub/SKILL.md`

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Agrippa、阿格里帕、Three Books of Occult Philosophy、De occulta philosophia、Agrippa 的仪式／祝圣／献祭／净化」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学、净化、能量）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 「Agrippa Book III 认为祝圣的效力取决于什么？引原文和章号。」
- 「书里仪式之前怎样洁净？心、身、物各要做什么？」
- 「Book I ch.43 的 suffumigations 为什么被说成能吸引天体礼物？机制和条件是什么？」
- 「Agrippa 的献祭章为什么最后落在 bread and wine？这与其他献祭怎么区分？」
- 「vessels／utensils 在书里的洁净链条里处于什么位置？」
- 「我想按 Book III 做一套净化——先帮我读懂原文条件，不要给操作清单。」

**不应触发**：
- 只出现「魔法、仪式、神秘学、净化、能量」等泛化词，没有点名 Agrippa 或原书 → 不激活本 skill。
- 问八字、六壬、奇门、紫微、风水、塔罗、现代占星或现代卫生 → 转对应技能，不借 Agrippa 作答。
- 要现实仪式步骤、材料采购单、香方／剂量、祝圣服务或疗效承诺 → 本 skill 只做文本解读；按现实诉求分流。
- 只报生日／时间地点、没有问及原书文本 → 不激活；本 skill 不排盘。

## R：原文锚点

1. "Suffumigations alfo,or perfumings,that are proper to the Stars, are of great force for the opportune receiving of Celeftiall gifts under the rayes of the Stars, in as much as they do ftrongly work upon the Aire, and breath."（《Three Books of Occult Philosophy》 · Book I, ch. 43 · Of Perfumes, or Suffumigations, their manner and power）
2. "forholy Religion purgeth the mind, and maketh it Divine, it helpeth nature, and ftrengtheneth naturall powers"（《Three Books of Occult Philosophy》 · Book III, ch. 1 · Of the necessity, power and profit of Religion）
3. "But all muft be done in moft pure gold, or Virgin Parchment, pure,clean and unfpotted, alío with Jnke made for this pur- pofe, of the fmoak of confecrated wax lights, or incenfe, and holy water; The actor ruft be purified and cleanfed by facri- fice, and have an infallible hope; aconftant faith and his mind lifted upto the moft high God"（《Three Books of Occult Philosophy》 · Book III, ch. 11 · Of the Divine names, and their power and vertue）
4. "For the mind is purged, and expiated by cleanfing , by abftinence , by penitency , by almes"（《Three Books of Occult Philosophy》 · Book III, ch. 53 · How he that will receive Oracles must dispose himself）
5. "we muft obferve that the mind be pure, and the heart pure, and then the impure powers cannot afcend"（《Three Books of Occult Philosophy》 · Book III, ch. 54 · Of cleanness, and how to be observed）
6. "Now man being made thus clean becomes celeftiall : and fpirituall, and is fitted for the fight of and union with God"（《Three Books of Occult Philosophy》 · Book III, ch. 54 · Of cleanness, and how to be observed）
7. "preferve the body clean by lotions, frictions, exercifes, and clothings , and corroborate their fpirits by lights, and fumes and bring it to a pure and thin finefs."（《Three Books of Occult Philosophy》 · Book III, ch. 55 · Of abstinence, fastings, chastity, solitude）
8. "by facrifices, baptifmes, and adjurations, benedictions , con- fecrations, fprinklings of holy water, by anoyntings, and fumes"（《Three Books of Occult Philosophy》 · Book III, ch. 57 · Of those things which being outwardly administered conduce to Expiation）
9. "Lord Iefus Chrift the true high prieft concluded all facrifices in bread and wine only, as in the primary fubftance of mans meat, needing further the offering up of no animals"（《Three Books of Occult Philosophy》 · Book III, ch. 59 · Of sacrifices and oblations, and their kinds and manners）
10. "The efficacy of confecrations is perfe&ed by two things cfpecially, viz, the vertue of the perfon himfelf confecrating , and the vertue of the prayer it felf."（《Three Books of Occult Philosophy》 · Book III, ch. 62 · Of Consecrations, and their manner）
11. "Thofe holy rites are as. it were certain agreements be- twixt the Gods and us, exhibited with praife, reverence or obedience, by the means of which we very oft obtain fome wonderfall vertue from that divine power, on whom fuch re- verence 1s beftowed"（《Three Books of Occult Philosophy》 · Book III, ch. 63 · What things may be called holy, what consecrated, and how these become so betwixt us and the Deities; and of sacred times）
12. "But the greacelt part of all ceremonies confiits in obferving cleannefs, and purity , firft of the mind, then of the body, and of rhofe things which are about the body, as in the skin, in garments, in habications, in veffels , ucenfils, oblations, facrifices"（《Three Books of Occult Philosophy》 · Book III · Of Theurgia (after ch. 65, The Conclusion of the whole Work)）
— 核验：以上 12 条英文引文均已按「空白折叠、忽略大小写」与仓库 `tools/verify_citations.py` 的拉丁字母数字归一法核为 `sources/agrippa-three-books.txt` 的子串；OCR 原拼写保留，Book／chapter 以原书 ToC 为准。

## I：核心解释

1. **对象与卷次**：本 skill 只读 Agrippa 文本里的「仪式—器皿—献祭—净化」条件。主战场在 Book III（宗教、预备、洁净、圣水／香、祝圣、圣物），另取 Book I ch.43 的 suffumigations 作交叉；不扩到 Book II 的图像／行星时。
2. **为什么先讲宗教**：R2 开篇把 holy Religion 说成「purgeth the mind, and maketh it Divine」并「strengtheneth naturall powers」；也就是说，在书里的体系里，仪式依附于宗教与预备，不是一套独立的「操作术」。
3. **净化的层级**：R5 把「mind pure, and heart pure」放在最前，说这样 impure powers 才不会 ascend；R6 说人被洁净后「becomes celestiall… and is fitted for the sight of and union with God」；R7 落到身体与物：lotions, frictions, exercises, clothings, lights, fumes；R12 把层级说全：先是 mind，然后是 body，再是身体周围之物——skin, garments, habitations, vessels, utensils, oblations, sacrifices。读法上，书里的「洁净」是宗教性的 cultic purity，不是现代卫生结论。
4. **预备手段**：R4 把 mind 的 purging 归于 cleansing、abstinence、penitency、alms；R3 在材料段（gold、virgin parchment、consecrated wax lights／incense、holy water）之后说 actor 须「purified and cleansed by sacrifice」，并有 faith、mind lifted to God。
5. **祝圣与器皿**：R10 给 consecration 的效力条件——效力由两件事成全：祝圣者本人的 vertue 与祷词本身的 vertue；不是只靠器物。R12 把 vessels、utensils、oblations、sacrifices 列入应洁净的「身体周围之物」，说明器皿在书里的位置是 purity 链条的一环。
6. **献祭**：R9 说 Christ 作为 true high priest「concluded all sacrifices in bread and wine only」，在书里的基督教框架内，献祭的顶点是 bread and wine；因此 Book III 的献祭章要按书里的基督教语境来读，不把它抽成跨宗教通用的操作手册。R8 列了外在施行的 expiation 手段（sacrifices, baptisms, adjurations, benedictions, consecrations, sprinklings of holy water, anointings, fumes）。
7. **仪式／香／圣水的文本地位**：R1 说 suffumigations 对「opportune receiving of Celestiall gifts」有「great force」，理由在书里是它们作用于 Aire 与 breath；R11 把 holy rites 说成 Gods 与人之间的「certain agreements」，人「oft obtain some wonderfull vertue」；这些是 17 世纪文本的因果声称，不是现代可验证结论。引用时保留「书里说」与条件，不把它们转成现实操作承诺。
8. **版本边界**：Agrippa 用 1651 年英文 OCR（如 `Suffumigations`、`veffels`、`ucenfils`、`greacelt` 等原样保留）；Book／chapter 按原书 ToC；Book III「Of Theurgia」在 ch.65 结论之后，无章号，引用时只标篇名。

## A1：来源应用

**问题→篇卷→R 对照**：

| 用户问的 | 先查 | 必引 R | 读法要点 |
|---|---|---|---|
| 香／suffumigations 有何作用、条件 | Book I ch.43 | R1 | 作用于 Aire 与 breath；书里说的「great force」；条件在「opportune」「under the rayes of the Stars」 |
| 宗教为何是仪式前提 | Book III ch.1 | R2 | Religion 净心、使心 Divine、增强自然力 |
| 圣水／金／羊皮纸／墨与施术者预备 | Book III ch.11 | R3 | 材料需 pure／clean／unspotted；actor 先被 sacrifice 洁净；信心与心向 God |
| 心／身／物如何洁净 | Book III ch.53–55；Of Theurgia | R4–R7, R12 | mind→body→body 周围之物；cleansing／abstinence／penitency／alms；lotions／frictions／exercises／clothings／lights／fumes |
| 外在的 expiation 手段、献祭 | Book III ch.57, ch.59 | R8, R9 | 圣礼性手段清单；Christ 以 bread and wine 结束献祭（书里基督教框架） |
| 祝圣的效力条件 | Book III ch.62 | R10 | 祝圣者的 vertue + 祷词的 vertue |
| 圣礼／圣物的位置 | Book III ch.63 | R11 | holy rites 是 Gods 与人的 agreements；书里声称可由此得 vertue |

- 先问用户要的是「文本里怎么说」还是「现实中怎么做」；本 skill 只做前者。
- 给英文原句 + 卷章 + 中文释义（标「释义」）。
- 保留书里的基督教框架：不把 baptism／consecration 等改成泛灵性的「能量净化」而不标出自创。
- 不替用户决定该用哪种仪式；不把材料清单变成采购单或剂量表。
- 如果用户问「这有没有科学依据」→ 书里说法与现代证据分栏；不替古书背书。
- Picatrix 的仪式／献祭只在用户点名时另引，不混。

## A2：典型触发场景

1. **祝圣效力**：「Agrippa 认为祝圣的效力取决于什么？」→ R10（人 + 祷词），R3（actor 先洁净、信心、心向 God）；说明 R12 把器皿放在洁净链条里。
2. **净化层级**：「书里仪式之前怎样洁净？心、身、物各要做什么？」→ R4–R7、R12，列「心→身→周围之物」三层表，标 cultic purity。
3. **香／圣水的机制**：「suffumigations 为什么在 Book I ch.43 被说成能吸引天体礼物？」→ R1 的「work upon the Aire, and breath」；标为书里的机制声称，条件为「opportune」与「under the rayes of the Stars」。
4. **献祭的归宿**：「Agrippa 的献祭章为什么最后落在 bread and wine？」→ R9；标为书里的基督教立场，不把它抽成通用规则。
5. **器皿位置**：「vessels／utensils 在书里的洁净链条里处于什么位置？」→ R12（身体周围之物）；R3（材料例）；R10（祝圣条件不在器物本身）。
6. **读者请求「按书做」**：「我想按 Book III 做一套净化——先帮我读懂原文条件，不要给操作清单。」→ 按 R2–R12 出「层面—条件—声称效果—依据」表，不做操作步骤。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门、判题型 | 用户原话 | 进入／不进入；题型：仪式定义／材料与预备／净化层级／献祭／祝圣条件／跨书比较；一句复述 |
| 2 定位卷章取句 | 题型 | Book／Chapter + R 编号（2–4 条）；原句与缺项 |
| 3 列「层面—条件—声称效果—依据」表 | R 句 | 表：心／身／物／祝圣者／祷词／香 → 书中做法 → 书里声称 → R → 是否基督教语境 |
| 4 分界与边界 | 表 | 「书里说法」vs「现代事实」；cultic purity vs 现代卫生；材料／仪式留在文本层 |
| 5 收口 | 以上 | perspective／insight／action + condition_match／missing_info；一条文本核对动作 |

1. **过闸门并判题型**　输入：用户原话 → 输出：进入/不进入 + 题型六类归属 + 一句中文复述。
   - 操作：确认显式点名 Agrippa／原书；归入六类；一句复述（例如「你要核的是 ch.62 对祝圣效力的两个条件，不是要一套开光步骤」）。
   - 🔴 **CHECKPOINT**：仅出现泛化词 → 不激活本 skill，整行不显示；闸门没过时不显示。
   - 如果用户要现实仪式／材料采购／祝圣服务 → 停在文本解读；把「读哪章哪条 R」作为 action；现实使用与风险判断交用户与合格专业意见。
   - 如果问题涉及身体（禁食、烟熏、入口物、健康） → 只作文本说明；涉及健康决定时转合格医疗专业人士，不给替代医疗处方。
   - 如果问题是其他体系 → 转对应技能。
   - 如果闸门判定失败 → 不激活本 skill，整行不显示；如果问题属其他体系 → 转对应技能。

2. **定位卷章并取原句**　输入：题型归属 → 输出：Book/Chapter + 2–4 条对应 R 编号与原句（速查见 [references/occult-agrippa-rites.md](references/occult-agrippa-rites.md) §A–§B）。
   - 操作：用 A1 表落章；取 2–4 条 R 句；英文原句在前，中文释义在后并标「释义」。
   - 🔴 **CHECKPOINT**：每条引文都能在 `sources/agrippa-three-books.txt` 规范化后找到；Book／chapter 与 R 节一致；Book III 的章号按 ToC；`Of Theurgia` 只标篇名；OCR 原拼写保留。
   - 如果引文找不到或卷章对不上 → 不在回答中使用该条；回源文件重取；缺章号就写「原书目录未给出」。
   - 如果用户问的细节 R 节没有覆盖（如具体祝圣词、器物尺寸、香方配比） → 写「本 skill 的 R 节未载」；只列可查章节，不补造条目。
   - 如果引文核对失败 → 弃用该条，回源按 Book／chapter 重取；缺章号就标明。

3. **列「层面—条件—声称效果—依据」表**　输入：已选 R 句 → 输出：带 R 编号的层面/条件/声称对照表（填写入 [references/occult-agrippa-rites.md](references/occult-agrippa-rites.md) §C1）。
   - 操作：把所引 R 句拆成表，参考：

     | 层面 | 书中条件／做法 | 书里声称的效果 | R |
     |---|---|---|---|
     | 心 | cleansing、abstinence、penitency、alms | mind 被 purged、expiated | R4 |
     | 心／身 | mind pure、heart pure | impure powers 不会 ascend | R5 |
     | 人的整体 | 被洁净 | becomes celestiall／spirituall，fitted for union with God | R6 |
     | 身 | lotions、frictions、exercises、clothings；lights、fumes | 身体洁净、spirit 纯而细 | R7 |
     | 祝圣者 | 被 sacrifice 洁净；信心、心向至高的 God；holy water、金、羊皮纸、墨等材料 | 得以祝圣 | R3 |
     | 祝圣 | 祝圣者本人的 vertue + 祷词的 vertue | 祝圣的效力得以成全 | R10 |
     | 器皿与周围之物 | skin、garments、habitations、vessels、utensils、oblations、sacrifices 的洁净 | 洁净是仪式的一大部分 | R12 |
     | 外在手段 | sacrifices、baptisms、adjurations、benedictions、consecrations、holy water、anointings、fumes | 用于 expiation | R8 |
     | 献祭 | Christ 以 bread and wine 结束献祭 | 书里说不需再献动物 | R9 |
     | 香 | suffumigations 适时、在星的光线下使用 | 书里说利于接收天体礼物，作用于 Aire 与 breath | R1 |
     | 仪式整体 | holy rites 作为 Gods 与人的 agreements | 书里说常由此得 vertue | R11 |
     | 宗教 | holy Religion | 净心、使心 Divine、强化自然力 | R2 |

   - 🔴 **CHECKPOINT**：每行有 R 编号；「书里声称的效果」一律用「书里说／被说成」，不用现代事实或「一定」的写法；宗教词（God、Christ、baptism）保留。
   - 如果 R 句之间有表面冲突（R1 说香有「great force」vs R5 说 mind／heart pure 在先 vs R12 说洁净占 ceremonies 的大部分） → 作为「不同层面的强调」并列，各引各的；若用户追问「哪个才必要」，答「原书没有给出可打分的必要/充分清单」，并引原文条件。
   - 如果用户想复刻材料细节 → 只给 R 节提到的类别与文本条件；R 没有的尺寸、配比、祝圣词写「未载」，不编造。
   - 如果用户要求判断「哪个仪式最灵」 → 说明这是文本比较问题，本 skill 只列各条 R 的声称与条件；不评「灵不灵」。
   - 如果表格核对失败 → 回第 2 步补引或删去无 R 编号的行；如果「书里声称」被写成现代事实 → 回退改写并标 inference。

4. **分界与边界**　输入：层面条件表 + 用户现实诉求 → 输出：「书里说法（firsthand）」与「现代读者注（inference）」分栏结果。
   - 操作：两栏：`书里说法（firsthand）` 只放 R 句与贴近原意的释义；`现代读者注（inference）` 放「cultic purity 与现代卫生／医学不是同一概念」「这些因果声称需要现代证据另证」等。
   - 🛑 **CHECKPOINT**：不把「洁净」写成现代卫生结论；不把香／圣水／祝圣写成疗效或产品背书；不替用户做医疗、法律、投资、婚育或职业决定。
   - 如果用户问「这有没有科学依据／能否治病」 → 只述文本主张与条件；说明现代验证需要独立证据；涉及健康决定时交合格医疗专业人士。
   - 如果用户要求「帮我直接做／念／配」 → 只把 R 条件交清；把可执行内容落成「读原句—核条件—列缺项」；现实操作与风险由用户自行判断并咨询合格专业人士。
   - 如果分界核对失败 → 删除操作化措辞、改回文本条件；如果文本内容涉及现实健康决定 → 转合格医疗专业人士。

5. **收口成答**　输入：条件表 + 分栏结果 → 输出：perspective／insight／action + condition_match／missing_info。
   - 输出固定四块：`perspective`／`insight`（R 编号 + 原句要点）／`action`（一条文本核对动作）／`condition_match`＋`missing_info`。
   - 🔴 **CHECKPOINT**：`action` 是读哪章哪条 R、核对哪些词；不用「去祝圣／去禁食／去熏香」的写法。`missing_info` 只列真正影响读法的缺项。
   - 如果用户只问一句术语 → 直接给定义句 + 出处 + 版本注，不硬塞整张条件表。
   - 如果用户提供自己的仪式描述 → 按 R 句逐条标「对得上／R 未载」，形成文本对照表；不评「有效／无效」。
   - 如果收口检查失败 → 重写为文本核对动作；如果 action 变成现实仪式指令或所问细节 R 节未载 → 分别重写 action、写 missing_info 与可查章节，不补造。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**输出样例（假设问：Agrippa 的祝圣效力取决于什么？）**：
- perspective：文本条件题（Book III ch.62）；只述原书对 consecration 的条件，不把它当现实操作说明。
- insight：R10：效力由「祝圣者本人的 vertue」与「祷词本身的 vertue」两件事成全；R3 补充施术者须被 sacrifice 洁净、存信心、心向至高的 God；R12 把 vessels／utensils 放在洁净链条的「身体周围之物」层级。
- action：回读 `sources/agrippa-three-books.txt` Book III ch.62 的 R10、ch.11 的 R3；把「人—祷词—器物」三栏各写一条原文条件。
- condition_match：已对到 R10、R3、R12；missing_info：若问具体祝圣词／步骤，R 节未载，需另核原书相应章或页图。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把祝圣当现代「开光」／能量加持 | 「照着念就有效」 | 回 R10 的文本条件；不承诺效果 |
| 把洁净当现代卫生／无菌结论 | 「洗洗就卫生」 | 标 cultic purity；引 R5／R12 的层级；不混现代医学 |
| 删去基督教框架只谈「能量」 | 把 baptism／consecration 改写成泛灵技术 | 保留原书宗教词与语境；自创词标「自创」 |
| 把 suffumigations 的「great force」当现实疗效／产品背书 | 给香方、剂量、疗程 | 只述 R1 文本与条件；不做现实操作指导 |
| 给器具编造尺寸／材质／祝圣词 | 明细清单 R 节没有 | 写「R 节未载」；只述 R12 的类别与 R3 的材料例 |
| 混入 Book II 图像／Picatrix 仪式 | 「Agrippa 的器皿开光配方」 | 按卷／书重取与分别标注；不调停 |
| 把 OCR 残词改顺 | `ucenfils`→`utensils` 后当原文 | 保原拼写；重要处回页图 |
| 把禁食／烟熏当成现代健康方案 | 「照书禁食／熏香能净化身体」 | 只述文本的宗教操练；健康问题交合格医疗专业人士 |

**如果 X 失败 → Y**：
- 如果用户把祝圣当现实操作／开光 → 回 R10、R3，改成文本条件表；不承诺效果。
- 如果把 cultic purity 当现代卫生／疗效 → 分栏说明；删去医学化措辞；把健康问题交合格医疗专业人士。
- 如果引文找不到或章节不明 → 不用该引文；按 Book／chapter 重取；缺章号就标明。
- 如果用户具体物／祝圣词 R 节未载 → 写「本 skill 的 R 节未载」；列可查章节，不补造。
- 如果用户要求跨书合并（Agrippa + Picatrix） → 各书分列、各标出处；两说并陈，不合并成一句。
- 如果用户用自述仪式求「有效」判定 → 改成「逐条对照 R 的文本核对表」；不评有效性。

**边界规则**：
1. 只给原书条件与读法，不用「一定／必然／注定」作结，不承诺超验效果。
2. 不替用户做医疗、法律、投资、婚育或职业决定；涉及身体、禁食、烟熏、入口物时，现实决定交合格专业人士。
3. 数据不足照实列缺；古书中的评价语／断语标明「书里这一类说法」，不落到具体人身上。
4. 版本边界：Agrippa 用 1651 年英文 OCR 文本；重要处回扫描页图核；`Of Theurgia` 位于 ch.65 结论之后，无章号；Picatrix 用 Source Library AI 英译 v1.0.0（未经审校），两书并陈、各标出处。

**自查清单**：
- [ ] 用户是否显式点名 Agrippa／阿格里帕／原书？
- [ ] 是否只引所问主题的 R，且带 R 编号 + 正确卷章？
- [ ] 是否把 cultic purity 与「现代卫生／疗效」分开？
- [ ] 是否保住 OCR 原拼写、没有编造器皿尺寸／祝圣词／香方？
- [ ] 是否没有把仪式内容写成现实操作清单或效果承诺？

## 📖 练习手册

1. **层级表**：用 R5／R6／R7／R12 画「心→身→身体周围之物」层级表，每格标 R，并写一句书里声称的效果。
2. **优先级对照**：对照 R1（香）与 R5（心纯净），说明书里是否给出「哪个才必要」的打分标准；写你的读法并引 R 句。
3. **回源核**：核 R10，回源文件抄下前后两句，说明「consecrations 的效力」在书里由哪两件事成全。
4. **误读改写**：给一段把 R12 说成「现代卫生指南」的文字，指出三处错位（概念、依据、效果）。
5. **缺项练习**：用户问「祝圣一只银杯要念什么」，写出该问题为何落在 R 节之外，以及能引哪些 R（R10／R3／R12）。
6. **跨书比较**：若用户提 Picatrix 的献祭／祝圣，写两组并陈的句子，各标书名与版本，不合并成一句。

## 🚫 反例黑名单（不要做的事）

1. 把 R10 改写成「谁念得响／谁的器皿贵谁就有效」。
2. 用 R3 的 holy water／金／羊皮纸／墨清单给用户开采购单或制作步骤。
3. 把 R4 的 abstinence／penitency／alms 变成现代节食／健康方案。
4. 把 R9 的「bread and wine only」读成对非基督教献祭的贬低或普遍规则——标为书里的基督教立场。
5. 把 R11 的「agreements」当现实合同／交易承诺。
6. 把 R12 的「vessels, utensils」扩写成具体器物尺寸、材质、开光流程。
7. 把 OCR 的 `veffels`、`ucenfils`、`greacelt` 改顺后称原文。
8. 用 R1 的「great force」给香／圣水产品做功效宣传或疗程承诺。

## 灰色地带

- **R1（Book I 的香）与 Book III 的宗教／洁净框架并陈**：两处侧重点不同，前者讲自然中介，后者讲预备与圣礼；都给、各带 R 编号，不合并成一套「操作总则」。
- **「仪式一定要神职人员吗」**：书里说 consecration 效力取决于 person 的 vertue 与 prayer（R10），R11 又把 rites 说成向 Gods 的 agreements；保留其宗教语境，不替读者裁定今日谁可主持。
- **用户想复刻材料**：只做文本清单（R3 的金、羊皮纸、墨、圣水等）；现实采购／使用交用户自决；涉及健康或环境风险时咨询合格专业人士。
- **用户问「这有没有科学依据」**：呈现「书里说法」与「现代证据问题」两栏；本书不作验证，也不用 R 句充当科学证据。
- **用户给自述仪式求判定**：按 R 节逐条打勾为文本对照表；不评「有效／无效」，也不给「神是否悦纳」的判词。
- **R1 的「great force」与 R12 的「洁净占大部分」**：一个是具体手段的强度声称，一个是整体预备的占比声称；两句都保留，不替原书排「最重要／次重要」。
- **献祭章的类型列表很长**：本 skill 的 R 节只收 R8／R9 两句；用户若问具体古代祭仪的种类，回 Book III ch.59–60 另取原句并核，不凭记忆列名单。
