---
name: horary-house-4-parents-lands
description: 当用户显式请求卜卦占星并问及第四宫（父亲/父母、土地、房屋、田产、买卖、搬迁、地下埋藏物与家宅状况）时使用；依据《Christian Astrology》第四宫各章的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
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

# 第四宫：父母、土地与家宅

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-house-4-parents-lands.md](references/horary-house-4-parents-lands.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式说出「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过时本体系整行不显示，连「本轮不激活」也不写。

**应该触发**：
- 用户显式说「卜卦占星」并问第四宫的含义、原文条件、判断顺序或某一术语。
- 问父亲（或泛称父母）与本人的关系/意愿/遗产；问土地、房屋、田产、庄园、城镇、买卖房屋、搬迁、住家状况。
- 问“书里第四宫为什么既管父亲又管土地”“第四宫在失物或地下埋藏物题里怎么用”等篇目/规则问题。
- 已有一张卜卦盘（或愿意提供提问时刻、时区、地点），要把第四宫规则落到该盘上核对。

**不应触发**：
- 只说“星座/星盘/运势/出生信息”，未显式点名卜卦占星 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、塔罗、风水等其他体系的结论，或只做现代房地产估价/法律产权意见 → 不激活本 skill。
- 用户显式说「卜卦占星」，但所问明确落在别的宫位（婚姻→第七宫、疾病→第六宫、子女/孕产→第五宫、事业→第十宫）→ 交给对应宫位 skill，本 skill 不抢答。
- 单问母亲的个人事项：本 skill 的 R 节只明言 Father/Fathers 与泛称 Parents，未给出母亲单独象征星；不把“父母”自动换成“母亲单列判断”。

## R：原文锚点

1. “it is Feminine, and the North Angle: In Nativities or Que- ftions,this fourth houfe refeprefents Fathers, fo doth the ® by day and T? by night; yet if the ® be herein placed, he is not ill* but rather fhewes the Father to be of a noble difpofition, &c.”（《Christian Astrology》Book I, Chap. VII）
2. “Tins is the Houfe of Parents, of Lands,Tenements, He¬ reditaments, Cities, Towns, Villages, Farmes, Man- nours, Caflles, Treafure-trove, or of any thing hid* in the ground, See.”（《Christian Astrology》Book II, Chap. XXXI）
3. “If you find the Lord of thefecond in any Angle, you may* ^dge the thing loft, hid or miffing, is within the houfe of him ' that demands the Queftion”（《Christian Astrology》Book II, Chap. XXXII）
4. “Give the fourth houleythe Planet therein placed, and the D sfind Lord ofthe fourth houfe to the Houfe, Ground or Mannour to be bought or purchafed.”（《Christian Astrology》Book II, Chap. XXXIII）
5. “But if either V 9 or SI be in the fourth, or the Lord of the fourth in his owne houfe, viz. in the fourth, the Purchaser may expeft good fuccefle in the Land or Houfe now in buying, and that it may continue a long time with his Pofterity,and it’s an argument hejfhalf hayegppd encrea§ for (his'^Joney by that Bargaine.”（《Christian Astrology》Book II, Chap. XXXIII）
6. “YOU muft in this Gjueftion give the afcendant and Lord therof to the Querent; the fourth houle,Lord thereof and Planet pofited in the fourth for the Slgnificator of the Father;”（《Christian Astrology》Book II, Chap. XXXIV）
7. “for if the Lord of the fourth be in the feventh, and be a good Planet, and the Lord of the firft and feventh be good Planets, or ftrong in that part of Heaven where they are, or in the whole Figure, if they be Direft, and of fwift motion, and in afpeft with good Planets, it is good then to abide (tilf and not remove from the place where the Querent is; but if the Lord of the feventh be with a good Planet, and the Lord of the fourth with an evil! one, it is then not good to ft ay, for if he doe, he fhall receive much damage there”（《Christian Astrology》Book II, Chap. XXXV）
8. “and if the Lord of the fourth was unfortunate, or the fourth houfe it felfe I judged the houfe was unlucky, and few that had lived therein did thrive, or that the Rcpaires of the houfe had much weaknedhim*”（《Christian Astrology》Book II, Chap. XXXV）
9. “obferve in the Figure whether % or 9 or & be in the fourth houfe, there’s then probability of Treafure being there”（《Christian Astrology》Book II, Chap. XXXVII）
10. “the qualities of the Houles are fignified by v? the Signe'of the fourth,and h Lord thereof,who having no materiall debilities', except R-etrogradation and Cadency, being alfo in A with ® j the Houfes were really o!d,but ftrong and able to hand many yeers.”（《Christian Astrology》Book II, Chap. XXXVIII）

> 说明：以上保留 1647 年版 OCR 拼写与长 s（如“houfe”即 house、“difpofition”即 disposition），只作原文核对；不按现代英语改写引文，也不把原文的星曜符号强行转写成未核实的行星名。

## I：核心解释

1. **第四宫不是“家庭温情”这一件事。** R2 把它的主题列为 Parents、Lands、Tenements、Hereditaments、Cities、Towns、Villages、Farmes、Mannours、Castles、Treasure-trove，以及“hid in the ground”的东西。判断前先确定用户问的是哪一类，不能把“父亲”和“房子”当成同一个条件。
2. **父亲有专门象征，不等于第四宫只有一个标签。** R1 说在问卦与本命里第四宫代表 Fathers，且太阳（昼）或土星（夜）也可作父亲象征；R6 在“是否享有父亲产业”题里，把上升与上升主星给问者，把第四宫、第四宫主星与宫内行星给父亲。遇到这类题要区分“宫位本身”“宫主星”“宫内行星”“昼/夜光体”四层，不能只报一个宫头。
3. **父亲动产另取第五宫，这是转宫逻辑。** R6 明说父亲的动产（personal Estate or Goods moveable）取第五宫及其主星。它与“我自己的钱取第二宫”不是冲突，而是以父亲为基准重新起宫。若用户问“父亲愿不愿意给我钱”和“父亲名下动产有多少”，要分别标明取宫依据。
4. **房产买卖先定象征，再谈结果。** R4 把待买/待卖的房屋、土地、庄园（House, Ground or Mannour）给第四宫、宫内行星与第四宫主星；R5 才开始谈买方能否顺利、能否长久留给后代，且要求第四宫或第四宫主星处于原书列出的有利位置。不能跳过“先定宫位”直接说“四宫有吉星所以必赚”。
5. **搬迁与居住要三宫合看。** R7 把上升、第四宫与第七宫的主星放在一起比较：若第四宫主星在第七宫且相关主星状态良好，原书说可留下；若第七宫主星近吉星而第四宫主星近凶星，则说留下会受损。R8 中“房子不吉、住者不旺、修缮耗财”的话是 Lilly 的经验断语，只能标为“书里这一类说法”，不能改写成房屋本身有超自然诅咒。
6. **地下埋藏物只可说“probability”。** R9 的条件是第四宫出现原书所列的行星，才有“Treasure being there”的 probability。本 R 节没有给“必能找到/必定值钱/可以去挖”的保证，更不能替代产权、文物或土地法规；若要把原文后续“在本宫”等条件也纳入，须回 Book II, Chap. XXXVII 另行核对。
7. **失物章属于第四宫篇，但不是“第四宫主星管一切失物”。** R3 在第四宫问事的“找失物”章里，把失物的象征星（第二宫主星）落在角宫，判断失物在问者屋内；这提醒我们：书中同一篇会调用其他宫主星。不要把 R3 说成“所有失物都看第四宫主星”。
8. **出处边界**：本 skill 的结论只来自 R1–R10 的条件；原文没有写到的价格、合同效力、具体年份、寿命、母亲单列象征星，都不补造。古书里的“noble/old/unlucky”等评价只作历史文本标签。

## A1：来源应用

| 用户的小问 | 先取哪几条 R | 盘面/材料核对字段 | 缺这些就只停条件层 |
|---|---|---|---|
| 第四宫到底管什么 | R1、R2、R6 | 无需盘面；句义与主题词 | 若把“父母”改问成“母亲单独” → 标母亲证据缺 |
| 父亲是否愿意/能否把产业给我 | R1、R6 | 上升与上升主星、第四宫宫头/主星/宫内行星、第五宫（父亲动产）、相关相位与尊贵 | 提问时刻/时区/地点或完整盘；父亲动产所在宫位资料 |
| 买房/买地是否顺利、能否长久 | R4、R5 | 第四宫宫头/主星/宫内行星、买方与卖方象征（按同章核对）、相关吉凶星状态 | 盘面缺项；R5 所列有利位置是否成立；原文未列的价款/合同条款 |
| 留下还是搬走 | R7、R8 | 上升主星、第四宫主星、第七宫主星、凶星落点与相位 | 具体住址/搬迁对象；盘面；缺第七宫资料 |
| 宅地地下是否有东西 | R9 | 第四宫落星 | 盘面；不得跳过“probability”说“有宝”；现实发掘须合法合规 |
| 房屋/土地的实际状况 | R10、R8 | 第四宫与主星状态；历史案例只能作类比 | 现场勘察、登记文件、测绘/结构评估；不能由盘代替 |
| 某东西藏在屋里哪里 | R3（并回同章核对失物主星） | 失物属于谁、第二宫主星是否角宫、第四宫篇的方位规则 | 所有权/失物类别；不要把第四宫主星硬套成失物主星 |

- **应用方式**：先问“问题的主词是父亲、房屋/土地、搬迁、埋藏物还是失物？”然后只取对应一组的 R；条件跨组时逐条列“R编号｜用户事实｜满足/不满足/缺资料”。
- **文本题**：只讲原文句义、Book/Chapter、原书条件，不需提问时刻/地点/盘面。
- **盘题**：没有完整盘面就不硬排；若需要报具体盘面配置，使用已验证的排盘工具并注明宫制与输入；工具失败就退回文本条件，不手算假盘。

## A2：典型触发场景

1. **父亲卖房给问者**：用户说“用卜卦占星看父亲是否会把老宅卖给我”。先取 R1/R6 定父亲与房产（第四宫）；若问价款/资金，再加第二宫作为次路由；若缺提问时刻/地点或盘，只列缺项，不给“会卖/不会卖”的现实结论。
2. **买房后能否安居**：用户已有盘，问“这套房买下来能住长久吗、会不会很快转手”。按 R4 定房屋，再核 R5 的有利/不利位置与 R7/R8 的居住条件；只给“按原书条件倾向”，不保证投资收益或产权。
3. **搬家或留下**：用户问“卜卦占星，继续住现屋还是搬走”。按 R7 比较第一、第四、第七宫主星与吉凶星位置；R8 的“unlucky”只作历史断语引用，不劝用户因占星结论违约或匆忙搬家。
4. **纯文本题**：用户问“《Christian Astrology》第四宫除了父亲还管什么？”，引 R1/R2 逐项列主题，说明 R2 的“Parents”是集合称谓，R1/R6 明言的是 Father；不索要时间地点。
5. **地下埋藏物**：用户问“卜卦占星，祖宅地下是不是埋着东西”。用 R9 只核第四宫落星与本宫条件，明确写“原书只说 probability，不是发现或所有权的证据”；不得提供擅自挖掘或侵占文物的操作建议。
6. **房屋质量/修缮**：用户已有盘，问“这房子是不是有问题”。只按 R8/R10 的原文状态条件说明，同时提醒现实结构安全、产权与合同要由检验/法律专业人士判断。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门、分题型 | 用户原话 | 是否进入；术语/文本题还是具体盘题 |
| 2 定主词与对象 | 问题原文、人物关系 | 主词（父亲/房产/搬迁/埋藏物/失物）；问者与对象 |
| 3 收齐盘题输入 | 提问时刻、时区、地点或已有盘；相关宫位字段 | 可用盘面字段或 `missing_info`；宫制/数据来源说明 |
| 4 按 R 分组核条件 | 盘面/文本事实与 R1–R10 | 条件对照表：R编号、原书条件、用户事实、满足/不满足/缺资料 |
| 5 收口 | 条件对照与缺项 | perspective/insight/action；condition_match；missing_info |

1. **过闸门、分题型**　输入：用户原话 → 输出：是否进入 + 术语/文本题或具体盘题判定。
   - 检查显式卜卦词；没有则本体系整行不显示。术语、句义、篇目题走文本分支，不索要盘；只有要把规则落到具体人/房/搬迁时才进入盘题。
   🔴 **CHECKPOINT**：泛化词“星盘/星座/运势/出生信息”单独出现 → 不激活；纯文本题不索要时间地点。
2. **定主词与对象**　输入：问题原文与人物关系 → 输出：主词（父亲/房产/搬迁/埋藏物/失物）+ 基准宫位（对照 [references/horary-house-4-parents-lands.md](references/horary-house-4-parents-lands.md) §B1）。
   - 用一句话写清“谁问、问谁的什么、以谁为基准起宫”。例：“我（问者）买父亲（第四宫基准）名下住宅（第四宫田产）”；“父亲（第四宫）的动产（第五宫）是否给我”。若主词是母亲单列，按触发边界标证据不足，不用 R2 的 Parents 蒙混。
   🔴 **CHECKPOINT**：父亲、父亲动产、问者自己的钱分别取宫，不能都归到第四宫或第二宫。
3. **收齐盘题输入**　输入：提问时刻、时区、地点或已有盘面 → 输出：可用盘面字段或 `missing_info` + 宫制/数据来源说明。
   - 核对所问之事、提问时刻（公历/农历 + 时区）、地点，或用户已有盘面的上升、宫头、宫内行星、相位、宫制。缺任何一项只列 `missing_info`；先给文本条件，不硬起盘。
   🔴 **CHECKPOINT**：缺时刻/地点/盘面 → 不给上升、宫主落宫或“会不会成”；不能拿本命盘或生日盘冒充问事盘。
4. **按 R 分组核条件**　输入：盘面/文本事实与 R1–R10 → 输出：分组条件对照表（对照 [references/horary-house-4-parents-lands.md](references/horary-house-4-parents-lands.md) §C1）。
   - 文本题：逐句说明 R1/R2 的主题范围、R3 的失物章语境、R6 的转宫、R7 的搬迁比较、R9 的 probability 界限；给 Book/Chapter。
   - 盘题-父亲/产业：核 R1/R6（父亲、父亲动产、相关宫主星与宫内行星）。
   - 盘题-房产买卖：核 R4/R5（房屋取宫、有利条件）；原文未列的“价款/卖方意愿”若未在 R 中，只说明需回同章或判断法子 skill 核对，不自行补语法。
   - 盘题-搬迁/居住：核 R7/R8（第一、第四、第七宫主星；凶星位置；室内修缮/居住经验语）。
   - 盘题-埋藏物：核 R9（第四宫落星），只到 probability 层；原文后续条件未收入 R 节时不擅自补入。
   🔴 **CHECKPOINT**：每条结论必须挂一个 R 编号；只要出现“一定/必然/必赚/必能找到”，立刻退回条件层。
5. **收口**　输入：条件对照表与缺项 → 输出：`perspective`/`insight`/`action` + `condition_match` + `missing_info`。
   - 文本题只给句义/条件/出处；盘题给 `perspective`（按书里这一类读，条件足/不足/偏…）、`insight`（关键 R 与事实）、`action`（例如补齐哪项资料、先查产权/结构/合同，或观察哪些事实）；`condition_match` 写已核 R 编号与成立情况，`missing_info` 写缺项。不给具体年份、价格、寿命或法律胜负。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**失败回退（如果 X 失败 → Y）**：
- 如果用户只问术语/句义，却被索要盘面 → 立即回到文本分支，不索要时间、地点或出生信息。
- 如果缺提问时刻、时区、地点或完整盘面 → 输出 `missing_info`，只做文本条件读法，不猜盘、不报上升与宫位结论。
- 如果所问是母亲单列事项 → 明说 R 节只支持 Father/Fathers 与泛称 Parents，母亲单列证据不足；不用“父母”一词硬推。
- 如果 R 中没有直接对应句（如具体价款、合同效力、现代房屋估值）→ 写“R 节无对应句”，只保留同章已核条件或转判断法子 skill，不编造规则。
- 如果盘题结论要求具体年份/价格/寿命/法律产权 → 停在条件与边界，改列可核对事实和现实专业路径。
- 如果回书核失败（引文与 `christian-astrology.txt` 不匹配）→ 删改该引文，以核验结果为准，不带病输出。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 未过闸门就激活 | 用户只说“帮我看看我家房子风水/星座”，回答出现第四宫卜卦断语 | 先查显式卜卦词；未过整行不显示；风水/星座问题交对应体系，不混入 |
| 把“父母”直接换成“母亲单列” | 用户问母亲，回答用 R2 的 Parents 断母亲如何 | 标“本 skill R 仅明言 Father/Fathers，母亲单列证据不足”；不编母亲象征星 |
| 房产题只凭一颗吉星断必赚 | 看见 R5 的有利位置，就说“一定买到、必升值” | 回到 R4 先定象征，再列 R5 的成立条件与缺项；不给收益/价格保证 |
| 把父亲的动产与问者自有钱混在一起 | 把父亲的钱放进第二宫，或把问者自己的钱放进第五宫 | 依 R6：父亲动产取第五宫；问者自己的财取第二宫；按基准分别列 |
| 拿“unlucky house”断房屋有诅咒 | 直接说“这房子不吉，住的人一定衰/会出事” | 标明这是 R8 的 17 世纪经验断语；只列书里条件，现实层面看结构/合同/环境 |
| 埋藏物题说“一定有宝/可以挖” | 引 R9 的 probability，却漏掉“probability”和本宫条件 | 改回“可能有/证据不足”；不加现实挖掘或占有结论 |
| 缺盘硬排/拿本命盘冒充 | 缺时刻地点仍报第四宫主星，或用本命第四宫代替问事盘 | 列 `missing_info`；只做文本条件；本命材料不进问卦判断 |
| 越界承诺或代替专业意见 | 给具体房价、合同效力、继承份额、诉讼输赢、寿命 | 收回条件层；改给事实清单与现实专业路径，不写“一定/必然” |

**如果 X 失败 → Y**：
- 如果闸门判断失败 → 按未过处理，本体系整行不显示，不输出任何第四宫结论。
- 如果主词判断失败（父亲/房产/搬迁/埋藏物混在一起）→ 先分题，只保留一个主词；其他标“次问题待处理”，不合并成一句。
- 如果资料不足（缺盘、缺宫位或事实）→ 列缺项并停在条件层；只给已能核到原文的文本读法。
- 如果盘面与原文条件相反 → 写“条件不成立/证据冲突”，不强行圆成吉或凶。

**边界规则**：
1. 只给原书条件、倾向与证据等级；不写“一定/必然/注定”，不给具体应期、房产升值、寿命或终身断语。
2. 不替用户做医疗、法律、投资、婚育或职业决定；房产/土地/继承问题以产权登记、合同、律师、测绘与专业估价为准。
3. R 节保留 OCR 原拼写，出处写 Book/Chap；原文没有的条件、母亲单列象征、现代估值规则都标缺依据。
4. 古书中的“noble/old/unlucky/barren”等评价只作为文本中的历史说法，不贴到现实中的家庭、房屋或地域上。

**自查清单**：
- [ ] 是否显式点名卜卦占星？是否分清文本题与盘题？
- [ ] 是否先定主词（父亲/房产/搬迁/埋藏物/失物），再选 R？
- [ ] 父亲（第四宫）、父亲动产（第五宫）、问者自己的财（第二宫）是否分清？
- [ ] 是否保留 R9 的 probability、R8 的历史经验语，不升级为现实保证？
- [ ] 是否没有具体价格/年份/法律产权/寿命断语，且缺项都列入 `missing_info`？

**安全兜底**：涉及就医、用药、急症或危机，只给现实提醒与陪伴，不做诊断或替代专业意见；涉及产权、合同、继承、租赁和重大财产决定，提示查登记/合同并咨询律师或相关专业人士。占卜文本不能作为法律文件或投资依据。

## 📖 练习手册

1. **主题分类练习**：从 R2 抄出至少八个第四宫主题词，分别标“父亲/人物”“土地房屋”“城镇地点”“隐藏物”；再说明 R1/R6 明言的 Father 与 R2 的 Parents 有什么范围差别。
2. **转宫练习**：用 R6 解释为什么“父亲名下的动产”取第五宫，而“我自己的存款”取第二宫；写出一位客户问“父亲是否会给我钱”时的取宫草稿，并标出仍缺哪些盘面字段。
3. **条件改写练习**：把 R5 改写成“只有……才可能……，但仍不能推出……”的句子，至少写出两个前提和一个不能推出的现实结论。
4. **错句纠错练习**：下面三句各错在哪里？①“第四宫有吉星，所以这套房一定升值。”②“第四宫代表父母，所以问母亲也用同一套结论。”③“R9 说第四宫有星就是有宝藏，可以挖。”分别写出回退动作。
5. **文本题输出练习**：用户问“《Christian Astrology》第四宫为什么也用来找失物？”请用 R3 的章节点和“失物主星取第二宫主星”的语境写一段 150 字内说明，不索要时间地点。

## 🚫 反例黑名单（不要做的事）

1. **看见“房/父亲”就自动激活**：没有显式卜卦词也大谈第四宫，违反准入条件。
2. **把“父母”偷换成“母亲”**：用 R2 的 Parents 直接断母亲个人的事项，忽略 R1/R6 只明言 Father。
3. **只看宫头就断吉凶**：只报“第四宫是某星座”或“四宫有吉星”，却不核宫主、宫内行星、相位与 R5 的条件。
4. **保证房产升值或合同一定成立**：把原书条件句写成现实投资/法律结论。
5. **把“unlucky house”说成房子被诅咒或一定家破**：把 17 世纪经验断语当现代事实，制造恐惧。
6. **把埋藏物说成“一定有宝，去挖”**：无视 R9 的 probability、本宫条件及现实产权/文物法律。
7. **缺时间地点硬起盘、拿本命盘替代问事盘**：用生日/本命第四宫或默认时间凑出盘面。
8. **编造母亲、价款、现代估价或具体年份的“原文规则”**：R 节没有的内容直接标缺，不补造。

## 灰色地带

- **父亲既是亲属又是房产所有人**：同一颗第四宫同时涉及“父亲”和“房产”时，把问题拆成“父亲意愿”与“标的物状况”两条条件列，再合并为倾向；不能用一个宫位吉相同时证明两件事。
- **“父母”与“母亲”**：R2 用 Parents，R1/R6 用 Father/Fathers。若用户说“父母”，可依 R1/R2 说明第四宫在原文中可指父母；若具体问母亲的个人事项，标“母亲单列证据不足”，不用 R 节未明言的象征星硬判。
- **搬迁与合同违约风险**：R7 只给原书“留/迁”的占星条件，不替代租约、违约金、房屋买卖合同的现实审查；如果条件指向“迁”，应先核合同与资金，而不是要求用户立刻违约搬走。
- **地下埋藏物与土地权属**：R9 只给概率与星象条件；现实中地下物可能涉及国家/他人产权、文物或施工安全，不得把占星 probability 当作发掘、占有或交易的依据。
- **已有盘但宫制未注明**：先按用户提供的数据标“未注明宫制”，关键宫位有疑义时只做文本条件，不自行改用整宫/普拉西度再给确定结论。
- **用户要求“直接说哪年买房、房价多少”**：本 skill 的 R 没有现代价格或具体年份规则；可解释 R5 的“长久/后代”只是原书条件，现实购房时间与价格看市场、贷款、合同和专业评估。
