---
name: horary-judgement-method
description: 当用户显式请求卜卦占星并问及「问卦总则：起盘、考量与判断次序」时使用；依据《Christian Astrology》中起盘、问卦条件、判断次序、成事/不成事的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定；术语问句算显式。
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

# 问卦总则：起盘、考量与判断次序

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-judgement-method.md](references/horary-judgement-method.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用卜卦占星讲讲「问卦总则：起盘、考量与判断次序」这条怎么看，原书依据是什么？
- 我在看卜卦占星，问题落在「起盘、问卦条件、判断次序、成事/不成事」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名卜卦占星 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. And if the or the Degree afeending be in thofe degrees - we call Voyd, be the Native or Querent faire or foule, his un- deritanding will be fmall, and his judgement lefle then the world fuppofeth, and the more thou conferred with him, the grener defe& fhalt thoirfindein him.（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
2. matter at that not concerning the feventh houfe, but belonging to any other houfe, it's an argument the judgment of theAftrologer will give fmall content, or any thing pleafe the Querent 5 for the feventh houfe generally hath fignification of the Artift.（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
3. I2 In the feventh either corrupts the judgement of tlie Atfro- legery or is a Signe the matter propounded will come from one misfortune to another* If the Lord of the Afcendant be ComBuft, neither queftion propounded will take, or the Querent be regulated.（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
4. . Having .well confidefed the leverall applications and fepara- tio»s of the Lords of thofe houfes fignifying your queftion, as alfo the }) ,the Scite of Heaven and quality of the afpeft the 2> , . and each Significant hath to other, you may begin to judge and ? confider whether thething demanded wil come to paflevea or n° 5-ii\What5 °r w^°^e nieanes, the time when, and whether ^Dwillbegoodforthequerent to proceed further in his de¬ mands yea or no.（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
5. ¥0 know whether d thing demanded will be brought to perfection H E * Ancients have delivered unto us, that there are four iWayes or meanes, which difeover whether ones queftion An IntroduStion to Ajlrologic. 125 or the thing demanded fhall be accomplifhed yea or nof.（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
6. Firft, by Conjunction when as therefore you find the Lord of cinjunSioru the Afcendant,and Lord of that honfe which fignifies the thing demanded, haftening to a d, and in the firft ho life, or in any Angle, and the ffgnifoaters meet with no prohibition or rcfrena- t forty before they come to perfeft d ; you may then judge, that the thing fought after, (hall be brougnt to paffe without any manner of let or impediment, the foOner, if the Significators be fwift in motion, and Effentially or Accidentally ftrong;（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
7. Things are alfo produced to perfe&ion, when the Signifi- ^ cators apply by □ afpeft, provided each Planet have dignity ar^ <P • in the Degrees wherein they arc, and apply out of proper and good Houfes, otherwife not. Sometimes it happens, that a matter is brought to paffe when the Significators have apply- ed by cP, but it hath been, when there hath been mutual 1 re* ception by Houfe, and out offriendly Houfes, and the }) fepe- rating from the Significator of the thing demanded, and ap¬ plying prefently to the Lord of the Afeendant, I have rarely (een any thing brought to perfe£tibn by this way of oppoliti- on; but the Querent had been better the thing had been un¬ done : for if the Q^ieftion was concerning Marriage, the par¬ ties feldome agreed,but were ever wrangling and jangling,each 5 party repining at hite evil! choyce,laying the blame upon their covetous Parents, as having no minde to it themfelves : and if the QJjefiion was aboutTortion or Monies, the querent did its true, recover his Money or Portion promifed, but it coft him more to procure it in fuit of Law, then the debt was worth, &c. and fo have I feen it happen in many other things, See.（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
8. Matters are alfo brought to perfection, when as the two principall Significators doe not behold one another, but both caft their feverallAfpeCts to a more weighty Planet then them-* felves, and they both receive him in fome of their effentiall dignities ; then fhall that Planet who thus collects both their Lights, bring the thing demanded to perfection: which fig- nifies no more in Art then this, that a Perfon fomewhat inte- reffed in both parties and deferibed and fignified by that Pla¬ net, fhall perfornie, effeCt and conclude the thing which other* wayes could not be perfected : As many times you fee two fall at variance, and of themfelves cannot think of any way ofao* commodation, when fuddenly a Neighbour or friend acciden¬ tally reconciles all differences, to the content of both parties: And this is called ColleHion•（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
9. Laftly, things are fometimes perfected by the dwelling of Planets in houfes,z>i&.when the Significator of the thing deman¬ ded is,cafpally pofited in the Afcendant; as if one demand if he fhall obtaine fuch a Place or Dignity, if then the Lord of the tenth be placed in the Afcendant, he fhall obtaine the Benefit, Office, Place or Honour defired ; This rule of the An¬ cients holds not true, or is confentanious to reafon: except they will admit, that when the 1 , befides this dwelling in houfe, doth transferre the light of the Signified or of the thing defired, to the Lord of the Afeendant; for it was well cbferved that the applictaion of the Sigmficators (hew inclination of the parties, but reparation ufually privation ; that is, in more plaine termes, when you fee the principall Significators of the. Querent, and thing or party qnefited after feperated,there's then little hopes of the effeftingor perfe&ing what is deilred, ('not- withftanding this dwelling in houfesj but if there be applica¬ tion the parties feeme willing, and the matter is y et kept on foot, and there is great probability of perfetting it, or that things will come to a further treaty.（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
10. When the Significator* both of Querent and Quefited are fepa- rated from d or ^ or A afpeCts of each other, and fome one Planet or other doth feparate himfelfe from one of the Signifi- cators, of whom he is received either by Houfe, Triplicityor Terme, and then this Planet doth apply to the other Signified.- tor by d or afpeCt, before he meeteth with the cf orafpeCfc of any other Planet, he then tran dates the force, influence and vertue of the firft Significator to the other, and then this inter¬（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
11. Confider what houfe the Planet interpofing or tranflating the nature and light of the two Planets is Lord of,and deferibe him or her, and fay to the party, that fuch a party fhall doe good in the bufinefie of, &c. viz. if Lord of the fecond, a good Purfe effeCts the matter j if Lord of the third, aKinfmanor Neighbour; and fo of all the reft of the Houfes: of which more fhall be faid in the following Judgments.（《Christian Astrology》·问卦总则：起盘、考量与判断次序）
12. A s the Afeendant reprefents the perfon of the Querent, and the lecond his Eftate, the third his Kinred, the fourth his Father, the fifth his Children, the fixth his Servant or Si ck- neffe, the feventh his Wife, the eight the manner of his Death, the ninth his Religion or journeys, the tenth his Eftimation or hnour, the eleventh his Friends, the twelfth his iecret E- ne So you muft alfo underftand, that when one askes concer¬（《Christian Astrology》·卜卦判断法）
13. you muft alfo underftand, that when one askes concer¬ ning a Woman or any party fignified by the feventh Houfe and the Lord thereof, that then the 7* Houfe fhall be her Afeen¬ dant and fignifie her perfon, the eight Houfe (hall fignifie her Kftate and be her fecond, the ninth Houfe (hall fignifie her Brethren and Kindred, the tenth (hall reprefent her Father^ eleventh her Children or whether apt to have Children, the twelfth her Sickneffe and'Servants, the firft Houfe her Sweet¬ heart, the fecond Houfe her Death, the third her Journey, the fourth her Mother, the fifth her Friends, the fixth her forrow,（《Christian Astrology》·卜卦判断法）
14. Houfe, the next his fecond Houfe, and To continuing round a- bout the whole Heavens or twelve Houfes. If a queftion be made of a King, the tenth is his firft houfe, the eleventh his fecond, and fo orderly : but in Nativities, the Afcendant ever fignifieth the party borne, whether King or Beggar: Thefe things preceding being wel underftood,you may（《Christian Astrology》·卜卦判断法）
15. not that it is neceflary you have all that is wrote,in your memoryexattly,but thatuyou be able to know when you are in an errour, when not; when to judge a que- ftion$ when not: I (hould alfo have (hewed how to take the（《Christian Astrology》·卜卦判断法）
16. if a King propound an A^rohgicall Queffion^ the Afcendant is for him, as well as for any meaner party; and all the houfes in order, as for any vulgar perfon: For Kings are earth, and no more then（《Christian Astrology》·卜卦判断法）
17. If the Significator of the Querent, or the Mfon5 and Signified- ten* of the thing looked after, be joyned to any Planet who col¬ lets the light of both Planets, be he an Infortune or inform-1 irate, hedeflroyes the matter, and permits it not to be accom- pliflied, unleffe himfelfe receive both the Significator s 5 if he re¬ ceive one ondy of them, it matters not, the matter will not be- performed.（《Christian Astrology》·判断法）
18. Coniider likewife, whether the Significator of the Querent be in the houfe of the thing dtrhred, or going to d of his Lord, ’ this intimates the Querent is going to the thing quelited after y if the Significator of the thing demanded be found in the Afcen- dant$ or haifeningjto the d of the Significator of the Querent,* at imports the matter enquired of, or thing ddired fhall come to the Querent, receptions not with handing, the 2 and other（《Christian Astrology》·判断法）
19. If the Quereni fbould continue Rich, > ■■ This I refolved by thecufp of the fecond,which being a Sign* fixed, and ® in it, and Win his exaltation and Angular, and< 9 theDi^ofitor ofd" , and the D in 515 a hrme and [table Sign, I judged he would continue in a plentifull eftate, and that the riches God-fhould bldle him withall would be permanent 5 I meane, he would (till have a competent fortune,and not be re- duced to poverty or want. . -（《Christian Astrology》·判断法）

## I：核心解释

1. 本 skill 只读《Christian Astrology》中「问卦总则：起盘、考量与判断次序」所管的主题：起盘、问卦条件、判断次序、成事/不成事。
2. R 节的原句是条件句：先说明每句在什么条件下说，再谈倾向；条件不齐时不把原文句子升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Christian Astrology 只取 Book I 基础与 Book II 问卦；Book III 本命法不在本 skill 范围内。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些盘面/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到卜卦占星的相关盘面/材料，问「问卦总则：起盘、考量与判断次序」在书里到底怎么读。
2. 用户把「问卦总则：起盘、考量与判断次序」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「问卦总则：起盘、考量与判断次序」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 收问题/盘面 | 问题与材料 | 盘面字段或文本题标记 |
| 3 先过考量/文本核对 | 盘面或 R 文本 | Void/受制/Combust 状态或条件 |
| 4 定象征星/次序 | 盘面与 R 或文本 R | 象征星/相位/成事法对照或文本条件 |
| 5 收口 | 条件对照 | 成事/不成事/条件不足倾向 |

1. **过闸门**　输入：用户原话 → 输出：是否进入本 skill（未过则整行不显示）。
   - 核对是否显式出现「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」或明确卜卦术语问句。
   🔴 **CHECKPOINT**：泛化词（占星、星盘、星座、运势、出生信息）单独出现 → 整行不显示、不引原书、不下结论。

2. **收齐问题与盘面**　输入：问题与已有材料 → 输出：文本题/盘题归类 + 盘面字段或 `missing_info`。
   - 盘题收齐：所问之事、提问时刻（公历/农历+时区）、地点、已有星盘（上升、宫位、行星位置）。
   - 只问「判断法是什么」或术语的文本题走文本分支：不索要时间、地点或盘面，按 R1–R19 对判断次序、考量与成事条件做文本核对；缺盘只做文本读法，不硬起盘。
   🔴 **CHECKPOINT**：盘题缺时刻、时区或地点 → 停在文本读法与缺项清单，严禁给上升与宫位结论。

3. **先过考量关**　输入：盘面上升度数、七宫状态、上升主星状态 → 输出：考量关核对表（对照 [references/horary-judgement-method.md](references/horary-judgement-method.md) §B1）。
   - 按 R1–R3 与 R15 逐条核对 Void 度数、第七宫受制或主星逆行、Asc 主星 Combust 等考量；逐条标「有/无/缺资料」。
   🔴 **CHECKPOINT**：考量关未过或关键字段缺失 → 停在考量警示与条件层，严禁跳过考量进入成事断定。

4. **定象征星并排判断次序**　输入：通过考量关的盘面（或文本 R 条目） → 输出：象征星定位、成事法与阻碍核对表（对照 [references/horary-judgement-method.md](references/horary-judgement-method.md) §B2–§C1）。
   - 问者取 Asc 主星，所问之事按其宫位取宫主星（按 R12 十二宫定位；问七宫所指之人按 R13 转宫法，以 R14 核对循环、国王示例与本命例外，以 R16 区分国王自问仍以上升为本人），月亮为共象征星；再看两主星入相/出相、相位、宫位强弱、接纳/尊贵与阻碍。
   - 按 R4–R11 核对成事法（合相 R6、刑相/对分 R7、集中光 R8、宫内驻留 R9、光转移 R10 及中介星宫位 R11）、按 R17 核对集中光凶星不接纳双方时破坏成事、按 R18 核对谁向谁去、按 R19 示例核对宫头/宫内/擢升/角宫/月亮的判断次序；当前 R 节缺起盘法与六合/三合成事句，用到须明说缺依据。

5. **收口**　输入：考量结果、成事法对照与缺项 → 输出：终稿（含 `perspective`/`insight`/`action`、`condition_match`、`missing_info`）。
   - 盘题给「成事/不成事/条件不足」倾向 + 关键条件 + R 编号 + 边界；文本题给「判断次序 + R 条件 + 出处 + 缺依据」；不承诺结果、不给应期、不替用户做决定。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设材料，仅示范）**：
- perspective：这是签约问卦盘题，R 只给考量与成事条件，不能保证签约成败。
- insight：假设已给上升主星与七宫主星，尚未给相位；先按 R1–R3 标 Void/受制/Combust 的「有/无/缺资料」，再按 R4–R11 列成事法、R12–R14 取象征星、R18/R19 列谁向谁与判断次序。
- action：请补两主星相位、宫位强弱与月亮状态；材料不足只列条件。
- condition_match：已核象征星取法（R12–R14）与成事法清单（R4–R11）；missing_info：R1–R3 的 Void/受制/Combust、R17 中介星/阻碍、两主星相位与宫位强弱资料未齐。
（不造应期或现实保证。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 跳过考量直接断成事 | 不看 Void/Combust/受制，直接说会成 | 退回 R1-R3，先列考量结果，再谈成事法 |
| 单相位当保证 | 只凭一个合相/刑相就给肯定结果 | 同时核两象征星尊贵、宫位、接纳、月亮与阻碍；缺项写条件不足 |
| 拿 Book III 本命材料断卜卦 | 用寿夭/父母本命段回答问题 | 只用 Book I/II 的卜卦材料；无原句就说缺依据 |
| 给应期或替用户决策 | 说何时一定成、该不该离婚/换工作 | 只给倾向、条件与边界，现实决策交还用户与专业意见 |

**如果 X 失败 → Y**：
- 如果准入条件核验失败（无显式卜卦词或属其他体系）→ 本体系整行不显示，不引原书、不下结论。
- 如果考量关核验未过（出现 Void 度数、七宫受制、Asc 主星 Combust）或相关字段缺失 → 退回第 3 步标明警示或 `missing_info`，不进入成事断定。
- 如果问到起盘算法或六合/三合成事原句（本 skill R 节未命中）→ 明说「本 skill R 节无对应句」，不凭记忆补造。
- 如果用户要求以单一相位/驻留直接断必然成事、给确定应期或替其决策 → 停在条件对照层，列出阻碍与缺项，现实决策交还用户。
- 如果涉及就医、用药、危机、法律或重大财产决定 → 优先给出现实专业/急救路径，仅保留历史文本边界说明。


**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语或现实保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. 当前 R 节没有起盘法与六合/三合成事法；用到时必须明说「本 skill 的 R 节无对应句」，不补造。
**自查清单**：
- [ ] 是否先过 Void/受制/Combust 考量？
- [ ] 是否定象征星并说明判断次序？
- [ ] 是否按 R 节列成事法（含 R10 光转移、R11 中介星说明、R12 宫位定位、R13 转宫法、R14 转宫示例/本命例外、R15 何时判断/不判断、R16 国王自问、R17 集中光凶星不接纳则破坏、R18 谁向谁、R19 示例判断次序），并标出缺起盘、六合、三合？
- [ ] 是否不给应期、不替用户决策？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **考量关实操**：给出一张盘（上升落 Void 度数、土星落七宫、非七宫问事），按 R1–R3 逐条写出考量判定，并说明为何此时应停在条件层。
2. **转宫演练**：按 R12–R14、R16 分别写出「问妻子的钱财」「问国王的财务」「国王本人问事」各自应取哪一宫作为第一宫与第二宫。
3. **集中光 vs 光转移**：对照 R8、R10、R11、R17，列出集中光（Collection）与光转移（Translation）的成立条件，以及中介星为凶星且仅接纳一方时的结果。
4. **出相与驻留**：读 R9 与 R18，说明当两主星已出相（Separation）但所事主星落上升时，为什么原书认为希望渺茫。

## 🚫 反例黑名单（不要做的事）

1. 跳过 R1–R3 的 Void 度数、七宫受制、Asc 主星灼伤考量关，直接进入成事断定。
2. 只凭单一合相、刑相或宫内驻留就保证成事，忽略入相/出相（R9）、尊贵、接纳与阻碍（R6/R17）。
3. 把本 skill R 节未载的六合/三合成事法或起盘算法当成原书已引条文补造出来。
4. 拿 Book III 本命法材料（如本命寿夭/父母）来充当卜卦问事判断次序。
5. 混淆「问国王之事（十宫作其一宫，R14）」与「国王本人问事（上升为其一宫，R16）」。
6. 给出确定应期（具体年月）、替用户做婚育/职业/法律/投资决定，或混入八字/奇门/星座体系。

## 灰色地带

- **原书同一主题有不同说法时**：两说并列并各标出处与 R 编号，不替原书强行调停。
- **对分相（Opposition）成事**：R7 指出即使满足宫主互容与月亮传光而勉强成事，往往伴随争执或诉讼成本高于所得；输出时须同时写明「可成条件」与「代价警示」，不简化为「能成」。
- **盘面资料仅给一半（如只知主星落宫，不知入相/出相与度数）**：明确停在「条件不足」，列出待补字段（度数、入出相、接纳、阻碍），不按落宫猜成败。
- **同一盘出现多个成事线索又伴随阻碍**：按 R15/R17 并列有利与不利条件，不强行合成一边倒的结论。
- **术语题与盘题混问**：先给判断次序与 R1–R19 文本核对，再另列盘题所需字段。
