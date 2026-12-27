---
name: horary-dignities-significators
description: 当用户显式请求卜卦占星并问及「尊贵、接纳与象征星」时使用；依据《Christian Astrology》中本质/偶然尊贵、接纳、象征星与月亮的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定；术语问句算显式。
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

# 尊贵、接纳与象征星

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-dignities-significators.md](references/horary-dignities-significators.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用卜卦占星讲讲「尊贵、接纳与象征星」这条怎么看，原书依据是什么？
- 我在看卜卦占星，问题落在「本质/偶然尊贵、接纳、象征星与月亮」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名卜卦占星 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. THe exa& way of judicature in Aftrology is, firft, by being perfeft in the nature of the Planets and Signes. Secondly, by knowing the ftrength, fortitude or debility of the Planets,Significators,and a well poyiing of them and their alpe&s and feverall mixtures, in your judgment.（《Christian Astrology》·尊贵、接纳与象征星）
2. Reception is when two Planets that are fignificators in any Qjieftion or matter, are in each others dignity 5 as © in V * and cf in SI 5 here is reception of thefe two Planets by Hou¬ les j and certainly this is the ftrongeft and belt of all recepti¬ ons. It may be by triplicity terme or face,or any effentiall digJ（《Christian Astrology》·尊贵、接纳与象征星）
3. The ufe of this is much * for many times when as the effect¬ ing of a matter is denyed by the APpe&s, or when the fignifi- cators have no Alpeft to each other, or when it feemes very doubtfull what its promiled by □ or cP of the fignificators* yet if mutuall Reception happen betwixt the principall figni¬ ficators, the thing is brought to pafle, and that without any great trouble, and fiiddenly to the content of both parties.（《Christian Astrology》·尊贵、接纳与象征星）
4. Hoever interrogates, be his Condition what it will be. Kings Noble, Pricft or Layman^ the Afcendant, the Lord thereof and the 2> are his ftgnificators : and（《Christian Astrology》·尊贵、接纳与象征星）
5. I o Btet in every Dijeafe have care to the place of the 7> , for fife is a general! Significatrix in all things•（《Christian Astrology》·尊贵、接纳与象征星）
6. A Planet is then faid to be really ftrong tvhen he hath many Eflential dignities, which are knownc, by his being either in his Houfe5ExaItation,Triplicuy,Terme or Face,at time of ere¬ cting the Figure. As for Example :（《Christian Astrology》·尊贵、接纳与象征星）
7. for accidental! dignities in this manner of judgement, giveth hopes, but not real! afluranee.（《Christian Astrology》·尊贵、接纳与象征星）
8. of the Querent, or thing quefted ; we meane no other thing then that Planet who is Lord of that Signe w hxh afcends, or Lord of that Signe from which houfe the thing demanded is re¬ quired » as if from the feventh houfe, the Lord of that Signs defcending on theCiifp is Significator, and fo in the reft: but of this in the enfuing judgments.（《Christian Astrology》·尊贵、接纳与象征星）
9. Aknuten, of any houfe is that Planet who hath moft dignities in the Signe afcending or defcending upon the Cufp of any houle5whereon or from whence you require your judgment.（《Christian Astrology》·尊贵、接纳与象征星）
10. Cbp^nijicator is when you find another Planet in afpe6h ov conjunftion with that Planet who is the principall Signifi-* cator ; this Laid Planet ihall have fignification more or lefle, and either aftlft or not In effc&ing the thing deiired, andiV hath fomething to doe in the Judgment, and ought to be con- fidcred : if a friendly Planet, he notes good $ if an infortune the contrary, viz. either the deftru&ion of thekhing, or diftur- bance in it*（《Christian Astrology》·尊贵、接纳与象征星）
11. A Planet is then Paid to be Peregrine., when he is in the de¬ grees of any Signe wherein he hath no effentiall dignity : As T? in the tenth degree of V , that Signe being not his Houle* Exaltation* or of his Triplicity, or he having in that degree either Terme or Faces, he is then Paid to be Peregrine 5 had he been in 27, 28, &c. of T * he could not be termed Peregrine* becaule then he is in his owne Terme.（《Christian Astrology》·尊贵、接纳与象征星）
12. Accidentall Fortitudes. n the Mid'heaven or Aj Cendant n the feventb,fourth & elevMtb boujes n the fecond and fifth n the ninth n the third boure（《Christian Astrology》·尊贵、接纳与象征星）
13. )Wtft in motion h ¥ <d when Orient all 5 and $ when Occidental! fk j) encreafmgy or when fie is OccF > dentall j ?reefrom Combufiion and ® Beams In the heart of the ® 5 or Cazimi ln part ill d with % and 2 In part ill d with SI [n par till Ato ¥ and 2 - - In partiU^ to % and 2 In d with Cor Ltfonis* in 24»degr» Si Or in d with Spied J# > in 18* ^ In the twelfth Houfe（《Christian Astrology》·尊贵、接纳与象征星）
14. Retrograde Slow in motion T? % d Occident all 2 2 Orient all 3) decreaftng in light Comkufl of the ® Vnder the ® Beatnes Part HI d with h td Bcjisgedof Tj and d PartillcPofh ord PartillOcfyj erd In d with Caput Alget' in 20. b' y or within] five degrees（《Christian Astrology》·尊贵、接纳与象征星）
15. It may be by triplicity terme or face,or any effentiall digJ nity 5 as 9 in Y, and ® in 5 here is reception bytiiplici- ty, if the Queftion or Nativity be by day : fo 9 in the 24. of y*and d" in the 16* of H 5 here is reception by terme*cf being in the terms of 9 ,and (he in his termes.（《Christian Astrology》·尊贵、接纳与象征星）
16. So the © in any part of s is Peregrine, having no manner of dignity in that Signe. This is very much materiall in all Qneftions to know the Peregrine Planet,iefpecially in queftions of Theft 5 for euer al-（《Christian Astrology》·尊贵、接纳与象征星）
17. Peregrine Planet,iefpecially in queftions of Theft 5 for euer al- moft the fignificator of the Theefe is known by the Peregrine Planet pofited in an Angle, or the Pecond HouPe.（《Christian Astrology》·尊贵、接纳与象征星）
18. Vojd of cours A Planet is voyd of courfe,when he is Peperated from a Pla¬ net, nor doth forthwith, during his being in that Signe, ap¬ ply to any other: This is molt ufually in the 3); in judges ments doe you carefully oblerve whether {he be voyd of courle yea or no; you (hall Peldome lee a bufinefle goe handfomely forward when fhe is Po.（《Christian Astrology》·尊贵、接纳与象征星）
19. F ruff rat ion* F ruftration is, when a Pwift Planet would corporally joyne with a more ponderous, but before they can come to cP * the more weighty Planet is/oyned to another, and fo the cP of the An IntroduStion to AUrologte. iI3 the firft is frti ft rated, as 5 in ten degrees of V , d twelve, V in thirteen of V i here y ftrives to come to d with d , but d firft gets to d with ¥ > whereby y is fruftrated or the d ofcf :inQue- ftions it fignifies as much as our common Proverb, Two Voggef qmrrell, a third gets the Bone,（《Christian Astrology》·尊贵、接纳与象征星）
20. A Planet is laid to be Co nbuft of the ® , when in the fame ComhujHon* Signe where, the ® is in, he is not diftant h orn the ® eight de¬ grees and thirty minutes, either b.fore or after the ®; as 'if in the tenth degree of T , and ® in the eighteenth of T ; here Y is combuft: or let the ® be in eighteen of T , and 'if in twenty（《Christian Astrology》·尊贵、接纳与象征星）
21. Hayz is, when a Mafculine and Diurnal Planet is in the day Hayz. time above the earth, and in a Mafculine Signe, and fo whena Feminine, Nofturnal Planet in thenigHFif in a Feminine Sign and under the earth •* in Qneftions it ufually fhewes the content of th^ Querent at time of the Qieftion, when his ftgnificator i$ lb found. „（《Christian Astrology》·尊贵、接纳与象征星）
22. Life which you find moft verity in : the ftgnificator o£ the Querent combuft, fhewes him or her in great feare, and over- powred by fome great p f on. A Planet is faid to be ltiil under the ^un-beames,until 1 he is 'Under the 0 fully elongated ordiftant from his body I7,degr. either before beams*（《Christian Astrology》·尊贵、接纳与象征星）
23. A Planet is in the heart of the Sunne,or in Cazimi,when he Cazimi,or in is not removedfrom him 17.min.or is within 17.min.forward the hart of orbackward,as ® in 15.30. £ in 15,25.0! <d * here y is the ®« in Cazimi, and all Authors doe hold a Planet in Cazimi to be fortified thereby ; you mult obferve all Planets may be inCom-（《Christian Astrology》·尊贵、接纳与象征星）
24. h V and c? ,are Orientall of the © ,from the time of their cf with him, untill they ome to his cP* from whence untill againe they come to d , they are faid to be Occidental!; to be Orientall is no other thing then to rile before the ® : to be Occidental! is to be feen above the Horiron, or to fet after the ■- © isdowne: 2 and 2 can make no G A or cP <0 the（《Christian Astrology》·尊贵、接纳与象征星）
25. Befieging is, when any Planet is placed betwixt the bodies of the two Malevolent Planets 7?: and v as Tj in 15. Vy ; cf in 10. of T, 2 in 13 V : here Venw is befieged by the two - in fortunes, and it represents in queftions, a Man going out of Gods bleiling into the warme Sunne \ I mean if 2 be a fignifi- catrix that time in the figure*（《Christian Astrology》·尊贵、接纳与象征星）
26. When a Planet moveth forward in the Signe, as going out of 3 3«degr. into 14. and fo along* W hen a Planet goeth backward, as out of 10c degr. into 9, When he moves not at all, as the (uperiours doc not 2,3, or 4, dayes before Retrogradation..（《Christian Astrology》·尊贵、接纳与象征星）
27. A ready T able whereby to examine the Fortitudes and Debilities of the Planets. Effentiall Dignities. A Planet in bis own: boufe9 or intnu- Uial reception with another Planet by' houfe, pad have Dignities In bis exaltationy or reception by ex¬ altation In bis owne Tr/plicity In bis owne Derm: Decanate or Face Debilities. In bis Detriment 5 ; In bis Fall（《Christian Astrology》·尊贵、接纳与象征星）
28. vulgarly knowne : fhe finifheth her courfe through the whole twelve Signs in 27 days, 7 hours and 43 min. or thereabouts: her meane motion is 13 degr. 10 min, and 3 6 leconds, but fhe moveth fometimes lefTe and fometimes more, never exceed¬ ing 15 degr. and two min* in 24 hours fpace.（《Christian Astrology》·尊贵、接纳与象征星）

## I：核心解释

1. 本 skill 只读《Christian Astrology》中「尊贵、接纳与象征星」所管的主题：本质/偶然尊贵、接纳、象征星与月亮。
2. R 节的原句是条件句：先说明每句在什么条件下说，再谈倾向；条件不齐时不把原文句子升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些盘面/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到卜卦占星的相关盘面/材料，问「尊贵、接纳与象征星」在书里到底怎么读。
2. 用户把「尊贵、接纳与象征星」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「尊贵、接纳与象征星」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 收问题/盘面 | 问题与材料 | 盘面字段或文本题标记 |
| 3 定象征星/文本取法 | 盘面或 R 文本 | 盘面身份或取法条件 |
| 4 查尊贵/接纳 | 盘面或文本条件 | 本质/接纳/其他状态/偶然缺项 |
| 5 收口 | 象征星与条件 | 条件表/倾向/不作保证 |

1. **过闸门**　输入：用户原话 → 输出：是否进入本 skill（未过则整行不显示）。
   - 核对是否显式出现「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」或明确卜卦术语问句。
   🔴 **CHECKPOINT**：泛化词（占星、星盘、星座、运势、出生信息）单独出现 → 整行不显示、不引原书、不下结论。

2. **收齐问题与盘面**　输入：用户问题与已有材料 → 输出：文本题/盘题归类 + 盘面字段或 `missing_info`。
   - 盘题收齐：所问之事、提问时刻（公历/农历+时区）、地点、已有星盘（上升、宫位、行星位置）。
   - 只问术语/句义或象征星取法 → 走文本分支：不索要时间、地点或盘面，直接按 R4/R8/R5/R9/R10 与 R2/R3/R6/R27 做文本核对；缺盘只做文本读法，不硬起盘。
   🔴 **CHECKPOINT**：盘题缺时刻、时区或地点 → 停在文本读法与缺项清单，严禁给上升与宫位结论。

3. **定象征星**　输入：所问之事与盘面（或文本取法问题） → 输出：五类象征星身份对照表（对照 [references/horary-dignities-significators.md](references/horary-dignities-significators.md) §B1）。
   - 问者取 Asc 星座及主星（R4），所问之事取对应宫头星座主星（R8），月亮为普遍共象征星（R5）；与主象征星成相位或合相的行星按 R10 记为共同象征星（co-significator）；该宫头星座中本质尊贵最多者按 R9 记为 Almuten。
   🔴 **CHECKPOINT**：宫主、Almuten、共同象征星三者是否各自标明取法且无混写；未分清前不进入强弱评估。

4. **查尊贵与接纳**　输入：已定位的象征星落座/度数/宫位/相位 → 输出：四层尊贵与状态核对表（对照 [references/horary-dignities-significators.md](references/horary-dignities-significators.md) §B2–§C1）。
   - 本质：按 R6 五类（House/Exaltation/Triplicity/Term/Face）与 R27 强弱表；按 R11/R16/R17 查游走（Peregrine，盗窃题尤重）。
   - 接纳：按 R2/R3/R15 查宫主互容及三分性/界接纳。
   - 其他状态：按 R18–R26 查空亡（Void of course）、挫折（Frustration）、灼伤（Combust ≤8°30′）/日光下（Under beams ≤17°）、得时得位（Hayz）、日心（Cazimi ≤17′）、东出/西出、围困（Besieging）、顺逆行/留；按 R28 查月亮运动速度。
   - 偶然：按 R7/R12–R14 列角/续/果、顺逆、东西出、月相、离灼、日心、吉凶星相、十二宫、围困等表头；明确标注 R7「只给希望、不作保证」，且 R12–R14 无分值、OCR 失真，缺项明说不补造。

5. **收口**　输入：象征星表、四层尊贵核对结果与缺项 → 输出：终稿（含 `perspective`/`insight`/`action`、`condition_match`、`missing_info`）。
   - 盘题输出「象征星表 + 尊贵/接纳依据 + 缺项」；文本题输出「定义/取法 + R 条件 + 出处 + 缺依据」；不把古籍断语当现实保证。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设材料，仅示范）**：
- perspective：这是象征星与尊贵盘题，R 只给各行星的尊贵/接纳与条件，不能由单一相位断成事。
- insight：上升白羊、第一宫主火星落摩羯、所事宫主金星落天秤；先分别列宫主/共同象征星/Almuten 取法，再按 R6/R27 列本质尊贵、按 R2/R3 查接纳、按 R7/R12–R14 列偶然尊贵缺口；偶然尊贵只给希望，OCR 缺值不当分值。
- action：请补两主星宫位、相位与度数；文本题只读 R6/R27/ R2/R3/R7。
- condition_match：已核宫主身份、本质尊贵与接纳；missing_info：共同象征星/Almuten 取法与相位、偶然尊贵完整表头与 OCR 分值缺。
（不混写宫主/Almuten/共同象征星。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把宫主/Almuten/共同象征星混为一谈 | 只说「宫主」却换成另一个行星 | 分别列：宫主=宫头星座主星；Almuten=该宫头星座中尊贵最多；共同象征星=与主象征星成相位的行星 |
| 用偶然尊贵或单一相位保证结果 | 见吉星或相位就断成事 | 先按 R6/R2/R3 列本质尊贵、接纳与宫位，再谈倾向；R7 只给「希望」 |
| 不看宫位只看行星性质 | 忽略所事宫主与宫位强弱 | 先定位问题所属宫，再取该宫主星；盘面缺项写缺 |
| 缺盘硬断/越界承诺 | 缺时间地点仍给上升结论，或给一定应期 | 列缺项，仅做文本读法；只给条件与倾向 |

**如果 X 失败 → Y**：
- 如果准入条件核验失败（无显式卜卦词或属其他体系）→ 本体系整行不显示，不引原书、不下结论。
- 如果盘面缺提问时刻、地点或行星度数 → 停在文本读法，列出 `missing_info`，不硬算尊贵分或报上升。
- 如果象征星身份混淆（宫主、Almuten、共同象征星混写）→ 退回第 3 步，逐一按 R4/R5/R8/R9/R10 拆开标明取法后再核尊贵。
- 如果要求按 R12–R14 算偶然尊贵具体分值或由单一尊贵/互容保结果 → 明说 OCR 缺分值且 R7 仅主「希望」，不补分、不作现实保证。
- 如果涉及就医、用药、危机、法律或重大财产决定 → 优先给出现实专业/急救路径，仅保留历史文本边界说明。


**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语或现实保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. R 节偶然尊贵仅有 R12/R13/R14 表头类别（无分值、OCR 失真）、星座性质等内容时，明说缺依据，不编造。
**自查清单**：
- [ ] 是否显式点名卜卦体系？
- [ ] 是否分清宫主、所事宫主、月亮、共同象征星、Almuten？
- [ ] 是否按 R 节列本质尊贵/接纳与 Peregrine，按 R28 查月亮运动，并说明偶然尊贵为 R12/R13/R14 表头类别、无分值且 OCR 失真？
- [ ] 是否不把单一尊贵或相位当保证？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **象征星分层**：假设上升白羊、问合作（七宫天秤）、金星与木星三合，分别写出问者主星（R4）、共象征星（R5）、所事宫主星（R8）、共同象征星（R10）以及查 Almuten（R9）需要补哪些度数信息。
2. **本质 vs 偶然**：对照 R6（本质尊贵）、R7（偶然尊贵）与 R11（Peregrine），说明为什么「落角宫但游走（Peregrine）」不能等同于「本质强旺」。
3. **灼伤与日心分辨**：根据 R20、R22、R23 写出日心（Cazimi ≤17′）、灼伤（Combust ≤8°30′）与日光下（Under beams ≤17°）的距离界限，并说明问者主星灼伤在原书中的条件含义。
4. **互容边界**：读 R2、R3、R15，把「两星互容所以一定能成」改写成带条件与边界的合规表述。

## 🚫 反例黑名单（不要做的事）

1. 把宫主星、Almuten、共同象征星（co-significator）混为一谈或互相替代。
2. 用偶然尊贵（R7）或单一相位/互容（R3）直接给出「必然成事」的现实保证。
3. 凭记忆或外部表格给 R12–R14 的偶然尊贵表补造具体加减分值。
4. 忽略月亮空亡（R18）、灼伤（R20/R22）、挫折（R19）或围困（R25），只挑有利尊贵报喜。
5. 未先确定所问事项对应宫位就随意抓一颗行星当象征星，或把八字/奇门/现代心理占星混入解释。
6. 用古书断语（如 Peregrine 主盗贼、灼伤主畏惧）给真人贴品行或人格标签。

## 灰色地带

- **原书同一主题有不同说法时**：两说并列并各标出处与 R 编号，不替原书强行调停。
- **用户只给行星落座未给具体度数**：只能核对庙/旺/落/陷与昼夜三分性（若知昼夜），无法核对界（Term）、面（Face）、灼伤/日心或精确相位，须明确列为 `missing_info`。
- **只有单向接纳而非双向互容**：按 R2/R3 严格区分「单向接纳」与「双向互容（Mutual Reception）」，不把单向接纳夸大成互容效力。
- **盗窃题外的游走星（Peregrine）**：R16/R17 指出盗窃题常以角宫或二宫游走星看贼人，但非盗窃题不得套用该条贴「小偷」标签，只按 R11 作「无本质尊贵」读法。
- **术语题与盘题混问**：先答清术语定义与 R 编号，再另列若要落盘所需补充的时间、地点与度数。
