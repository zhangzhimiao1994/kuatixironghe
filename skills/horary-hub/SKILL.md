---
name: horary-hub
description: 当用户显式请求卜卦占星（卜卦盘、问事盘、时占盘、卜卦星盘）并需要总入口分流、输入核对或判断路线时使用；负责准入条件、主次主题路由、证据交接与边界；不承诺结果、不替用户做决定。
input_schema:
  required: [user_message]
  optional: [question, time_and_place, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [route, missing_info]
---

# 卜卦占星总入口

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜路由与交接工作纸：[references/horary-hub.md](references/horary-hub.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式说出「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句（如「卜卦占星是什么」）算显式。只说「占星、星盘、星座、运势、出生信息」不算进入；闸门没过时本体系整行不显示，连「本轮不激活」也不写。

**应该触发**：
- 用户显式说「卜卦占星」并问总览、判断顺序、该从哪一支读，或直接给出一个尚未分宫的卜卦问题。
- 用户同时提到两个以上宫位主题（如「父亲卖房」「换工作又租房」），需要定主次路由。
- 用户只问卜卦占星的术语、篇目、起盘考量或某句原文的出处。

**不应触发**：
- 只有「星座、运势、星盘、出生信息」等泛化词，没有显式卜卦词 → 不进本入口。
- 要八字、六壬、奇门、紫微、塔罗、风水等其他体系结论 → 不进本入口。
- 没有卜卦词，却要医疗诊断、法律结论、投资买卖指令或人生重大决定 → 不进本入口，按现实专业路径处理。

## R：原文锚点

1. “aforefaid Meridian and Horizon 5 fo the whole Heaven is di¬ vided into twelve equall parts, which the Aftrologers call Houfes or, Manfions, taking their beginning from the Eaft.”（《Christian Astrology》Book I, Chap. VI）
2. “There is nothing appertaining to the life of man in this worlds which in one way or other hath not relation to one of the twelve Houfes of Heaven, and as the twelve Signes are ap¬ propriate to the particular members of mans body * fo allb doe the twelve houfes reprefent not onely the feverall parts of man, but his a&ions,quality of life and livings and the curiofity and judgment of our Fore-fathers in Aftrology, was fuch, as they have alotted to every houfe a particular iignification5 and fa diftinguifhccl humane accidents throughout the whole twelve houfes, as he that uuderftands the Queftions appertaining to each of them,{hal not want fufficient grounds wheron to judge or give a rationall anfwer upon any contingent accident, and fuccefle thereof.”（《Christian Astrology》Book I, Chap. VII）
3. “the Queftion then (hall be taken for radicall, or fit to be judged, when as the Lord of the hour at the time of propoling the Queftion, and erefting the Figure, and the Lord of the Alcendant or firft Houfe,are of oneTriplicity,or be one, or of the fame nature.”（《Christian Astrology》Book I, Chap. XIX）
4. “When the teftimonies of fortunes and lnfortunes are equal, deferre judgment, it’s not poftlble to know which way the Ba¬ lance will turne : however, deferre you your opinion till ano¬ ther queftion better informe you.”（《Christian Astrology》Book I, Chap. XIX）
5. “When any Queftion is propounded, the Signe afeending and his Lord are alwayes given unto him or her that asks the queftion.”（《Christian Astrology》Book I, Chap. XX）
6. “You muft then coniider the matter propounded,and fee to which of the twelve houfes it doth properly belong :”（《Christian Astrology》Book I, Chap. XX）
7. “not that it is neceflary you have all that is wrote,in your memoryexattly,but thatuyou be able to know when you are in an errour, when not; when to judge a que- ftion$ when not:”（《Christian Astrology》Book I, Chap. XX）
8. “you may then judge, that the thing fought after, (hall be brougnt to paffe without any manner of let or impediment, the foOner, if the Significators be fwift in motion, and Effentially or Accidentally ftrong;”（《Christian Astrology》Book I, Chap. XXI）

> 说明：以上保留 1647 年版 OCR 拼写与长 s（如“Houfe”即 House），只作原文核对，不改写成现代英语。

## I：核心解释

1. **入口只做分流，不抢答子领域。** 原书先把天球分为十二宫（R1），并说人的生活没有一件事不与十二宫之一相关（R2）。所以第一步不是背行星含义，而是把用户的**所问之事**落到正确的宫位和子 skill。
2. **先分题型，再谈资料。** 只问术语、句义、篇目或判断顺序，走文本路线，不索要出生时间、地点或星盘；要把规则落到一个具体盘面，才需要所问之事、提问时刻（含时区）、地点或用户已有的完整盘面。缺项只列缺，不猜盘。
3. **象征星与宫位主星不能凭主题名硬套。** 原书说，任何问题提出时，上升星座及其主星总是给提问者（R5）；然后要先看所问之事“究竟归十二宫哪一宫”（R6）。这条是路由规则，不是替用户直接断吉凶。
4. **“可判断”本身有门槛。** R3 给出一个原书的 radical 条件：时主星与上升主星同三分性、同一颗或同性；R4 又提醒吉凶证据相等时应暂缓判断。入口若发现资料不足、问意摇摆或证据对半，就标 `条件不足/暂缓`，不硬凑结论。
5. **成事说法必须带条件。** R8 只给出一条带限定的判断：在“no let or impediment”、主星顺行且本质/偶然强等条件下，才可判断事成且更快；合相、刑相、接纳、光转移等完整成事法见 `horary-judgement-method`，入口不替它补全。R7 也提醒：读法在于知道何时判断、何时不判断，而不是把所有条文一次背完。子 skill 必须逐条核条件，不能只截半句。
6. **证据等级与边界要写明。** 原文条件标 firsthand；由原文条件推到现代场景的说明标 inference。入口不给具体应期、终身断语、诊断、处方、法律或投资保证；涉及现实高风险时，先给现实安全/专业路径，再决定是否保留文本读法。

## A1：来源应用

**先按问题定位宫位与证据，再选子 skill**：

| 用户所问 | 原书落点 | 走哪一支 |
|---|---|---|
| 十二宫/七政/相位/盘面字段是什么 | Book I, Chap. VI–XXI 的基础定义 | `horary-fundamentals` |
| 尊贵、接纳、互容、象征星如何取 | Book I 的尊贵/象征星规则 | `horary-dignities-significators` |
| 立盘考量、受问时、成事法、判断次序 | Book I, Chap. XIX–XXI 及问卦总则 | `horary-judgement-method` |
| 问者本人、生命、身体、外貌 | 第一宫 | `horary-house-1-life` |
| 财帛、动产、借贷、盈亏 | 第二宫 | `horary-house-2-riches` |
| 兄弟、短途、书信、消息 | 第三宫 | `horary-house-3-brethren` |
| 父亲/父母、土地、房屋、买卖租赁、搬迁 | 第四宫 | `horary-house-4-parents-lands` |
| 子女、孕产、使节、使者、宴乐 | 第五宫 | `horary-house-5-children` |
| 疾病、仆役、小牲畜、劳作 | 第六宫 | `horary-house-6-sickness` |
| 婚姻、诉讼、对手、买卖对方 | 第七宫 | `horary-house-7-marriage` |
| 死亡、嫁妆、遗产、债务 | 第八宫 | `horary-house-8-death-dowry` |
| 长途、宗教、梦、异国 | 第九宫 | `horary-house-9-journeys` |
| 官禄、名誉、升迁、职业 | 第十宫 | `horary-house-10-preferment` |
| 朋友、希望、议会、恩人 | 第十一宫 | `horary-house-11-friends` |
| 监禁、隐藏敌人、大牲畜 | 第十二宫 | `horary-house-12-imprisonment` |

- **应用规则**：只把与所问对应的 R 条件交给子 skill。例：问“父亲卖房”，主路由第四宫（父亲 + 房产），次路由可在需要时加第二宫（价款/资金）；不要一开始就把二宫、四宫、十宫全混成一句“会成”。
- **原文缺口**：子 skill 的 R 节没有对应句，就写“本 skill R 节无对应句”，不能拿另一宫的原句冒充；需要时只保留文本层面的条件说明。
- **版本边界**：本入口与各子 skill 以 Book I 基础、Book II 问卦为主；Book III 本命材料不能改写成问卦规则。

## A2：典型触发场景

1. **第一次接触**：用户说“我想用卜卦占星看一件事，但不知道从哪步开始”，先过闸门，再给“问题 → 时刻/地点/已有盘 → 基础或判断法 → 对应宫位”的路线，不先排盘。
2. **单主题但未分宫**：用户说“用卜卦占星看父亲卖房给我”，主路由到第四宫，提示可能需要的次路由（价款/资金）和最低输入；缺时刻/地点则列 `missing_info`。
3. **多主题混合**：用户说“卜卦占星：换工作、母亲身体、租房同时问”，入口先把三件事拆开，排主次（先问最明确、最紧迫且可判定者），分别标注对应宫位；涉及健康急症先给现实医疗路径。
4. **纯术语题**：用户问“卜卦占星里第五宫和第六宫怎么分？”，只按文本层给宫位分工与出处，不索要提问时刻、地点或盘面。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门、分题型 | 用户原话 | 是否进入；术语/文本题还是具体盘题 |
| 2 拆出所问之事 | 问题原文与上下文 | 一句去歧义的主问题；提问者/所问对象 |
| 3 核输入与安全边界 | 时间、时区、地点、已有盘面、风险词 | 缺项清单；文本路线或盘题路线；必要的现实安全路径 |
| 4 选主路由与次路由 | 主题、宫位、已有材料 | 主 skill + 至多一个次 skill；交接的 R 编号 |
| 5 交接并收口 | 子 skill 返回的条件对照 | perspective / insight / action；route；missing_info |

1. **过闸门并分题型**　输入：用户原话 → 输出：是否进入 + 术语/文本题或具体盘题判定。
   - 先看有没有显式卜卦词（R1–R2 的体系入口由闸门管）。纯术语/句义题走第 5 步的文本分支；具体盘题或混合题继续。
   🔴 **CHECKPOINT**：只有泛化占星词 → 本体系整行不显示；术语题不索要出生时间或提问时刻。
2. **拆出所问之事**　输入：问题原文与上下文 → 输出：去歧义主问题 + 提问者与所问对象（按 R5/R6）。
   - 用一句话复述“谁问、问谁/什么、想要判定什么”。例如把“父亲卖房给我能成吗”拆成“我买父亲的房”与“父亲作为卖方是否愿意/能成”；把“他会不会回来”先问清“他”是谁、关系为何，否则不选宫。
   🔴 **CHECKPOINT**：一句里有两个以上独立问题 → 列主问题 + 次问题，不合成一个模糊结论。
3. **核输入与安全边界**　输入：时间、时区、地点、已有盘面与风险词 → 输出：`missing_info` 缺项清单 + 文本/盘题路线 + 必要的现实安全路径。
   - 盘题需要所问之事、提问时刻（公历/农历、时区）、地点，或用户已有且注明宫制的星盘；缺任何一项只列 `missing_info`，不猜补（按 R3/R4 门槛）。检查是否出现急症、危机、自伤/伤人、重大法律或财产风险；有则先给现实紧急/专业路径，再说明可保留的文本读法。
   🛑 **CHECKPOINT**：出现急症/危机/自伤风险 → 优先给急救或专业路径；盘题缺时刻或地点 → 不进入排盘，只给文本读法与缺项，严禁用“默认时间/地点”代替。
4. **按路由表选主、次 skill**　输入：去歧义主题、宫位归属与已有材料 → 输出：主 skill + 至多 1 个次 skill（对照 [references/horary-hub.md](references/horary-hub.md) §B–§C）。
   - 以问题中**明确说出的主题词**定主路由（如“父亲/房子”→第四宫，“子女/怀孕/使者”→第五宫，“疾病/仆役/小牲畜”→第六宫）；跨主题时最多保留一个次路由并写明它只处理哪一小问。若问题在相邻宫位间摇摆（如“父亲的钱”），先区分父亲本人（第四宫）与他的动产（第四宫 skill 所据 Book II, Chap. XXXIV 取第五宫），不要直接猜。
   🔴 **CHECKPOINT**：一次不铺开三条以上路由；主路由不是由泛化词或自行脑补的主题决定。
5. **交接并收口**　输入：交接单与子 skill 返回的条件对照（含 R7/R8 边界） → 输出：`perspective`/`insight`/`action` + `route` + `missing_info`。
   - 给子 skill 的交接单：`主问题｜已给事实｜缺失资料｜要核的 R 编号｜不得越界点`（见 [references/horary-hub.md](references/horary-hub.md) §C1）。
   - 子 skill 返回后，入口只做三件事：列 `route`（主/次）、列 `missing_info`、按输出纪律收口。文本题不硬塞行动；盘题若条件不足，明确写“按现有材料只能停在条件层”。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**失败回退（如果 X 失败 → Y）**：
- 如果用户只说“星盘/运势/星座”而没有显式卜卦词 → 本体系不激活，不进入任何 horary 子 skill。
- 如果缺提问时刻、地点或已有盘面 → 输出 `missing_info`，只给文本读法或等待资料，不猜盘、不代填。
- 如果主、次路由冲突或分不清主问题 → 只保留最明确的主路由，次问题标“待分题”，不混合断语。
- 如果子 skill 的 R 节没有所问主题的原句 → 明说“该子 skill R 节无对应句”，只保留可核条件，不用其他宫位或其他体系补造。
- 如果出现医疗急症、法律风险或重大财产决定 → 先回到现实安全/专业路径；本入口只保留历史文本解释，不代替专业意见。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 泛化词误入 | 用户只发“帮我看看星盘”，回答却出现卜卦占星术语或子 skill | 回到准入条件；未过则本体系整行不显示 |
| 术语题被索要盘面 | 用户问“第五宫管什么”，却先要出生时间、提问地点 | 改走文本分支，直接引 R1/R2 与宫位表；不索盘 |
| 缺盘硬起盘 | 只有一句愿望（“我会不会发财”），却报出上升、宫主与确定结论 | 列 `missing_info`；只做条件/文本读法 |
| 主次混成一盘 | 把“父亲卖房”同时用四宫、二宫、十宫各断一句，彼此矛盾 | 先定主问题与主路由；次路由只处理一个小问，分别标注 |
| 抢答子领域 | 入口自己给出“必成/不成”或具体年份，未交给子 skill 核 R | 收回结论层；只交路由、缺项和条件核对，请子 skill 给证据 |
| 越界承诺 | 给诊断、处方、法律结论、投资指令或“一定/必然”的结果 | 明确边界；改给条件、可核对事实与现实专业路径 |
| 拿本命材料当问卦 | 用 Book III 本命盘的寿夭/六亲段回答当下卜卦问题 | 回到 Book I–II 的卜卦材料；无对应句就标缺依据 |

**如果 X 失败 → Y**：
- 如果“有没有显式卜卦词”判断失败（拿不准）→ 按未过闸门处理，不输出本体系内容；可提示用户若要问需明确说出卜卦占星。
- 如果盘题输入检查失败（缺时间/地点/盘面）→ 转文本路线，列缺项，不给盘面结论。
- 如果路由表找不到唯一落点 → 只给最接近的主路由 + “需先确认所问对象”，不擅自开第二条结论线。
- 如果子 skill 返回越界承诺 → 入口拦截并改写成“条件/倾向 + 边界”，不把子 skill 的越界句传给用户。

**边界规则**：
1. 只给原书条件、可核对的倾向与证据缺口；不写“一定/必然/注定”，不给具体应期或终身断语。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运、化解或超自然效果承诺。
3. 缺资料照实列缺，不猜补；引用保留原书 OCR 拼写并标 Book/Chap。
4. 证据等级要分清：原文句 firsthand；概括与跨场景说明 inference；未核到的内容标“缺依据”。

**安全兜底**：出现胸痛、呼吸困难、意识不清、大出血、抽搐、自伤/伤人风险或症状迅速加重 → 立即联系当地急救/急诊；涉及法律、重大财产、孕产或用药 → 先走现实专业意见。入口的文本读法不替代这些路径。

## 📖 练习手册

1. **闸门练习**：给下面三句分别标“进入/不进入”并写理由：①“帮我用星盘看看这周运势”；②“卜卦占星里什么叫 radical？”；③“我想问父亲卖房，卜卦盘要注意什么？”。
2. **路由练习**：把“卜卦占星：父亲卖房给我，钱不够能不能借到”拆成主问题、次问题、主路由与至多一个次路由，并列出至少两项缺了就不能排盘的资料。
3. **文本/盘题分流练习**：把“卜卦占星第五宫是什么”改写成不含盘面要求的文本回答提纲；再把“第五宫是否会有孩子”改写成盘题提纲，补上所问之事、时间、地点与已有盘面字段。
4. **失败回退练习**：假设用户说“卜卦占星，我胸痛，是不是心脏有问题，能不能靠盘看寿命”，写出你的第一动作、第二动作和不能说的内容。
5. **证据核对练习**：从 R3、R4、R8 各取一条，分别改写成“满足什么条件才可这样判断”，并标明哪句原文支持哪一项。

## 🚫 反例黑名单（不要做的事）

1. **没显式卜卦词也硬开**：“帮我看看星盘”是泛化词，不要自动进入 horary-hub 或任何子 skill。
2. **术语题索要生日/地点**：用户问“卜卦占星是什么”时先索要时间地点，违反先分题型。
3. **缺时间/地点直接给上升和宫位**：用“默认现在”或“默认北京”补时间地点，属于造盘。
4. **Router 变成结论机**：“这个一定是第四宫的问题，所以父亲一定同意卖房”，把宫位归属直接改写为现实结果。
5. **多题混断**：“父亲、钱、合同、健康”四件事一锅端，既不拆题也不分主次。
6. **越界输出**：给诊断、停药指令、法律输赢、投资收益或具体年份保证，都不是入口该做的事。
7. **伪造原文**：把现代改写句、目录残句或别的书的话标成《Christian Astrology》原文；R 节只使用回书核过的句子。

## 灰色地带

- **已有一张盘，但未注明宫制或时间**：先写“按你给出的数据只能核对这张盘”，要求补上升度数、宫头制、时区与时间来源；不能自己换宫制后再断。
- **同一句里同时问了父亲和房产**：第四宫同时涉及父亲与土地/房屋，主路由仍是第四宫，但问题要分成“父亲意愿”与“房产本身”两个条件列，不能互相代替。涉及价款/资金时再加第二宫，只处理价款这一小问。
- **问“母亲”而其他材料只写“父母”**：本入口的 R1–R8 未分别给出母亲象征星；不要把“父母”自动替换成“母亲单独事项”，应标“母亲单列证据不足，需由第四宫/判断法子 skill 另核或补原文”。
- **想用卜卦代替现实文件**：涉及产权、合同、医疗、诉讼时，卜卦文本只能作为历史读法；结论必须回到产权登记、合同、医生或律师意见。
- **用户只说“帮我看看他”**：对象和关系不明，最多问两个必要问题（“他是谁/与你的关系”“你具体想判定什么”）；问清前不选区、不定宫位。
- **盘题与急症同时出现**：先给现实急救/急诊路径，再说明历史文本读法能解释什么、不能解释什么；不能为了完整走完 E 节而延迟现实处置。
