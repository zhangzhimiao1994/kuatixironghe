---
name: horary-house-1-life
description: 当用户显式请求卜卦占星并问及「第一宫：问者本人与生命」时使用；依据《Christian Astrology》中问者、生命、身体、性情与来意的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定；术语问句算显式。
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

# 第一宫：问者本人与生命

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-house-1-life.md](references/horary-house-1-life.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用卜卦占星讲讲「第一宫：问者本人与生命」这条怎么看，原书依据是什么？
- 我在看卜卦占星，问题落在「问者、生命、身体、性情与来意」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名卜卦占星 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. Of the firfl Houfe and its fignification. The fird houfe, which containeth all that part of Heaven' &otn the line where the figure one ftandeth, until! the figure- two, where the fecond houfe bcginneth. >（《Christian Astrology》Book I, Chap. VII·第一宫：问者本人与生命）
2. It hath fignification of the life of man,of the ftature, colour, complexion* forme and fhape of him that propounds the Que- dion, or is borne } in Eclipfes and great Con junctions, and sipon the © his annuall ingreffe into T $ it fignifieth the Com¬ mon people, or generall State of that Kingdome where the Fi~ gure is ere&ed.（《Christian Astrology》Book I, Chap. VII·第一宫：问者本人与生命）
3. The Confignificators of this houfe are T and T?; for as this houfe is the firft houfe, fo is T the firft Signe, and h the firft oi ‘the Planets,and therfore when h is but moderately well fortifi- ed,in this houfe,andin anybeneuolent afpeft of^ $ ®or 2> ,tt promifeth a good fober conftitution of body, and dually long life * 5 doth alfo joy in this houfe, becaufe it reprefents the Head, and he the Tongue, Fancy and Memory: when he is well dignified and pofited in this houfe, he produced! good Orators : it is called the Afcendant, becaufe when the © com- meth to the cufp of this houie* he alcends, or then aiifeth, and is vifible in our Horizon.（《Christian Astrology》Book I, Chap. VII·第一宫：问者本人与生命）
4. Of colours, it hath the White ; that is, if a Planet be in^ this houfe that hath fignification of white, the complexion of the Party is more pale, white or wan j or if you enquii e after the colour of the cloaths of any man, if his fignificatcr be ill the firft houfe, and in a Signe correfponding, the parties appa¬ rel! is white or gray, or fomewhat neer that colour, fo alio if the Qjefiion be for Cattle, when their Significators are found in this houfe, it denotes them to be of that colour or neer it:（《Christian Astrology》Book I, Chap. VII·第一宫：问者本人与生命）
5. There is nothing appertaining to the life of man in this worlds which in one way or other hath not relation to one of the twelve Houfes of Heaven, and as the twelve Signes are ap¬ propriate to the particular members of mans body * fo allb doe the twelve houfes reprefent not onely the feverall parts of man, but his a&ions,quality of life and livings and the curiofity and judgment of our Fore-fathers in Aftrology, was fuch, as they have alotted to every houfe a particular iignification5 and fa diftinguifhccl humane accidents throughout the whole twelve houfes, as he that uuderftands the Queftions appertaining to each of them,{hal not want fufficient grounds wheron to judge or give a rationall anfwer upon any contingent accident, and（《Christian Astrology》Book I, Chap. VII·第一宫：问者本人与生命）
6. And as it is the firfl houfe, it reprefents the head and face of man, fo that if either T? or ^3 be in this houfe, cither at the time of a Q^iedion, or at the time of birth, you (hall obferve（《Christian Astrology》Book I, Chap. VII·第一宫：问者本人与生命）
7. fome blemilh in the face, or in that member appropriate to the Signe that then is upon the culp of the houle ; as if T be in the Afcendant, the mark, mole, or fcarre is without fade in the head or face * and if few degrees of the Signe afeend, the mark is in the upper part of the head ; if the middle of the Sign be on the cufp, the mole, mark or fear is in the middle of the face,or neeritj if the later degrees afeend, the face is blemifhed neec the chin,towards the neck: This I have found true in hundreds of examples.（《Christian Astrology》Book I, Chap. VII·第一宫：问者本人与生命）
8. The houfe is Mafculine,（《Christian Astrology》Book I, Chap. VII·第一宫：问者本人与生命）
9. four or five hours after; that very hour and minute of hour when I,break it open, and perceive the intention oftht Querent* is the time to which I ought to erect my Figure, and-from thence to draw mine Attrologicall Judgment: This way and man¬ ner have I pradifed, and found fucceffe aniwerable: And（《Christian Astrology》·第一宫：问者本人与生命）
10. and after it a Table of Houfes for the latitude of 52. degrees, which will ferve in a manner, all the Kingdome of England on this fide Newark^ upon 7>e«f, without fenfible errour ; and this（《Christian Astrology》·第一宫：问者本人与生命）

## I：核心解释

1. 本 skill 只读《Christian Astrology》中「第一宫：问者本人与生命」所管的主题：问者、生命、身体、性情与来意。
2. R 节的原句是条件句：先说明每句在什么条件下说，再谈倾向；条件不齐时不把原文句子升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Christian Astrology 只取 Book I 基础与 Book II 问卦；Book III 本命法不在本 skill 范围内。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些盘面/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到卜卦占星的相关盘面/材料，问「第一宫：问者本人与生命」在书里到底怎么读。
2. 用户把「第一宫：问者本人与生命」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「第一宫：问者本人与生命」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 收问题/盘面 | 问题与材料 | 盘面字段或文本题标记 |
| 3 定位第一宫 | 盘面 | 上升/宫主/宫内行星/共象征星 |
| 4 逐项核对 | 盘面 | 身体/头面/肤色条件与缺项 |
| 5 收口 | 条件与缺项 | 倾向/依据/不作医疗诊断 |

1. **过闸门**　输入：用户原话 → 输出：是否进入本 skill（未过则整行不显示）。
   - 核对是否显式出现「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」或明确卜卦术语问句。
   🔴 **CHECKPOINT**：泛化词（占星、星盘、星座、运势、出生信息）单独出现 → 整行不显示、不引原书、不下结论。

2. **收齐问题与盘面**　输入：问题与已有材料 → 输出：文本题/盘题归类 + 盘面字段或 `missing_info`。
   - 盘题收齐：所问之事、提问时刻（公历/农历+时区）、地点、已有星盘（上升、宫位、行星位置）。只问第一宫含义或术语的文本题走文本分支：不索要时间、地点或盘面，按 R1–R10 列宫位主题、身体外貌条件与缺依据；只有盘题才进入第 3 步定位上升与宫主。
   🔴 **CHECKPOINT**：盘题缺时刻、时区或地点 → 停在文本读法与缺项清单，严禁给上升与宫位结论；题涉信函来往时按 R9 以拆信并领会问者来意之刻核对受问时间，按 R10 纬度宫位表理解宫位随地点不同。

3. **定位第一宫**　输入：盘面上升/宫主/宫内星与相位 → 输出：第一宫字段表（对照 [references/horary-house-1-life.md](references/horary-house-1-life.md) §C1）。
   - 列上升星座与度数、第一宫主星及其落宫/落座、第一宫内行星、与上升或主星成相位的行星；按 R1/R2 取第一宫主题（生命、身体、外貌、性情），以 R5 十二宫总纲说明宫位分工，按 R6/R4 取头面/肤色条件，按 R3 看上升共象征星（白羊/土星；水星喜居第一宫）与上升命名，按 R8 注明第一宫为阳宫。

4. **逐项核对（按所问子题筛选）**　输入：第一宫字段 + 所问子题 → 输出：筛选后的条件对照表与 R 编号（对照 [references/horary-house-1-life.md](references/horary-house-1-life.md) §B1）。
   - 先定本问落在生命/身体/外貌/肤色/痣痕哪一项，只列相关 R（身体/生命看第一宫与主星强弱 R1–R3；头面痣痕看 R6+R7 完整触发段；肤色/衣色看 R4）；未问肤色/痣痕不把 R4/R6/R7 全列成通用清单。「性情」只有 R3 言语/想象/记忆部分支撑，标部分；问者「来意」无对应 R 句时明说缺依据，不把上升星座直接当来意。
   🛑 **CHECKPOINT**：若涉及现实急症、身体不适或要求断寿命长短 → 停在条件层并优先给出现实医疗路径，严禁由 R3 长寿句断寿命或做医疗诊断。

5. **收口**　输入：条件对照、缺项与边界 → 输出：终稿（含 `perspective`/`insight`/`action`、`condition_match`、`missing_info`）。
   - 盘题输出「上升/宫主/宫内行星 + 对应 R 条件 + 哪些缺依据」；文本题输出「句义/主题 + R 条件 + 出处 + 缺依据」；不承诺健康、寿命或现实结果，不替用户做医疗决定。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设材料，仅示范：本问只问「生命/身体」，未问肤色/痣痕/性情/来意）**：
- perspective：这是第一宫盘题，R 只能给生命/身体的原书条件，不能断寿命或诊断。
- insight：上升白羊、第一宫主火星落第一宫、宫内见土星；只核生命/身体主题：看第一宫、宫主强弱与宫内行星，按 R2 取生命/身体主题、R1 取宫位字段；「性情」只有 R3 部分支撑，本问未问不展开；「来意」无 R 句标缺依据。未问肤色/头面痣痕，不列 R4/R6/R7。
- action：请补上升度数/宫位表与相关行星相位；现实健康问题交专业意见。
- condition_match：已核第一宫、宫主与 R1/R2 的生命/身体条件；missing_info：上升度数/宫位表/相关相位未给。若所问改为肤色、痣痕或性情，再分别取 R4、R6+R7、R3 部分支撑。
（不作健康/寿命判断。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把上升星座当「来意」 | 只说「上升白羊所以想问新事」 | 「来意」没有 R 句就标缺；只用 R 的第一宫主题（生命/身体/外貌/性情） |
| 健康/寿命断语 | 由第一宫得吉就断长寿，或得凶就断重病 | 只列 R 条件与倾向，不给寿命/诊断；医疗问题交专业意见 |
| 痣痕当必然 | 见 R6+R7 度数段就断言某人有痣 | 先核 R6+R7 完整段（土/火落第一宫触发 + 头面痣痕 + 度数定位），资料不足只写条件 |
| 缺盘硬排 | 缺时刻地点仍给上升与宫位 | 列缺项；只做第一宫文本读法 |

**如果 X 失败 → Y**：
- 如果准入条件核验失败（无显式卜卦词或属其他体系）→ 本体系整行不显示，不引原书、不下结论。
- 如果盘题缺提问时刻、时区、地点或上升度数 → 停在第一宫文本读法，列出 `missing_info`，不硬排盘、不报上升。
- 如果用户问「问者来意」或同刻异地上升完整机制（R1–R10 未命中）→ 明说「R 节缺该原句/仅有 R10 纬度表线索」，不凭上升星座编造来意。
- 如果用户要求由第一宫断寿命、做疾病诊断或断言必有痣痕 → 停在原书条件层（R3/R6/R7 须核触发前提），医疗与生命安全交专业医生。
- 如果涉及就医、用药、危机、法律或重大财产决定 → 优先给出现实专业/急救路径，仅保留历史文本边界说明。


**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语或现实保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. R 节缺「来意」原句、而同刻不同城市上升差异仅有 R10 纬度表线索（完整机制未载）时，明说缺依据，不补造。
**自查清单**：
- [ ] 文本题是否不索要时间地点？盘题是否收齐提问时刻、地点或盘面，并按 R9 核对信函受问时？
- [ ] 是否核对上升/宫主/宫内行星/共象征星，并按 R8 注明第一宫为阳宫？
- [ ] 是否标出 R 缺「来意」原句、城市差异仅有 R10 纬度表线索？
- [ ] 是否不做健康/寿命诊断？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **子题筛选**：用户问「卜卦盘第一宫看身体状态怎么读」（未问肤色与痣痕），写出应引用的 R 编号（R1–R3）及为何不应把 R4/R6/R7 全量堆入回答。
2. **触发前提核对**：读 R6 与 R7，写出「头面痣痕」成立前必须先核对哪两项盘面条件（土/火落第一宫 + 上升度数落初/中/末度）。
3. **缺依据识别**：对照 R1–R10，指出「问者来意」「完整性格鉴定」为什么不能直接从上升星座推导。
4. **安全改写**：把「土星在第一宫有吉相，所以你一定长命百岁」改写成符合本 skill 口径的条件句与边界声明。

## 🚫 反例黑名单（不要做的事）

1. 把上升星座直接当成「问者来意」或真人完整人格鉴定，无视 R 节缺「来意」原句。
2. 由 R3 土星得力长寿句或第一宫吉凶星直接给出寿命断言、重病预言或现代医疗诊断。
3. 脱离 R6/R7 的土/火落第一宫触发前提，见上升度数就断言某人脸上必有痣痕。
4. 用户只问生命/身体却把未问的肤色（R4）、痣痕（R6/R7）全部堆成模板清单。
5. 缺提问时刻、时区或地点时硬起盘报出上升度数与宫位，或把八字/奇门/现代星座性格混入解释。
6. 编造原书未载的改运/化解法或用 Book III 本命盘寿夭法替代第一宫问卦读法。

## 灰色地带

- **原书同一主题有不同说法时**：两说并列并各标出处与 R 编号，不替原书强行调停。
- **用户只给上升星座未给度数与宫内星**：只能说明第一宫主题与该星座的基本归属，无法核对 R7 初/中/末度痣痕或 R3/R4 宫内星条件，缺项列入 `missing_info`。
- **问者同时问健康不适与第一宫状态**：先给现实就医/急诊路径，再说明本 skill 仅提供 R1–R3 历史文本条件，疾病专题归 `horary-house-6-sickness`。
- **信函或异步提问的时间争议**：按 R9 以占星师拆信并领会问者来意之刻为原书依据；若用户仅知发信时间不知受问时间，标明时间口径差异。
- **世俗盘（日月食/春分入白羊）vs 个人问事**：R2 提及世俗盘中第一宫主民众与国态，个人问事时不得把世俗盘义项混套到个人身上。