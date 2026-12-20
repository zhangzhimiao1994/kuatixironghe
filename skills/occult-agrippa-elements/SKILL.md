---
name: occult-agrippa-elements
description: 当用户显式请求西方秘学并问及「Agrippa·元素、自然物与三界」时使用；依据《Three Books of Occult Philosophy》中四元素、自然物、天界与地界的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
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

# Agrippa·元素、自然物与三界

**来源**：`sources/agrippa-three-books.txt`（《Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「西方秘学、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用西方秘学讲讲「Agrippa·元素、自然物与三界」这条怎么看，原书依据是什么？
- 我在看西方秘学，问题落在「四元素、自然物、天界与地界」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名西方秘学 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点





1. FT Hereare four Elements, and original! grounds of alfcor- À poreall things, Fire, Earth, V Vater, Aire, of which all clementated inferiour bodies are compounded ; not by way of heaping them up cogether,but by tranfmutation,and union ; and when they are deftroyed, they are refolved into Elements.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
2. For there is none of the fenfible Elements that is pure,but they are more orlefsmixed, and apt to be changed one into the other: Even as Earth becoming dirty, and being diffolved, becomes Water, and the fame being made thick and hard, be- come Earth again ; but being evaporated through héat,paffeth into Aire, and that being kindled, paffethinto Fire , and this being extinguifhed , returns back again into Aire, but being cooled again after its burning, becomes Earth, or Stone, ot Sulphur, and this is manifefted by Lightening（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
3. Now every one of the Elements hath two fpecificall qualities, the former whereof it retainsas proper to it felf, in the other, as a mean, it agrees with-that which comes next afterit. For Fire is hot and dry, . the Earth dry and cold, the V Vater cold and moift, the Aire moift and hot.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
4. And fo after this manner the Elements,according to two contrary qualities, are contrary one to the other, as Fire to V Vater, and Earth to Aire. Moreover,the Elements are upon another account oppofite one to the other : For fome are heavy, as Earth and V Vater, and others are light, as Aire and Fire. VVherefore the Stoicks called the former paffives , but the latter actives.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
5. Of the fecond Order are Elements that are compounded, changeable,and impure,yet fuch as may by art be reduced to their pure fimplicity, whofe vertue, when they are thus reduced to their fimplicity, doth above all things perfect all occult, and common operations of nature : and thefe are the foundation of the whole naturall Magick.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
6. The properties of the Fire that is above, are heat, making all things Fruit- full, and light, giving life to. all things. The properties of the infernall Fire are a parching heat, confuming all things, and darknefs, making all things barren.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
7. Fire and Earth ,which are fufficient for the operation of all won- derfull things : the former is active, the latter paffive.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
8. As therefore the fpirits of darknefs are ftronger in the dark: fo good fpirits, which are Angels of Light, are augmented, not only by that light, which is Divine,of the Sun,and Celeftiall, but alfo by the light ofour . common Fire.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
9. Hence it was that the firft, and moft wife infti- tutors of Religions, and Ceremonies ordained, that Prayers, Singings, and all manner: of Divine Worthips whatfoever fhould not be performed without lighted Candles,or Torches.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
10. Now the Bafis; and foundation of all the Elements, isthe Earth, for that is the object, fubje&, and receptacle .of all Celeftiallerayes, and OF Occult Pbilofophy. influencies; init are contained the feeds,and Seminall vertues of all things; and therefore itis faid to be Animall, Vege- table, and Minerall. It being made fruitfull by the other Ele- ments, and the Heavens, brings forth all things of it felf- Tt re- ceives the abundance of all things, and is, as it were the firft fountain,from whefice all things fpring, it is the Center,foun- dation, and mother of all things.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
11. Take as much of it as you pleafe, feperated, wafhed, depurated, fubtilized, if you let it lye inthe open Aire a little while, ic will, being full, and a- bounding with Heavenly vertues, of it felf bring forth Plants, Worms, and other living things, alfo Stones, and bright {parks of Metals.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
12. Water, and Aire are not lefs efficaciousthen the former ; neither is nature want- ing to work wonderfull things in them. There is fo great a neceffity of Water, that without it no living thing can live. No Hearb, nor Plant whatfoever, without the moiftening of Water can branch forth.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
13. In i£ is the Seminary vertue of all things, efpecially of Animals, whofe feed is manifeftly wate- The feeds alfo of Trees, and Plants, although they are earthy, müft notwithftanding of neceffity be rotted in Water, before tfiey-can be fruitfull ; whether they be imbibed with the iffoifture of che Earth, or with Dew, or Rain, or any other W ater that is on purpofe put to them.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
14. For Zofes writes,that only Earth, and Water bring forth a living foul. But he af- cribesa twofold production of thingsto Water,vis. of things fwimming inthe V Vaters, and of things flying in the es above（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
15. Chrift himfelf teftified to Nicodemus. Very great alfo is the vertue of itin the Religious Worfhip of God, in expiations, and purifications; yea,the neceffity of it isno le then that of Fire. Infinite are the benefits, and divers are the ufes thereof, as being that by vertue of which all things fübfift , are gene- rated nourifhed,and increafed.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
16. Thence it was that 7 ba/er of Miletus, and Hefied concluded that Water was the béginning of all things, and faid it was the firft of all the Elements, and the moft potent, and that becaufe it hath the maftery over all the reft. For, as P/izy faith, Waters fwallow up the Earth, extinguifh flames, afcend on high, and by the ftretching forth of the clonds,challenge the Heaven for their own: the fame falling down become the.Caufe of all things that grow in the Earth.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
17. Very many are the wonders that are done by Waters, according to the Writings of P/izy, Solinus, and many other Hiftorians, of the wonderfull vercue whereof, Ovid alfo makes mention in thefe Verfes.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
18. 9ofephus alfo makes relation of the wonderfull nature of a cer- tain river betwixt Arcea,and Raphanea, Cities of Syria: which runs with a full Channell all the Sabboth Day, and then ona fudden ceafeth, as if the fprings were (topped, and all the-fix dayes you may país over it dry-fhod: but again onthe fea-（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
19. The Gofpel * alfo teftifies ofa fheep- poole, into which whofoever ftepped fitft, after the Water was troubled by the Angel, was made whole of whatfoever difeafe he had.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
20. Paufunias alfo reports, that in Lycezs, a mountain of Arccdia,there was a {pring called _Agria, to which, as often —as the drynefs of the Region threatned the deftruction of fruits. Jupiters Prieft of Lycems went, and after the offering of Sacrifices,devoutly praying to the V Vaters of the Spring, hold- ing a Bough of an Oke in his hand, pot it down to the bor- tome of the hallowed Spring; Then the waters being trou- bled, a Vapour afcending from thence into the Air was blown into Clouds, with which being joyned together, the whole Heaven was overfpread（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
21. It remains that I {peak of the Aire. This is a vitall fpirir, , paffing through all Beings, giving life, and fubfiftence to all things, binding, moving, and filling all things. Hence itis that the Hebrew Doctors reckon it not amongft the Elements, but count it asa Afedium or glew, Joyning things together, and as the refounding fpirit of the worlds in(trument.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
22. It immedi- * atly receives into it felf the influencies of all Celeftiall bodies, and then communicates them to the other Elements, asalío to all mixt bodies: Alfo it receives into it felfjas if it were a divine Looking: glafs, the fpecies of all things, as well naturall, as ar- tificíall,as alío of all manner of fpeeches, and retains them;（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
23. And carrying them with it,' and entering into the bodies of Men, and other Animals, through their pores, makesanIm- preffion upon them, as well when they fleep, as when they be awake, and affords matter for divers ftrange Dreams and Di- vinations. Hence they fay itis, that a man paffing by a place where a man was {lain,or the Carkafe newly hid,ismoved with fearand dread ; becaufe the Aire in that place being full the dreadfull fpecies of Man-flaughter, doth, being breathed in, move and trouble the fpirit of the man with the like fpeci- es, whence it isthat he comesto be afraid.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
24. Whence it is, that many Philofophers were of opinion that Aire is the caufe of dreams, and of many other impreffions of the mind, through the prolonging of Images, orfimilitudes, or Ípecies (which are fallen from things, and fpeeches, multiplyed in the（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
25. multiplyed in the very Aire)untill they come to the fenfes,and then to the phan- - tafy,and foul ofhim that receives them,which being freed from cares, and no way hindred, expecting to meet füch kind of {pecies, is informed by them.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
26. For the fpecies of things, al- though of their own propernature, they are carrved to the enfes of men , and other animals ín generall, may notwith- itanding get fome impreffion from the Hcaven, whileft they by reafon of which, together with the aptnefs and difpofition of himthat receives them, they may be carryed to the fence of one,rather then of another.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
27. And we fee how by the South wind the Air is condenfed into thin clouds, in which, as in a Looking: glafsare reflected -reprefentations at a great diftance of Cafiles, Mountains, Horfes, and Men, and other things; which when the clouds are . gone, prefently vanith.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
28. a Rainbow- is conceived ina cloud of the Aire, asina Looking-glafs.. And A/bertws faith, that the effigies of bodies may. by the ftrength of nature, in a moift Aire be eafily repre- fented,（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
29. In like manner,by the artificialnefs of fome certain Look- ing-glaffes, may be produced at a diftance in the Aire, befide the Looking-glaffes, what images we pleafe ; which when ig- norant men fee, they think they feethe appearances: of {pirics, -（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
30. And itis wellknown,i£ ina dark place where there is no light but by the coming in of a abeam of the Sun fomewhere through alitle hole; a white- paper,or plain Looking-glafs be fet up againft that light, that there may be fecn uponthem, whatfoever thingsaredone without, being (hined upon by the Sun.（《Three Books of Occult Philosophy》·Agrippa·元素、自然物与三界）
31. And all thefe, and many more, and greater then thefe are grounded in the very nature ofthe Aire, and have their reafons, and caufes declared in Mathematicks,and Opticks.（《Three Books of Occult Philosophy》·Agrippa·空气与光学）
32. And as thefe re- femblances are refle&ed back to the fight, fo alfo fometimes to the hearing, as is manifeft in the-Echo. But there are more fecrét arts then thefe, and fuch whereby any one may ata very remote diftance hear, and underítand what another 7 {peaks, or whifpers foftly.（《Three Books of Occult Philosophy》·Agrippa·空气与光学）



## I：核心解释

1. 本 skill 只读《Three Books of Occult Philosophy》中「Agrippa·元素、自然物与三界」所管的主题：四元素、自然物、天界与地界。
2. R 节的原句是文本陈述或条件：先说明书中在讲什么、适用条件是什么，再谈倾向；不要把每句都读成条件句，也不把文本陈述升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Picatrix 用 Source Library AI 英译 v1.0.0（未经审校）；Agrippa 用 1651 年 OCR 文本；两书并陈，说法不同各标出处。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些文本/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到西方秘学的相关文本/材料，问「Agrippa·元素、自然物与三界」在书里到底怎么读。
2. 用户把「Agrippa·元素、自然物与三界」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「Agrippa·元素、自然物与三界」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 做文本解读 | 元素/性质问题 | R1–R32 对应与四元素性质 |
| 3 逐条对照 | 用户所问的物 | 对应关系或「R 无」 |
| 4 引用层级 | R 句 | 篇名/1651 OCR 边界/原文形态 |
| 5 收口 | 对照结果 | 原句/关系/缺项/不操作 |

1. **过闸门**：用户是否显式点名 Agrippa/阿格里帕/Three Books of Occult Philosophy/西方秘学；没有 → 整行不显示。
   🔴 **CHECKPOINT**：泛化词（元素、自然、魔法）单独出现不激活。

2. **只做文本解读**：
- 用户问四元素、性质、混合或对立时，按 R1 列「Fire/Earth/Water/Air」为万物原始元素，按 R2 说明元素不纯、可相互转变，按 R3 列各元素一对性质（Fire hot/dry、Earth dry/cold、Water cold/moist、Air moist/hot），按 R4 列相反性质与重/轻（Earth/Water 重、Air/Fire 轻）。 R5 说明复合元素可作为自然魔法的基础。
- R6 说明天上火与地狱火的性质差异。
- R7 说明火土足以行奇事、火主动土被动。
- R8 说明光/火与灵性力量的关系。
- R9 说明古代圣贤以点烛/火炬行祈祷与崇拜。
- R10 说明土为元素根基/万物母体。
- R11 说明取土得天德可自生植物虫石金属。
- R12 说明水/气同样有效，水为生命与植物必需。
- R13 说明水中含万物种子之德、种子需水腐熟。
- R14 说明土水带出活魂、水有两重产物。
- R15 说明水在礼拜净化中的德用与万物赖以存续。
- R16 说明古希腊哲人以水为万物始源/最强元素。
- R17 说明水行诸多奇迹有史家诗人记述。
- R18 说明安息日河流的反复满流/干涸记载。
- R19 说明羊池/泉水治病记载。
- R20 说明 Agria 泉祈雨/水汽化云降雨。
- R21 说明气为生命精灵/世界媒介。
- R22 说明气受天体影响并传其他元素/如镜收存形相。
- R23 说明气入体致梦与凶地恐惧。
- R24 说明气是梦/心灵印象之因。
- R25 说明空气中形相入感官/幻想/灵魂。
- R26 说明形相受天界印相并依适合性入某人感官。
- R27 说明空气如镜反射远景。
- R28 说明彩虹与湿空气呈像。
- R29 说明人工镜片在空气投影被误认灵体。
- R30 说明暗室小孔日光在白纸/镜上映室外影。
- R31 说空气成像根于数学/光学。
- R32 说回声与远距听觉秘术。。
   🔴 **CHECKPOINT**：不把古代元素论当成现代化学事实。

3. **逐条对照**：把用户问题映射到一条 R 句；用户问「某物属哪元素」时，只引 R 中的对应关系或说明 R 节没有该物，不凭现代常识补表。

4. **引用层级**：标明这是 Agrippa 的文本陈述（尽量给 Book I + 篇名，无法确认不补造），引「Agrippa·元素、自然物与三界」；Agrippa 用 1651 OCR，重要断句回页图核。遇到 OCR 错字（如 Fire 的拼写）不静默改写，必要时给原文形态。

5. **收口**：给「对应原句 + 性质/对立关系 + 缺项」；不提供炼金、改运或现实操作步骤。

**完整输出样例（假设问题：Agrippa 的火元素是什么性质？）**：
- perspective：这是文本元素论题，只按 Agrippa 的旧自然哲学读法，不把它当现代化学。
- insight：R1 说四元素为 Fire/Earth/Water/Air 是万物原初；R3 说 Fire is hot and dry；R4 说 Fire 与 Water 相反、Fire 与 Air 属轻。只展开 R1/R3/R4，不全量铺陈。
- action：若问现实炼金/仪式操作，说明越界；可回查 1651 OCR 并回页图核。
- condition_match：已核 R1/R3/R4；missing_info：若问章号，只到篇名不补造。
自然语言答段：据《Three Books of Occult Philosophy》Book I（1651 OCR，引文保留 Aire 等 OCR 形态），四元素是 Fire/Earth/Water/Aire；其中 Fire is hot and dry（R3），并与 Water 相反、与 Aire 同属 light（R4）。这是旧自然哲学，不是现代元素周期表。
（不把 OCR 当现代化学、不提供炼金操作。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把四元素论当现代化学 | 用元素周期表/物理阐释 Agrippa | 标明这是 1651 文本的旧自然哲学，不作现代事实 |
| 编造某物的元素归属 | R 无该物却给对应 | 只引 R 已列关系；缺就明说缺依据 |
| 把「相反」说成任意对立 | 只说火克水，不引性质对 | 按 R3/R4 先给性质与重/轻，再谈 opposition |
| 给出炼金/仪式操作 | 由元素关系推导做法 | 只作文本解释，不给现实操作或效果承诺 |

**如果 X 失败 → Y**：
- 如果把四元素论当现代化学 → 标明这是 1651 文本的旧自然哲学，不作现代事实。
- 如果编造某物的元素归属 → 只引 R 已列关系；缺就明说缺依据。
- 如果把「相反」说成任意对立 → 按 R3/R4 先给性质与重/轻，再谈 opposition。
- 如果给出炼金/仪式操作 → 只作文本解释，不给现实操作或效果承诺。


**边界规则**：
1. 只给文本条件与历史读法，不写「一定/必然/注定」，不承诺超自然效果。
2. 不替用户做医疗、法律、投资或职业决定。
3. R 节无 Book/Chapter 或现代对应时，明说缺依据，不补造。
**自查清单**：
- [ ] 是否显式点名 Agrippa/西方秘学？
- [ ] 是否按所问 R 编号核对（只在相关处展开四元素、性质、相反、轻重），不把按需作答变成全量铺陈？
- [ ] 是否不把古代元素论当现代化学？
- [ ] 是否不给炼金/仪式操作？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

- 从本 skill 的 R 节选一条原句，写出它要求的文本/材料条件，并标出你手上缺哪一项。
- 找一句书里的断语，改写成「原书在某条件下这样说」，不当作对某人的事实判断。

## 🚫 反例黑名单（不要做的事）

1. 只抓一个术语/一颗星/一句赋文就下整盘或现实结论。
2. 把「Agrippa·元素、自然物与三界」之外的其他体系（八字、奇门、星座等）混进来解释。
3. 用古书断语给用户贴标签；编造原书没有的改运方法或出处。
4. 不得把 1651 OCR 当现代化学；不核页图不引用误读；不得把 R5–R11 的炼金线索当现实操作指令。

## 灰色地带

- 原书同一主题有不同说法时，两说并列并各标篇名/出处，不替原书调停。
- 用户只给部分资料时，先区分文本题与择时题；只有涉及具体天文时刻且资料不足时才停下要缺项。
