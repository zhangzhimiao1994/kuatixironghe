---
name: occult-agrippa-elements
description: 当用户显式请求西方秘学并问及「Agrippa·元素、自然物与三界」时使用；依据《Three Books of Occult Philosophy》中四元素、自然物、天界与地界的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
input_schema:
  required: [user_message]
  optional: [question, element_or_object, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·元素、自然物与三界

**来源**：`sources/agrippa-three-books.txt`（《Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-elements.md](references/occult-agrippa-elements.md)

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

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

1. **过闸门**　输入：用户原话 → 输出：是否进入 + 所问元素/现象类型。
   - 核对用户是否显式点名 Agrippa/阿格里帕/Three Books of Occult Philosophy/西方秘学；没有 → 整行不显示。
   🔴 **CHECKPOINT**：泛化词（元素、自然、魔法）单独出现不激活；若属中医五行、现代化学或其他体系则直接不激活。

2. **只做文本解读**　输入：元素/性质/自然现象问题 → 输出：对应 R1–R32 原句与四元素性质对照（速查见 [references/occult-agrippa-elements.md](references/occult-agrippa-elements.md) §A–§B）。
   - 用户问四元素、性质、混合或对立时，按 R1 列「Fire/Earth/Water/Air」为万物原始元素，按 R2 说明元素不纯、可相互转变，按 R3 列各元素一对性质（Fire hot/dry、Earth dry/cold、Water cold/moist、Air moist/hot），按 R4 列相反性质与重/轻（Earth/Water 重、Air/Fire 轻）；按 R5 说明复合元素还原纯简后为自然魔法基础。
   - 问火：按需引 R6（天上火与地狱火差异）、R7（火主动土被动）、R8（光/火与灵性力量）、R9（古代点烛/火炬崇拜）。
   - 问土：按需引 R10（土为元素根基/万物母体）、R11（洁净之土受天德自生植物虫石金属）。
   - 问水：按需引 R12–R15（生命与植物必需、种子之德、土水活魂与水两重产物、礼拜净化）、R16–R20（泰勒斯始源说、古史水奇迹、安息日河、羊池、Agria 泉祈雨）。
   - 问气与光学：按需引 R21–R26（生命精灵/世界媒介、承接天体影响、如镜收存形相、致梦与凶地恐惧、形相入感官）、R27–R32（云镜反射、彩虹、人工镜投影被误认灵体、暗室小孔成像、归于数学与光学、回声与远听）。
   🔴 **CHECKPOINT**：只展开所问元素/现象对应的 R 编号，不全量倾倒 R1–R32；严禁把古代元素论当成现代化学或物理事实。

3. **逐条对照**　输入：用户所问具体事物 + R 句 → 输出：原书对应关系或「R 节未载」标缺。
   - 把用户问题映射到对应 R 句并填写入 [references/occult-agrippa-elements.md](references/occult-agrippa-elements.md) §C2 对照表；用户问「某物属哪元素」时，只引 R 中的对应关系或说明 R 节未载，不凭现代常识补表。

4. **引用层级与版本标注**　输入：已选 R 句 → 输出：卷名/篇名 + 1651 OCR 形态提示。
   - 标明这是 Agrippa 的文本陈述（尽量给 Book I + 篇名，无法确认不补造），引「Agrippa·元素、自然物与三界」；Agrippa 用 1651 OCR，重要断句回页图核。遇到 OCR 错字（如 `V Vater`、`Aire`、`fpecies`）不静默改写，必要时给原文形态。

5. **收口成文与边界核查**　输入：对照结果 + 缺项 → 输出：速览 + 原句 + 性质/对立关系 + 缺项 + 边界与可打勾行动。
   🛑 **CHECKPOINT**：用户要求由四元素推导炼金配方、祈雨/净化仪式或现实操作步骤时，必须停在文本解读层，绝不提供现实操作指令或效果承诺。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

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

1. **四元素性质表**：不看原文，用 R1–R4 默写火/土/水/气各自的两种性质、对立关系与轻重主被动，再回查 R3–R4 纠错。
2. **转化链还原**：用 R2 写出「土→水→气→火→气→土/石/硫」的相互转化过程，并标注哪一句说明感官元素皆非纯粹。
3. **文本与现代分栏**：针对 R11（洁净之土自生植物虫石）与 R30–R31（暗室小孔成像与光学），各写一段「书里说法」与「现代边界」，区分旧自然哲学记述与现代实证。
4. **误读改写**：把「火克水、土克风，所以火元素人不能和水元素人合作」改写成符合 R3–R4 边界的文本读法（不给真人贴元素标签）。
5. **缺项练习**：假设用户问「Agrippa 说塑料/咖啡属于哪种元素」，按本 skill 写出 `missing_info` 与退回话术，不凭现代常识补表。

## 🚫 反例黑名单（不要做的事）

1. 把 Agrippa 的四元素论（R1–R4）当成现代化学元素周期表或物理学实证结论。
2. 只说「火克水」却漏掉 R3 的性质对（hot/dry vs cold/moist）与 R4 的轻重/主被动区分。
3. 把中医五行（金木水火土）、八字或现代星座四象限混入 Agrippa 四元素解释。
4. 凭记忆为 R 节未提及的具体现代物品编造元素归属，不标「R 节未载」。
5. 把 R5（复合元素还原纯简）、R11（土自生金属）或 R20（祈雨）改写成现实炼金配方或仪式操作步骤。
6. 擅自修改 1651 OCR 原拼写（如 `V Vater`、`Aire`）后冒充逐字原文，或用四元素给真人贴性格标签。

## 灰色地带

- **R29–R31 的「光学/数学」解释**：Agrippa 明确将暗室小孔成像与空气镜象归因于 Mathematicks 与 Opticks，并指出无知者误把人工镜投影当作灵体；回答时应如实呈现其理性/光学一面，不将其全盘贴上迷信标签，也不等同于现代物理教科书。
- **同一元素在不同章的多重面向**：例如火既有 R6 的天上火/地狱火区分，又有 R9 的礼拜点烛用法；回答时按用户所问精准选 R，两说并列不压扁。
- **古史奇迹记载（R17–R20）**：安息日河、羊池、Agria 泉祈雨属于 Agrippa 引述古史与经文的自然奇事记述；应标明「书里转述的古史例证」，不作现代真伪裁决或操作指南。
- **用户只问部分元素或跨卷关联**：若只问单元素则只展开对应 R；若延伸至行星归属或护符制作，标明超出本 skill 范围并转相应 Agrippa 分题 skill。
