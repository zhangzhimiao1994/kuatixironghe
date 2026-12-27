---
name: horary-house-10-preferment
description: 当用户显式请求卜卦占星并问及「第十宫：官禄、名誉与升迁」时使用；依据《Christian Astrology》中官禄、名誉、职位、王国与升迁的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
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

# 第十宫：官禄、名誉与升迁

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜**取证范围**：Book I, Chap. VII 的宫义 + Book II, Chap. LXXXII–LXXXVI 的问事条文；不取 Book III 的本命断法。｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-house-10-preferment.md](references/horary-house-10-preferment.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- “请用卜卦占星看：我这次竞聘部门主管能不能成？盘面是……”
- “卜卦盘里第十宫主落第一宫、月亮入相，按 Lilly 原书怎么读？”
- “我已经在这个职位上，问会不会被调离、以后能否复职。”
- “卜卦占星问职业方向时，第十宫和第几宫一起看？”
- 只问文本：“《Christian Astrology》第十宫到底管哪些事？章里怎么规定？”

**不应触发**：
- 只给生日或“帮我看看今年事业运”，没有点名卜卦占星 → 不激活。
- 要八字、六壬、奇门、紫微、风水、塔罗、现代表座运势，或要本命盘事业格局 → 不激活。
- 核心问“这笔钱/薪资数额能否拿到”而不是职位、职级、任命、去留 → 转第二宫类问题，不用本 skill 代替财帛判断。
- 要替自己做职业决定、保证录用、给具体到任年份 → 可进入本 skill，但只到原书条件层，不给保证或应期。

**R 节引文说明**：以下引文逐字保留源文件的 OCR 拼写、长 s 作 f、`¬` 断词、页内符号与空格，只把连续空白压成单空格。每条均为 `sources/christian-astrology.txt` 的归一化子串；读义时参照 I 节，不据模糊 OCR 字形反推现代星体。

## R：原文锚点

1. “Commonly it perfonateth Kings, Princes, Dukes, Earles, judges, prime Officers,Commanders in chiefe, whetkr in Ar¬ mies or Townes $ all forts of Magiftracy and Officers in Au¬ thority, Mothers, Honour, Preferment, Dignity, Office, Law¬ yers 5 the profeflron or Trade any one ufeth , it hgniiies King- domes, Empires, Dukedomes, Counties.”（Book I, Chap. VII）
2. “TH E firft houfe and his Lord are given to they#ere»t,the tenth houfe and his Lord (hall fignifie the Placey Office, Preferment, Command, Honour, &c. enquired after”（Book II, Chap. LXXXII）
3. “if the Lord of the afcendant and the 3) be both joyned to the © 3 or to the Lord of tenths or either of them, and the Lord of the tenth behold the tenths or be perfonally therein, the querent fhall then have the thing fought after, butnotgrrfl/r 5 nay, he rnuft beftir himfelfe, and ufe all the friends he can about it”（Book II, Chap. LXXXII）
4. “If the Lord of the tenth receive the Lord of the firft or the }> by any reception* or in any houfe* the matter will be effected with much content and profit.”（Book II, Chap. LXXXII）
5. “If the Lord of the tenth doe not defire the d of the Lord of the firft*but the Lord of the afcendant his*and doth really come to d of the Lord of the tenth, without the abfciffion of any other Planet before d * the Office will be obtained* but the querent muft labour hard for it.”（Book II, Chap. LXXXII）
6. “If the Lord of the tenth be joyned to c? or T? * and they or either of them in the afcendant, in their owne houfe or exaltation* and themfelves Orientall and Direfr* and not one oppolite to another* this doth argue obtaining the Preferment* though with much importunity.”（Book II, Chap. LXXXII）
7. “if none of the Significators be joyned to the Lord of the tenth, fee if the Lord of the firfl or 3) be in the tenth, he fhall then attain what he defires, if that Planet be not impedited: The Lord of the tenth in the firft, fo he be a lighter Planet then the Lord of the firft, though no afpeft be betwixt them, yet fhall he attain the Place or Office defired •-> but with more eafe and lefle labour when the Lord of the tenth is in the afcendant,and is either go¬ ing to d ^or A afpeft with the Lord of the firft.”（Book II, Chap. LXXXII）
8. “If any Planet transferre the vertue of the Lord of the firft to the Lord of the tenth* then the thing will be perfected* or Of¬ fice obtained by meanes of another that labours in the matter* and not by himfelfe”（Book II, Chap. LXXXII）
9. “If the Lord of the tenth be more light then the Lord of the firft, and be joyned unto him, he (hall returne and continue; fo alfo, if the i be joyned to the Lord of the tenth, and Hie behold the tenth houfe, unlefle fhe commit her difpofition to a peregrine Planet under the earth : if the Lord of the firft be received of a Planet not impedited, he returnes : if not received, no re¬ turne.”（Book II, Chap. LXXXIII）
10. “confider the afcendant and his Lord,theLord of the ioth and roth houfe, and efpecially the places of d* and $ $ for thefe two Planets are the Significators of Magiftery,Trade or Profeffion”（Book II, Chap. LXXXIV）

## I：核心解释

1. **本宫管什么**：第十宫是“职位、任命、官阶、荣誉、管辖权、职业门类”的宫。R1 把 Kings、Princes、magistrates、Honour、Preferment、Dignity、Office、profession or Trade 都列入第十宫；R2 在问事章把“所问的 Office / place of preferment”直接交给第十宫及其主星。它不等于第一宫的问者本人，也不等于第二宫的钱财。
2. **问者与所问之物**：R2 明说第一宫及第一宫主给问者，第十宫及第十宫主给所问的职位；I 节按原书读法把月亮与上升主星并列作问者这一侧的象征星（R3、R4、R7 都以“Lord of the ascendant / Moon”并看）。先钉死“谁在问、问哪一个具体职位”，再取象征星。
3. **主成事链**：R3 的条件是：上升主与月亮同时与太阳或第十宫主（或其中之一）相合，并且第十宫主照第十宫或本人在第十宫；即使如此，原文紧接着说“nay, he rnuft beftir himfelfe, and ufe all the friends he can about it”，要问者自己奔走并动用朋友。不能只截“得所问”三个字。
4. **替代成事链**：没有直接相合时，R7 给两条替代：上升主或月亮在第十宫且未受 impedited；或第十宫主在第一宫且比上升主“轻”（运行更快），即使二者无相位也可得所问。R7 末尾还说，第十宫主在第一宫并与上升主将成合相或三合时“more eafe and lefle labour”。
5. **接纳与入相**：R4 看第十宫主是否以任何接纳（reception）接纳上升主或月亮，或是否与他们在同宫；满足时“with much content and profit”。R5 看上升主是否直接入相第十宫主、途中没有别的行星先截断（abscission）；这条即使成功也带“labour hard”。R8 看另一颗行星是否把上升主的力量转交给第十宫主（translation of virtue），这表示靠中间人奔走而成。
6. **强阻力配置**：R6 的条件是指定凶星与第十宫主相合，凶星本人或其中之一在上升宫、且在本宫或擢升、东出、顺行、彼此不对冲；此时仍“argues obtaining”，但“with much importunity”。这是“能成而极费力”的条件组合，不是见到凶星就断失败。
7. **两处会改变结论的否定句**：R7 保留“if that Planet be not impedited”；R9 保留“if not received, no returne”。读表时必须把这两句留在结果里。原书没有给“若干吉条件相减算总分”的公式，本 skill 不做自行配分。
8. **去留与复职**：问“已在职会不会继续/能否复职”，走 R9。R9 明说第十宫主若比第一宫主“轻”且相合，则“returne and continue”；又说第一宫主受一颗未受 impedited 的行星接纳则返回，不受接纳则“no return”。问“被调离/免职的完整触发条件”，本 R 节没有收全，只能标缺，不补造；更不能换算成现实日期。
9. **职业/行业分支**：问“适合哪一类职业/行当”而不是“能否得到某个具体职位”，走 R10。R10 指向第一宫主、第十宫主，并特别点出两颗职业象征星的位置；但该章的行业细分表不在本 R 节内，问具体“入哪一行”时只能给此总则与缺项，不补造。
10. **名誉的边界**：R1、R2 的 Honour / Dignity 是官职、身份、受尊重的古义，不是现代流量、舆情热度或“全网口碑”。现代 reputation、粉丝、热搜类问题在本 R 节没有对应条文，直接标“缺依据”，不硬套第十宫。
11. **技术记号**：原文用 OCR 混写的星体符号与相位记号，常见对应为 `3)`/`}>`/`$` = 月亮、`©` = 太阳、`© 3` 与相邻星体符号有黏连、`c?` = 火星、`T?` = 土星、`d` = 合相。引文保持 OCR 原样；落到具体星名与相位前按清晰底本复核，符号不清的条件不得当作已满足。

## A1：来源应用

| 用户所问 | 先判分支 | 取用的 R | 必须核对的字段 | 读法上限 |
|---|---|---|---|---|
| “这次竞聘/任命/升职能否成？” | 取得职位 | R2、R3、R4、R5、R6、R7、R8 | 上升主、月亮、第十宫主、太阳、宫内星、彼此相位、接纳、入相/离相及截断、行星顺逆与东出西入、是否 impedited | 只写“条件成立/部分成立/缺资料”；不写“必得”，不给日期 |
| “我已经在职，会保住职位还是被调离？以后能否复职？” | 续任/复职 | R2、R9、R8 | 上升主与第十宫主谁更“轻”、是否相合、是否分离、谁接纳谁、接纳星是否 impedited；有无中间行星传力 | R9 只给“returnes / continue / no return”的条件；被调离/免职的完整触发规则不在本 R 节，标缺；不换算年份 |
| “我更适合什么职业/行业？” | 职业门类 | R10、R2 | 上升主、第十宫主、该章指定的两颗职业象征星落宫/落座；已给具体行业群时其对应象征 | R 节只有总则，没有现代职业清单；具体行业分类标缺 |
| 只问“第十宫管什么/原句何意” | 文本题 | R1、R2；可辅以 R3–R10 作条件例 | 原句、章次、句中条件 | 不索要时间地点、不排盘、不落到提问者个人 |
| “我会不会出名/上热搜/口碑翻盘？” | 超出本 R | 无对应条文 | 无 | 明说“R 节无现代名誉/流量条件”，只可解释 R1 的 Honour 古义 |

**引用纪律**：
- 正文每个实质判断后标 R 编号；没有 R 支持的年份、次数、现代行业名、他人动机，全部不写。
- 原句里的条件词（if、unless、if not received、not impedited、must bestir himselfe）必须一起保留，不得改写成无条件吉语。
- 接纳与相位只从盘面字段读；盘面缺字段就写“缺资料”，不拿反推填满。

## A2：典型触发场景

1. **有盘的具体竞聘**：“卜卦占星盘：上升巨蟹，月亮在第十宫，第十宫主火星在第一宫，问这次主管岗位能否拿到。” → 走 R2/R3–R8；先核第十宫主与上升主/月亮的连接、接纳、入相、是否 impedited。
2. **在职去留**：“我在这个岗位上，问会不会被调走/复职。” → 走 R9 的续任/复职条件（谁轻、合或离、接纳与否）；被调走/免职的完整触发规则不在本 R 节，逐项列缺。
3. **职业方向**：“问适合做什么行业。” → 走 R10；只给原书总则与所缺行业分类，不编行业表。
4. **文本核对**：“Lilly 是不是说第十宫主落第十宫就一定升职？” → 文本题不索盘；指出 R7 需“未 impedited”等条件，R3 还要求自行奔走，并非无条件。
5. **边界问法**：“只报生日，帮我看看今年升迁运势。” → 无显式卜卦词，不激活；若用户补“卜卦占星”与提问时刻地点，再进入 E。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门并分题 | 用户原话、所问之事 | 进入本 skill / 不激活 / 转其他宫或文本边界 |
| 2 分流并收材料 | 问题、盘或时间地点 | 文本题标记；或盘题的时间、地点、已有盘、缺项 |
| 3 定象征星 | 盘面字段或文本 R | 上升主、月亮、第十宫主、宫内星、相位/接纳清单；缺项 |
| 4 逐条核条件 | 盘面事实与本问分支 | 条件对照表：R 编号、原书条件、盘面事实、满足/不满足/缺资料 |
| 5 查否定句与反证 | 条件表 | 被触发的限制语、替代链、反证与强度说明 |
| 6 收口 | 条件、缺口、边界 | perspective / insight / action 与 condition_match / missing_info |

1. **过闸门并分题**　输入：用户原话与所问之事 → 输出：是否进入本 skill + 分支归类（取得职位/续任复职/职业门类/文本题）或转其他宫（对照 [references/horary-house-10-preferment.md](references/horary-house-10-preferment.md) §B1）。
   - 读到显式词「卜卦占星／卜卦盘／问事盘／时占盘／卜卦星盘」才进入；文本术语问句也算显式。泛化“事业运/升迁运”没有显式词时，整行不显示本 skill。
   - 如果核心是“薪资数额/奖金” → 不用本 skill 充当财帛判断；如果核心是“某具体职位的任命、去留、复职、职业门类” → 进入本 skill。
   - **🔴 CHECKPOINT**：未核对准入条件就不引 R、不给结论；不以“事业”二字硬触发。
2. **分流文本题与盘题**　输入：问题、已有盘或时间地点 → 输出：文本题标记，或盘题的时间、地点、已有盘面与 `missing_info`。
   - 只问章句、术语、某条件含义 → 不索要时间地点，直接读 R 并标章次；要落到具体人/事 → 收齐：①所问职位或机构；②提问的当地日期与时刻、时区（有夏令时则说明是否已校正）；③地点经纬度；④已有盘面（上升/宫位/行星/相位）。
   - 包内有 `tools/horary.py` 时，可用下列格式从问时排盘（整宫制，只给盘面，不给断语）：
     `python tools/horary.py --question "能否获得某职位" --date 2026-12-20 --time 14:30 --tz 8 --lat 31.23 --lon 121.47 --place 上海 --json`
     读取返回的 `result.asc`、`result.houses`、`result.planets`、`result.aspects`；时区与夏令时由输入者确认，工具不自动判夏令时。
   - **如果排盘命令失败 → 只用用户已给的完整盘面；如果也没有盘面 → 不报上升、宫位与相位，转文本读法并列出缺项。**
   - **🔴 CHECKPOINT**：缺提问时刻或地点时不给上升/宫位；缺所问具体职位时不判断“能否获得”。
3. **定象征星**　输入：盘面字段或文本 R → 输出：上升主、月亮、第十宫主、太阳与宫内星清单 + `missing_info`（对照 [references/horary-house-10-preferment.md](references/horary-house-10-preferment.md) §C1）。
   - 从盘面逐个写出：上升星座与上升主、月亮落宫/落座/相位、第十宫宫头与第十宫主、第十宫内行星、太阳（R3 用到）、上升主/月亮/第十宫主之间的相位与接纳、入相或离相、是否被截断、相关行星顺逆与东出西入。
   - **如果上升主、月亮、第十宫主三者中任一看不到 → 该问关键象征链缺资料，不进入“成/不成”结论。**
   - **🔴 CHECKPOINT**：盘面只支持它写出的字段；不把未给的月亮位置、接纳、速度补出来。
4. **逐条核条件**　输入：盘面事实与本问分支 → 输出：条件对照表（`R 编号｜原书条件｜盘面事实｜满足/不满足/缺资料`）。
   - 取得职位：先核 R3 的直接链；再核 R4 接纳、R5 直接入相且无截断、R6 凶星配置、R7 两种替代落宫、R8 传力。R7 的“not impedited”必须单列；R3 的 “must bestir himselfe / use friends” 也要单列。
   - 续任/复职：核 R9 的轻重、合/离、接纳与否；需要时再引 R8 说明中间人。核纳星是否 impedited。被调离/免职的完整触发规则不在本 R 节，逐项标缺。
   - 职业门类：核 R10 的三组象征星；R 节没有的行业细分逐项标缺。
   - 文本题：只列原句条件与章次，不填盘面字段。
   - **如果某条需要的盘面字段未给 → 该条只能写“缺资料”，不得计为“满足”。**
   - **🔴 CHECKPOINT**：一条成立只记一条；R3 的“得所问”、R7 的替代条件、R9 的复职条件均不等于全盘保证。
5. **查否定句与反证**　输入：第 4 步条件对照表 → 输出：限制语复核、替代链与冲突并列说明。
   - 把原文限制语逐条找回：R3 的 “must bestir himselfe / use friends”、R5 的 hard、R6 的 importunity、R7 的 not impedited、R9 的 if not received no return。出现凶相位或“没直接相位”时，先看 R7 的替代是否成立，再看 R4/R8 的接纳与传力；仍缺关键条件就写“原书成事链不完整”。
   - 如果多条 R 结论看起来相反 → 按各自条件并列，不擅自取平均；说明“R3/R7 的 ease 条件与 R5/R6 的 labour 条件分别是否成立”。
   - 如果只有“第十宫主落第十宫”或只有“月亮入相”→ 写“单一征象”，不写成全条件成立。
6. **收口**　输入：条件表、缺口与边界 → 输出：`perspective`/`insight`/`action` + `condition_match` + `missing_info`。
   - `perspective`：这是什么分支、按哪几条 R、倾向到哪一层、哪里缺资料。
   - `insight`：逐条写“象征星/盘面事实 + R 编号 + 条件成立情况”。
   - `action`：只写可核对动作，例如“确认该岗位是否为正式任命、决策人与截止日期”“按 R8 核是否真有中间人传力（盘面有传力再写有）”。不写“去拜某神/改运”。
   - `condition_match`：列已核 R 与逐条成立情况；`missing_info`：列缺字段。
   - **如果用户要求“一定能成/具体到任年月” → 只回条件层，写明本 R 节无应期公式，给可核对条件与下一步补件，不写承诺。**
   - **如果用户是问第三人、且盘面没说明用谁的上升 → 明说问者象征星与第三人象征星未定，停在缺项，不把提问者上升硬套给对方。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设盘面，仅示范；非真实天象）**：
> 问：卜卦占星，我这次竞聘某部门主管能否成？假设盘面：上升摩羯，上升主土星落第十宫天秤（擢升）；月亮也落第十宫天秤；第十宫头天秤，第十宫主金星落第一宫摩羯、顺行；太阳位置、完整相位与容许度未给。

- **perspective**：这是第十宫“取得职位”盘题。按 R2 第十宫主为所问职位；按 R7 的替代条件，月亮在第十宫，且第十宫主金星在第一宫、比上升主土星“轻”（运行更快），有两条落宫/轻重事实支持“原书条件可争取”；尚未核 not impedited 与完整相位，不能写成“稳获”。
- **insight**：上升主=土星，月亮=问者侧另一象征星，第十宫主=金星。R7 第一支“Lord of the ascendant or Moon in the tenth, if not impedited”有月亮落第十宫这一事实；第二支“Lord of the tenth in the first, lighter than Lord of the first”有金星落第一宫且比土星轻这一事实（无相位也可）。R3 需要上升主与月亮同时合太阳或第十宫主，太阳未给、合相未给，不能算满足。R4 接纳未给，R5 是否有他星截断未给，R6/R8/R9 缺资料或不适用。
- **action**：核对这个岗位是否正式编制、任命权在谁、截止日期；如果确有中间人，再按 R8 核对盘面是否出现传力，未出现就写“无盘面支持”。现实职业决定按招聘条件与专业意见办。
- **condition_match**：R2 定位成立；R7 两条落宫/轻重候选有盘面事实（not impedited 仍待完整盘面确认）；R3 仅部分字段；R4、R5、R6、R8 缺资料；R9、R10 不适用。
- **missing_info**：太阳位置及与双方相位；第十宫主/上升主/月亮的接纳关系；是否存在其他行星先截断；完整相位容许度与行星状态（尤其是否 impedited）；所问岗位的正式名称与机构。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 未过闸门却激活 | 用户只说“今年事业运”，回答却开始读第十宫主 | 查显式卜卦词；没有就整行不显示，连“本轮不激活”都不写 |
| 混入本命断法 | 用出生盘的 Book III 荣耀段、或把“事业格局”当问事盘结论 | 说明本 skill 只用 Book I 宫义与 Book II 问事章；本命问题另分体系 |
| 单一征象当全条件 | “第十宫主落第十宫，必升职” | 逐条核 R3–R8；缺条件写“单一征象” |
| 忽略限制语 | 引 R3 得所问，却删掉 “must bestir himselfe / use friends”；引 R7 却删掉 not impedited；引 R9 却删掉 no return | 把否定句与条件后半句逐条列回条件表，再下结论 |
| 把 Honour 偷换成现代名气 | 用本宫断“上热搜/全网口碑/粉丝增长” | 明说 R 节无现代名誉与流量条件；只解释古义 |
| 薪资/职位混题 | 把“薪资多少”直接按第十宫主断数 | 拆题：职位/职级按第十宫，财帛/薪资按第二宫类问题；不在本 skill 硬判金额 |
| 缺盘硬排 | 缺提问时刻/地点却报上升、宫位 | 只做文本读法，列缺项；或只用用户已给的完整盘 |
| 编造章句或行业表 | 说“原书第某章列了现代行业清单”却无引文 | 回 R 节逐条核；没有就写缺依据，不把补充当原话 |

**如果 X 失败 → Y**：
- 如果过闸门失败（无显式卜卦词） → 整行不显示，不用泛化“事业”词硬激活。
- 如果题型分流失败（只有“事业运”，缺具体职位/任命/去留/职业门类） → 只做第十宫文本读法，列出需补的具体问题，不硬判成败。
- 如果收齐盘面失败（缺提问时刻、地点或盘面关键字段） → 不补造盘面；写缺项，能评的只限 R 文本条件。
- 如果回书检索失败（R 节没有对应主题：现代名气、热搜、具体薪资数额） → 明说“R 节无对应句”，给边界与可改问的切片。
- 如果反证核对失败（只有一条征象成立） → 写成“仅 R× 触发”，不写“全条件成立”。
- 如果边界收口失败（用户要求必然结果或具体年月） → 停在条件层，给缺口与可核对动作，不作保证。

**边界规则**：
1. 只给原书条件与条件级倾向，不写“一定/必然/注定”，不给具体应期、终身断语或录用保证。
2. 不替用户做职业、法律、财务决定；不写改运、化解、请托鬼神类效果。
3. 缺字段照实列缺；不确定性来自原文条件或资料不足时，直接标明是哪一种。

**自查清单**：
- [ ] 是否显式点名卜卦占星？是否分清了“取得职位/去留复职/职业门类/文本题”？
- [ ] 是否用了问时、地点或完整盘面来定上升主、月亮、第十宫主？
- [ ] 是否逐条核 R2–R8（或去留的 R9、职业的 R10）并把否定句保留？
- [ ] 是否至少有一条反证/阻碍检查，且没有把单一征象写成全条件成立？
- [ ] 是否把 Honour 古义与现代名气分开，把职位与薪资分开？
- [ ] 是否没有给具体年月、必然结果或职业指令？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **找条件**：读 R3，圈出“得所问”之前与之后的所有条件；再说明删掉 “nay, he rnuft beftir himfelfe, and ufe all the friends he can about it” 会怎样改变结论。参考答案要点：R3 同时要求上升主与月亮同太阳/第十宫主相合的链条、第十宫主照第十宫或在内，且仍需自行奔走并动用朋友；删掉会把“可成而费力”改成“无条件可成”。
2. **做条件表**：假设盘面为“上升摩羯，上升主土星落第十宫天秤（擢升）；月亮也在第十宫天秤；第十宫主金星落第一宫摩羯、顺行；太阳位置、完整相位与容许度未给”。按 E 节写五行条件表，指出哪条 R 能满足、哪条因缺太阳/接纳/截断不能算满足。参考答案要点：R7 两条落宫/轻重候选可用（not impedited 待核）；R3 因太阳与“双方同时相合”链未齐只能记部分；R4、R5 缺资料。
3. **拆错答**：用户说：“第十宫主落第十宫，所以一定三周内升职。”写出三处错误并改成合规表述。参考答案要点：单一征象；无三周应期条文；删掉 not impedited/自行奔走等限制；应改为条件表 + 缺项 + 不作保证。
4. **文本核验**：只根据 R1、R2 与 I 节，向一个只问“第十宫是不是只管事业”的人解释它还列了哪些古义、哪些古义不属于本 skill 的现代用法。参考答案要点：R1 列王侯、长官、母亲、荣誉、职位、职业、王国；本 skill 取官职/职位/职业门类，现代名气与薪资不套入。

## 🚫 反例黑名单（不要做的事）

1. 不要用出生盘、星座太阳或本命段落代替“问事时刻的卜卦盘”。
2. 不要把“第十宫主落第十宫/庙旺”单条写成必然升职；不要把 R9 的“continue”写成永久任职。
3. 不要把 “nay, he rnuft beftir himfelfe, and ufe all the friends he can about it”、`not impedited`、`if not received` 等限制句删掉后引用。
4. 不要把 Honour / Dignity 扩写成现代流量、名声修复、全网口碑。
5. 不要把“薪资多少”当“职位能否获得”；不要把“问朋友的职位”直接套成问者自己的盘。
6. 不要编造行业分类表、应期公式、章句或“原书说三周内”。
7. 不要替用户下“辞职/接受 offer”等现实决定，也不写改运操作。

## 灰色地带

- **“问一个具体职位”还是“问能得到某位贵人提携”**：前者归第十宫（R2）；若问的是“希望某人帮我”且并未落到某个具体职位，先保留第十宫与第十一宫的差别，不把“希望/朋友”硬并进本宫。跨宫时只写各自条件，不合成总分。
- **R7 的“lighter”**：原文是比较两颗象征星的“轻/重”，不是单指现代天文速度的数值高低；落盘前要按清晰底本与本书术语核对，字段不足就标缺。
- **同时有 R3 直接链与 R5/R6 费力链**：原书没有给出“冲突时取哪条、哪条更高分”的规则。两套条件都成立就并列写“可得但费力/需请托”，不自行算分。
- **第三人的晋升**：本 R 节按“问者上升主/月亮—第十宫主”的框架行文；第三人该用哪个宫作上升，本 R 节没有完整交代。未给出可核的盘面依据时只做文本读法，不硬用提问者上升代替。
- **现代“名誉/热度/流量”**：R 节只支持古义 Honour/Dignity；现代指标没有条文，写“缺依据”，不用本宫包装成精准预测。
- **OCR 不清的星体符号**：引文保留 OCR，解读要回清晰底本；符号不能确认的那一条只能列“待核”，不计入条件成立数。
- **时间/时区**：用户给的提问时刻若是约数、跨时区或夏令时未核，先标“时间未校正”；不出上升/宫位结论，转文本或要求补件。
