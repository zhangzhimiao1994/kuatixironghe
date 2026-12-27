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

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-house-3-brethren.md](references/horary-house-3-brethren.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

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

1. **过闸门**　输入：用户原话 → 输出：是否进入本 skill（未过则整行不显示）。
   - 核对是否显式出现「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」或明确卜卦术语问句。
   🔴 **CHECKPOINT**：泛化词（占星、星盘、星座、运势、出生信息）单独出现 → 整行不显示、不引原书、不下结论。

2. **收齐问题与盘面**　输入：问题与已有材料 → 输出：文本题/盘题归类 + 盘面字段或 `missing_info`。
   - 盘题收齐：所问之事、提问时刻（公历/农历+时区）、地点、已有星盘（上升、宫位、行星位置）。只问第三宫含义或术语的文本题走文本分支：不索要时间、地点或盘面，按 R1–R12 做文本核对；缺盘只做文本读法，不硬起盘。
   🔴 **CHECKPOINT**：盘题缺时刻、时区或地点 → 停在文本读法与缺项清单，严禁给上升与宫位结论。

3. **定位第三宫与筛选子题**　输入：所问子题与盘面 → 输出：第三宫字段表与子题归类（对照 [references/horary-house-3-brethren.md](references/horary-house-3-brethren.md) §B1）。
   - 列上升主星与第三宫主星、第三宫内行星、与上升/三宫主成相位的行星；按 R1/R2 定第三宫主题（兄弟、姐妹、邻里、短途、消息、谣言），并先区分本问落在「兄弟和合 / 兄弟有无性别 / 短途出行 / 消息谣言」哪一子题。长途旅行（非当日/次日往返）转 `horary-house-9-journeys`。

4. **核对对应子题条件**　输入：第三宫字段 + 所选子题 → 输出：条件对照表与 R 编号（对照 [references/horary-house-3-brethren.md](references/horary-house-3-brethren.md) §C1）。
   - 兄弟邻里和合：只核 R3/R4/R9（一宫主与三宫主相照或互容、最后相位、吉凶星落一/三宫与过错归属、土/火/南交落三宫的失尊/逆行/燃烧条件）。
   - 兄弟有无/性别：核 R10/R11/R12（阴阳星座与行星；注明 R10 Lilly 保留、R11 本命优先与 R12 截断仅作触发句）。
   - 短途出行：核 R5（20–40 英里或当日/次日往返；一宫主/月亮行速、落三宫或相位、最强尊贵星座定方位）。
   - 消息与谣言：核 R6/R7（一宫主/月亮及其定位星、四角固定星座、月金离凶入吉）与 R8（凶消息按行星区分受损对象）。未问的子题不列成通用清单。
   🔴 **CHECKPOINT**：核对土/火落三宫时是否已查本质尊贵、逆行、燃烧；核对谣言时是否已核 R6/R7 四角与固定星座，缺项必须标缺。

5. **收口**　输入：条件对照、缺项与边界 → 输出：终稿（含 `perspective`/`insight`/`action`、`condition_match`、`missing_info`）。
   - 盘题输出「上升/三宫主/宫内行星 + 对应子题条件 + 缺项」；文本题输出「句义/主题 + R 条件 + 出处 + 缺依据」；不替用户处理现实亲属纠纷，不承诺关系一定如何。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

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

**如果 X 失败 → Y**：
- 如果准入条件核验失败（无显式卜卦词或属其他体系）→ 本体系整行不显示，不引原书、不下结论。
- 如果盘题缺提问时刻、地点、三宫主或四角星座资料 → 停在第三宫文本读法，列出 `missing_info`，不硬排盘。
- 如果用户问长途/出国旅行（超出 R5 短途定义）→ 转 `horary-house-9-journeys`，不拿第三宫硬套。
- 如果用户要求未核 R6/R7 就断谣言真假，或替其裁决亲属/邻里是非 → 停在条件对照层，不作现实纠纷裁决。
- 如果涉及就医、用药、危机、法律纠纷或重大财产决定 → 优先给出现实专业/急救路径，仅保留历史文本边界说明。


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

1. **子题分流**：用户问「卜卦盘看这则公司裁员谣言是真的吗」，写出应取哪几条 R（R6/R7，若涉受损对象再看 R8）以及为何不列 R3/R4 兄弟和合句。
2. **凶星落三宫条件**：读 R4 与 R9，写出土星或火星落第三宫时，哪项例外条件可以缓解失和判断（在其自身本质尊贵内），哪三项状态会加重失和（游走/逆行/燃烧）。
3. **短途 vs 长途**：按 R5 写出原书对「短途」的界定，并说明若用户问「下月去欧洲出差」应转交哪一个 skill。
4. **方法边界**：对照 R10、R11、R12，说明为什么不能把 R12 截断句擅自补全，也不能无视 R11 的「本命优先」声明。

## 🚫 反例黑名单（不要做的事）

1. 见土星或火星落第三宫，不核本质尊贵、逆行、燃烧条件（R4/R9）就直接断「兄弟必害/邻里必反目」。
2. 未核 R6/R7 的四角固定星座、一宫主/月亮/定位星与吉凶相位，仅凭传闻内容就断谣言真假。
3. 把长途旅行、留学或跨国迁移（第九宫）混入第三宫短途规则（R5）。
4. 擅自补全 R12 截断句，或忽略 R11 本命优先与 R10 Lilly 对兄弟数量规则的保留态度。
5. 只看吉星落一宫就单方面指责亲属/邻居全错，挑拨现实亲属关系或替用户做纠纷决定。
6. 混入八字、奇门、现代星座体系，或用古书「evil conditioned」等评价语给真人贴标签。

## 灰色地带

- **原书同一主题有不同说法时**：两说并列并各标出处与 R 编号，不替原书强行调停。
- **表面和合但后续隐患（R4）**：R4 指出有时提问当下看似和睦，但若三宫凶星游走/逆行/燃烧且受克，后期易生怨怼；输出时须标明原书条件，不制造无根据的猜忌。
- **跨城出差介于短途与长途之间**：按 R5「当日或次日可往返」界定；超过此范围或涉异国长途转 `horary-house-9-journeys`，边界模糊时先向用户确认行程时长与距离。
- **问公共事件谣言 vs 私人消息（R8）**：R8 同时给出私人与国家/公共事务两套读法；须先明确用户问的是私人消息还是公共传闻，不混套国家官员类象。
- **用户只给部分盘面资料**：只核已有条件，缺四角星座或月亮相位时停在 `missing_info`。
