---
name: horary-house-9-journeys
description: 当用户显式请求卜卦占星并问及第九宫「远途/海外航行、行旅归来、宗教/圣职俸禄、学问技艺、梦象是否有意」时使用；依据《Christian Astrology》Book I Chap. VII 与 Book II Chap. LXXIV–LXXVII 的原文条件作答，只给书里读法、条件表、出处与边界，不承诺结果、不替用户作现实决定；术语问句算显式。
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

# 第九宫：长途、宗教与梦

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》；取 Book I Chap. VII、Book II Chap. LXXIV、LXXV、LXXVI、LXXVII，Book III 本命章不取）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-house-9-journeys.md](references/horary-house-9-journeys.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 「卜卦占星：我下半年去海外长驻/远途航行顺不顺利？盘面如下……」→ 第九宫长途/海上行旅，取 R1–R4。
- 「问事盘：出国很久的家人什么时候回来？」→ 行旅归来条件，取 R4；同时须确认所问者的象征星。
- 「卜卦盘：我适合读这个高等学位/学这门技艺吗？盘……」→ 第九宫学问与技艺，取 R5。
- 「问事盘：申请教会圣职/宗教俸禄有没有希望？」→ 第九宫宗教与 benefice 条件，取 R1、R6；只作历史条件对照。
- 「卜卦占星：昨晚这个梦有没有意义？」→ 第九宫梦象条件，取 R7–R9；不做周公解梦或心理诊断。
- 「请解释第九宫为什么管长途、宗教和梦，并给原文。」→ 纯文本题，取 R1–R9，不索时间地点。

**不应触发**：
- 没有显式卜卦词，只给生日、星座、本命盘或泛泛说「占星」 → 不激活本 skill。
- 只问短途出行、兄弟姐妹、消息或流言 → 转第三宫主题。
- 只问搬家、房产、家宅或父母 → 转第四宫主题。
- 只问婚姻或配偶本人 → 转第七宫；只问职业升迁与名誉 → 转第十宫。
- 普通周公解梦、心理分析或宗教教义讨论，未请求卜卦 → 不激活本 skill；只问梦境符号含义时，不把书里的梦占当作符号词典。
- 要求直接给旅行安全保证、录取/聘书保证、梦境预言或现实移民/法律意见 → 只保留条件读法与边界。

## R：原文锚点

> 说明：以下保留源文本 OCR 拼写与断词；中文句意见 I 节。引文均以拉丁字母数字归一后回核 `sources/christian-astrology.txt`。

1. By this Houfe we give judgement of Voyages or long jour- nies beyond Seas of Religious men, or Clergy of any kinde, whether Bilhops or inferiour Minifters; Dreames, Vifions,for- raigKC Countries, of Books, Learning, Church Livings, or Benefices, Advowlions $ of the kindred of ones Wife, & ftc e contrario.（《Christian Astrology》Book I, Chap. VII · Of the twelve Houses）
2. Alfo for the fuceefle of a journey, behold the Lord of the af¬ cendant, the ninth houfe and the 3>, and if they be all well aflfe&ed, it fheweth a fortunate Journey*（Book II, Chap. LXXIV · Of good or ill in questions concerning this House）
3. Look to the ninth houfe, if it be good and ftrong, and af- pefted of good Planets,' or good Planets in the faid houfe, ef- pecially if the Lord of the afeendant and the tenth be well affe¬ cted, it is very good : but if thoufindeft T? d1 or the y there, then is the way evill, if the Lord of the ninth be with an evill Planet, it is evill, and he (hall not (peed well in the way, or get any wealth by that Voyage : c? in the ninth, intimates danger by Theeves or Pyrates 5 T? threatneth Ioffe of Goods, or ficknetfe 5 the ^ doth import the fame that d* doth, but moft part with cozenage and deceit.（Book II, Chap. LXXIV · Of good or ill in questions concerning this House）
4. If the Almuten of the firfl be in the ninth or third from the af* Cendant, applying to a Planet in the afeendant, it fignifieth he is in his journy homewards:the fame alio doth the Lord of the afeendant fignifie if he be in the 8 th or fecond, applying to any Planet in the tenth; yet notwithftanding, if the Lord of the afeendant be cadent,and doe not apply to any Planet in an an¬ gle, or behold the afeendant, it is a token of tarrying.（Book II, Chap. LXXIV · Of good or ill in questions concerning this House）
5. Give to the querent the afcendant, his Lord and the D 5 the ninth houfe. Planet therein pofited, and Lord thereof for the Science endeavoured to be attained : See if the Lord of the ninth be fortunate or not, Orientall or Occidental/, cadent from an angle, in an angle or fuccedant houfe, and whether he be¬ hold the Lord of the afcendant or not with ^ or A ; if he be a Fortune and behold the Lord of the firft, the man hath good knowledge in him, and what is reported of the man is true, and he will doe good by his knowledge; and the more if it be with Reception : if the afpeft be by D or cP, the man knowes much, but fhall doe no good thereby 5 if an Infortune afped ei¬ ther the Lord of the ninth or firft, the man hath wearied him- fclfe, and will dbe, but to no purpofe, for he (hall never attain the perfeft ion of the knowledge he defires.（Book II, Chap. LXXV · If one shall profit by his Knowledge）
6. if the Lord of the 9th be in the 9^, or behold the houfcr, it ar¬ gues the Gierke or Prieft fhall obtaine the Benefice defired, but with labour and induftry, and his owne very much paines ta¬ king, which I confeffe they doe willingly ;（Book II, Chap. LXXVI · If an idle covetous Priest shall obtain a good Parsonage）
7. Behold the ninth houfe, and give it to fignifie the preamp, if any of the ie- ven Planets be therein pofited, he Ihall have figmfication ot the jjreame:（Book II, Chap. LXXVII · Of Dreames, whether they signifie any thing or not）
8. The very true way of judging whether Dreames, how tejxibk. foevk*Jiay5 or fhall haye any influence upon the querent, is by obferving whether the Lor d of the ninth, or any Planet pofited in the ninth, doth behold the Lord of the afeendarit with □ br <p, for then aflii- redly the querent fhall receive prejudice thereby in one kind or other 5 ufually crofles or affli&ions to his perfon : But if the Lord of the ninth affli& the Lord of the feeond,he receives fome prejudice by one or other in poifit of Eftate, and fo doe in all the other houfes, (confederate confiderandis.)（Book II, Chap. LXXVII · Of Dreames）
9. A good Planet in the ninth, no ill fhall happen by the Dreame; a good Planet in the afeendant fignifies the fame; or the Lord of the afeendant in A of 0 ^ or $ argues the fame, the Infortunes the contrary.（Book II, Chap. LXXVII · Of Dreames）

## I：核心解释

1. **范围边界**：本 skill 只读 Book I Chap. VII 与 Book II Chap. LXXIV、LXXV、LXXVI、LXXVII 的第九宫条件；Book III 本命旅行/宗教章与现代占星不混入。「长途」指原书的 Voyages or long journeys beyond Seas；不要把短途（3 宫）、搬家/土地（4 宫）、事业名望（10 宫）都并入九宫。
2. **九宫主题清单**：R1 列出 Voyages/long journeys beyond seas、Religious men/Clergy（主教或下级牧职）、Dreams/Visions、foreign Countries、Books/Learning、Church Livings/Benefices、Advowsons、wife's kindred 等。本 skill 只读这些主题；每次按所问取子题，未问的子题不展开。
3. **问者与行程的象征星**：问者仍以 1 宫主与月亮为主；所问的旅行、宗教、学问、梦象由第九宫、九宫主与九宫内行星承担（R2、R3、R5、R7）。R3 另把第十宫主的状态纳入「行程好坏」条件；缺第十宫主状态时，R3 的完整条件不齐。
4. **行旅吉凶是组合条件**：R2 说 1 宫主、9 宫与月亮「若都状态良好」才示吉；R3 说 9 宫强、被吉星照或宫内有吉星，尤其 1 宫主与 10 宫主状态好才「very good」；9 宫见土/火/月等凶象，或 9 宫主与凶星同处，则示恶、行路不顺、途中失财或遇盗/欺诈。R3 的吉凶清单必须整体核，不能只看「9 宫有吉星」。
5. **归来条件**：R4 从上升主（或上升的 Almuten）所在宫位、与何宫行星 apply、是否 cadent、是否照上升/apply 到角宫行星等看「在归途/延宕」。这是原书条件，不给具体归期；应期规则不在本 skill 的 R 节。
6. **学问与宗教俸禄**：R5 看 1 宫主、月亮、9 宫与 9 宫主的状态及其与上升主的相位（三合/六合 vs 刑/冲）、吉凶星与 reception；R6 是特定的牧职/benefice 题：9 宫主在 9 宫或照 9 宫，示有希望但带劳苦（同章后续条件未收入 R 节）。两者都是条件式历史说法，不等于现代录取、学位、职位或宗教真伪的保证。
7. **梦象条件**：R7 先把第九宫给梦象：九宫内有七政之一，则梦有其象；R8 看九宫主或九宫内行星是否与上升主成刑/冲，以判梦是否带来困扰（并区分困扰落在人身、财物或其他宫位）；R9 看九宫吉星及上升主与日/木/金的三合：吉星在九宫，「no ill shall happen by the Dreame」，凶星则相反。原书没有现代梦符号词典；不做心理诊断、不把梦当预言。
8. **输出边界**：文本题只解句义、条件与出处；盘题只列「条件｜事实｜成立/不成立/缺资料」。不承诺旅行平安、考试/录取、圣职俸禄或梦境吉凶；不替用户作现实移民、医疗、心理、法律或职业决定。

## A1：来源应用

| 子问题 | 先核哪些 R | 盘面/材料字段（缺则标缺） | 输出口径 |
|---|---|---|---|
| 长途/海外行旅是否顺 | R2、R3 | 1 宫主与月亮状态；9 宫宫头/9 宫主/9 宫内行星；1 宫主与 10 宫主是否受克/吉照；9 宫主是否与凶星同处；盘中凶星类型（土/火/月等）与所在宫位 | 列「9 宫强、吉星照、1/10 宫主好」与「9 宫见凶/9 宫主遇凶」两组条件；缺 10 宫主状态则 R3 不完整 |
| 行旅归来/是否尚在归途 | R4 | 1 宫主（或上升 Almuten）落宫（1/9/3/8/2 等）；与 1 宫/10 宫行星的 apply；是否 cadent、是否照上升或 apply 到角宫行星 | 只报「书里条件偏在归途/偏延宕」；无具体日期，R 节未收应期规则 |
| 学问/技艺是否真有、能否获益 | R5 | 1 宫主、月亮；9 宫、9 宫主与宫内行星；9 宫主受吉/凶星相位（三合/六合或刑/冲）、reception、角/续/弱宫状态、顺逆 | 区分「有学问」与「能获益」；只写条件，不替现实能力/学历作证明 |
| 宗教志业/圣职俸禄（历史条件） | R1、R6 | 9 宫主是否在 9 宫或照 9 宫（R6 所收条件）；R6 是特定圣职题（同章后文另有逆行星/燃烧等补充，未收入本 R 节，遇此类项标「本 skill 的 R 未收」） | 说明 R6 的历史语境与条件；不保证现代职位、宗教身份或教义真伪 |
| 梦象是否有意/是否带来困扰 | R7、R8、R9 | 9 宫及其行星；9 宫主或 9 宫内行星是否刑/冲上升主；该行星落在哪个宫位（人身、财物或其他）；吉凶星与上升主/日木金的三合关系 | 只读第九宫梦占条件；不解具体梦境符号，不作心理诊断或预言 |
| 纯文本术语/句义 | R1–R9 中相关者 | 无盘面字段 | 句义 + 原书条件 + Book/Chap；不索时间地点 |

- 先把问题拆成「子题（行旅/归来/学问/宗教俸禄/梦象）+ 文本题或盘题 + 所问者是谁」三栏；与 3/4/7/10 宫重叠时先分流，不混答。
- 缺 9 宫主、10 宫主、月亮、上升主等关键字段时，相关 R 条件标「缺资料」，不补造盘面。

## A2：典型触发场景

1. **纯术语题**：用户问「第九宫为什么管长途、宗教和梦？原书依据是什么？」→ 取 R1 列主题并给 Book I Chap. VII；再以 R2–R9 简述条件结构，不索盘、不作现实判断。
2. **远行/海上行程盘题**：用户给出所问之事、提问时间（含时区）、地点与盘面，问「海外长途是否顺利」→ 用 R2/R3 逐条核对九宫强弱、吉凶星、1 宫主/月亮与 10 宫主状态；只读旅行子题，不顺手断学业或梦。
3. **归来题**：用户问「出国多年的家人何时回来」→ 先确认所问者象征星（按其与问者关系取宫），再用 R4 查上升主/Almuten 所在宫位、与 1 宫/10 宫行星的 apply、是否 cadent 或照上升；缺盘或所问者宫位则列缺，不给归期。
4. **学问/圣职题**：用户分别问「这门学问是否真有用」与「能否取得圣职俸禄」→ 前者用 R5，后者用 R1/R6；说明 R6 是特定教会俸禄语境，只作历史条件对照，不保证现代录取或职位。
5. **梦象题**：用户给盘问「这个梦是否有意义」→ 用 R7–R9 查九宫与上升主的相位、吉凶星；只作条件表；不做周公解梦、心理诊断或预言。
6. **混合边界题**：用户把「短途出差、搬家、换工作、梦境」放在同一个问题里 → 先分到 3/4/10/9 宫；一次只答九宫子题；其余标分流，不混用象征星。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门并定子题/分宫 | 用户原话 | 是否进入 + 子题（行旅/归来/学问/宗教俸禄/梦象/文本）+ 宫位分流结论 |
| 2 分流文本/盘题并收料 | 问题、盘面或时间地点 | 文本题/盘题标记、字段清单、缺项 |
| 3 定象征星与角色 | 盘面字段或 R2/R3/R4/R5/R7 | 1 宫主与月亮、9 宫主/宫内行星、10 宫主（行旅时）、所问者象征星 |
| 4 逐条核 R 条件 | 象征星 + 盘面事实/文本 | R2–R9「条件｜事实｜成立/不成立/缺资料」表 |
| 5 边界与反证审查 | 第 4 步草稿 | 去掉现实保证、梦境预言、具体归期与越界指令 |
| 6 输出 | 审计后的条件表 | 速览、条件表、R 出处、缺项、可核对行动 |

1. **过闸门并定子题/分宫**　输入：用户原话 → 输出：是否进入 + 子题（行旅/归来/学问/宗教俸禄/梦象/纯文本）+ 初选 R 编号与宫位分流（对照 [references/horary-house-9-journeys.md](references/horary-house-9-journeys.md) §B1）。
   🔴 **CHECKPOINT**：没有显式卜卦词不进入；如果是短途/兄弟姐妹/消息、搬家/房产、婚姻、事业名望 → 转 3/4/7/10 宫，不按 9 宫硬答。
   **如果 X 失败 → Y**：如果用户只用「占星/星盘/星座」泛化词或只想现实旅游攻略/解梦百科 → 不激活本 skill，转总入口或现实信息渠道。
2. **分流文本/盘题并收料**　输入：问题与已有材料 → 输出：文本题/盘题标记 + 字段清单与 `missing_info`（文本题不索盘）。
   盘题至少核实：所问之事；提问时刻（公历/农历 + 时区）；地点；已有盘面的上升度数与宫头、1 宫主、9 宫宫头/9 宫主/9 宫内行星、月亮、10 宫主（行旅吉凶所需的 R3）、相位、尊贵、顺逆、reception；若问的是他人，核实其所属性宫位与象征星。
   🔴 **CHECKPOINT**：缺时刻、地点或关键宫位状态时，不给盘面结论；不拿现代星历或「大概星座」猜盘。
   **如果 X 失败 → Y**：如果用户只给问题没有盘/时间地点 → 转文本条件读法并列缺项；如果用户要求「直接说吉不吉」→ 只列条件与缺口，不硬排。
3. **定象征星与角色**　输入：盘面字段或 R 文本 → 输出：角色表（对照 [references/horary-house-9-journeys.md](references/horary-house-9-journeys.md) §C1）：
   问者 = 1 宫主 + 月亮；所问的行旅/学问/宗教/梦 = 9 宫、9 宫主、9 宫内行星；行旅吉凶另看第 10 宫主（R3）；若有「他人行旅/归来」，另按所问者关系取其宫主与月亮（R4 中上升主/Almuten 的语言按原书保留）。
   🔴 **CHECKPOINT**：问题里「对方」关系不明时，先标所问者象征星待定；不把九宫主直接当现实中的老师、牧师或旅人本人。
   **如果 X 失败 → Y**：如果用户把「9 宫有吉星」直接当「一定能顺利/录取/职位」，退回 R3/R5/R6 补足其余条件，未齐的一律标缺。
4. **逐条核 R 条件**　输入：象征星与盘面事实/文本 → 输出：条件表（`R 编号｜原书条件｜盘面事实/文本｜成立/不成立/缺资料`）。
   - 行旅：R2、R3；归来：R4；学问/技艺：R5；宗教俸禄：R1、R6；梦象：R7、R8、R9。
   - 先判断子题对应哪些 R：例如问「行旅是否顺」不套 R5/R6；问「梦境」不套 R2/R3。
   - 同一题里出现吉/凶两组条件或原文不同侧重时，写「条件张力」，并列展示，不替原书调停。
   🔴 **CHECKPOINT**：R3 缺 1 宫主或 10 宫主状态、R2 缺月亮或 9 宫状态、R5 缺相位/reception、R8 缺上升主状态时，各自条目只能写「缺资料」；不把「缺一项」写成「不吉/不成」。
   **如果 X 失败 → Y**：如果结论找不到 R 编号 → 标「推断」或删掉；如果用户要具体归期/录取日期 → 回「R 节未收应期规则，无对应 R」，不给日期。
5. **边界与反证审查**　输入：第 4 步草稿 → 输出：无现实保证、无梦境预言、无具体归期的审定稿。
   - 去掉「一定平安/一定考上/一定能拿到圣职/这个梦一定会应验」等现实断言；改成「按 R× 条件，盘面该项成立/不成立/缺资料，书里倾向……」。
   - 梦境题不做周公解梦、心理诊断或创伤分析；宗教题不判断宗教真伪；行旅题不替代签证、医疗、航运或安全信息。
   - 若用户的问题实质是现实移民/法律/医疗/心理危机，先回到现实事实与专业支持，不用占星条件作决定依据。
   🔴 **CHECKPOINT**：出现具体日期、保证、梦境预言、心理诊断、宗教真伪断言 → 重写；出现 3/4/7/10 宫主题混入 → 退回第 1 步分流。
   **如果 X 失败 → Y**：如果用户要求现实保证或把占星盘当决策凭据 → 只保留条件表与缺项，现实事务依事实与相应专业意见处理。
6. **输出**　输入：审计后的条件表 → 输出：2–3 句速览 + 条件表 + R 编号与 Book/Chap + `missing_info` + 可打勾行动。
   按 frontmatter 的 perspective / insight / action 与 condition_match / missing_info 回填；文本题不造盘面字段。
   🔴 **CHECKPOINT**：每条结论有 R 编号或标「推断」；未问的子题不展开；缺项集中列在末尾。
   **如果 X 失败 → Y**：如果输出没有 R 出处或条件依据 → 退回第 4 步补表；如果输出滑向现实决策/预测 → 删去，只留条件与可核验事实。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整走查例 A（纯文本，假设材料仅示范）**：
- 问：「第九宫为什么既管长途又管宗教和梦？请引原书。」
- perspective：文本题，按 Book I Chap. VII 与 Book II Chap. LXXIV–LXXVII 的 R 说明范围与条件。
- insight：R1 把 Voyages/long journeys beyond seas、Religious men/Clergy、Dreams/Visions、foreign Countries、Books/Learning、Church Livings/Benefices、wife's kindred 并列在第九宫；但 R2/R3 讲行旅条件，R5 讲学问，R6 讲特定圣职俸禄，R7–R9 讲梦象条件；范围并列不等于任意梦境都能解或任意旅行都吉。
- action：若要读具体盘面，请补所问之事、提问时刻（含时区）、地点和已有盘面；文本题不索盘。
- condition_match：已核 R1 的主题范围与各条的用途边界；missing_info：无（文本题）。

**完整走查例 B（盘题，假设材料仅示范）**：
- 假设：用户问海外长途行程是否顺；已有盘面：上升主火星落 9 宫、9 宫主土星落 9 宫（尊贵/顺逆状态待核）；月亮与木星三合；第 10 宫主资料待补；9 宫是否有凶星尚未列全。
- perspective：这是第九宫行旅盘题，只核 R2、R3；盘面不足以断「一定顺利」。
- insight：R2 看 1 宫主、9 宫与月亮是否都状态良好：月亮与木星三合为一项有利；9 宫主土星在 9 宫，其尊贵/顺逆与 9 宫是否有凶星同宫待核；R3 还需 1 宫主与 10 宫主状态良好、9 宫无凶星与 9 宫主未遇凶星；第 10 宫主缺失，条件不齐，不能只凭月亮三合写「very good」。
- action：补 9 宫主尊贵与顺逆状态、10 宫主状态、9 宫是否有凶星及其类型；现实行程仍以航运、签证、安全与保险信息为准，不把盘当安全保证。
- condition_match：R2 部分（月亮三合成立；9 宫整体状态待核）；R3 部分（1/10 宫主条件缺 10 宫主、9 宫吉凶星清单未全）；missing_info：10 宫主状态、9 宫主完整状态、9 宫凶星检查。
- （结论只到条件层：有利项一项、缺项两项，条件不足，不作安全或成行保证。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把短途/搬家/事业并进九宫 | 同一天出差、搬家、换工作全用九宫主断 | 按第 1 步分流 3/4/10 宫；一次只答九宫子题 |
| 见九宫吉星就断一定顺利 | 只引 R3 的「good Planets in the ninth」，漏掉 1/10 宫主状态、9 宫强弱与凶星 | 退回 R2/R3 完整条件表；缺项写「条件不足」 |
| 把梦境占断当预言/心理诊断 | 由 R9「no ill shall happen」断「梦一定成真/没事」，或分析潜意识创伤 | 只做 R7–R9 条件表；不作预言、心理诊断或周公解梦 |
| 把学问/圣职条件当现实保证 | 见 R5 吉相就说「一定能拿学位」；见 R6 就说「必定获圣职」 | 回到 R5/R6 的条件与历史语境；现实录取/职位依现实标准与程序 |
| 自补归期或应期 | 把月亮度数、宫位换算成「X 天/月回来」 | R 节未收应期规则，标「无对应 R」；只保留归途/延宕的条件描述 |
| 拿本命章或现代占星替代 | 把 Book III 本命旅行/宗教章或现代九宫占星混入问卦 | 删除；只以 Book I Chap. VII 与 Book II Chap. LXXIV–LXXVII 的 R 为依据 |
| 引文错章/残句当规则 | 把目录行、页眉或别的宫章句子当九宫 R | 换成本文件已回核的 R；回核未中即删，不拼造原文 |

**如果 X 失败 → Y**：
- 如果缺时刻/地点/关键盘面 → 不排盘、不猜补；只给文本条件与缺项。
- 如果 R2/R3 的吉星条件只成立一部分 → 写「部分条件成立，整体条件不足」，不下顺利/不顺利结论。
- 如果 R5 的学问判断缺 reception/相位细节 → 只保留已成立项，其余标缺；不作现实能力/学历保证。
- 如果用户要求具体归期、录取日期或梦境预言 → 回「R 节未收应期/预言规则」，不编日期或事件。
- 如果问题混入 3/4/7/10 宫主题 → 先分流，不把不同宫位的象征星混成一次判断。
- 如果引文回书核未命中或章节不明 → 删掉该引文，不以现代转述冒充原文。

**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语、现实安全/录取/职位保证或梦境预言。
2. 不替用户做医疗、心理、法律、投资、移民、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. 缺盘、缺关系、缺关键位置时照实标缺，不猜补；R 节没有的规则不补造。

**自查清单**：
- [ ] 是否显式点名卜卦占星/卜卦盘/问事盘/时占盘/卜卦星盘？
- [ ] 是否把问题限定为行旅、归来、学问、宗教俸禄、梦象或纯文本之一，并排除 3/4/7/10 宫混入？
- [ ] 行旅题是否同时核 R2/R3 的 1 宫主、9 宫/9 宫主、月亮与 10 宫主条件？
- [ ] 学问/圣职/梦象题是否分别取 R5、R6、R7–R9，未互相挪用？
- [ ] 是否没有具体归期、现实保证、梦境预言、心理诊断或宗教真伪断言？
- [ ] 每条结论是否有 R 编号/Book/Chap，缺依据处明确标缺？

**安全兜底**：涉及就医、用药、危机、心理困扰、法律或重大财产/移民决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **范围与分宫**：从 R1 抄出至少六个第九宫主题，并把「明天去邻市开会」「搬到新家」「申请海外硕士」「问一个梦」分别判到 3/4/9/9 宫。核对点：short journey 归 3，搬家归 4，long journeys/learning/dreams 归 9。
2. **行旅条件表**：假设「上升主火星落 9 宫、9 宫主土星落 9 宫但尊贵/顺逆待核、月亮三合木星、10 宫主状态缺失」，按 R2/R3 填条件表。核对点：月亮三合只算一项；9 宫强弱、凶星与 10 宫主条件未齐；不得写「一定顺利」。
3. **梦象题**：用户问「昨晚梦见去世的亲人，是不是预兆？」按 R7–R9 写回答。核对点：只读九宫/上升主相位与吉凶星；不解梦符号、不诊断哀伤、不作预言，并提示现实哀伤支持。
4. **学问/圣职题**：分别写「我想知道自己的学问是否名副其实」和「申请宗教俸禄有无希望」的开头答复。核对点：前者取 R5，后者取 R1/R6；注明 R6 的特定历史语境，不保证现代录取/职位。
5. **归期题**：用户要求「给个具体回国月份」，写出合规回答。核对点：R4 只能描述归途/延宕条件；明确本 skill 的 R 无应期规则，缺盘只列缺。
6. **改错**：把「9 宫有吉星，所以这次远行一定平安」改为条件式回答。核对点：补 R2/R3 的其余条件，区分「书里倾向」与「现实安全保证」。

## 🚫 反例黑名单（不要做的事）

1. **见九宫吉星就断一定顺利**：忽略 R2/R3 对 1 宫主、月亮、9 宫强弱与 10 宫主的要求；只可说条件成立到哪里。
2. **把梦当预言或心理诊断**：用 R9 断「梦一定会应验/绝无问题」，或分析潜意识创伤——只做 R7–R9 条件表，不做预言、诊断或周公解梦。
3. **把圣职/学问条件当现实保证**：从 R5/R6 推「必然录取/必然拿到职位」——只作历史条件对照，现实录取/职位有独立标准。
4. **自造归期/应期**：把月亮度数、宫位换算成具体日期，或从 R4 直接给「X 天后回来」——R 节未收应期规则。
5. **宫位混答**：把短途出差、搬家、职业升迁、梦境全部塞进第九宫——先分流 3/4/10/9 宫。
6. **拿本命章/现代占星凑答案**：用 Book III 本命旅行宗教章或现代九宫占星替代 R 节——超出本 skill 来源范围。
7. **错章/残句当原文**：把目录、页眉、别的宫章句子或现代转述加引号冒充 R——删除并换用已回核 R。

## 灰色地带

- **长途旅行与移居同问**：问「去海外长驻是否好」可能同时触及 9 宫（长旅/外国）与 4 宫（落脚地/家宅），甚至 10 宫（事业）；先按用户主诉选一个子题，其余标分流，不把三宫象征星混成一次吉凶判断。
- **普通旅游 vs 卜卦问事**：用户只问现实行程攻略或安全信息时，不进入本 skill；只有显式要卜卦盘/问事盘时才用 R2/R3，并仍不替代现实航运/签证/安全信息。
- **学问题与职业题重叠**：问「读这个学位对职业有没有帮助」可能同时是 9 宫（学习）与 10 宫（职业）；本 skill 只读 R5 的学问条件，职业部分标分流或用十宫主题，不把 R5 扩成就业保证。
- **宗教志业/圣职俸禄**：R6 是 17 世纪教会俸禄的特定条件，现代宗教职位、雇佣与薪酬制度不同；只作历史文本对照，标出语境差异，不给现实职位保证。
- **梦境与心理健康**：若梦后有明显痛苦、失眠或现实风险，先按现实心理支持与安全渠道处理；R7–R9 只用于解释原书梦占条件，不作临床诊断或创伤分析。
- **他人行旅/归来**：R4 原文用「Lord of the ascendant/Almuten」语言；若问的是他人的归来，先确定该他人的象征宫位与主星，再列条件，不用九宫主自动代替那个人。
- **缺少应期规则**：用户追问具体归期/录取/职位公布日时，明说本 skill 的 R 未收应期规则；不把度数换算、现代经验或猜测写成书里结论。
