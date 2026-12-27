---
name: horary-house-2-riches
description: 当用户显式请求卜卦占星并问及「第二宫：财帛与所有物」时使用；依据《Christian Astrology》中财帛、动产、金钱与得失的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定；术语问句算显式。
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

# 第二宫：财帛与所有物

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-house-2-riches.md](references/horary-house-2-riches.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用卜卦占星讲讲「第二宫：财帛与所有物」这条怎么看，原书依据是什么？
- 我在看卜卦占星，问题落在「财帛、动产、金钱与得失」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名卜卦占星 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. Hoever interrogates, be his Condition what it will be. Kings Noble, Pricft or Layman^ the Afcendant, the Lord thereof and the 2> are his ftgnificators : and（《Christian Astrology》·第二宫：财帛与所有物）
2. Confider the Signe afcending on the Culp of the feeond Houfe, the Lord thereof, the Planet or Planets therein pofited, or afpe&ing the Lord of that houfe or Gulp thereof; the Part of Fortunes the Signe and place of Heaven where it is placed,（《Christian Astrology》·第二宫：财帛与所有物）
3. If the Lord of the Afcendant, or the 2> , and Lord of the fe¬ cund houfe, viz. of Subftance, be corporally joyned together*（《Christian Astrology》·第二宫：财帛与所有物）
4. Herein you mu ft obferve,that if theLord of the fecond houfe be in the fecond, the querent fhall obtain an Eftate by his owne labour and proper induftry 5 Jf the Lord of the fecond be pla- mdm the Afcendant, .he fhall unexpectedly come to a Fortune* all manner of Qiieftions. \ 6$ or without much labour attaine it.（《Christian Astrology》·第二宫：财帛与所有物）
5. If that the Lord of the fe cond or the }> doe promile fubilance by any afpeft they have to .each other3 you mufl confider from what Houle the afped is, or of what Houle the ]) is Lady of, or if neither of thele pro¬ mile Jubilance; fee to the® what houfe it is in,and what Houle of Heaven the Viftofer is Lord of.（《Christian Astrology》·第二宫：财帛与所有物）
6. From this houfe is required judgment concerning the eftate or fortune of him that asks the Qjjeftion, of his Wealth or Poverty, of all moveabk Goods, Money lent, of Profit or gaine, Ioffe or damage;（《Christian Astrology》·第二宫：财帛与所有物）
7. Firft, if you find the Planets all angular, ifs one good Signe of Subftance; if they be in fuccedant houfes, direft and fwift in> motion, it’s a good figne.-（《Christian Astrology》·第二宫：财帛与所有物）
8. ^ ,or be in cf with. <8> ,or if the Lord of the fecond be in the Af¬ cendant, or the .}) , or. Lord of the Afcendant in the fecond, or ?fany Planet transfer the light and vertue of the Lord of die fecond to the Lord of the Afcendant, or if benevolent Planets caft their ^ or A to the Cufpe of the Afcendant or @ , or any .lissdStarre of the nature of If and 9 , doe afeend with the cufpe of the fecond or ® be in with or neerto fuch a fix d Starre; or if If who is natural! fignificator of fubftance,or 9 ] who is naturally a fortune or Q> be in the fecond, and no in¬ fortune caft his afpeft unto them, or if you finde all the Pla* nets dire$ and fwift in motion/viz*') if their daily motion be more then what is affigned for their meane or middle motion,（《Christian Astrology》·第二宫：财帛与所有物）
9. If the Planets be in good houfes^ direft, and but moderate^ , 163 T/jf K efolutionof ly dignified in cflentiall Dignities, it’s an hopefull argument of an Eftate : Thofe Rules are general!.（《Christian Astrology》·第二宫：财帛与所有物）
10. If the Lord of the feventh houfe fortunate the Lord of the fecond, or the Gufp-of the houfe, or the ® y or that Planet which is pofited in the fecond3 let the Querent expe& Gods blefting, by meanes of a rich and good Wife, or the afliftance of Lome loving Woman : As alfo, if a Gentleman propound the（《Christian Astrology》·第二宫：财帛与所有物）
11. If the Lord of the eighth be that Planet who fortunates the Significators above named, the Qjterent fhall either have feme* Legacy bequeathed him by Teftament of a deceafed party, or a further encreafe of his Wives Portion, little by him expe&ed*' at time of his Queftion, or fhall goe uncompelled, and refide in Lome Country, where encreafe of fubftance fhall happen unto* him, viz, he fhall unexpectedly fettle himfelfe where formerly1 he had no intention, and there fhall thrive and grow rich,（《Christian Astrology》·第二宫：财帛与所有物）
12. If the Lord of the fecond be fortunate in the tenth houfe, or the Lord of the tenth and fecond be in reception, or the Lord ofthe tenth doe behold the Lord of the fecond or Cufpe of the fecond houfe, or a Planet therein,or the © with any benevo¬ lent configuration ; let the Querent endevour the lervice or im- ploymenc of lonie King, Prince, Nobleman, Gentleman, Ma- ,fter, or the like, and thereby he lhall augment his eftate orget（《Christian Astrology》·第二宫：财帛与所有物）
13. ^IftheXord of the eleventh be that benevolent Planet who is li<mificator in the premifes, viz. the Planet fortunating, then fome /riend (lull commend the party inquiring to accept nf fome imployment very advantagious, or fome Merchant, Courtier, orfervantof a Nobleman, King, or great perfon ftall be the meanes of railing the to a Fortun-, and then things lhall unexpeftedly happen unto the querent which i.„ n’ver thought of.: and this for good.（《Christian Astrology》·第二宫：财帛与所有物）
14. h If the Fortunate Planet, who calls his Afpeft as aforelaid,be in the twelfth, the querent (hall advance his Fortune by great Cattle Horfe-raceSj by imprifonments, or men lmpriioned^it（《Christian Astrology》·第二宫：财帛与所有物）
15. fourth or eleventh; but if they be not in « ,. then that they ap¬ ply by * or A u-nh mutual reception: nay,although they apply by □ or o', yet if it be with reception, the party will thrive- or have an eftate, though with much labour, and many inter- raimg d mculu s> yet will he ever more abound then wan%（《Christian Astrology》·第二宫：财帛与所有物）
16. In this Judgment carefully obferve the Planet obftru£ or who doth moft afflift the Lord of the fecond, or 0,or the cufp of the fecond the », or Lord or Difpofitor of the ® ; iff t he caufe0fifhtheLobd Hf1 frrnet^n the Q^en, himfelfc i, the crthJr r h ldrf thf fecond d°e with □ or <p behold ®,. SuSkSthi Jejf“n.dy !henwant of Money or a fufficient 1°f hTM*5lfeimployment is the caufe: if Lord of the（《Christian Astrology》·第二宫：财帛与所有物）
17. that in what Houle you find Cauda DtacojUs^ it prenotes detri¬ ment and inpediment in fuch things as are fignified by that houfe, as if he be in thefecond, he denotes confumpticm of Eftate by the Qjereux's owne folly or not thriving, by his owne proper negiefifc : in the third, hinderance by evil!, beggarly or（《Christian Astrology》·第二宫：财帛与所有物）
18. Sor if TTi r 3t if th£ L°rd of 1(16 Tecond houfe/or Di” ^fitor of ® be Infortunes, yet if rih y have Effentiall Digni- !vfcl!l!,re C tey T3 rr afPe,5s t0 Sood Planets, or be placed in benevolent hands as I formerly mentioned, they may be Significa* Slgnificators of Acquisition of Subftance; and in like nature（《Christian Astrology》·第二宫：财帛与所有物）
19. Slgnificators of Acquisition of Subftance; and in like nature both V and 9 being afHi&ed or impedited, or Signilicators, as aforefaid, nuy be the Planets obftru&ing as well as any other, for every Planet muft doe the work for which he is by（《Christian Astrology》·第二宫：财帛与所有物）
20. The Lord of the Alcendant and the D are his Signilicators, the Lord of the fecond of his Subftance. The leventh Houle, and the Lord thereof fignifie him or her of whom he intends todemand or borrow Money : In proceed¬（《Christian Astrology》·第二宫：财帛与所有物）
21. See if the Lord of the Alcendant or the J be joyned to the Lord of the eighth, who is Lord of the Subftance of the party quefited after, or fee if either of them be joyned*, or in afpett to a Planet polked in the eighth, if the Planet in the eighth be a Fortune, or the afpe& it felte fortunate, he lhall obtaine the mo¬ ney delired j or if he would borrow the money required will be lent him 5 if he have depofited any Pledge, it will be refto- red, whether the fortunate Planet in the eighth be received or（《Christian Astrology》·第二宫：财帛与所有物）
22. not: yea, if an infortunate Planet be in the eighth, or Lord of the eighth, and receive either the Lord of the Afcendant or the j thc Querent lhall obtaine his defire : but if no reception beT he will hardly or ever procure his demands, and if ever, with fo much difficulty and labours he would rather wilh the thing.（《Christian Astrology》·第二宫：财帛与所有物）
23. in like manner, if tbe Lord of the eighth be in tne ftrft, or -17 ° - T^he Resolution of in the fecond, and the Lord of the fecond receive him, it's pro bable the bufinefTe will be effefted s but if the Lord of the fe- yenth, or of the eighth be in the firft or fecond, and neither have reception of the Lord of the firft or fecond houfe, or of the J , it’s an argument he (hallnot have his defire accomplifh- ed, but (hall receive a deniall or more prejudice in the thins de¬（《Christian Astrology》·第二宫：财帛与所有物）
24. - If the Lord of the Afcendant and the i be joyned to 4 For- § >une ‘hat hath dignity in the Signe afcending, or Sisne inter¬ cepted in the Afcendant, the matter will be effc&ed.j or if any ol them be joyned to an Infortune who hath dignity in the A(- cendant, asd that I*fortune receive the Lord of the Aftendant or the $ , the bufinelTe will be difpatched : Or if the Lord of . the Alcendant or the j be joyned to afortunateplanet, an dire well placed either in the tenth or eleventh, the matter (hall be perfeffed, though there be no reception : The Judgments of（《Christian Astrology》·第二宫：财帛与所有物）
25. perfeffed, though there be no reception : The Judgments of ,this Chapter lhall thenhave.place and prove true, when as the the matter in .qneftion is amongft ordinary perfims, or with ,fuch people as with whom there is a community, as Citizens with Citizens, Countrymen with Countrymen, one Tradef- man with another; from this Judgment we exempt Kings, Princes, Noblemen and fuch, who pay Debts flowly, and on whom the Law takes little notice. 1（《Christian Astrology》·第二宫：财帛与所有物）
26. The refolutionhereof will ferve for any Queftion of the like nature, where the Querent is much inferiour to the Quefited or from whom he expefts the accomplilhment The Afcendanti Lord thereof and i fignifiehim that askes the Qpeftion ; the tenth houfe and Lord thereof, fignifie the Quejitedyjsr Perfon fought after, or from whom the matter is to he required; the fecond houfe and Lord thereof are to be confi¬ ned for the guennt, the eleventh houfe and Lord thereof lhall（《Christian Astrology》·第二宫：财帛与所有物）
27. If in the Qjeftion you doe find the Lord of the Afcendant or the D joyned to the Lord of the eleventh houfe, or if any of them be joyned to any Planet in the eleventh houfe; and that Planet be'a Fortune, not in any meafure impedited,or ill difpoied, then you may affirms that the Querent (hall obtaine what Salary, wages,debt,or mo- ney the great perfon of what quality foever owes unto him 5（《Christian Astrology》·第二宫：财帛与所有物）
28. or if it happen that the }) and Lord of the afcendant be Joyned to an unfortunate Planet, and he receive them into fome of his effinthll dignities,thequerent fhall obtaineliis Monies, Wa-' ges,8tc. but not without much folicitation, many weary ad^ drefLs, feares and difirufts; if it happen any Afpeft be betwixt the Significators, the one being ah infortune and without re¬ ception, the querent will never obtaine what he defires: In thisr manner of Judgement be very carefull to obferve the Planets true efientiall dignities, and their mutuall receptions, and by Which of their mutuall dignities they receive each other.（《Christian Astrology》·第二宫：财帛与所有物）
29. Some ot the Ancients have faid, that if at the boure of the Queftion the Planet which fignifies the perfe&ion of the thing demanded be in one Signe with the Lord of the Afcendant,the matter (hall then be brought to conclufion when that Planet and the Lord of the Afcendant come to corporal 1 conjun&lon（《Christian Astrology》·第二宫：财帛与所有物）
30. But if that Planet (hall not receive the Lord of the Afcendant, then the matter will not be effe&ed, unlcfie the forefaid fignificators be in an Angle when the Conjun&ion (hall be, or in one of his owne Houfes（《Christian Astrology》·第二宫：财帛与所有物）
31. jingle reception by exaltation without other teftimonies profit teth not *, that reception by eflentiall dignities of Houfc,when benevolent Planets are fignificators, though by □ or doe ufually (hew perfe&ion, yea beyond expeft-ition, and therefore very certainly when by ^ or A afpeft it fo fals out.（《Christian Astrology》·第二宫：接纳补充）
32. And for the time when, 1 obferve, if a fortune, or the D or Lord of the tiling quefited be in the Afcendant, and have any eflenti- all dignity therein, the number of Degrees betwixt the Cufp of the Attendant and body of the Planet, doth denote the time when, dayes if a moveable Signe, and the bufine(ie capableof fcreing perfeded indayes, moneths, or yeers, according to the Segue, its quality and nature of the bufineiTe.（《Christian Astrology》·第二宫：时间判断）

## I：核心解释

1. 本 skill 只读《Christian Astrology》中「第二宫：财帛与所有物」所管的主题：财帛、动产、金钱与得失。
2. R 节的原句是条件句：先说明每句在什么条件下说，再谈倾向；条件不齐时不把原文句子升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些盘面/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到卜卦占星的相关盘面/材料，问「第二宫：财帛与所有物」在书里到底怎么读。
2. 用户把「第二宫：财帛与所有物」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「第二宫：财帛与所有物」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 收问题/盘面 | 问题与材料 | 盘面字段或文本题标记 |
| 3 定位第二宫/文本核对 | 盘面或 R 文本 | 盘面字段或主题/取法条件 |
| 4 查得财条件 | 盘面与 R 或文本 R | 盘题条件表/文本条件表 |
| 5 收口 | 条件表 | 倾向/依据/不作投资保证 |

1. **过闸门**　输入：用户原话 → 输出：是否进入本 skill（未过则整行不显示）。
   - 核对是否显式出现「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」或明确卜卦术语问句。
   🔴 **CHECKPOINT**：泛化词（占星、星盘、星座、运势、出生信息）单独出现 → 整行不显示、不引原书、不下结论。

2. **收齐问题与盘面**　输入：问题与已有材料 → 输出：文本题/盘题归类 + 盘面字段或 `missing_info`。
   - 盘题收齐：所问之事、提问时刻（公历/农历+时区）、地点、已有星盘（上升、宫位、行星位置）。只问第二宫含义或术语的文本题走文本分支：不索要时间、地点或盘面，按 R6/R2/R1 做主题、宫头/宫主/福点与问者象征星的文本核对；缺盘只做文本读法，不硬起盘。
   🔴 **CHECKPOINT**：盘题缺时刻、时区或地点 → 停在文本读法与缺项清单，严禁给上升与宫位结论。

3. **定位第二宫与交易对象**　输入：所问财帛类型与盘面 → 输出：第二宫及相关对照宫象征星表（对照 [references/horary-house-2-riches.md](references/horary-house-2-riches.md) §B1）。
   - 按 R6 列第二宫主题（财产、动产、借贷、盈亏）；按 R2 取第二宫宫头星座、宫主、宫内行星、相位与福点；按 R1 取问者象征星（上升主星/月亮）；平级借贷按 R20 取七宫为对方、八宫为对方之财；向地位悬殊雇主/贵人索薪按 R26 取十宫为对方、十一宫为对方之财。

4. **查得财与阻碍条件**　输入：象征星表与盘面相位/尊贵 → 输出：五组条件对照表（对照 [references/horary-house-2-riches.md](references/horary-house-2-riches.md) §C1）。
   - 基础得财：R4/R5/R7/R8/R9（二宫主落宫、相位来源、角续宫、吉星与顺行等）。
   - 助财：R10–R14、R24–R28（妻/遗产/公职/朋友/大牲畜/求取财禄与薪债；先按 R6 确认主题范围）。
   - 阻碍与风险：R15–R19（刑冲接纳、克制之星、Cauda Draconis、凶星得尊/吉星受制）。
   - 借/索款与拒绝：R20–R23（八宫吉相、接纳与无接纳被拒；R25 标明平民范围）。
   - 接纳补充与时间：R29–R31（同座入合、单凭擢升接纳不足而本宫本质尊贵接纳可成）；R32 时间度数只作原书条件，不承诺现实应期；R3 只给开头缺结果句，直说缺依据。
   🛑 **CHECKPOINT**：若用户要求买卖指令、收益保证或确定发财年份 → 停在条件对照层，标明 R32 仅为文本条件，严禁给投资指令或收益承诺。

5. **收口**　输入：五组条件对照、缺项与边界 → 输出：终稿（含 `perspective`/`insight`/`action`、`condition_match`、`missing_info`）。
   - 盘题输出「二宫主/宫内行星/相位/福点 + 条件是否足 + 风险」；文本题输出「句义/主题 + R 条件 + 出处 + 缺依据」；不承诺一定得财，不给现实投资指令。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设材料，仅示范）**：
- perspective：这是第二宫财富盘题，R 只给得财/阻碍的条件与倾向，不看单宫主落宫就断必富。
- insight：上升主星与二宫主入相、福点落二宫；按 R6/R2/R1 列主题与象征星，按 R4/R5/R7/R8/R9 列基础得财，按 R10–R14/R24–R28 列助财，按 R15–R19 列阻碍/风险，按 R20–R23 列借索；R3 只有开头，缺结果句直说。
- action：请补二宫主/月亮相位、R7/R8 所需角续宫与七政顺逆资料；条件不足不给财务操作指令。
- condition_match：已核 R6/R2/R1 主题与象征星、R4/R5 得财条件；missing_info：R7/R8 角续宫/七政顺逆资料、R10–R28 亲属/朋友/借索材料未齐、R3 结果句缺。
自然语言答段：按 R6/R2/R1 先确认第二宫主题与象征星；R4/R5 说得财要看二宫主/月亮的相位来源；R7/R8 看角续宫与七政顺行；R10–R14/R24–R28 为助财条件，R15–R19 为阻碍，R20–R23 为借索/遗产条件；R3 只给开头，缺结果句时直说。以上是文本条件表，不是投资保证。
（不把条件表升级为投资保证。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 看见二宫主落二宫就断必富 | 只凭单一落宫结论 | 同时核对 R5 的相位来源、月亮与太阳条件及 R15–R19 阻碍；缺项写条件不足 |
| 把第二宫和第八宫/第十宫混淆 | 用第十宫主断自有财，或平级借贷与向雇主索薪混宫 | 按 R6/R20/R26 分清自有财（二宫）、平级对方财（八宫）、雇主财（十一宫） |
| 补造 R3 残句或动产/借贷条件 | R3 缺结果句或某项无原文时自行补规则 | 明说 R3 缺结果句；具体条件缺就标缺 |
| 给投资/财务操作指令或确定应期 | 说买某资产必赚、某月必发财 | 停在条件层；R32 只作原书文本条件，现实决策交用户与专业意见 |

**如果 X 失败 → Y**：
- 如果准入条件核验失败（无显式卜卦词或属其他体系）→ 本体系整行不显示，不引原书、不下结论。
- 如果盘题缺提问时刻、地点、福点或相位资料 → 停在第二宫文本读法，列出 `missing_info`，不硬排盘。
- 如果问到 R3 残句结果或原书未载的现代金融/投资规则 → 明说「R3 缺结果句/R 节无对应句」，绝不自行补造。
- 如果用户要求投资买卖指令、财务收益保证或确定发财时间 → 停在条件对照与风险层，不替用户做财产决定。
- 如果涉及重大财产纠纷、借贷法律问题或危机 → 优先提醒咨询律师/财务专业人士，仅保留历史文本边界说明。


**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语或现实保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. R 节对某些结果句或条件缺原文时，明说缺依据，不补造。
**自查清单**：
- [ ] 是否定位第二宫主题与宫主？
- [ ] 是否按 R2/R4–R32（含 R29/R30、R31 接纳补充、R32 时间条件）核对条件、按 R6 看主题范围，并标 R3 结果句缺？
- [ ] 是否标出 R3 缺结果句？
- [ ] 是否不给投资/财务保证？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **取宫区分**：分别写出「问自己能否攒钱」「问向朋友借钱」「问向老板讨要欠薪」各自对应的问者、对方与对方之财宫位（对照 R6、R20、R26）。
2. **凶吉互换条件**：读 R18 与 R19，说明为什么原书说凶星有时可成得财象征星，而木星/金星受克时反而可能成为阻碍之星。
3. **接纳与残句核对**：对照 R31（单凭擢升接纳 vs 本宫本质尊贵接纳）与 R3（缺结果句），写一段 120 字内的合规文本说明。
4. **边界纠错**：把「二宫主落一宫，再过 5 度合相，5 个月后你一定发横财，去满仓吧」改写成符合本 skill 口径的条件句与边界声明。

## 🚫 反例黑名单（不要做的事）

1. 看见二宫主落二宫（R4）或吉星落二宫就直接断「必富」，忽略 R15–R19 的阻碍与受克条件。
2. 混淆自身财帛（二宫）、平级对方之财（八宫，R20）与雇主/贵人之财（十一宫，R26）。
3. 擅自补写 R3 缺失的结果句，或无视 R25 对平民/共同体范围的限定。
4. 把 R32 的度数推时条件升级为「某年某月必然得财」的现实应期承诺。
5. 给出股票/房产/加密资产买卖指令、投资收益保证，或混入八字/奇门/现代星座财运解释。
6. 用古书断语（如 R17 南交点「own folly」）指责或羞辱用户，或编造招财/改运方法。

## 灰色地带

- **原书同一主题有不同说法时**：两说并列并各标出处与 R 编号，不替原书强行调停。
- **刑冲相位但带接纳（R15）**：原书说虽多劳碌阻滞仍可得财；输出时须同时写明「可成条件」与「劳碌阻滞」，不得简化为「轻松发财」。
- **单凭擢升接纳无其他吉证（R31）**：明确按 R31 标明「单凭擢升接纳不足」，不得夸大为必成。
- **用户既问借钱又问是否起诉讨债**：借贷资金走第二宫（R20–R23），诉讼对抗转第七宫（`horary-house-7-marriage`），现实维权交律师处理。
- **缺福点或行星行速资料**：仍可核对已有宫主与相位，但 R2/R7/R8 相关项须列入 `missing_info`，不补算假福点。
