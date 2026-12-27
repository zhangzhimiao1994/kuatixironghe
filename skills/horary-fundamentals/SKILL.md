---
name: horary-fundamentals
description: 当用户显式请求卜卦占星并问及「基础：黄道十二宫、七政、宫位与相位」时使用；依据《Christian Astrology》中星座、行星、宫位、相位与基础判断语言的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定；术语问句算显式。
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

# 基础：黄道十二宫、七政、宫位与相位

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-fundamentals.md](references/horary-fundamentals.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用卜卦占星讲讲「基础：黄道十二宫、七政、宫位与相位」这条怎么看，原书依据是什么？
- 我在看卜卦占星，问题落在「星座、行星、宫位、相位与基础判断语言」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名卜卦占星 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. aforefaid Meridian and Horizon 5 fo the whole Heaven is di¬ vided into twelve equall parts, which the Aftrologers call Houfes or, Manfions, taking their beginning from the Eaft.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
2. THe whole Zodiack is divided into twelve equal! parts, which we call Signes, and give them the names of living Grea-（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
3. THe Sun is placed in the middle of all the Planets, and is Sol} ' called amongft the Ancients, both Poets and Hiilorians,（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
4. hSextil afpeft is the diftance of one Planet from another by the fixt part of the Zodiack or Circle ; for fix times fixty degr. doe make 3 60. degr. this afpeft you fhall find called fometimes a Sexangular afpeft, or an Hexagon.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
5. The Trine afped confifts of no degrees, or by a third part of the Circle^ for three times an hundred and twenty degrees make the whole Circle^ or 360 degrees i It’S called a triangular（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
6. ^ An OVPofitian or Diametrall Radiation is, when two Planets are equally diftant 180 degrees, or halfe the Circle from each（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
7. A Quadrate afpeft, or Quadrangular, orT’etragovall3 is the di¬ ftance of two Points, or two Planets by a fourth part of the Circle, for four times ninety doe containe three hundred and fixty degrees.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
8. when two Planets are in one and the lame degree and minute of a Signe（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
9. Of Moon her properties and ftgnifi cations* Name• Motion, Latitude* TIoufe. T’riplicitj, TH E Moon we find called by the Ancients, Lucixv, yCnthia9 Viand, Phoebe, Latona9 Nottituca, Proferpina 5 fhe is the neereft totheEarthof all the Planets 5 her colour in the Element is vulgarly knowne : fhe finifheth her courfe through the whole twelve Signs in 27 days, 7 hours and 43 min. or thereabouts: her meane motion is 13 degr. 10 min, and 3 6 leconds, but（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
10. Of ibe Flanet Saturne, and bis fignification. 'E is called ufually Saturne, but in Tome Authors Chronos, Names. .Pbcenon, Falcifer. He is the fupreameft or higheft of all the Planets ; is placed betwixt Jupiter and the Firmament, he is not very bright or glorious, or doth he twinckle or fparkle, but is of a Pale,Wan Colour. or Leaden, Alhy colour, flow in Motion, finifhing his Gourfe through the twelve Signes of the Zodiack in 29 yeers, 157 dayes, or thereabouts 3 his middle motion is two minutes and Motion, one fecond ; his diurnatl motion fometimes is three, four, five, or fix minutes, feldome more3 his greateft North latitude Latitude. from the Ecliptick is two degrees 48 minutes; his South lati¬ tude from the Ecliptick is two degrees 49 minutes 3 and more then this he hath not.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
11. Azure colour. In his Motionhe exceeds Saturne^ finiftiing his Motion courle through the twelve Signes in twelve yeeres : his midle motion is 4 min. 59 feconds: his Diurnall motion is 8 10 12, or 14 min. hardly any more.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
12. Of the Vianet Mars, and bis [ever all ftgn if cat ions. MARS doth in order fucceed Jnfiter, whom the Ancients fometimes called flavors. Axis, Vyrois, Gradivus % he is lefle in body then Jupiter or Venus, and appeareth to our fight of a fhining, fiery, fparkling colour, he finifheth his courfe in the Colour in the Zodiack in one yeer 321 dayes, or thereabous 5 his greateft la- Moment. titude North is 4 31 min. his South is 6 degr. and 47. Latitude. His mean motion is 31 degr. 27 min.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
13. Fter the Sunne fucceedeth Venusj who is fometimes cal- _ _Ied Cytherea, Aphrodite, Phoffborosufferugo^Eafdna^ She is of a bright Ihining colour,and is well known amongft the vulgar by the name of the evening Starre or Heflem b and that is when fhe appeares after the Sunne is fet: common peo¬ ple call her the morning Starre, and the learned Lucifer, when ftie is feen long before the riling of the Sunne : her meane mo¬ tions 59. min* and-8. feconds: he* diurnal! motion is fome-（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
14. Of Mercury., and his ftgnification, nature and property, . IT is called Hermes, Stilbon, Gyllenius, Archas. 1 Mercury is the leaft of all the Planets, ever diftant from the Sun above 27. degrees } by which reafon he is feldome vllible to our light: He is of a duskie lilver colour} his mean motion is 59* min. and 8. feconds} but he is fometimes fo fwift that he moveth one degree and 40* min. in a day, never more; fo that you are not t >r marvaile if you Hnde him lometimes goe 66 68 70 80 86 or 100 in a day 1 he is Stationary one day, and retrograde 24. dayes.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
15. He fignifies Judges, Senators, Couneellours, Ecclefialhcall Men & tbesf men Bifhops, Priefts, Minifters, Cardinals, Chancellours, Do= quality inge- ftors’ of the Civxll Law, young Schollers and Students m an neraS.- llniverfity or Colledge,Lawyers.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
16. He fignificth Kings, Princes, Emperours, 8tc. Dukes, Mar- quefles, Earles, Barons, Lieutenants, Deputy-Lieutenants of Counties, Magiftrates, Gentlemen in generall, Courtiers, de- firers of Honour and preferment, Juftices of Peace, Majors, High-Sheriffs,High-Conftables, great Huntfmen, Lieutenants, Deputy-Lieutenants, Stewards of Noble-mens houfes, the principall Magiftrate of any City, Towne, Gaftle or Country- Viihge, yea, though a petty Con liable, where no better, or greater Officer is; Goldfmlths, Brafiers, Pewterers, Copper¬ smiths, Minters of Money.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
17. She flgnifieth Queens, Conntefles, Ladies, all manner of 1 1 Women; as alfo, the common People, Travellers, Pilgrims, Sailors, Fifliermen, Fith-mongers, Brewers,Tapfters,Vintners.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
18. He generally fignifies ailditerated men, Philofophers, Ma- Occidental. men and-pro- thematicians, Aftrologians, Merchants, Secretaries, Scrive- fejjicns. ners. Diviners, Sculptors, Poets, Orators, Advocates, School- mafters. Stationers, Printers, Exchangers of Money, Attor¬ neys, Emperours Embafladours, Commiflloners, Clerks, Ar- • tificers, generally Accomptants,Solicitors,fometimes Theeves, pratling muddy Minifters,bufie Se&aries, and they unlearned Gramarians, Taylors, Carriers, Meflengers, Foot-men, U- ferers.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
19. When d" is Oriental!* he fignifies Valiant men, fome white Qr^nt0jj9 minced with their redneife, a decent talneffe of Body, hairy of HIS Duuy • y ^ - Very ruddy Complexion’d, but mean in Stature, lit® head, Occidenttill, a fmooth Body, and not hairy ; yellow Hair, ftiffe,the fijiturali humours generally more dry. ■ 1 Princes Ruling by Tyranny and Oppreffion, or Tyrants, Qualities cf Ufurpers, new Conqueror.:'!-. men and fra. Generals of Armies, Colonels, Captaines, or any Souldiers ^0,u having command in Armies, all manner of Souldiers, Phyfi- tians. Apothecaries,Chirurgions, Alchimiils,Gunners, Butch¬ ers, Marlhals, Sergeants, Bailiffs, Hang-men,Theevcs, Smiths, Bakers, Armourers,Watch-niakers, Botchers,Tailors, Cutlers of Swords and Knives, Barbers, Dyers, Cooks, Carpenters, Gamefters,Bear-wards,Tanners,Curriers. _（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
20. iI7Shee.figaifieS a quiet man’ not 8iven to Law» Quarrel or Manners and Wrangling} not Vicidus, Pleafant, Neat andSp uce, loving quality xem, 1 ^ Mirth well placed.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
21. In generallhe fignilieth Husbandmen, Clownes, Beggars, Quality of Day-labourers, Old men, Father?, Grandfathers, Monks, Je- men. fuits, Se&arifts. * • Curriers, Night-farmers, Miners underground. Tinners, Frofcjfion* Potters, Biooin-men, Plummers, Brick-makers, Malfters, Chimney-fweepers,Scxtons of Churchts,Bearers of dead corps. Scavengers, Hoftlers, Colliers, Carters, Gardiners, Ditchers, Chandlers, Diers of black Cloth, an Kerdfman, Shepheard or Cow-keeper. ( ;（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
22. the twelve Houfes of Heaven, and as the twelve Signes are ap¬ propriate to the particular members of mans body * fo allb doe the twelve houfes reprefent not onely the feverall parts of man, but his a&ions,quality of life and livings and the curiofity and judgment of our Fore-fathers in Aftrology, was fuch, as they have alotted to every houfe a particular iignification5 and fa diftinguifhccl humane accidents throughout the whole twelve houfes, as he that uuderftands the Queftions appertaining to each of them,{hal not want fufficient grounds wheron to judge or give a rationall anfwer upon any contingent accident, and fuccefle thereof.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
23. A Conjunction, Coition, Sjmd or Congreffe（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
24. From this houfe is required judgment concerning the eftate or fortune of him that asks the Qjjeftion, of his Wealth or Poverty, of all moveabk Goods, Money lent, of Profit or gaine, Ioffe or damage;（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
25. MA.ny are the Demands which may be made concerning Queftions appertaining to this Houfe ; but iii efredfc, the moft principal! and material!'' of them, and which naturally doe arife from hence, concern e the Querents Brethren,"Sifters, Kinred, or whether there is like ro be Unity and-Concord be¬ twixt the Querent and them, vea or ro ; or if the Que¬ rent (hall live in peace with his Neighbours,or what are their condition good or bad ^ or of alhort Journey ^whe¬ ther profperous, yea OMiot.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
26. Tins is the Houfe of Parents, of Lands,Tenements, He¬ reditaments, Cities, Towns, Villages, Farmes, Man- nours, Caflles, Treafure-trove, or of any thing hid* in the ground, See. •（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
27. Of the fixt House, and its Viz. Sicknejje^ Servants^ j'mall Cattle. j（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
28. Of the fifth House, and its Questions. Chap. XXXIX. If one fhallbave Children,yea or no .?（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
29. The ninth House, and thole Qu estio properly belonging unto it. Long Journeys, Religion, Pilgrimage, Dre antes, &>c.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
30. Preferment, Command, Honour, &c. enquired after $ if the Lord of the afcendant and the 3) be both joyned to the © 3 or to the Lord of tenths or either of them, and the Lord of the tenth behold the tenths or be perfonally therein, the querent fhall then have the thing fought after, butnotgrrfl/r 5 nay, he rnuft beftir himfelfe, and ufe all the friends he can about it: if none of the Significators be joyned to the Lord of the tenth, fee if the Lord of the firfl or 3) be in the tenth, he fhall then attain what he defires, if that Planet be not impedited: The Lord of（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
31. It is the Houfe ofFriends> Hope, Substance of Kings. jChap. LXXXVIL Of good drill in queflions Concerhing this Houfe* IF the Lord of this houfe be ftrong, fortunate, and well afpe- Qbed of the Lord of the afcendant, it. fordheweth the obtain The Refolution ef jp« of the thing at prefent hoped for; as alfo, love and con¬（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
32. Offecret Enemies, not named* ' F a Qneftion be asked, , concerning Enemies, and none na« ■ med, fee to the Lord of the twelft; but if any be named, Jl then to the feventh houfeand the Lord thereof ; diligently confidering their applications to and with the Lord of the afeendant, and by what afpeft, and out of what houfes ; for if the Lord of the twelfth behold the Lord of the afeendant with □ or tf, out of the eighth, fixt or twelft,or out of thofe houfes which have a □ afpeft to the afeendant, or no afpeft at all, then there is feme that privately and fecretly wiih him ill, and doe him tnifehiefe, or is a fecret enemy unto him.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
33. Of the firfl Houfe and its fignification. The fird houfe, which containeth all that part of Heaven' &otn the line where the figure one ftandeth, until! the figure- two, where the fecond houfe bcginneth. > It hath fignification of the life of man,of the ftature, colour, complexion* forme and fhape of him that propounds the Que- dion, or is borne } in Eclipfes and great Con junctions, and sipon the © his annuall ingreffe into T $ it fignifieth the Com¬ mon people, or generall State of that Kingdome where the Fi~ gure is ere&ed.（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
34. A s the Afeendant reprefents the perfon of the Querent, and the lecond his Eftate, the third his Kinred, the fourth his Father, the fifth his Children, the fixth his Servant or Si ck- neffe, the feventh his Wife, the eight the manner of his Death, the ninth his Religion or journeys, the tenth his Eftimation or hnour, the eleventh his Friends, the twelfth his iecret E-（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
35. cepted : for let us fuppofe a Letter is fent or delivered unto me, wherein I am defired to refolve fome doubts j perhaps I receive the Letter into my hands at three of clock in any day of the week, but in regard of fome occafions, doe not read it untill four or five hours after; that very hour and minute of hour when I,break it open, and perceive the intention oftht Querent* is the time to which I ought to erect my Figure, and-from thence to draw mine Attrologicall Judgment: This way and man¬ ner have I pradifed, and found fucceffe aniwerable: And（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
36. and after it a Table of Houfes for the latitude of 52. degrees, which will ferve in a manner, all the Kingdome of England on this fide Newark^ upon 7>e«f, without fenfible errour ; and this（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）
37. They are againe divided in divifion of the Elements* for fome Signes in nature are Fiery, Hot and Dry, viz. T SI atid thefe three Signes conftitute the Fiery Triflicity. Others are Dry, Cold and Earthly, viz* ^ > and make the Earthly Triflicity* Others are Airy, Hot and Moyft, viz. U ^ which make theAiery‘Friflicity* ' J : . Others are Watry, Cold and Moyft,:vi&% y ana are dflled the Wary triflnity, Againc3（《Christian Astrology》·基础：黄道十二宫、七政、宫位与相位）

## I：核心解释

1. 本 skill 只读《Christian Astrology》中「基础：黄道十二宫、七政、宫位与相位」所管的主题：星座、行星、宫位、相位与基础判断语言。
2. R 节的原句是条件句：先说明每句在什么条件下说，再谈倾向；条件不齐时不把原文句子升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Christian Astrology 只取 Book I 基础与 Book II 问卦；Book III 本命法不在本 skill 范围内。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些盘面/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到卜卦占星的相关盘面/材料，问「基础：黄道十二宫、七政、宫位与相位」在书里到底怎么读。
2. 用户把「基础：黄道十二宫、七政、宫位与相位」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「基础：黄道十二宫、七政、宫位与相位」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 分词题/盘题 | 问题与材料 | 文本题/盘题与缺项 |
| 3 读盘字段 | 盘面 | 星座/宫位/行星/相位字段 |
| 4 解释层级 | 字段 | 四层解释与 R 依据 |
| 5 收口 | 条件与边界 | 定义/字段/不作保证 |

1. **过闸门**　输入：用户原话 → 输出：是否进入本 skill（未过则整行不显示）。
   - 核对是否显式出现「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」或明确卜卦术语问句。
   🔴 **CHECKPOINT**：泛化词（占星、星盘、星座、运势、出生信息）单独出现 → 整行不显示、不引原书、不下结论。

2. **分词题与盘题**　输入：问题与已有材料 → 输出：文本题/盘题归类 + 必填字段与缺项清单（`missing_info`）。
   - 只问十二宫、七政、相位等术语/句义 → 直接走第 4 步，不索要时间、地点或盘面。
   - 要落到具体盘面 → 收齐所问之事、提问时刻（公历/农历+时区）、地点、已有星盘（上升、宫位、行星位置），缺项只列缺，不硬起盘。按 R35 的受问时例（信函以拆信见来意之刻）核对问时；按 R36 的纬度宫位表（北纬 52°）理解宫位随地点不同；需要报具体盘面时，先用用户时区填 `--tz TZ`，再运行 `python tools/horary.py --date YYYY-MM-DD --time HH:MM --tz TZ --lat LAT --lon LON --json`，读取返回的 `result`（整宫制：上升/中天、七政、十二宫、相位）；命令失败、缺经纬度或工具未接入时，只做文本读法，不报配置。
   🔴 **CHECKPOINT**：盘题缺时刻、时区或地点 → 停在文本读法与缺项清单，严禁给上升与宫位结论。

3. **读盘字段**　输入：盘面或文本问题 → 输出：四层字段表（上升/十二宫、星座、七政、五类相位）及对应 R 编号（对照 [references/horary-fundamentals.md](references/horary-fundamentals.md) §B–§C）。
   - 按 R1/R2/R22/R33/R34 列上升星座、宫头与十二宫位置；按 R3/R9–R21 列七政落宫/落座与原书性质象征；按 R4–R8/R23 列五类相位（合相、六合、三合、刑相、对分）；按 R37 列星座四元素三分性。细星座性质与同日异地上升完整机制超出 R 时，明说缺该义项。

4. **解释层级**　输入：四层字段与 R 原文 → 输出：分层条件对照表与原书依据（R 编号）。
   - 先分辨「星座/宫位/行星/相位」四个层级，不互相替代；相位先给几何定义（R8 合相、R4 六合、R5 三合、R7 刑相、R6 对分），再说明它在卜卦中的结构用途，成事判断交 `horary-judgement-method`。
   🔴 **CHECKPOINT**：四层是否分开、所有象征是否可回指 R1–R37；凡 R 未载义项必须标「缺依据」，不得补造。

5. **收口**　输入：分层条件对照、缺项与边界 → 输出：终稿（含 `perspective`/`insight`/`action`、`condition_match`、`missing_info`）。
   - 文本题给「句义/定义 + R 条件 + 出处 + 缺依据」，盘题给「上升/宫位/七政/相位 + R 条件 + 缺项」；不承诺结果、不给应期、不替用户做决定。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设材料，仅示范）**：
- perspective：这是问「相位是什么」的文本题；R 只支持把合相当作几何结构条件，不能直接断成事。
- insight：先列层级——宫位 R1、星座 R2、太阳 R3、五类相位 R4–R8（合相 R8）、七政性质 R9–R14；月亮合相土星属合相结构，具体成事仍需 horary-judgement-method 的考量。
- action：文本题不索盘；若后续要落到个人盘面，再补提问时刻、地点与盘面；R9–R21 的行星性质/象征与 R37 的星座四元素性质按原文读；细星座性质与同日异地上升机制仍缺时直说缺依据。
- condition_match：已核 R1–R8 层级与相位定义；missing_info：无（文本题）。
（不把星座/宫位/行星混层；相位仅作结构，不作现实保证。）

**盘题完整输出样例（假设盘，仅示范）**：
- perspective：这是盘题，R 给黄道/宫位/七政/相位的字段与定义，不直接断成事。
- insight：假设上升白羊、月亮与土星合相；按 R1 宫位、R2 星座、R3 太阳、R4–R8 五类相位、R9–R14 七政性质、R37 星座四元素性质列字段；月亮/土星性质只引 R9/R10 已有段落。
- action：用用户时区跑 tools/horary.py（--date/--time/--tz/--lat/--lon/--json），缺经纬度则只做文本读法；成事判断交 horary-judgement-method。
- condition_match：已核上升白羊、月亮合土星两项；其余宫位/七政/相位字段待完整盘；missing_info：完整盘面字段、细星座性质与 R35/R36 线索按需补。
（相位仅结构，不保证现实结果。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 星座、宫位、行星混成一层 | 用「白羊座」代替「第一宫」或反过来 | 先写清层级与字段，再给解释 |
| 缺盘硬起盘 | 缺提问时刻/地点或星盘，却给上升与宫位结论 | 列缺项；只做术语/句义读法；不硬起盘 |
| 补造行星象征意义 | 把 R 没有的行星象征（如「金星主爱欲」）当成原文 | 明说 R 节缺该义项；只引 R9–R21 已有的行星性质/象征与定义 |
| 相位即保证 | 看到三合/合相就断成事 | 相位只是结构；成事判断交判断法 skill，且要核其他条件 |

**如果 X 失败 → Y**：
- 如果准入条件核验失败（无显式卜卦词或属其他体系）→ 本体系整行不显示，不引原书、不下结论。
- 如果盘题资料不全（缺提问时刻、时区、地点或完整盘面）→ 停在文本读法，列出 `missing_info`，不猜盘、不代填默认时间地点。
- 如果所问行星/星座细节在 R1–R37 中未命中 → 明说「本 skill R 节缺该义项」，绝不凭现代占星或记忆补造。
- 如果用户要求由单一相位或宫位直接断成事、给具体年份或替其决策 → 停在结构定义层，成事法转 `horary-judgement-method`，现实决策交还用户。
- 如果涉及就医、用药、危机、法律或重大财产决定 → 优先给出现实专业/急救路径，仅保留历史文本边界说明。


**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语或现实保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. R 节缺所问的行星象征义项、细星座性质或城市时角差异原句时，明说缺依据，不补造。
**自查清单**：
- [ ] 是否显式点名卜卦占星/卜卦盘？
- [ ] 是否区分术语/句义题与起盘题，按 R35 核对受问时、按 R36 核对纬度宫位表，并列出四层字段？
- [ ] 是否只引 R 节已有的星座四元素性质（R37）、行星性质与相位定义，缺失就标缺？
- [ ] 是否不补造行星象征意义、不给现实承诺？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **四层拆解**：给出一张假设盘面（上升白羊、太阳落十宫摩羯、月亮与木星六合），分别用 R1、R2、R3、R4、R37 标出星座、宫位、行星、相位四层，检查有无混层。
2. **缺项拦截**：用户只说「帮我用卜卦盘看看合相好不好，我没记时间」，按 E 节第 2 步区分术语问法与盘题，写出「可答部分」与 `missing_info`。
3. **受问时核对**：对照 R35（拆信见来意之刻）与 R36（北纬 52° 宫位表），说明为什么缺时区或经纬度不能报出上升度数与宫位。
4. **断语改写**：把「月亮合土星就一定不成」改写成符合本 skill 口径的条件句，并说明后续应转交哪一个 skill 核对成事法。

## 🚫 反例黑名单（不要做的事）

1. 只抓一个术语、一颗行星或一条相位就下整盘或现实成败结论。
2. 把星座与宫位混为一层（例如用「白羊座」代替「第一宫」，或把「十宫」等同「摩羯座」）。
3. 凭现代占星补造 R1–R37 未载的行星象征、细星座性格或三王星（天海冥）义项。
4. 缺提问时刻、时区或地点时用「默认现在/默认北京」硬起盘并报出上升和宫位。
5. 把八字、奇门、紫微、现代心理占星或 Book III 本命法混入本 skill 解释。
6. 用古书对七政人物/职业的列举（R15–R21）给用户贴身份或人格标签，或编造改运/化解方法。

## 灰色地带

- **原书同一主题有不同说法时**：两说并列并各标出处与 R 编号，不替原书强行调停。
- **用户只给部分资料时**：先区分术语文本题与具体盘题；术语题直接给定义与 R 依据不索盘，盘题缺关键字段时停在缺项清单。
- **问到 R 节未覆盖的细星座性质或现代行星（天海冥）**：明说《Christian Astrology》仅用古典七政（R3、R9–R14），超出 R 节范围直接标「缺依据」，不跨体系补造。
- **工具命令失败或未提供经纬度**：不报配置或伪造宫头，退回纯文本层级读法并说明待补字段。
- **用户把单一相位当成事保证**：先给 R4–R8 几何结构定义，再明确成事须核考量关、尊贵与阻碍（转 `horary-judgement-method`）。
