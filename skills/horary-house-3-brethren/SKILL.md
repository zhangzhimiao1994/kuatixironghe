---
name: horary-house-3-brethren
description: 当用户显式请求卜卦占星并问及「第三宫：兄弟、短途与消息」时使用；依据《Christian Astrology》中兄弟姐妹、近亲、短途、消息与谣言的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定；术语问句算显式。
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

# 第三宫：兄弟、短途与消息

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用卜卦占星讲讲「第三宫：兄弟、短途与消息」这条怎么看，原书依据是什么？
- 我在看卜卦占星，问题落在「兄弟姐妹、近亲、短途、消息与谣言」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名卜卦占星 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. ©f the third House, viz. OfBrethren^Sifers^ Kinred\ f ort Journeys. MA.ny are the Demands which may be made concerning Queftions appertaining to this Houfe ; but iii efredfc, the moft principal! and material!'' of them, and which naturally doe arife from hence, concern e the Querents Brethren,"Sifters, Kinred, or whether there is like ro be Unity and-Concord be¬ twixt the Querent and them, vea or ro ; or if the Que¬ rent (hall live in peace with his Neighbours,or what are their condition good or bad ^ or of alhort Journey ^whe¬ ther profperous, yea OMiot.（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
2. If the Querent and hit Bmher,Neighbour or Sifter pall agree or love each other. THe Lord of the Attendant is for him that asks the Queftt- on, the Lord of the third for the Brother, Siller or Neigh- bonr quel!ted after* &（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
3. it the Lord of the third be a Benevolent 'Planet^ or if he be in the Aiccndantj oi if a foitunatc Planet be in the thirds or if the * Lord of the third and Lord of the Afcendant be in * or a . alpeft within the orbs of either Planet, or if they be in mutual!* reception,, or if the Lord of the third caft his * or A to the cufp of the Afcendant, or Lord of the Afcendant call his ^ or（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
4. A to the third houfe 3 theres then no doubt but unity and con¬ cord will be betwixt the Qjierent and Brother, Sifter, Neigh¬ bour or Kinfman quefited after 3 if a Fortune be in theAfcendant or the Lord of the Afcendant behold the cufp of the third, and the Lord of the third doe not alpeft either the Afcendant, or be in a (pea with the Lord thereof, you may judge the Querent to be ot good condition, and that there will be no default in > him, but that the defed will be in the Brother, Sifter, Neigh¬ bour, or Kinfman quefited after 3 when either 7? or & or are locally placed in the Afcendant, it ftiewes the Querent to be evill conditioned,. and the fault in him, but if you find either b c? or *3 in the third, unleffe in their owne effentiall Digni¬ ties, it’s an allured evidence the 0,-ierent (hall expeft little good from his Brethren, Sifter, Kinred or Neighbour, and leffe if they are Peregrine, Retrograde or Combuft, or in any male¬ volent configuration with any other Planet3 for though at the ofthe quefiion, there is apparence of unity, yet whx it not continue, but ufiially mortall hatred or untoward grumbling doth afterward arife*（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
5. Of a fhort Journey, if good to goe, yea or no $ which way intended. By a {hort Journey I intend, twenty, thirty or forty miles, or fo farre from ones home, as he may goe and come in a day, or at left on the next i now if you would know whether it will be beft for you to goe, yea or not i herein cofilider the Load of the Afcendant at the time of propounding the Queftion, and The lutton feeif he b* fwifi: or fb w in motion, or in any of the Dignities of the Lord of the third, or placed in the third, or in ^ A or d either with the Lord of the third, or with a Benevolent Pla¬ net polited in the third, or if the j) apply to the Lord of the third, or to any Planet policed in the third, or be in the third,' or caft her ^ afpeft to the Signe afcendlng* or her □ in Signs offhort afcenlions, in any houfe whatfoever, or if {he be fwife in motion, ally or any of thefe are arguments, that the party ftuligoe his ftiort Journey, and with good fucceflfe; and if you would know to what part of Heaven the place lyeth whether he would goe , confider the Signe of the third houfe, the Signe wherein the Lord of thethird is* and wherein the D is, and judge by which of them is ftrongeft in eflentiall Dignities where he is j if the principal! Significator be in aNoithernc Signe, then his Journey is intended North ^ and fo of the reft, with their due limitations, - -（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
6. s If Rumours be true orfalfe, according to the Confider the Lord of the Afcendant and the D, and fee which ofthem is in an Angle, orif the Dbpoficor of the 2) be in an Angle, and a fixed Signe, or if any of thefe be in any fuc- cedant houfe and fixed Signe, or in good afpeft with the for¬ tunate Planets, viz. in * or A of % $ or ®, you may then judge the Rumours are true and very goods but if you find the Lord of the Afcendant affii&ed by the Infortunes, or cadent in houfe* you mud judge the contrary though heftronginthe £ b Signe（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
7. Signe wherein he is. Rumours are for the moft part true when the Angles of the Figure are of fixed Signs,v.zi SI HI xa, and the y and '5 in fixed Signes, feparating from the Infortuner, and applying to a fortunate Planet, placed in any Angle. Ill Rumours hold true,ifthe Angles of the fourth and tenth houfe Le fixed,and the I) received in them; I fay, they will be in fome（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
8. Taycs to the degree afcendingj then the Querent (hall receive prejudice by the newes he heares, if it coacerne him or her felfe; or if it concerne theCommon-wealth, fome dammage hath happened to their Minifters or Parties : if h fignifie the mif- chiefe, their poor Country-friends have been plunderedy loft their Corne and Cattle; if , then fome ftragling parties of theirs is cut off; if 5 , fome of their Letters have mifearried, or been intercepted ; if the ® be the Signifitator, their principal! Officer or Commander in chiefe is in fome difirefle, 8tc. if i or t$ , the roifehiefe fals on (ome Gentlemen,their friends, or fuck as take part with them.Herein vary your rules according to the（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
9. lars from a at eftion : the unity amongft Brethren or Kinred, either in the prelent or future, is difccrnable by the laft afpeft the Lord of the third,and Lord of the Afcendant were in, or by the happy pofiture of Benevolent or malignant Planets in the Afcendant or third y for where the Former are placed, from thence it may be expe&ed ail unity and concord from that par¬ ty : from the Querent, if they be in the Afcendant: from the Brother, Sifter or Kinred in generall, if the Fortunes be in the third. The ill pofiture of h or cf out of their effchtiall Dignities in the third,or therfin,is a ftrong argument of untoward and c.ofie Brethren,Sifters oi Kinred,and of no unity betwixt them* but concinuail difeord, wrangling and jangling, &c.（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
10. yet you may judge he hath Brethren or Sifters; Bro¬ ther or Brethren, if a Mafcuiine Signe be there, and the Lord thereof in a Mafculine Signe or houre, or in afpeft: with a Mas¬ culine P lanet: Sifter or Sifters, if a Feminine Signe and Planet be in the third, or the Significators in Feminine Signes or Hou- fes, and in d or application to Feminine Planets *, Lome fay, fo many Planets as are in the houfe, or that the Lord of the third is in afpeft with, fo many Brothers or Sifters the Qjierent hath ; but I ever held it too fcrupulous to require fuch particu¬（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
11. Although this is better refolved from the proper Nativity of the Querent, then the Que ft ion ; yet you may oblerve thefe rules, which I have found true by experience*（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）
12. Viz. If you find upon che cufp of the third houfea fnaitfull Sign,ass in. X（《Christian Astrology》Book II, Chap. XXVIII·第三宫：兄弟、短途与消息）

## I：核心解释

1. 本 skill 只读《Christian Astrology》中「第三宫：兄弟、短途与消息」所管的主题：兄弟姐妹、近亲、短途、消息与谣言。
2. R 节的原句是条件句：先说明每句在什么条件下说，再谈倾向；条件不齐时不把原文句子升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些盘面/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到卜卦占星的相关盘面/材料，问「第三宫：兄弟、短途与消息」在书里到底怎么读。
2. 用户把「第三宫：兄弟、短途与消息」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「第三宫：兄弟、短途与消息」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 收问题/盘面 | 问题与材料 | 盘面字段或文本题标记 |
| 3 定位/文本核对 | 盘面或 R 文本 | 盘面字段或 R 条件 |
| 4 核对和合条件 | 盘面与 R 或文本 R | 盘题和合表/文本条件表 |
| 5 收口 | 条件表 | 倾向/依据/不作现实纠纷判断 |

1. **过闸门**：用户是否显式点名卜卦占星/卜卦盘/问事盘/时占盘/卜卦星盘；没有 → 整行不显示。
   🔴 **CHECKPOINT**：泛化词单独出现不激活。

2. **收齐问题与盘面**：所问之事、提问时刻（公历/农历+时区）、地点、已有星盘（上升、宫位、行星位置）。只问第三宫含义或术语的文本题走文本分支：不索要时间、地点或盘面，仍按 R1–R12 做文本核对（不进入第 3 步盘面定位）；盘题才定位上升、三宫主与宫内行星。缺盘只做文本读法，不硬起盘。
   🔴 **CHECKPOINT**：缺时刻或地点时不给上升与宫位结论。

3. **定位第三宫**：列上升主星与第三宫主星、第三宫内行星、与上升/三宫主成相位的行星；按 R1/R2 取第三宫主题（兄弟、姐妹、邻里、短途），按 R12 先看三宫头是否多产星座、按 R10 判断兄弟姐妹的有无/性别，并注明 Lilly 的保留，按 R11 说明此问更宜由本命判断、问卦规则仅作经验补充，按 R3/R4/R9 查和合与失和（含最后相位、吉凶星落上升或三宫）、过错归属、土火水落三宫的失尊/逆行/燃烧条件；按 R5 核对短途成行与方向；按 R8 核对消息/信件的吉凶；按 R6/R7 核对谣言真假。

4. **核对和合条件（按所问主题筛选）**：先定本问是兄弟和合、短途、消息还是谣言，只列相关 R；问兄弟和合只核 R3/R4（上升主与三宫主相照或互容、最后相位、失尊/逆行/燃烧、过错归属），问短途加 R5，问消息加 R8，问谣言加 R6/R7（上升主/月亮及其定位星、固定星座、吉星相位；四角固定、月金离凶入吉）；未问的子题不列成通用清单。R10/R12 仅在对应触发条件出现时用（R12 截断只作触发句），R11 只说明本命优先。文本题只列 R 条件和出处、不落盘。

5. **收口**：盘题输出「上升/三宫主/宫内行星 + 和合或失和条件 + 缺哪条 R」；文本题输出「句义/主题 + R 条件 + 出处 + 缺依据」；将 perspective/insight/action 与条件对照/缺项依次回填（无盘文本题不造盘面字段）；不替用户处理现实亲属纠纷，不承诺关系一定如何。

**完整输出样例（假设材料，仅示范：本问是「与兄弟是否和合」，未问短途/消息/谣言）**：
- perspective：这是第三宫盘题，只核兄弟和合条件，不替现实亲属纠纷下结论，也不展开未问主题。
- insight：上升白羊、三宫主水星落三宫、宫内见土星；R12 仅作三宫头多产星座的触发句，R10 只在问兄弟姐妹有无/性别/数量时用，R11 只说明本命优先；按 R3/R4 核上升主与三宫主相照/互容、最后相位、失尊逆行燃烧与过错归属。未问短途/消息/谣言，不列 R5/R8/R6/R7。
- action：请补上升度数、宫位表与月亮相位；文本题只做相关 R 的文本核对，不索盘。
- condition_match：已核 R2/R3/R4 的兄弟和合条件（R10/R11/R12 仅按触发或方法边界引用）；missing_info：上升度数/宫位表/月亮相位未给。若所问改为短途、消息或谣言，才分别取 R5、R8、R6/R7。
自然语言答段：本问只按 R3/R4 看上升主与三宫主是否相照/互容、最后相位、失尊逆行燃烧与过错归属；R12 只作触发句，R11 只说明本命优先。未问短途/消息/谣言就不展开 R5/R8/R6/R7。以上只给第三宫兄弟和合的条件与倾向，不替现实亲属纠纷下结论。
（不把单一落宫当现实保证。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把第三宫当兄弟关系必然 | 见土火落三宫就断兄弟必害 | 按 R4 先核失尊/逆行/燃烧等条件，缺项写条件不足 |
| 凭传闻断谣言真假 | 没有按 R6 就断言消息真伪 | 按 R6/R7 核上升主/月亮/定位星、固定星座与吉星相位 |
| 只取吉星不看过错 | 见吉星落上升就断对方全错 | 按 R4 同时看 R3 的互容与过错规则 |
| 缺盘硬排 | 缺时刻地点仍给上升与宫位 | 列缺项；只做第三宫文本读法 |

**如果 X 失败 → Y**：以上四条失败模式同时作为回退规则——标缺依据、只列条件、核完整触发段、缺盘只做文本读法。


**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语或现实保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. R 节缺某条件时，明说缺依据，不补造；短途按 R5、谣言按 R6/R7、消息按 R8。
**自查清单**：
- [ ] 是否定位第三宫与上升主/三宫主？
- [ ] 是否按 R12 多产星座触发、R10 兄弟姐妹有无/性别/数量及保留、按 R11 说明本命优先与方法边界、和合/失和与过错归属？
- [ ] 是否按 R5 核对短途、R8 核对消息、R6/R7 核对谣言真假？
- [ ] 是否不替用户处理现实亲属纠纷？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

- 从本 skill 的 R 节选一条原句，写出它要求的盘面/材料条件，并标出你手上缺哪一项。
- 找一句书里的断语，改写成「原书在某条件下这样说」，不当作对某人的事实判断。

## 🚫 反例黑名单（不要做的事）

1. 只抓一个术语/一颗星/一句赋文就下整盘或现实结论。
2. 把「第三宫：兄弟、短途与消息」之外的其他体系（八字、奇门、星座等）混进来解释。
3. 用古书断语给用户贴标签；编造原书没有的改运方法或出处。
4. 不得仅凭传闻或未核 R6–R7 就断谣言真假；不得把土/火落三宫的失尊/逆行/燃烧条件漏掉。

## 灰色地带

- 原书同一主题有不同说法时，两说并列并各标篇名/出处，不替原书调停。
- 用户只给部分资料时，先区分文本问题与起盘问题；只有要落到具体盘面且资料不足时才停下要缺项。
