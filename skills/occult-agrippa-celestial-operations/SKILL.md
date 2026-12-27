---
name: occult-agrippa-celestial-operations
description: 当用户显式点名 Agrippa/阿格里帕/《Three Books of Occult Philosophy》/西方秘学，并问及天体观察、行星时、择时条件、行星尊贵、月相／月宿或图像与封印的时机时使用；依《Three Books of Occult Philosophy》Book II 的相关章读原文条件，必要时列缺项请用户补时间地点，只做历史文本解读，不承诺效果，不替用户做现实决定。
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

# Agrippa·天体魔法的时机与操作

**来源**：`sources/agrippa-three-books.txt`（《Three Books of Occult Philosophy》，1651 年英文 OCR 本）｜证据等级：firsthand（原书原话，保留 OCR 形态）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-celestial-operations.md](references/occult-agrippa-celestial-operations.md)
**本页范围**：Book II, ch. XXIX–XXXV、ch. L 中与「天体观察、时机、行星时、月宿、图像／封印时机」有关的原文条件。重点不是排现代星盘，也不是给万能吉日表，而是逐条核对 Agrippa 自己列出的条件。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Agrippa、阿格里帕、Three Books of Occult Philosophy、占星魔法、行星护符」之一时进入；泛化词（魔法、时机、行星、占星、星座、神秘学）单独出现不算。闸门没过整行不显示。

**应该触发**：
- 用户问「Agrippa 的行星时怎么分」「日间／夜间十二时」「第一小时归谁」或「不等时与黄道升度」。
- 用户问 Book II 所说的工作时机条件：行星的 House／Exaltation／Triplicity／term／face、combustion、角宫、月亮状态、二十八宿、吉凶相位。
- 用户问「图像／seals／Rings 什么时候才被说成获得天体德性」「是否自动生效」。
- 用户给出具体日期、地点与时间，要求按 Agrippa 的文本条件核对（可列条件与缺项，不把文本当现代择日保证）。

**不应触发**：
- 只问太阳星座、星座运势、现代占星行运、 MBTI、塔罗或其它体系；没有显式点名 Agrippa／Three Books／西方秘学。
- 只问「明天适合签合同吗」「几点开会吉利」而没有 Agrippa 语境——属于现实择时请求，不激活本 skill。
- 只问 Picatrix 的择时或护符操作，没有要求对照 Agrippa。
- 只做时间管理、效率安排或天文科普，和本页时机条件无关。

**边界样本**：
- 「阿格里帕的行星时是每颗星固定 60 分钟吗？」→ 触发：核 Book II, ch. XXXIV，纠正「固定 60 分钟」的现代理解。
- 「我 2026 年某日某地出生，按 Agrippa 看今天适合表白吗？」→ 若显式点名 Agrippa 则触发，但只列文本条件与所需真实盘面；缺时间／地点或未排盘时不给具体判定。
- 「今天双鱼座运势如何？」→ 不触发：现代星座运势，没有显式 Agrippa 语境。
- 「月亮在 Agrippa 的图像操作里重不重要？」→ 触发：核 R6–R7 的月亮条件与 R12 的「vivified」限制。

## R：原文锚点

1. "TE natural vertue doth work things far more wonderful when itis not onely compounded of a natural propor- but alfo is informed by a choice, obfervation of the Cele. leftials opportune to this"（《Three Books of Occult Philosophy》·Book II, Chapter XXIX）
2. "which the rays of Celeftial bodies upon the figure of the thing defcribe, according to which Celeftial vertues are infufed."（《Three Books of Occult Philosophy》·Book II, Chapter XXIX）
3. "And if thou haft more patterns. ofthy work, obferve them all being moft powerful"（《Three Books of Occult Philosophy》·Book II, Chapter XXIX）
4. "We call it an unfortunate Sign,or Pla- net, when it is by the aípectof Saturn or Aars, efpecially op- pofite, or quadrant; for thefe are afpe&ts of enmity; but a con- Lig 8 JunCtion;ora trine,or fextile afpe& are of friend(hip"（《Three Books of Occult Philosophy》·Book II, Chapter XXIX）
5. "But we muft take heed that they benot in the bounds or under the dominion of Saturn or CMars; leaft they be in dark Degrees.in pits or vacuityes."（《Three Books of Occult Philosophy》·Book II, Chapter XXX）
6. "Now we fhall have the \\AZoone powerful if (he be in her houfe,.or exaltation, or triplicity, or face, and in degree convenient forthe defired work, and if it hatha manfion of thefe twenty and. eight futable to it felf and the work"（《Three Books of Occult Philosophy》·Book II, Chapter XXX）
7. "Therefore her motion isto be obferved before the others, asthe parent of all conceptions"（《Three Books of Occult Philosophy》·Book II, Chapter XXXII）
8. "and in thefe twentyeight Manfions do lye hid many \"fecrets of the wifdom of the Ancients, by the which they wrought wonders on all things which are under the circle the Moon"（《Three Books of Occult Philosophy》·Book II, Chapter XXXIII）
9. "Hofoever will work according to the Celeftiall op» portunity, ought to obferve both or one of them, namely the motion of the Stars, ortheir times"（《Three Books of Occult Philosophy》·Book II, Chapter XXXIV）
10. "giving alwayes the firft hour of the day to the Lord of that day; then to every one by order"（《Three Books of Occult Philosophy》·Book II, Chapter XXXIV）
11. "the beams of the Celeftiall bodies being animated, living, fenfuall,and bring- i i ing along with them admirable gifts, and a moft violent pow- hr er, do, even ina moment, and at the firft touch, imprint won- A derfull powers in the Images, though their matter be lefs ca- pable"（《Three Books of Occult Philosophy》·Book II, Chapter XXXV）
12. "that fach images work nothing, unlefs they be fo vivified that either anaturall, or Celeftiall, or Heroicall, or animáfticall, or lemoniacall, or angelicall vertue be ià them, or affiftant to"（《Three Books of Occult Philosophy》·Book II, Chapter L）

> 版本说明：R 文保留 1651 年 OCR 的长 s（多作 f）、疑似误识、断行与页边字，不静默改成现代拼写；个别章的 OCR 章号或篇头字有残缺，本页按 Book II 上下文与目录序列标注 ch. XXIX–XXXV、ch. L。Book II, ch. XXXIV 同章还说行星时由黄道升度十五度构成（不等时），并按地区斜升表核；R10 只引其中「第一小时归当日主星」一段。

## I：核心解释

1. **「时机」不是泛泛的吉日（R1–R3、R9）**：Agrippa 所谓 celestial opportunity 先要求「natural virtue」与天体观察相合：看行星在何宫、何度、何相位，是否处于有力状态；行星多于一颗时，须看它们是否彼此和谐。R9 把「work according to celestial opportunity」具体化为观察星的运动与「times」——即分配给诸行星支配的日与时，而非现代日历上的泛化吉凶。
2. **行星有力与无力的条件（R2、R5、R6）**：文本把行星的尊贵（House、Exaltation、Triplicity、term、face）、是否 combustion、是否落在 Saturn／Mars 的界内、是否在暗度或空处，列为强弱条件；月亮另列宫、旺、三相、面、度数、是否合工作所需的月宿等条件。读法是逐项核对条件是否在原文出现，而不是把「有力」翻译成对用户事情必然有利。
3. **相位与吉凶（R4）**：合相、三合、六合被归为 friendship；Saturn／Mars 的对冲、刑（quadrant）被归为 enmity。这里「吉／凶」是文本内部的相位分类，不宜直接当现代事件预测或对人的道德判断。
4. **月亮的地位（R6–R8）**：月亮有自身的尊贵与月宿条件；R7 说她的运动要先于其它星辰被观察，是「万有受孕之母」；R8 说二十八宿中藏有古人据以在月下事物上行奇事的秘密。R8 应只作历史文本陈述，不据此承诺效果。
5. **行星时（R10 与同章）**：Book II, ch. XXXIV 先把日出到日落分为十二等分（day hours），再把日落到日出分为十二等分（night hours）；第一小时归当日主星，其后按序分配。同章另把行星时定义为黄道升度十五度所成的不等时，须按各地的斜升表求。R10 是「第一小时归当日主星」的原文锚点，不等于现代 60 分钟制。
6. **图像、封印与 R12 的限制（R11–R12）**：R11 说天体的光束会在适当时刻把力量印入 Images，甚至不理想质料也能受印，但质料与图形合宜时更强；R12 立即设限：图像若没有被 natural、Celestial、Heroical、animastical、demoniacal 或 angelical virtue「vivified」，就「work nothing」。因此读到 R11 时不应断章说「画了就有用」。
7. **文本边界**：本页是 1651 年 Agrippa 文本的历史解读；不把它当现代天文学、医学、心理治疗或投资择日依据。具体到某日某时，没有真实时间、地点与盘面数据时只列条件与缺项，不凭记忆猜行星位置。

## A1：来源应用

- **拆请求**：先判四类——（a）术语／制度题（行星时、月宿、相位）；（b）条件核对题（哪些条件才算「有力」）；（c）具体日期地点择时题；（d）图像／封印效力题。不同类型取不同 R，不混答。
- **对应表**：
  | 用户所问 | 先核 R | 可答 | 留缺或止步的越界 |
  |---|---|---|---|
  | 行星时怎么分 | R9–R10 + 同章 | 日／夜各十二份、首时归当日主星、按序分配；同章十五度不等时 | 不给固定 60 分钟表、不凭记忆列某日全表 |
  | 行星有力条件 | R2、R5、R6 | 尊贵、燃烧、界、暗度、宫位、月宿等原文条件 | 不把「有力」写成现实好运保证 |
  | 月亮的条件 | R6–R8 | 月亮尊贵、度数、月宿、运动优先、二十八宿文本 | 不把月宿当现代择日结论 |
  | 具体某日某地 | R9–R10 + R1–R6 | 先列所需字段与条件；有真盘再对照 | 缺时间地点不给具体判定；不把文本当现代择日 |
  | 图像／封印是否自动生效 | R11–R12 | R11 的受印说与 R12 的 vivified 限制同呈 | 不给操作步骤、不承诺效果 |
- **回书核**：标 Book II 章次；OCR 断句或章号残缺处照实说明。R 中的长 s、误字与页边插字保留原形，重要处回页图或他版核对。
- **最小输出**：文本条件列点 + 对应 R + 缺项（时间／地点／盘面／月宿）+ 边界。只在用户给出充分数据且确需具体盘面时，按 AGENTS 的排盘规则取真盘，不以猜测补盘。

## A2：典型触发场景

1. **行星时定义题**：「Agrippa 的行星时是每颗星一小时吗？」→ 取 R10 与 ch. XXXIV：先说日夜各自十二等分，第一小时归当日主星；再说同章以十五度黄道升度为不等时、依地区斜升表求，纠正「固定 60 分钟」。
2. **条件核对题**：「书里说行星有力，具体要满足什么？」→ 取 R2、R5、R6：逐项列尊贵、是否 combustion、是否在 Saturn／Mars 界内、是否暗度或空处；月亮另列其宫／旺／三相／面／度数／月宿。只列条件，不替用户判好坏。
3. **月亮优先题**：「为什么图像操作要看月亮？」→ 取 R6–R8：月亮自身条件 + R7 的「motion observed before others, parent of all conceptions」+ R8 的二十八宿；再以 R12 提醒「vivified」限制。
4. **具体日期**：「2026 年某月某日某地，按 Agrippa 适合做某某吗？」→ 若已给足时间地点：先列所需字段（出生盘或择时盘、真太阳时、地点经纬、行星位置与宫位、月宿等），能排盘才排；缺任一项只列缺项与条件，不给「适合／不适合」的现实判断。
5. **图像自动生效题**：「买了行星图像或戒指，放在桌上就有力量吗？」→ 取 R11–R12：R11 说受印须在适当时机、合宜质料与图形；R12 说没有 vivified 就「work nothing」。不把文本读成自动保证，也不给祝圣或仪式步骤。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与分类 | 用户原话 | 进入与否；术语／条件／具体日期／效力四类 |
| 2 取 R 与列条件 | 所问主题 | R 编号表；该主题的全部原文条件 |
| 3 收齐字段 | 时间、地点、盘面、材料 | 已满足／未满足／缺项三类 |
| 4 隔离现实判定 | 条件与缺项 | 「文本条件」与「现实决策」分栏，无真实盘面则不给具体判定 |
| 5 组织回答 | 条件、R 引文、缺项 | perspective／insight／action／condition_match／missing_info |
| 6 收口自检 | 草稿 | 章次、OCR、缺项、边界全过或返工 |

1. **过闸门并分类**　输入：用户原话 → 输出：进入与否 + 题型四类归属（术语/条件/具体日期/效力）。
   - 确认用户显式点名 Agrippa／阿格里帕／Three Books／西方秘学或占星魔法／行星护符；再判属于「制度定义」「条件核对」「具体日期」「图像效力」哪一类。
   🔴 **CHECKPOINT 1**：现代星座运势、通用择日、无 Agrippa 语境的「吉时」问题一律不触发；闸门未过整行不显示。
   - 如果闸门失败 → 不激活本 skill，不以「行星时」泛词替代。
   - 如果用户只说「占星魔法择时」但未点名 Agrippa → 先确认是否要本页；确认后才进入。

2. **取 R 并列出原文条件**　输入：所问主题 → 输出：对应 R1–R12 编号 + 该主题全部原文条件（速查见 [references/occult-agrippa-celestial-operations.md](references/occult-agrippa-celestial-operations.md) §A–§B）。
   - 按 A1 表选 R；先把条件列尽（行星尊贵、燃烧、界、暗度、角宫、相位、月亮、月宿、图像 vivified），再谈结论。
   🔴 **CHECKPOINT 2**：至少同时核「主星条件」与「月亮条件」；缺一项即标缺，不把局部条件说成全部条件。
   - 如果用户问题涉及具体择时 → 必看 R9–R10；缺时间地点时只列所需字段，不猜星位。
   - 如果 R 节无对应句 → 说明本页 R 未覆盖，不补造章节。

3. **收齐字段**　输入：用户提供的时间/地点/盘面/材料 → 输出：字段核对表（填写入 [references/occult-agrippa-celestial-operations.md](references/occult-agrippa-celestial-operations.md) §C1，标明已满足/未满足/缺项）。
   - 需要具体盘面时，列出时间（精确到分）、地点（经纬与时区）、是否用真太阳时、行星位置与宫位、月宿、相位；已给字段标「已给」，未给标「缺」。
   🔴 **CHECKPOINT 3**：不以记忆或估算替代真实星历；未排盘或时辰只到「辰时」等时段时，上升／中天标「未校正」，具体宫位与尊贵不硬判。
   - 如果数据不足 → 停在第 2 步的条件说明，并在 `missing_info` 列缺。
   - 如果用户给出真实数据并要求盘面 → 按仓库排盘规则取真盘，再逐项对照 R。

4. **隔离现实判定**　输入：条件核对表 + 缺项 → 输出：「文本条件」与「现实决策」分栏结果。
   - 把「按 R 的条件，已满足／未满足／未知」与「现实中该不该做」分开；后者不进入本页输出。涉及医疗、法律、投资、重大人生决定时，只说明文本条件并将现实决策交由合格专业人士处理。
   🛑 **CHECKPOINT 4**：避免「今日必吉／必凶／一定成功」式表述，不把 R4 的相位吉凶升级为事件预测。
   - 如果用户追问「到底灵不灵」→ 回到 R11–R12 的文本限制与 1651 OCR 语境，不作超自然效果背书。
   - 如果出现健康或危机语句 → 停止占卜式展开，只作文本说明并标现实照护边界。

5. **组织回答**　输入：条件表 + R 引文 + 缺项 → 输出：perspective／insight／action／condition_match／missing_info。
   - 先给文本定位，再列相关 R 原文与中译要点，接着给「条件核对表」（条件／R 编号／已满足／缺项），最后给 `missing_info` 与版本说明。
   🔴 **CHECKPOINT 5**：`condition_match` 只列真正核过的 R；未核的 R 不列入。
   - 如果回答中的 R 编号超出 R 节 → 删去或补核。

6. **收口自检**　输入：草稿 → 输出：终稿（或回退返工）。
   - 对照 B 节失败表与自查清单，检查章次、OCR 保留、条件完整性、现实边界与缺项。
   🔴 **CHECKPOINT 6**：三项必过——R 引文逐字可回书、条件不漏月亮与 vivified、现实判定未越界。
   - 如果任一失败 → 回第 2 或第 4 步重写后再答。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**如果 X 失败 → Y（本页执行中的通用回退）**：
- 如果 X = 闸门未过 失败 → Y = 整行不显示，不进入本 skill。
- 如果 X = 缺时间、地点或真盘 失败 → Y = 只列条件与缺失字段，不给具体择时判定。
- 如果 X = 用户索要现实吉凶或效果保证 失败 → Y = 回到文本条件与 1651 语境，不作承诺。
- 如果 X = 章次或 OCR 可疑 失败 → Y = 保留原形并标「需页图复核」，不补造章节。

**完整输出样例（假设问题：Agrippa 的行星时怎么分？）**：
- perspective：这是 Book II, ch. XXXIV 的制度定义题；按 1651 OCR 原文读，不套现代 60 分钟小时制。
- insight：同章先把日出到日落、日落到日出各分为十二等分；R10 说第一小时归当日主星，之后按序分配。同章又以黄道升度十五度构成不等（行星）时，须按地区斜升表求。R9 更先把「观察星的运动或它们的时日」列为按天体机会工作的前提。
- action：若要用于具体某日，先补时间、地点、时区与真盘；本页只列条件与缺项，不作现代吉凶判定。
- condition_match：已核 R9、R10 与同章十五度不等时段（Book II, Chapter XXXIV）。
- missing_info：具体日期的行星时表需按地点与真太阳时计算；OCR 篇头有断字，重要处回页图。
自然语言答段：Agrippa 不是把每颗行星固定为 60 分钟：Book II, ch. XXXIV 先把日、夜各分成十二份，第一小时归当日主星，再按序分配；同章还以黄道升度十五度构成不等时，按地区斜升表求。以上是 1651 文本的制度说明，不是现代通用吉时表。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把行星时讲成固定 60 分钟 | 直接套 24 小时等分，忽略日／夜十二份与十五度不等时 | 回 R10 与 ch. XXXIV；先讲文本分法，再标「同章十五度不等时」 |
| 忽略月亮或只讲行星 | 只列 House／Exaltation，漏月亮与月宿 | 回 R6–R8；「主星 + 月亮 + 月宿」合核 |
| 把「有力／吉相位」说成现实好运 | 「今日必吉」「适合作重大决定」 | 只保留文本条件分类；现实决策不进入输出 |
| 无真盘却判具体日期 | 凭生日或约略时辰猜行星宫位、月宿 | 列缺时间地点与真盘要求，标「未校正／未计算」 |
| 把图像／封印说成自动生效 | 只引 R11，不引 R12 的 vivified 限制 | 同引 R11–R12，强调 R12 的限定 |
| 版本与章次混编 | 把别书择时、把不同章合成一句 | 逐句标 Book II 章次；OCR 残缺处回页图，不编章号 |

**如果 X 失败 → Y**：
- 如果用户未显式点名 Agrippa／Three Books → 整行不显示，不激活本 skill。
- 如果缺时间、地点或真盘 → 只列条件与缺失字段，不给具体择时判定。
- 如果引文只支持一半 → 把「已核」与「未核」分开写，缺依据处标缺。
- 如果用户要现实吉凶或效果保证 → 回到文本条件与 1651 语境，不作承诺。
- 如果 OCR 章号或断句可疑 → 保留原形并标「需页图复核」，不补造章节。

**边界规则**：
1. 只给原文条件、章次与历史解读；避免「一定／必然／注定」式断语，不作超自然效果保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；涉及现实照护时交由合格专业人士处理。
3. 具体盘面以真实时间、地点与星历为准；缺项照实标，不用记忆猜算。

**自查清单**：
- [ ] 是否显式点名 Agrippa／Three Books／西方秘学／占星魔法／行星护符？
- [ ] 是否同时核了主星条件、月亮条件与（如相关）vivified 限制？
- [ ] 是否区分「文本条件」与「现实判定」，未写现实保证？
- [ ] 涉及具体日期时，是否列了缺项而未猜盘？
- [ ] 是否标明 Book II 章次与 1651 OCR 的版本边界？

## 📖 练习手册

1. **行星时分法复述**：合上书，用 R10 与 ch. XXXIV 说明「日／夜各十二份 + 首时归当日主星」与「十五度黄道升度之不等时」两种说法；写出两者各自需要的输入。
2. **条件清单**：从 R2、R5、R6、R9、R12 中列出做「图像时机」核对所需的全部条件，并标出哪些条件在用户给出时间地点前属于缺项。
3. **边界改写**：把「月亮在双鱼座，所以今天适合表白」改写成不违反 I 节与 R6–R8 的文本陈述。
4. **数据缺口题**：用户只给「某日下午三点，在中国某城市」而无日期与出生信息，写出你应列出的缺失字段与暂不给出的判断。
5. **辨伪题**：同学写「Agrippa 说画了图像就自动有效，只要在周四」。请指出遗漏的 R 与条件，并重写一句。

## 🚫 反例黑名单（不要做的事）

1. 把行星时说成固定 60 分钟、套用现代 24 小时等分，完全忽略 ch. XXXIV 的十二份与十五度不等时。
2. 只看行星尊贵，漏掉月亮、月宿或 R12 的 vivified 限制。
3. 凭生日或约略时辰猜星位、宫位、相位，或把出生时辰只到时段时的上升／中天硬写成已校正。
4. 把 R4 的「enmity／friendship」相位分类当现代事件吉凶或给人贴「克星」标签。
5. 从 R11 单句推出「图像／戒指自动有效」，或编写祝圣、择时操作步骤来承诺结果。
6. 把 Picatrix、现代择日、星座运势混入同一句而不标出处，或虚构章号。

## 灰色地带

- **两种行星时说法并存**：同一章既讲日／夜各十二等分，又讲黄道升度十五度的不等时；两说都列出，各标段落，不替原书调停。
- **章号与篇头残缺**：OCR 中个别章题或章号不完整；本页按上下文与目录序列标注，并公开回推依据，重要判断回页图。
- **月亮优先与月亮被动**：R7 说月亮运动先于其它星辰被观察，R6 又说她的尊贵与度数要合工作；两句并呈，不压成单一规则。
- **「vivified」的所指**：R12 列出多种可能的 virtue，文本未在本段给出操作细则；只按 R12 说明条件，不补作仪式教程。
- **具体盘面**：可先用真实时间地点排盘核对条件；若盘面本身缺项或未校正，只写条件与缺项，不将文本条件冒充现实预测。
