---
name: horary-house-8-death-dowry
description: 当用户显式请求卜卦占星并问及第八宫「失联者生死、死亡方式（仅文本）、嫁妆/妻财、遗产与承诺份额、恐惧是否有因」时使用；依据《Christian Astrology》Book I Chap. VII 与 Book II Chap. LXVII–LXIX 的条件作答，只给书里读法、条件表与边界，不预测个人寿夭、不诊断、不承诺结果；术语问句算显式。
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

# 第八宫：死亡、嫁妆与债务

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》；取 Book I Chap. VII、Book II Chap. LXVII、LXVIII、LXIX，Book III 本命章不取）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-house-8-death-dowry.md](references/horary-house-8-death-dowry.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 「卜卦占星：失联很久的家人/伴侣是否还在世？盘面如下……」→ 第八宫的失联生死条件，取 R1–R3；只做条件对照，不作现实生死判决。
- 「问事盘：按《Christian Astrology》的写法，怎样从八宫看死亡方式？已有盘……」→ 仅文本/历史条件读法，取 R4；不把古书条款套到现实个人身上。
- 「卜卦盘：配偶承诺的嫁妆、遗产或份额能否拿到？」→ 第八宫的妻财/份额条件，取 R5–R8。
- 「问事盘：有人说会留给我一笔遗产/有承诺的份额，盘里怎么看？」→ 取 R1、R5–R8；普通借贷先分清是不是八宫主题。
- 「问事盘：我对这件事的恐惧有没有根据？」→ 原书把 fear/anguish 列在八宫，取 R9；只做书里条件对照，不作医疗或心理诊断。
- 「请解释第八宫在书里管什么，并给原文。」→ 纯文本题，取 R1–R9，不索要时间地点。

**不应触发**：
- 没有显式卜卦词，只给生日、星座、本命盘或泛泛说「占星」 → 不激活本 skill。
- 现实急症、用药、预后、丧亲安抚或心理危机咨询 → 走现实安全与专业支持，不用占星判断替代。
- 普通收入、借贷或工资问题，没有涉及逝者、遗产或对方份额 → 先分流到 2 宫/7 宫主题。
- 只问婚姻成不成 → 转 7 宫；只问短途/梦 → 转 3/9 宫；本命八宫 → 不取 Book III 本命章。
- 要求直接给死亡时间、寿命、医疗诊断或投资/继承保证 → 只保留文本条件读法与边界。

## R：原文锚点

> 说明：以下保留源文本 OCR 拼写与断词；中文句意见 I 节。引文均以拉丁字母数字归一后回核 `sources/christian-astrology.txt`。

1. The Eftate of Men deceafed, Death, its quality and nature ; the Wils, Legacies and Teftaments oFMen deceafed 3 Dowry of the Wife, Portion of the Maid, whether much or little, ea- fie to be obtained or with difficulty. In Duels it reprefents the Adverfaries Second 3 in Lawfuits the Defendants friends.What kinde of Death a Man fhall dye. itfignifies feare and anguifh of Minde. Who fhall enjoy or be heire to the Deceafed.（《Christian Astrology》Book I, Chap. VII · Of the twelve Houses）
2. Give the firft houie and his Lord for the ftgnifica- tor of the querent> but for the party quefited, give the Signe of that houfe he is fignified by, the Lord thereof and the }) for his Signifrators: if you find the Lord of his afeendant in the iourth or eighth, either from his owne afeendant, or of the r igure,that configuration is one argument the man or wbman enquired after,is deceafed j（Book II, Chap. LXVII · If the absent party be alive or dead?）
3. 1 doe onely obferve* if the Significant of the abfent be ftrong* and feparated from a Fortunes and in a good houfe* the abfent lives; if he be aftlXied, or Was lately in □ or & of the Inf or- tunes * he was perplexed* or fufferedmuch mifery* according to the nature of the houfe from whence affii&ed; but I judge him not dead, unleffe together with that mifehance*the Lord of the eighth doe unfortunate him*（Book II, Chap. LXVII · If the absent party be alive or dead?）
4. In this manner of judgment obferve the Lord of the eighth^ if he be therein pofited, or what Planet is neereft to the cufp of the houfe, and hath Dignities therein * for you muft take fig- nification of the quality of death from either of thefe, or from that Planet who affli&s the Lord of the afcendant, and have D'gnitics in the eighth :（Book II, Chap. LXVII · If the absent party be alive or dead?）
5. Behold in this judgement the Signe of the eight" / houfe,the Lord thereof, the Planet pofited therein. Thecufpofthe eight in the termes of % or $ give good , Hopes of Wealth, or % or $ pofited in that houfe 5 plenty of Wealth if they are effentially dignified, dire&> and free from Gombuftion 5 not fo much, if they or cither ofthem be Retro* grade, Combuft, or flow in motion: for though in effentiail dignities and fo qualified, theyexprefle a fufficicnt and large proportion, yet with fome kinde 'of trouble it will come to the querent.（Book II, Chap. LXVIII · Whether the Portion of the Wife will be great）
6. The Lord of the eight in the eight no-wayes impedited,gives good hopes of fo me Inheritance or Land t© fall to the wife: or “woman, or by fome Legacy, fome Eftate j the more certaine, if either the Lord of the fourth in the figure, or the Lord of the tenth and the Lord of the eight be in any benevolent afpeft ' out of Angles or fuccedant houfes, or out of the eleventh and eight.（Book II, Chap. LXVIII · Whether the Portion of the Wife will be great）
7. The Lord of the eight Combuft, flow performance, fcarce ability in the Parents to performe what is promifed.（Book II, Chap. LXVIII · Whether the Portion of the Wife will be great）
8. Lord of the eight in the fecond, or in A or >j< to the Lord of the fecond, the querent (hall have what is promifed, in □ with difficulty, in <p never, without much wrangling; if no recep¬ tion hardly at all.（Book II, Chap. LXVIII · Whether the Portion of the Wife will be great）
9. The fignifier of the queftion applying to infortunes, it is true ; to a fortune, and not received of an infortune,it is falfe.（Book II, Chap. LXIX · If one be afraid of a thing）

## I：核心解释

1. **范围边界**：本 skill 只读 Book I Chap. VII 与 Book II Chap. LXVII、LXVIII、LXIX 的第八宫条件；Book III 本命章、现代医学/心理学诊断、别的术数不混入。第八宫在原书里同时列「逝者遗产、死亡性质、遗嘱与遗赠、妻之嫁妆/女方份额、决斗中对方副手、诉讼中被告的朋友、恐惧与心下忧愁、继承人」；它不是「任何债务」或「任何死亡预测」的通用标签。
2. **死亡题只做历史文本与条件对照**：R2 把「所问者」交给其所属性宫位的宫主与月亮；并说所问者上升主落第四或第八（相对于其自身或本盘）是「已亡」的一个论证（one argument），不是单独定论。R3 给出相反面：失联者主星强、落吉宫，并符合原文「separated from a Fortunes」的条件时作生论（此处照录原词，不擅改为「离凶星」或「得吉星」）；若受克、近期遇凶星刑冲，只写困厄，**unless** 八宫主同时加害才作死亡判断。R4 则只说明「死亡方式」的取象位置（八宫主、八宫头最近且有尊贵的行星、或克上升主且在八宫有尊贵的行星）。这些只能用于解释原文条件；不把任何真实个人代入，也不推算死期。
3. **同章的保留条件**：Chap. LXVII 在讨论失联者生死时另设「长期失联、远在他方、有可靠消息相印证」的语境保留（转述，不是 R 节逐字引文）。缺这些现实信息或盘面不完整时，只列条件，不写「生/死」。
4. **嫁妆/份额/遗产的条件链**：R5 看八宫宫头星座、八宫主、八宫内行星；八宫宫头落木星/金星的界（terms），或木星/金星落八宫，给财富希望；但须本质尊贵、顺行、不燃烧，逆行、燃烧、迟行则幅度减且带麻烦。R6 说八宫主在八宫且无阻碍时，才有「继承、土地、遗赠、遗产」之希望，并要第四、第十、第八宫主有吉相（尤其角宫/续宫/第十一与第八宫）才更确定。R7 说八宫主燃烧则「慢、父母履行承诺的能力有限」。R8 说八宫主落二宫、或与二宫主成三合/六合（吉相）→ 所得承诺较顺；刑相难、对分无 reception 更难甚至不成；无 reception 则「hardly at all」。
5. **恐惧题的条件**：R9 只给：问事象征星 apply 到凶星 → 其恐惧「true」；apply 到吉星且未被凶星接纳 → 「false」。这是原书的占断句，不等于现代医学或现实风险判断；不能只凭一句「我很害怕」或一个落宫断真伪，也不做心理诊断。
6. **债务的边界**：本 skill 的 R 节没有「普通债务」的独立条款；只有 R1 的「逝者遗产/遗赠」与 R5–R8 的「妻之份额/承诺」范围。遇到普通借贷、工资、欠款，先按 2 宫（问者财物）或 7 宫（对方）分辨关系；若确实涉及逝者遗产/债务，只在 R1 的遗产与遗嘱范围内说，并明确具体债务条件「R 节缺独立规则」。
7. **输出边界**：文本题只解句义、条件与出处；盘题只列「条件｜事实｜成立/不成立/缺资料」。不写死亡日期、寿命、现实死亡方式、医疗诊断、继承或投资保证；不把古书的「fair death」「rich wife」等评价语贴到现实个人身上。

## A1：来源应用

| 子问题 | 先核哪些 R | 盘面/材料字段（缺则标缺） | 输出口径 |
|---|---|---|---|
| 失联者是否还在世 | R1、R2、R3 | 所问者由哪一宫代表（按其与问者关系）；该宫主与宫内星；月亮及其所离/所入；所问者主星是否落其第四/第八；R3 的强弱、吉凶星分离/接近；八宫主是否加害；失联时长/距离/可靠消息（同章保留） | 只列 R2 的「one argument」与 R3 的「not dead unless」条件；不写现实「已死/未死」 |
| 死亡方式（仅文本/历史） | R4 | 八宫主所在位置；距八宫头最近且有尊贵的行星；克上升主且在八宫有尊贵的行星；上升主状态 | 只解「书里从哪些位置取象」；不对真实个人判断死亡方式 |
| 配偶/对方的嫁妆、份额、遗产 | R5、R6、R7、R8、R1 | 八宫宫头星座/度数、八宫主与宫内行星；八宫宫头是否落木星/金星的界（terms）、木星/金星是否落八宫；相关行星的尊贵、顺逆、燃烧；二宫主与八宫主的相位/reception；四宫/十宫/十一宫主的吉相 | 逐项条件表；只写「书里条件偏可得/偏延迟/条件不足」；不作保证 |
| 被承诺的份额能否兑现 | R6、R7、R8 | 八宫主是否在八宫且无阻碍；是否燃烧；落二宫或与二宫主成何相位；有无 reception | 分清「有承诺」与「能否兑现」；R8 的对分/reception 条件要逐条核 |
| 恐惧/忧虑是否有因 | R9 | 问事象征星（先按用户所问确定，通常 1 宫主/月亮）apply 的行星是吉是凶、是否有 reception；盘面其余证据 | 只给 R9 的条件式原文解释；不作焦虑/创伤/医疗诊断 |
| 逝者债务/遗产 | R1（范围）+ R5–R8（若问的是份额/遗产） | 逝者与问者关系；遗产/遗嘱/份额的证据；盘面八宫与二宫主条件 | 普通债务无独立 R → 标缺；只在遗产/份额范围内按 R5–R8 类比要标明「类比推断」 |
| 纯文本术语/句义 | R1–R9 中相关者 | 无盘面字段 | 句义 + 原书条件 + Book/Chap；不索时间地点 |

- 先把问题拆成「主题（生死/死亡方式/份额/恐惧/债务）+ 文本还是盘题 + 所问者是谁」三栏；任何一栏不清，只列缺，不替用户补。
- 本 skill 不直接给出现实死亡风险；涉及真实安危或医疗问题，按安全兜底处理。

## A2：典型触发场景

1. **纯术语题**：用户问「《Christian Astrology》第八宫为什么管死亡、嫁妆和恐惧？」→ 取 R1 列主题、给 Book I Chap. VII；再以 R2–R4、R5–R9 简述条件结构，不索盘、不给个人判断。
2. **失联生死盘题**：用户给「失联者是伴侣、已失联很久、已有盘」→ 按 R2 找所问者象征星（其宫位主星 + 月亮），按 R2 的第四/第八落宫规则与 R3 的「强则生、受克不等于死、须八宫主同时加害」列条件表；缺失联语境、宫主位置或月亮状态则列缺，不写生死结论。
3. **份额/嫁妆盘题**：用户给「配偶家承诺一笔份额，何时拿到」→ 用 R5–R8 逐条核八宫宫头/主星/宫内星、尊贵、顺逆、燃烧、二宫主相位与 reception；不给具体时间与必然获得保证。
4. **恐惧题**：用户给盘问「这个担忧会不会成真」→ 先分清是现实具体风险还是泛泛焦虑；盘题按 R9 查 apply 行星与 reception；只做条件对照；若出现自伤/他伤或急症表述，先按现实安全渠道处理，不做占星判断。
5. **死亡方式文本题**：用户只问「R4 说的是怎么从八宫取死亡方式」→ 逐句解释三处取象（八宫主在八宫、八宫头最近且有尊贵之行星、克上升主且在八宫有尊贵之行星），并明确不作现实个人预测。
6. **债务题**：用户问「别人欠我钱能不能要回」但未涉及逝者/遗产 → 先分流 2 宫/7 宫；若确为逝者遗产中的债务，只用 R1 的遗产范围说明并标「本 skill 的 R 无独立债务条件」。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门并分主题 | 用户原话 | 是否进入 + 子题（失联生死/死亡方式文本/份额遗产/恐惧/债务）+ 候选 R |
| 2 分流文本/盘题、核现实语气 | 问题、盘面/时间地点、现实语境 | 文本题/盘题标记、缺项清单、现实安全分流 |
| 3 立象征星与角色 | 盘面字段或 R2 | 所问者所属宫/主星/月亮；八宫主与八宫星；二宫主（份额时）；问事象征星（恐惧时） |
| 4 逐条核 R 条件 | 象征星 + 盘面事实/文本 | R1–R9「条件｜事实｜成立/不成立/缺资料」表 |
| 5 生死与越界审查 | 第 4 步草稿 | 去掉个人死亡预测、医疗/继承保证、单条定论 |
| 6 输出 | 审计后的条件表 | 速览、条件表、R 出处、缺项、现实可核对行动 |

1. **过闸门并分主题**　输入：用户原话 → 输出：是否进入 + 子题（失联生死/死亡方式文本/份额遗产/恐惧/债务/纯文本）+ 候选 R（对照 [references/horary-house-8-death-dowry.md](references/horary-house-8-death-dowry.md) §B1）。
   🔴 **CHECKPOINT**：无显式卜卦词不进入；只问健康/丧亲支持/普通借贷且无卜卦与八宫关系 → 转现实支持或对应宫主题。
   **如果 X 失败 → Y**：如果用户只要现实医疗/死亡预后或遗产法律结论 → 回到现实专业意见与现实核验，本 skill 只保留文本条件读法。
2. **分流文本/盘题、核现实语气**　输入：问题、盘面/时间地点、现实语境 → 输出：文本题或盘题标记 + `missing_info` + 现实安全分流。
   - 文本题不索时间地点；盘题需要所问之事、提问时刻（公历/农历 + 时区）、地点、已有盘面（所问者宫位、其宫主、月亮、八宫主/八宫内星、二宫主、相位/尊贵/reception 等）。
   - 涉及现实安全或医疗急迫性时，先按总入口安全兜底处理，不把占星条件当诊断或延误现实求助。
   🛑 **CHECKPOINT**：有自伤/他伤、急症或丧亲危机 → 优先转现实安全/急救渠道；盘题缺时刻、地点或关键宫位时不给盘面结论，不猜补失联者的关系或所在宫位。
   **如果 X 失败 → Y**：如果仅有问题而没有盘面/时间 → 转文本条件读法；如果用户要求「直接说他还在不在」→ 只列 R2/R3 条件与缺口，不写生死结论。
3. **立象征星与角色**　输入：盘面字段或 R2 文本 → 输出：角色表（对照 [references/horary-house-8-death-dowry.md](references/horary-house-8-death-dowry.md) §C1）：
   所问者（按关系取宫，如伴侣 7 宫、父 4 宫、子 5 宫、仆 6 宫等）的宫主与宫内星、月亮及其所离/所入；问者 1 宫主与月亮；八宫主/八宫内行星；份额题的二宫主；恐惧题的问事象征星。
   🔴 **CHECKPOINT**：关系不明时，标「所问者宫位待定」，不默认都按 1 宫或 7 宫；不能把八宫主直接当作所问者本人。
   **如果 X 失败 → Y**：如果用户把「八宫主受克」直接等同于「所问者已死」→ 退回 R2/R3，补「one argument」「not dead unless 八宫主亦加害」与「同章保留」。
4. **逐条核 R 条件**　输入：象征星与事实/文本 → 输出：条件表（`R 编号｜原书条件｜盘面事实/文本｜成立/不成立/缺资料`）。
   - 失联生死：R2→R3；死亡方式文本：R4；份额：R5→R8（另可看 R1 的主题范围）；恐惧：R9；遗产/债务：R1 + 若涉及份额则 R5–R8，并标是否有直接规则。
   - 同一题里同时出现支持与阻碍条件时，写「条件张力」；不选边替原书拍板。
   🔴 **CHECKPOINT**：只有 R2 的「one argument」或只有 R3 的「受克」时，不写「已死」；R6 的「Lord 8 in 8」也要核「no-wayes impedited」与 4/10/8 吉相，单条不构成遗产保证。
   **如果 X 失败 → Y**：如果缺少八宫主状态、reception、所问者关系或月亮状态 → 把该 R 条目标「缺资料」，结论只到「条件不足」；如果要求具体死期/兑现日期 → 回「R 节无对应应期规则」。
5. **生死与越界审查**　输入：第 4 步草稿 → 输出：无个人死亡预测、无医疗/继承保证的审定稿。
   - 删去「会在 X 时间去世」「一定是病死/意外」「一定能拿到遗产」等现实断言；改成「按 R× 条件，盘面该项成立/不成立/缺资料，书里倾向……」。
   - 不把 R4 的死亡方式条款套到现实个人；不给医疗、心理、法律或投资意见。
   - 草稿若只凭「恐惧」就断现实危险或疾病 → 改为 R9 条件表 + 现实核验/专业支持提示。
   🛑 **CHECKPOINT**：出现死亡日期、寿命、诊断、继承保证、投资保证或对逝者的不敬断语 → 重写；出现「八宫 = 所有债务」→ 改为 R1 范围 + 标缺。
   **如果 X 失败 → Y**：如果用户坚持要现实生死/遗产保证 → 保留条件读法并说明现实问题需事实与专业意见；不把占星盘当现实凭据。
6. **输出**　输入：审计后的条件表 → 输出：2–3 句速览 + 条件表 + R 编号与 Book/Chap + `missing_info` + 可打勾行动。
   按 frontmatter 的 perspective / insight / action 与 condition_match / missing_info 回填；文本题不造盘面字段。
   🔴 **CHECKPOINT**：每条结论有 R 编号或标「推断」；对生死题必须写出「不做个人生死/死期判断」的边界；缺项集中列在末尾。
   **如果 X 失败 → Y**：如果输出缺少 R 出处或条件依据 → 退回第 4 步补表；如果输出滑向现实指令/预测 → 删去，只留条件与事实核验。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整走查例 A（纯文本，假设材料仅示范）**：
- 问：「第八宫为什么既管死亡又管嫁妆和恐惧？」
- perspective：文本题，按 Book I Chap. VII 与 Book II Chap. LXVII–LXIX 说明范围与条件。
- insight：R1 列 Estate of Men deceased、Death、Wills/Legacies/Testaments、Dowry/Portion、fear/anguish、heir 等；但 R2/R3 讲失联生死需两重条件，R4 只给死亡方式取象，R5–R8 给份额条件，R9 给恐惧真伪的占断条件。原书「death」词不等于现代人可以据以预测现实死亡。
- action：若要读具体盘面，请补所问之事、提问时刻（含时区）、地点与已有盘面；文本题不索盘。
- condition_match：已核 R1 的主题范围与各条的用途边界；missing_info：无（文本题）。

**完整走查例 B（盘题，假设材料仅示范）**：
- 假设：问「配偶家承诺的一笔份额能否拿到」；已有盘面：八宫主金星落八宫、逆行；八宫宫头是否落在木星/金星的界（terms）待核；二宫主木星与金星成六合但无 reception；四宫/十宫主资料未给。
- perspective：这是份额/嫁妆盘题，只核 R1、R5–R8；不给兑现日期或必有保证。
- insight：R5 看八宫宫头/八宫主/宫内星与尊贵、顺逆、燃烧：金星落八宫但逆行且是否燃烧待核 → 只能记「八宫主在八宫」及「逆行减色」条件；R8 六合但无 reception，「if no reception hardly at all」需并列；R6 所需的 4/10/8 吉相与无阻碍条件缺资料；R7 未给燃烧证据不套用。
- action：补四宫/十宫主状态、八宫主是否燃烧、reception 与完整相位；现实份额以遗嘱/合同/家庭沟通等事实核验，不把盘当权利凭据。
- condition_match：R5 部分（落宫成立；尊贵/逆行状态待核）；R6 缺 4/10/8 吉相；R7 缺燃烧状态；R8 六合成立但 reception 未定；missing_info：4/10 宫主、燃烧、reception。
- （结论只到条件层：有承诺线索与拖延/兑现条件，条件不足，不作保证。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 八宫主落八宫就断必得遗产 | 只看 R6 一条落宫，漏掉「no-wayes impedited」、4/10/8 宫吉相、燃烧/逆行 | 退回 R5–R8 条件表；缺阻碍、reception、宫主相位就写条件不足 |
| 单条生死论证当定论 | 见所问者主星落 4/8 或受克，就写「已死」 | 按 R2 的「one argument」与 R3 的「not dead unless 八宫主亦加害」并表；补齐所问者角色、强弱、月亮与八宫主条件 |
| 拿本命章或现代医学/心理诊断替代 | 用 Book III 本命八宫、医学预后或焦虑量表解释问事盘 | 删除；只读 Book I Chap. VII 与 Book II Chap. LXVII–LXIX 的 R；现实医疗/心理问题走现实专业支持 |
| 把八宫当所有债务 | 普通朋友欠款、工资、借贷都按八宫主断 | 先按 2 宫（问者财物）/7 宫（对方）分流；逝者遗产/遗嘱只在 R1 范围谈；普通债务标「无独立 R」 |
| 只凭恐惧或单条相位断真假/疾病 | 「我很怕，所以一定会出事」或「apply 吉星所以完全没事」 | 按 R9 的 apply 对象与 reception 双条件；不诊断焦虑/疾病；现实风险按事实与专业渠道处理 |
| 给死亡日期、寿命或继承保证 | 「X 年内会去世」「一定能拿到份额」 | 删去日期与保证，改成「按 R× 条件，当前资料只能到条件成立/不成立/缺资料」 |
| 引错章或拿目录/案例故事当规则 | 把章首问题、例子、目录行当 R，或把 Book III 的 case 当条件 | 换成本文件已回核的 R；回核未命中就删，不用现代转述冒充原文 |

**如果 X 失败 → Y**：
- 如果缺所问者所属宫位/主星、月亮或八宫主状态 → 不写生死或遗产结论，只列缺项与文本条件。
- 如果只有 R2 的单一论证成立 → 写「one argument，条件不足」，不改写成「已死」。
- 如果 R3 的受克与 R2 的单一论证相互支持但缺少「八宫主亦加害」/同章保留 → 仍写「条件未齐」；真实安危问题走现实渠道。
- 如果用户要求死亡日期、死亡方式预测、诊断或继承保证 → 回到文本/条件层，现实事务以事实与相应专业意见为准。
- 如果引文回书核未命中或章节不明 → 删掉该引文，不以其他段落拼成 R。
- 如果问题是普通债务、婚姻、短期出行或本命 → 先分流到 2/7/3/9 宫或本命主题，不在本 skill 硬答。

**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给死亡日期、终身断语、医疗诊断或现实继承保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. 缺盘、缺关系或关键位置时照实标缺，不猜补；本 skill 的 R 没有的规则不补造。

**自查清单**：
- [ ] 是否显式点名卜卦占星/卜卦盘/问事盘/时占盘/卜卦星盘？
- [ ] 是否把问题归到八宫的失联生死、死亡方式文本、份额/遗产、恐惧或明确标缺的债务范围？
- [ ] 生死题是否同时核 R2 的「one argument」与 R3 的「not dead unless」及同章保留？
- [ ] 份额题是否核 R5–R8 的尊贵、顺逆、燃烧、4/10/8 宫主与 reception？
- [ ] 是否没有个人死亡预测、死期、医疗/心理诊断或继承保证？
- [ ] 每条结论是否有 R 编号/Book/Chap，缺依据处明确标缺？

**安全兜底**：涉及就医、用药、危机、心理困扰、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **范围辨识**：从 R1 列出八宫原书主题（逝者遗产、死亡性质、遗嘱/遗赠、妻之嫁妆/份额、决斗副手、诉讼中被告的朋友、恐惧/心下忧愁、继承人），并各写一句「它不是什么」（例如不是所有债务、不是个人死期预测）。核对点：至少 5 个主题、无现实保证。
2. **角色表**：以「失联者是妻子/丈夫」为例，按 R2 写出所问者宫位、其宫主、月亮；再说明为何不能只用八宫主当所问者。核对点：所问者 ≠ 八宫，八宫用于 death/dowry 条件。
3. **条件表**：假设「八宫主在八宫但逆行且与二宫主无 reception」，逐条填 R5–R8 的成立/不成立/缺资料。核对点：R6 的「no-wayes impedited」未成立；R8「if no reception hardly at all」要写出；不能给必然结论。
4. **改写题**：把「八宫主受克，所问者已死」改为符合 R2/R3 的条件式回答。要求包含：one argument、not dead unless 八宫主亦加害、所问者强弱/月亮/同章保留、缺项。核对点：不出现「已死/将死/死期」。
5. **恐惧题**：用户说「最近很焦虑，盘里 R9 说 apply 吉星，能否断定没事？」写一段边界回答。核对点：核 reception、只做 R9 条件说明、不诊断焦虑/不作现实安全保证，提示现实支持。
6. **债务分流**：分别写出「朋友欠工资」「逝者遗嘱里给我的份额」「配偶家承诺的嫁妆」各应走哪个宫位/哪些 R；核对点：普通债务标缺或转 2/7 宫，逝者遗产用 R1+R5–R8 并标类比性质。

## 🚫 反例黑名单（不要做的事）

1. **见八宫主落八宫就断必得遗产**：忽略 R6 的无阻碍、4/10/8 宫吉相与 R5 的尊贵/顺逆/燃烧；只可说条件成立到哪里。
2. **单条落宫或受克断生死**：「他的主星落八宫，所以已经去世」——违背 R2 的 one argument 与 R3 的反面条件。
3. **给真实个人算死期或死亡方式**：把 R4 当作现实预测，写「会在某年/某病去世」——R4 只用于解释文本取象。
4. **把八宫当所有债务**：朋友借款、工资、普通合同欠款都搬 R5–R8——超出 R1 的遗产/份额范围，需分流。
5. **拿古书评价语贴现实**：说某配偶「rich wife」「poor」「fair death」是现实事实——只可标「书里这一类说法」。
6. **用现代医学/心理诊断替代占星边界**：凭盘断焦虑症、抑郁症或医疗预后——不做诊断，现实问题走专业支持。
7. **错章/残句当 R**：把目录、页眉、案例叙事或 Book III 本命句当第八宫规则——删改并回核来源。

## 灰色地带

- **失联时间很短或距离不明**：同章原文对失联生死设有「长期失联、远地、可靠情报印证」的语境保留。缺这些条件时只写 R2/R3 条件表，不把「失联」直接读成「已亡」。
- **问的是他人遗产但非配偶**：R1 包含「逝者遗产、遗嘱/遗赠、继承人」，可用；但须先确定所问者与八宫的关系及盘面证据。R5–R8 的「妻之份额」只作类比时必须标「类比推断，不是直接原文条款」。
- **份额承诺 vs 实际支付**：R6/R8 最多证明「书里条件对承诺、继承或兑现有利/有阻」；现实支付仍依遗嘱、合同与事实，不把盘当权利凭据。
- **恐惧题与现实风险/焦虑重叠**：R9 仅是原书占断条件，不能替代医疗、心理或现实安全评估；若用户出现自伤/他伤或急症表述，先走现实安全渠道，不做占星判断。
- **死亡方式文本题 vs 现实个人题**：前者可逐句解释 R4 的取象逻辑；后者不做预测、不给方式或日期，改为文本条件说明与边界。
- **债务题归属模糊**：普通借贷先看 2 宫（问者财物）或 7 宫（对方）；只有与逝者遗产、遗赠或配偶份额相关才进入 R1/R5–R8 的八宫范围；本 skill 的 R 无独立债务条款，须明标缺。
- **古书条件互相冲突**：例如八宫主在八宫但逆行/燃烧，与部分吉相并存；按 R5–R8 并列成立/不成立项，不调停、不合成「必得/必不得」。
