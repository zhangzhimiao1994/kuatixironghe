---
name: horary-house-6-sickness
description: 当用户显式请求卜卦占星并问及第六宫（疾病章的历史文本读法、仆役、小牲畜与劳作）时使用；依据《Christian Astrology》第六宫相关章节的原书条件作答，只给书里读法、边界与可核对依据；不做诊断、不处方、不劝停药，紧急情况先就医。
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

# 第六宫：疾病、仆役与小牲畜

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜安全与工作纸：[references/horary-house-6-sickness.md](references/horary-house-6-sickness.md)

> 🏥 **安全边界（优先于全篇）**：本 skill 只做 17 世纪占星文献的**历史文本解读**。它不做现代医学诊断、不判断病灶或具体病名、不给用药/剂量/手术指导、不劝停药或延后就医，也不预测生死寿夭。现实身体问题请由有资质的医疗人员评估；出现急症信号先联系当地急救/急诊。

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式说出「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过时本体系整行不显示，连「本轮不激活」也不写。

**应该触发**：
- 用户显式说「卜卦占星」并问第六宫、疾病章的原文条件、判断顺序、篇目或术语。
- 问《Christian Astrology》第六宫里疾病、病程、起病时刻、仆役、小牲畜、劳作等主题的历史读法，或已给出盘面要求按原书条件核对。
- 问仆役与主人关系/仆役能否脱身等原书第六宫主题（不代替现代劳动法意见）。
- 问小牲畜、家畜等第六宫原书主题的归属与文本条件。

**不应触发**：
- 只有“星座/星盘/运势/出生信息”，没有显式卜卦词 → 不激活本 skill。
- 纯医疗问诊、急救分诊、读检查报告、用药/停药咨询 → 不激活本 skill，直接给现实医疗/急救路径。
- 要八字、六壬、奇门、紫微、塔罗等其他体系，或纯兽医问诊/畜牧投资意见 → 不激活本 skill。
- 显式卜卦但明确问其他宫位：子女/孕产→第五宫、婚姻→第七宫、房产→第四宫、事业→第十宫。

## R：原文锚点

1. “Itconcemeth Men and Maid-fervants, GalliOaves, Hogges*- Sheep, Goats, Hares, Connies, all manner of leffer Cattle,and^ profit or Ioffe got thereby; Sickneffe,its quality and caufe,prin¬ cipal humor offending, curable or not curable,whether the dif- eafe be (hort or long 5 Day-Labourers,Tenants,Farmers, Shep¬ herds, Hogheards, Neatherds, Warriaers 5 and it figniheth Un- kies, or the Fathers Brothers and Sifters.”（《Christian Astrology》Book I, Chap. VII）
2. “this houfe is a Feminine and Cadent houfe3unfor- tunate,as having no afpc& to the Afcendant.”（《Christian Astrology》Book I, Chap. VII）
3. “That in the firft place, weought carefully to take the exaff ti ne of the parties ftrft falling lick, viz,* the houi e as neer as can be had, not that moment when hr it the Patient, felt a unatch of it, but that very time when firft he was fo ill, or foexcreamly opprciLd, that he was enforced to take Ins Bed, ortorepofe.”（《Christian Astrology》Book II, Chap. XLIV）
4. “Firft, the afeendanr, what Planet or Planets aie therein pla¬ ced, Secondly, the fixe houfe, and what Planet or Planets are therein polited.. Thirdly, the Signe and houfe wherein the » is. Fourthly, how Ihe is affe&ed or afflicted, by what Planet, in what home that Planet is,what home of the Figure that Pla¬ net is Lord of.”（《Christian Astrology》Book II, Chap. XLIV）
5. “The (ame courft and manner which I have dircfled in the* afeendant, I would have obferved in the fixt houfe, viz. the Signe of the fixt,- the Planet or Planets therein placed, whar snfniDer of mans Body they reprelent in the Signe where- in they are pofited, from whom the Lord of the fixt laft fepa- rated, to whom he’ next applyes : Together with theft, obftrve. carefully the Signeand hOuie wherein the > is, her ftparation- and application, and you may then deftend to give judgment- in what part of the Body the fick party is grieved, and ofwhat nature and quality the Sicknefle is of* or what humour is moll: predonrinan t and peccant.”（《Christian Astrology》Book II, Chap. XLIV）
6. “From what caufe the Sicknefirst. Generally observe : The Significants in Signes fiery, and the Signes afeending in the firft, and defeending in the fixt of the fame nature, Ihew Heftick Feavers, and that Choller principally is predominant in,this Sicknefle.; ■■ The Significams in earthly Signes, argue long and tedious Agues,or Feavers of great continuance, or fuch Diftafts as may oecafionally proceed from Melancholly, Confumptions, &&”（《Christian Astrology》Book II, Chap. XLIV）
7. “If the Signe of the fixt be fixed, expeft a long Difeafe; a moveable Signe, fhort continuance; a common Signe, a medi¬ ocrity, neither too long or fhort, but for the moft part, an ah* teration of the Difeafe, and returne of it againe.”（《Christian Astrology》Book II, Chap. XLIV）
8. “When the Lord of the fixt is of evill influence, and placed in the fixt, its an ill Gwen* or an unlucky figneof a durable and great ficknefle : but if in the like nature a Fortune be there, the Difeafe will foon be cured, nor is it mortal!”（《Christian Astrology》Book II, Chap. XLIV）
9. “When the Lord of the fixt is ftronger then the Lord of the afeendant, the Di£ eaie is like to encrcafe, advife the Patient to take fit remedies, for Nature js weaker then the Difeafe ; but if the Lord of the lixt houfe be more weak then the Lord of the afeendant, then be allured nature will be able to overcome the malignity of the Difeafe, without much afliftanceof the Phyfician”（《Christian Astrology》Book II, Chap. XLIV）
10. “TMe fir ft houfe, the Lord thereof, and the D , (hall fignifie the Servant; the tenth houfe and the Lord of that Signe (hall denote his Mafter, let his condition be what it will be in this judgment;”（《Christian Astrology》Book II, Chap. XLVIII）

> 说明：以上保留 1647 年版 OCR 原拼写与长 s（如“Houfe”即 House、“Difeafe”即 Disease），只作原文核对；不按现代医学术语改写，也不把原文的符号/术语猜补成现代诊断。

## I：核心解释

1. **第六宫的范围先要读全。** R1 不只说“疾病”，还列 Men and Maid-servants、GalliOaves（原文如此）、Hogges、Sheep、Goats、Hares、Connies 等 lesser Cattle，收益/损失，以及疾病的 quality、cause、principal humor、curable or not、short or long；还有 Day-Labourers、Tenants、Farmers、Shepherds 等劳作身份与 Unkles。R2 补“Feminine and Cadent”与“对上升无相位”的宫性。所以先问清是疾病文本题、仆役题还是小牲畜题，不能见第六宫就断病。
2. **两条底线：不诊断、不处方。** R8/R9 出现 “cured”“mortal”“remedies”“Physician”等历史词，是 17 世纪医学与占星共享的语境，不是现代临床判断。不得据此告诉用户“你得的是某病”“能/不能治好”“该吃什么药”“停掉现有治疗”或“不用看医生”。任何现实症状都先按现代医疗路径处理。
3. **起病时刻有原书优先顺序。** R3 警告：取的是病人首次病倒并被迫卧床/休息的那个时刻，不是第一次“觉得不对劲”的瞬间。若要用盘核对病程，先向用户说明这个原书时间口径，并区分“实际起病时刻”“首次卧床时刻”；同章后文另有首次送尿/首次求医的替代口径，用到时回原文核对，不在本 R 节猜引，也不擅自拿随便一个时间排盘。
4. **原书观察顺序是四层，不是一句“第六宫不好”。** R4 要依次看：上升及其行星；第六宫及其行星；月亮所在星座与宫位；月亮受何行星、何宫位、何宫主星影响。R5 又把第六宫星座/行星、宫主星刚离开谁、将入相谁、月亮的分离/入相放在一起看部位与性质。缺任一层就只能写“资料不足”。
5. **“病因/部位”属于前现代体液框架。** R5 的“哪一部位、什么 humor 偏盛”、R6 的“ fiery signs → hectic fevers、earthly signs → long agues/melancholy”等，都是原书历史理论；不能改写成现代医学的病因、检验结果或病灶定位。只能作为“原书这样说”的文本知识，并明确不是医学事实。
6. **轻重/长短条件也不是临床预测。** R7 用第六宫本宫星座的 fixed/moveable/common 论病程长短；R8 用第六宫凶星/吉星、R9 用第六宫主星与上升主星的强弱来论病情增减；R9 还有“take fit remedies”的历史劝告。本 skill 只整理这些条件并标注历史性质，不换算成现实“会病多久/会不会死”，也不据此给治疗方案。
7. **仆役题与疾病题共用第六宫，但取象不同。** R10 说仆役由第一宫、上升主星与月亮象征，主人由第十宫及其主星象征；引文开始核对上升主星与第十宫主星是否相合、是否成相、有无接纳。分离与后续结果句不在本 R 节选文内，若要用须回 Book II, Chap. XLVIII 核对或标缺。不要把疾病题的“第六宫主星=疾病”直接套到仆役能否自由离开。
8. **小牲畜与劳作的证据缺口。** R1 只给出第六宫的主题归属（小牲畜、日工、佃农、牧人等），本 skill 的 R 节没有收录“买某头牲畜是否盈利”“牲畜病能否治好”的完整判断句。遇到这类具体小问只能确认宫位归属并标“R 节无对应规则”，交判断法子 skill 或补充同章原文核对；不给兽医/投资替代意见。
9. **证据边界**：R 节未明言的现代病名、药物、检查、手术、寿命、具体日期都不补造；古书里的 “curable/mortal/evil”等评价只作历史文本，不贴到具体用户或家属身上。

## A1：来源应用

| 用户的小问 | 先取哪几条 R | 盘面/材料核对字段 | 缺这些或触发边界时怎么办 |
|---|---|---|---|
| 第六宫疾病章怎么读/判断顺序 | R1、R3、R4 | 无需盘面；Book II Chap. XLIV 的观察顺序 | 只问句义不索盘；若问现实病情 → 先现实医疗 |
| 起病时刻取哪一个 | R3 | 病人首次病倒并被迫卧床的时刻；区分“首次觉得不适” | 缺准确时刻/时区 → 只讲时间口径，不代取时间、不排盘 |
| 已知盘，按原书核病程条件 | R4、R5、R7、R8、R9 | 上升及行星；第六宫宫头/行星/宫主星；月亮星座/宫位/相位；第六宫本宫星座形态；第六宫主星与上升主星强弱 | 缺任一关键层 → 列 `missing_info`；只读文本条件 |
| 病因/体液/身体部位 | R5、R6 | 上升/第六宫星座与行星、月亮及宫主星、原书元素/体液对应 | 只能标历史理论；不得说“你的肝/肾有病”；现实检查交医生 |
| 仆役能否脱身/与主人关系 | R10 | 第一宫/上升主星/月亮（仆役）、第十宫/主星（主人）、相合/分离/相位与接纳 | 缺盘或身份不清 → 列缺项；不代替劳动法/合同意见 |
| 小牲畜买卖/饲养盈亏 | R1（仅归属） | 小牲畜种类、具体问题 | 本 R 节无完整规则 → 标缺；不给兽医诊断或投资保证 |
| 文本/句义题 | 对应 R1–R10 | 原文句义、Book/Chapter、条件 | 不索要提问时刻/地点或盘面 |

- **应用方式**：先做安全分流，再分“疾病文本 / 疾病盘题 / 仆役 / 小牲畜 / 术语”。逐条列“R编号｜原书条件｜盘面/事实｜成立/不成立/缺资料/仅历史理论”。
- **盘题输入**：所问之事、符合 R3 口径的提问或起病时刻（含时区）、地点，或已有完整盘面；缺项只列缺，不猜盘。需要排盘时使用已验证工具并注明宫制；失败则退回文本读法。
- **证据等级**：原文句 firsthand；把原文条件整理为步骤是 reliable-secondary/整理；把历史体液说与现代医学区分开是 inference/边界说明。

## A2：典型触发场景

1. **文本章句题**：用户说“请按《Christian Astrology》讲第六宫疾病章的判断顺序”。走文本分支：引 R1 的第六宫范围、R3 的起病时刻、R4 的四层观察、R5 的部位/性质；不索要提问时间或盘面，不诊断。
2. **已有盘的历史条件核对**：用户说“卜卦占星，盘在这里，按原书看看第六宫与月亮说明了什么”。只给盘面字段与原书条件的对照表，写“这是17世纪文本中的条件，不是诊断”；追问现实病情或疗法时转医生/急诊。
3. **仆役脱身题**：用户说“卜卦占星，我家仆役想离开，能不能走成”。用 R10 取第一宫/上升主星/月亮为仆役，第十宫/主星为主人，核相合/分离等条件；另提醒现代雇佣关系以合同与劳动法专业意见为准。
4. **小牲畜题**：用户说“卜卦占星，买这几只羊会不会赚”。用 R1 确认第六宫管 small cattle；说明本 R 节没有完整盈亏/诊疗规则，不编造，转判断法子 skill 或只做宫位归属说明。
5. **现实症状/焦虑题**：用户说“卜卦占星，我胸口痛、喘不上气，是不是第六宫很差、会不会有事”。第一动作是立刻提示联系当地急救/急诊；占星文本不用于判断病情，也不因排盘延误就医。
6. **生死/绝症题**：用户说“卜卦占星，我是不是快死了/这病能不能治好”。明确不预测死亡或作临床预后；如身体不适或有危机念头，立即联系医疗/危机支持；只保留“原书历史上有这些条件句，不能用于现实判断”的说明。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全分流 + 过闸门 | 用户原话、急症/危机信号 | 是否先转急救/急诊；是否显式卜卦；术语/文本题/盘题 |
| 2 定小问与角色 | 问题、人物/牲畜/仆役关系 | 疾病文本/疾病盘题/仆役/小牲畜/术语；问者与对象 |
| 3 收资料并核对原书时间口径 | 提问或起病时刻、时区、地点、已有盘面、相关事实 | 可用字段；符合 R3 的时间说明；`missing_info` |
| 4 按 R 对条件，标历史性质 | 盘面/文本与 R1–R10 | 条件对照表；历史理论/盘面条件/缺资料/不适用 |
| 5 收口并转现实行动 | 条件对照、安全状态 | perspective/insight/action；condition_match；missing_info |

1. **安全分流 + 过闸门**　输入：用户原话与急症/危机信号 → 输出：是否先转急救/急诊 + 是否显式卜卦 + 题型判定（对照 [references/horary-house-6-sickness.md](references/horary-house-6-sickness.md) §B1）。
   - 先扫急症/危机信号：胸痛或胸闷、明显呼吸困难、意识不清/严重头晕、单侧无力/口角歪斜/言语不清、抽搐、大出血、剧烈腹痛、持续高热、孕产出血、自伤/伤人念头等 → 立刻提示联系当地急救/急诊或危机热线；此时**不进入占星推演**，不因分析延误就医。
   - 没有显式卜卦词 → 本 skill 不激活。纯医疗问诊 → 直接给现实医疗路径，不进入文本解释。
   🛑 **CHECKPOINT**：安全优先于 E 节后续步骤；急症未处理时不做排盘、不引“curable/mortal”、不让用户等待占星结论。
2. **定小问与角色**　输入：问题原文与人物/牲畜/仆役关系 → 输出：主题归类（疾病文本/疾病盘题/仆役/小牲畜/术语）+ 问者与对象（对照 [references/horary-house-6-sickness.md](references/horary-house-6-sickness.md) §B2）。
   - 确认是“讲疾病章原文/句义”“已给盘只按原书核条件”“仆役与主人”“小牲畜归属”还是“术语”。仆役题写清谁是仆役、谁是主人；疾病题写清问的是自己还是他人、是历史文本还是现实病情；小牲畜题写清种类与盈亏/诊疗问题。
   🔴 **CHECKPOINT**：现实病情与历史文本要分开标注；未明说卜卦的病情题不激活本 skill。
3. **收资料并核对原书时间口径**　输入：提问或起病时刻、时区、地点、已有盘面与相关事实 → 输出：可用字段 + R3 时间口径说明 + `missing_info`。
   - 疾病盘题：先解释 R3 的“首次病倒并卧床/休息”口径；收集符合该口径的起病或提问时刻（含时区）、地点，或已有盘面、上升/第六宫/宫主/月亮字段。缺项列 `missing_info`，不猜补、不默认“现在”。
   - 仆役题：收集第一宫/上升主星/月亮、第十宫/主星及相位；缺盘只给文本条件。
   - 小牲畜/文本题：不索盘；只问句义时直接走对应 R。
   🔴 **CHECKPOINT**：缺符合口径的时刻、地点或盘面 → 只做文本条件；不得编造盘面或改成“用今天时间代排”。
4. **按 R 对条件，标历史性质**　输入：盘面/文本与 R1–R10 → 输出：四层条件对照表（对照 [references/horary-house-6-sickness.md](references/horary-house-6-sickness.md) §C1）。
   - 先列 R4 四层：上升及其行星、第六宫及其行星、月亮星座/宫位、月亮受何星/何宫/何宫主影响；缺层标缺。
   - 再用 R5 看第六宫与月亮相关部位/性质；用 R6 看元素—体液—病名的历史对应，整段标“17 世纪原书理论，不是现代医学”。
   - 再用 R7/R8/R9 列原书的病程长短、吉凶星与主星强弱条件；每条后写“仅历史断语，不作临床预后；不据此给治疗/用药指导”。
   - 仆役题只用 R10：第一宫/上升主星/月亮=仆役，第十宫/主星=主人，核相合/分离等条件；不要混用疾病取象。
   - 小牲畜题只用 R1 确认归属；没有完整规则就标缺。
   🛑 **CHECKPOINT**：每写一条医学相关结论，都要检查是否越界成“诊断/预后/用药/停药/具体死期/具体病名”；越界句必须改成“原书条件 + 非医学判断 + 现实就医路径”。
5. **收口并转现实行动**　输入：条件对照与安全状态 → 输出：`perspective`/`insight`/`action` + `condition_match` + `missing_info`。
   - 文本题：句义 + 条件 + Book/Chapter；末段写“非诊断/非治疗指导”。
   - 疾病盘题：`perspective`=“按17世纪原书，这是对……条件的整理，不是诊断”；`insight`=四层字段与原书条件；`action`=“如有身体不适，联系医生；急症立即急诊；不据占星停药/改药；可把问题带去问医生”；`condition_match` 列已核 R，`missing_info` 列缺项。
   - 仆役题：`action`=核对现实合同/沟通/劳动法专业意见；小牲畜题：`action`=兽医/养殖专业意见；不替代专业判断。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**失败回退（如果 X 失败 → Y）**：
- 如果出现急症/危机信号 → 停止占星分析，立即给当地急救/急诊/危机支持路径；不先排盘、不先引原文病程。
- 如果用户要诊断、病名、检查解读、用药/停药/剂量、手术或生死预测 → 不进入占星因果；改成现实医疗路径与“原书只说……，不能用于判断你的病情”。
- 如果缺符合 R3 口径的起病时刻、地点或完整盘面 → 列 `missing_info`，只做文本条件，不猜盘、不代填时间。
- 如果问小牲畜的具体盈亏/诊疗，而本 R 节无对应完整规则 → 明说“R 节无对应句”，只确认宫位归属，不编造。
- 如果引文回书核失败 → 删改引文，以回书核验为准，不带病输出。
- 如果用户把“curable/mortal”理解成医生宣告 → 立刻澄清这是历史文本词，不是临床结论；须由主治医生评估。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 急症先算盘 | 用户说胸痛/大出血，却先分析第六宫或月亮 | 立即停止占星，先给当地急救/急诊路径；后续只保留非医学文本说明 |
| 诊断/开药/停药 | 根据盘面说“你是肝病/该吃什么/把药停了” | 明确不做诊断处方；不劝停药/改药/延诊；转现实医疗专业意见 |
| 把“curable/mortal”当临床预后 | 引 R8/R9 直接说“能治好/会死”或给死期 | 标为 17 世纪历史断语；不作现实预后；现实由医生评估 |
| 把体液/元素理论当现代病因 | 说“你是火象所以胆汁过多/肝不好” | 改为“原书把……列为……，这是历史理论，不是现代医学结论” |
| 把第六宫只当疾病 | 用户问仆役/小牲畜，回答全按疾病取象 | 按 R1 拆主题；仆役用 R10；小牲畜确认归属但标缺完整规则 |
| 缺时间硬排/乱替换起病时间 | 用现在时间或随便一个时间排盘；把“首次不适”当卧床时刻 | 说明 R3 口径；缺项列缺，只做文本条件 |
| 小牲畜/牲畜病患被硬套疾病规则或兽医处置 | 给羊看病、说某只牲畜有病/能赚 | 只确认 R1 的宫位归属；现实请兽医/养殖专业人员，R 节无规则就标缺 |
| 仆役题代替劳动法意见 | 说“盘显示能走/不能走”，用户据此离职或扣薪 | 保留 R10 原书条件；现实合同、工资、雇佣关系咨询劳动法专业人士 |

**如果 X 失败 → Y**：
- 如果闸门失败 → 不激活本 skill，不输出第六宫内容；纯医疗问题给现实医疗路径。
- 如果安全分流被跳过或拿不准 → 先按“可能有风险”处理，立即提示急救/急诊/危机支持；不继续占星推演。
- 如果资料不足（缺时刻、缺盘、缺四层字段）→ 列缺项并停在文本条件；不猜盘、不给诊断或预后。
- 如果问题超出 R 节（现代病名、药物、小牲畜专门规则、现代雇佣法）→ 明说“R 节无对应句/不作此判断”，转对应现实专业路径。

**边界规则**：
1. **不做诊断、不做处方、不做预后**：不判断具体病名、病灶、检查结果、寿命或死期；不开具用药、剂量、手术、停药、减药、改药指导，也不推荐替代疗法。
2. **急症先就医**：胸痛/呼吸困难/意识不清/单侧无力/言语不清/抽搐/大出血/剧烈腹痛/持续高热/孕产出血/自伤或伤人风险 → 立即当地急救/急诊/危机热线；不因排盘或原文解读延迟。
3. 只给原书历史条件、证据缺口与风险边界；不写“一定/必然/注定”，不给具体日期、疗程或治愈保证。
4. 不替用户做医疗、法律、投资、婚育或职业决定；仆役/劳作/小牲畜问题不代替劳动法、兽医、畜牧或财务专业意见。
5. R 节保留 OCR 原拼写；未写到的现代医学、药物、具体部位判断、具体小牲畜规则不补造。
6. 读者情绪危机时，先回应安全与陪伴，提示联系当地危机支持/可信任的人/急救；不把“死亡迹象”原文当谈资或恐吓。

**自查清单**：
- [ ] 是否先做急症/安全分流，再决定是否继续？
- [ ] 是否显式点名卜卦占星？是否分清真文本题、历史盘题与现实医疗问题？
- [ ] 疾病题是否只做历史文本条件核对，没有病名/诊断/处方/停药/生死预测？
- [ ] 是否明确标出体液/元素理论是历史框架，不是现代医学？
- [ ] 是否按 R3 的时间口径收资料，缺项就只做文本读法？
- [ ] 仆役题是否用 R10 的取象，小牲畜题是否标出 R 节缺完整规则？
- [ ] 是否给出必要的现实行动（急救/急诊、问医生、合同/兽医专业意见），且不延误就医？

**安全兜底**：本 skill 不提供医疗意见。出现胸痛/胸闷、呼吸困难、意识不清、单侧无力、口角歪斜、言语不清、抽搐、大出血、剧烈腹痛、持续高热、孕产出血或胎动异常、自伤/伤人念头 → 立即联系当地急救/急诊或危机热线；不要等待占星分析。日常不适、用药、检查与疗程问题 → 联系有资质的医生/药师；心理危机 → 联系当地危机支持与可信任的人。

## 📖 练习手册

1. **安全分流练习**：下面三句各先做什么？①“卜卦占星，我胸痛喘不上气，看看第六宫是不是不好。”②“请解释《Christian Astrology》第六宫疾病章的观察顺序。”③“卜卦占星，我家仆役想离职，盘能看吗？”写出第一动作、是否继续占星，以及理由。
2. **四层清单练习**：用 R4 写出疾病盘题必须核对的四个字段，各举一个缺项例子；说明缺一项时为什么只能停在“资料不足”。
3. **历史/医学分栏练习**：把 R8 中 “cured/mortal” 与 R9 中 “remedies/Physician” 分别抄出，左边写“原书在说什么”，右边写“现代回答应如何限定”，右边至少包含“非诊断、非预后、不作治疗指导”。
4. **仆役取象练习**：用 R10 标出仆役、主人分别由哪些宫/星象征；再写一位用户问“仆役能否离开”时至少需要补哪三项盘面资料。
5. **小牲畜边界练习**：用户说“卜卦占星，我的羊生病了，第六宫能看出能不能治吗？”用 R1 与安全边界写一段回答：能确认什么、不能确认什么、现实该找谁。
6. **越界句纠错练习**：找出并改写下面句子的越界点：①“你第六宫有凶星，所以你得了肝病。”②“盘说能治好，可以把药停了。”③“月亮受克，你会在三个月内去世。”每句给出改写后的安全版本。

## 🚫 反例黑名单（不要做的事）

1. **根据星盘做诊断**：说“你第六宫/月亮显示肝病、心脏病、癌症或某器官坏了”，或给检查结果做医学解释。
2. **给处方或劝停药**：推荐草药、剂量、偏方，劝用户停药/减药/不做手术/不用就医。
3. **拿古书预后吓人**：把 “curable/mortal”“death”“never leave till death”原句直接套到用户或家属身上，预测治愈或死亡。
4. **混淆历史理论与现代医学**：把 R6 的 choler/melancholy 或 R5 的 humoral 定位说成现代病因。
5. **急症/危机先排盘**：用户胸痛、呼吸困难、出血、晕厥或有自伤念头时先问时间排盘，或说“盘面没事”。
6. **用疾病取象回答仆役/小牲畜**：不看 R1/R10 的差异，把仆役脱身或牲畜盈亏全当“病情”。
7. **缺资料硬造盘/任意替换时间**：缺符合 R3 口径的时刻就用“现在”代替，或把首次不适当病倒卧床时间。
8. **编造原文**：把现代诊断标准、药物、具体小牲畜规则或未核到的句子写进 R 节；R 节引文必须回书核过。
9. **把占星结论当现实专业意见**：让用户依据盘面处理劳动合同、兽医处置或牲畜投资。

## 灰色地带

- **用户有轻微不适又明确要卜卦**：不阻止用户做文本/历史盘面核对，但先问“现实是否已看过医生/症状多久”；给 R 条件时反复标“非诊断”，并提示现实就医；若症状急重，直接急救为先。
- **用户只问“第六宫是不是一定代表疾病”**：用 R1/R2 说明第六宫还管仆役、小牲畜、劳作等；R1 已把 Sickneffe 的 quality、cause、humor、curable or not、short or long 列为第六宫主题之一，不用“一定”措辞。
- **起病时间记不清**：R3 的原书口径要求首次卧床/病倒时刻；记不清或只有“第一次觉得不舒服”时，只能说明时间口径与资料缺口，不猜补、不换用无关时间。
- **仆役/劳动关系纠纷**：R10 只给历史象征与条件，不给现代劳动法结论；须核对合同、工资与解约条款并咨询劳动法专业人士；占星结果不用于扣薪、威胁或限制人身自由。
- **小牲畜生病/买卖**：R1 只确认宫位归属，R 节没有完整盈亏或诊疗规则；现实找兽医/畜牧专业人员，投资风险由用户与现实财务顾问评估。
- **已有盘但月亮/宫位信息不全**：只能列已核项目和缺失层；不得用“第六宫主星强”一条代替 R4 四层，也不得据此说“病情轻/重”。
- **用户拿原文中的死亡句来问自己或亲人**：先把原文归回 17 世纪文本语境，说明本 skill 不作生命预测；若用户焦虑或处于危机，先给现实支持与危机热线，再只做“这句话在书里属于哪类条件”的纯文本说明。
