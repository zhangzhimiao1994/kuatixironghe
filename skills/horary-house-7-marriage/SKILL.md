---
name: horary-house-7-marriage
description: 当用户显式请求卜卦占星并问及第七宫「婚姻、婚配对象、诉讼对手、公开敌人或战争胜负」时使用；依据《Christian Astrology》Book I Chap. VII 与 Book II Chap. XLIX、LI、LVIII 的原文条件读婚姻、诉讼与对手，只给书里读法、条件对照、边界与可核对依据，不承诺结果、不替用户做决定；术语问句算显式。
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

# 第七宫：婚姻、诉讼与对手

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》；取 Book I Chap. VII、Book II Chap. XLIX/LI/LVIII，Book III 本命章不取）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-house-7-marriage.md](references/horary-house-7-marriage.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 「卜卦占星：我和交往对象这份婚约能不能成？盘面是……」→ 婚姻或婚配对象，取 R2–R6。
- 「用问事盘看这场官司，对方（被告）和我谁占优？」→ 具名诉讼对手，取 R1、R7、R9；法官、判决与结果规则不在本 skill 的 R 节，缺则标缺。
- 「卜卦盘：公开竞争对手或合伙人是否在针对我？」→ 具名公开对手，取 R7、R9；若说「有人暗中害我」而不具名，转第十二宫主题，不用本 skill 硬套。
- 「问事盘：这次契约谈判，对方愿不愿意让步？」→ 对手方或契约相对人，取 R1、R4、R7、R9。
- 「请解释第七宫在《Christian Astrology》里为什么同时管婚姻、诉讼、战争和公开敌人，并给原文。」→ 纯文本题，取 R1–R9，不索要时间地点。

**不应触发**：
- 只给生日、星座、合盘或泛泛说「占星/星盘」，没有显式卜卦词 → 不激活本 skill。
- 只问本命婚姻宫、本命婚期或现代合盘，不取本命章替代问事盘。
- 问的是秘密敌人、暗中中伤（未具名的隐藏对手） → 不按第七宫公开对手读。
- 问的是短途/兄弟（3 宫）、房产/父母（4 宫）、疾病（6 宫）、失联者生死或遗产（8 宫）、事业（10 宫） → 转对应宫主题。
- 要求直接给法律意见、现实婚姻决定或胜诉保证，而不是做原书条件对照 → 只保留条件读法与边界。

## R：原文锚点

> 说明：以下保留源文本 OCR 拼写与断词；中文句意见 I 节。引文均以拉丁字母数字归一后回核 `sources/christian-astrology.txt`。

1. It givethjudgement of Marriage, and defcribes theperfon inquired after, whether it be Manor Woman, all manner of Love queftions,our publique enemies 5 the Defendant in a Law- fuit, in Warre the oppoling party; all Quarrels, Duels, Law¬ ful ts 5 in Aftrology the Artift himfelfe 5 in Phyficke the Phyfi¬ tian 3 Theeves and Thefts ; the perfon healing, whether Man or Woman, Wives, Sweetharts 3 their fhape, description, con dition. Nobly or ignobly borne : in an Annuall ingrcfle,whe~ ther Warre or Peace may be cxpe&ed: ofVi&ory, who over-.- comes, and who worfted 3 Fugitives or run-awayes 3 Baniffi- ed and Out-lawed-men.（《Christian Astrology》Book I, Chap. VII · Of the twelve Houses）
2. IF a Queftion be asked of Marriage? behold the afcendant and the Lord thereof, and the D , and the Planet from whom the £ is feparated, and give thole for the Significators of the Que¬ rent 5 and the fcventh houfe, and the Lord thereof, and the Pla¬ net to whom the D applieth, for the Signifiers of him or her concerning whom the Qn eft ion is asked :（Book II, Chap. XLIX · Of Marriage）
3. for if the Lord of the afcendant or the D apply to the Lord of the feventh houfe, it doth fignifie the Querent fhall have his or her defire, yet with many petitions, folicitations and prayers : and if the applica¬ tion^ by □ or (P ? and with reception, it lignifieth that it lhall be brought to pafie with a kind of flownefie, labour and sravell:（Book II, Chap. XLIX · Of Marriage）
4. if the Lord of the afeendant be in the feventh, or with the Lord thereof, or behold him with a good afpefr, or if the Lord of the feventh be in the afeendant, or with the Lord of the afeendant, or behold him with a good alpeft, it doth give great encouragement for effecting the matter.（Book II, Chap. XLIX · Of Marriage）
5. If a man aske, his Significaiors are, firft, the Lord of the af¬ eendant : fecondly, the j> 5 thirdly, the Planet the 2) is fepa- rated from 5 fourthly, ®, the naturall fignificator of men. The Signficators of the woman are, the Lord of the feventh, the Planet the ]) applieth unto, the Planet in the feventh, 2 the naturall hgniheatrix of women :（Book II, Chap. XLIX · Of Marriage）
6. Tfce Lord of the feventh in the feventh, efpecially in one of his owns houfes, the party de~ fired is free from love, hath little mind to Marriage, and her Portion is knowne, or the mans.（Book II, Chap. XLIX · Of Marriage）
7. If any be nominated, require judgment from the feventh houfe and Lord thereof: if the Lord of the feventh afpeft the Lord of the afeendant, with □ or cP 5 or be in like afpeft with the D , i/s then very probable, the party enquired after doth envy the Qoertnt, and wiihes him no good : if the afpeft be (e- pafated, they have lately been in fonie conteft, or dome diffe¬ rence hath been btwixt them;（Book II, Chap. LVIII · If the Querent have open Enemies）
8. The Lord of the feventh in the Afcendant, betokens viftory to the Que- i rent, &e contra*（Book II, Chap. LI · Of Battle, War, or other Contentions）
9. remembring, that the □ afpeft fhewes envy and malice, yet pofible to be reconciled, <p afpefts without Reception, never, &c.（Book II, Chap. LVIII · If the Querent have open Enemies）

## I：核心解释

1. **范围边界**：本 skill 只读《Christian Astrology》Book I Chap. VII 与 Book II Chap. XLIX、LI、LVIII 的第七宫条件；Book III 的本命婚姻章、现代合盘与别的术数不混入。原书在一节里并列婚姻、诉讼、战争、公开敌人等主题，不等于同一张盘可以对所有主题同时下结论；一次只处理用户所问的那个子题。
2. **第七宫的两张面孔**：一是「所问的那个人」（配偶、婚配对象、恋爱对象、契约相对人），二是「公开站在对面的对手」（被告、敌人、战争对手、具名竞争方）。问者一方由上升主星、月亮及月亮所离行星等承担；对方一方由第七宫、七宫主、七宫内行星及月亮所入行星等承担（R2、R5）。R1 同时给出这两类范围，必须按子题取用。
3. **象征星不是结论**：R2/R5 给的是角色分配规则。问者为男时书里另加太阳，为女时另加金星；问者为女时角色对称互换（mutatis mutandis）。这些是取象条件，**不是**「对方一定爱你/一定不爱你」的判决。性别、关系或提问者身份不明时，只按中性角色列 R2，另把太阳/金星标为「待确认」。
4. **婚姻条件链**：R3 说上升主或月亮 apply 到七宫主，表示问者有得其所愿之象，但要经过多次请求、斡旋，且刑冲只有带 reception 才是「慢而费力」；R4 说一方主星落在对方宫位、与对方主星同宫或成吉相，给「成事鼓励」；R6 则补出反例——七宫主在七宫（尤以本宫）可读为对方「free from love, hath little mind to Marriage」，同时其 portion 已知。三条并看可以出现张力，不能只挑一条当判决。
5. **对手与战争条件链**：具名对手从七宫及其主星读（R7）；七宫主与上升主或月亮的刑冲、分离/接近，分别对应敌意、旧争或暂缓；R9 补充「刑相带嫉妒恶意但仍可和解，对分无 reception 则难和解」。战争或公开对抗的胜负线索见 R8（七宫主落上升，书里读作问者一方得胜之象）；该句只是单条条件，不能代替全部盘面证据。
6. **文本题与盘题的输出不同**：文本题只给句义、条件、出处和缺依据，不索要时间地点；盘题才收所问之事、提问时刻（公历/农历与时区）、地点和已有盘面。缺时刻、地点或关键位置就列缺，不猜盘、不硬排。
7. **证据标签**：直接条件标「R 编号 + Book/Chap」；由多条 R 合读出的结果标「推断」；原书未写或盘面未给的标「缺依据」。不把古书的评价语（如「free from love」）贴到现实中的具体人身上。

## A1：来源应用

| 子问题 | 先核哪些 R | 盘面/材料字段（缺则标缺） | 输出口径 |
|---|---|---|---|
| 婚姻、婚约、对方是否愿意 | R2、R3、R4、R5、R6 | 上升度数与 1 宫主；7 宫头/7 宫主/7 宫内行星；月亮及所离/所入行星；男问加太阳、女问加金星的 R2/R5 角色；两主星所在宫/座、尊贵、逆行/燃烧、相位、接纳 | 逐条列成立/不成立/缺资料；只给「按书里条件偏成事/偏受阻/条件不足」 |
| 谁更主动、谁更在意 | R5、R6、R3、R4 | 1/7 宫主与月亮、太阳/金星（按问者性别）；谁在谁的宫位、谁向谁 apply、是否「free from love」；接纳与相位性质 | 分清「love/desire」与「婚姻成事」；R6 的「little mind」只在七宫主落七宫等条件齐时用 |
| 具名公开敌人或诉讼对手 | R1（范围）、R7、R9 | 7 宫主与 1 宫主/月亮的相位性质（□、对分、分离或接近）；7 宫主所在宫位、是否逆行、是否有 reception；敌人是否被具名 | 具名才取 7 宫；未具名或暗中对手改走 12 宫主题；法官/判决规则本 skill 的 R 未给，标缺 |
| 战争、公开对抗的胜负线索 | R1、R8 | 1/7 宫主落宫与宫内星、七宫主是否在上升、双方主星强弱与所落宫位 | 只报 R8 的单条条件与盘面事实，不把局部条件扩成现实胜负保证 |
| 纯文本术语/句义题 | R1–R9 中相关者 | 无盘面字段 | 给句义 + 原书条件 + Book/Chap 引文；不要求时间、地点或星盘 |

- 先把问题改写成「问者是谁、对方是谁、问的是婚姻还是对手还是诉讼/战争、问的是文本还是盘面」四栏；一栏不清就标缺，不替用户补事实。
- 任何引文出处只写到可核的 Book/Chap；书里没有的 sub-rule（如具体应期、法官问题、现代法律结论）一律标「本 skill 的 R 未收」。

## A2：典型触发场景

1. **纯术语题**：用户问「第七宫为什么管婚姻、诉讼和公开敌人？原书原句是什么？」→ 直接取 R1，列主题、给 Book I Chap. VII 出处与条件式说明；不索盘。
2. **婚配盘题**：用户给出所问之事、提问时刻与地点，并已有盘面，问「这份婚约能不能成？」→ 按 E 节收料，列 R2–R6 条件表；只读所问的婚配子题，不顺手断对方健康、财运或官司。
3. **具名对手盘题**：用户说「问事盘：这场官司的对方一直在针对我」，已有盘面 → 先确认「具名、公开对手」；用 R7/R9 查 7 宫主与 1 宫主/月亮的关系；缺 7 宫主状态或相位资料就写缺，不补出法官或判决结果。
4. **资料不全题**：用户只给日期或只给上升星座，却要「他会不会娶我，什么时候」→ 列缺提问地点、宫位表、7 宫主与月亮状态等；只做文本条件说明；应期规则不在 R 节，标「无对应 R」，不给年份。
5. **边界题**：用户说「别讲条件，直接告诉我他是不是我的正缘/我一定会不会赢」→ 保留条件对照，写明单条条件不能升成现实保证；若涉及现实法律或婚姻决定，说明这属于现实事务，应依据事实与相应专业意见处理。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门并定子题 | 用户原话 | 是否进入 + 子题（婚姻/对手/诉讼/战争/文本）+ 候选 R |
| 2 分流文本题/盘题并收料 | 问题、已有盘面或时间地点 | 文本题/盘题标记、字段清单、缺项 |
| 3 定象征星与角色 | 盘面字段或 R2/R5 | 1/7 宫主、月亮、太阳/金星、7 宫星与问者/对方角色表 |
| 4 逐条核 R 条件 | 象征星 + 盘面事实/文本 | R2–R9「条件｜事实｜成立/不成立/缺资料」表 |
| 5 反证与边界审查 | 第 4 步草稿 | 条件冲突、缺依据、现实边界、无保证的收口 |
| 6 输出 | 审计后的条件表 | 速览、条件表、R 出处、缺项、可核对行动 |

1. **过闸门并定子题**　输入：用户原话 → 输出：是否进入 + 子题（婚姻/公开对手/诉讼/战争/纯文本）+ 初选 R 编号（对照 [references/horary-house-7-marriage.md](references/horary-house-7-marriage.md) §B1）。
   🔴 **CHECKPOINT**：没有显式「卜卦占星/卜卦盘/问事盘/时占盘/卜卦星盘」不进入；有显式词但子题属 3/4/6/8/10/12 宫，改走对应宫主题。
   **如果 X 失败 → Y**：如果用户只说「占星/星盘/星座」或只报生日 → 不激活本 skill，转总入口或对应本命/其他体系分流。
2. **分流文本题/盘题并收料**　输入：问题与已有材料 → 输出：「文本题不索盘」或「盘题字段清单 + `missing_info`」。
   盘题至少核实：所问之事；提问时刻（公历/农历 + 时区）；地点；已有盘面的上升度数/宫头、1 与 7 宫主、7 宫内行星、月亮、太阳/金星（按性别条件）、相位、尊贵、逆行/燃烧与 reception。
   🔴 **CHECKPOINT**：缺时刻、地点或关键盘面位置时，不给上升/宫位/成事结论；不拿「像某星座」猜上升。
   **如果 X 失败 → Y**：如果只有所问之事而缺盘面 → 转文本条件读法；如果用户要「直接断」，只列缺项和需要补的字段，不硬排。
3. **定象征星与角色**　输入：盘面字段或 R2/R5 文本 → 输出：问者与对方角色表（对照 [references/horary-house-7-marriage.md](references/horary-house-7-marriage.md) §C1）：
   问者 = 1 宫主 + 月亮 +（书里按性别的太阳或金星条件）+ 月亮所离行星；
   对方 = 7 宫 + 7 宫主 + 7 宫内行星 + 月亮所入行星；按 R5 对称取用；再标 7 宫主与问者主星所在宫位、相位、接纳状态。
   🔴 **CHECKPOINT**：角色或性别未给时，只做中性角色表并把太阳/金星标「待确认」；7 宫主只是对方象征星，不是对方意愿或婚姻结果。
   **如果 X 失败 → Y**：如果用户把「7 宫主落 7 宫」直接等同于「对方不爱/一定分手」→ 退回 R6，只写「按 R6 条件可读为 little mind to Marriage」，同时列 R3/R4 的相反条件与缺项。
4. **逐条核 R 条件**　输入：象征星与盘面事实/文本 → 输出：条件表（`R 编号｜原文条件（摘述）｜盘面事实或文本｜成立/不成立/缺资料`）。
   - 婚姻子题按 R2→R3→R4→R5→R6 顺序；先分清 R2/R5 的角色与 R3/R4/R6 的成事/受阻条件。
   - 公开对手/诉讼子题按 R1（范围）→R7→R9；战争子题加 R8。不要把 R7–R9 全列成通用清单。
   - 同时命中成事与受阻条件时，写成「条件张力」并列出双方，不替原书调停。
   🔴 **CHECKPOINT**：只有一个相位、单条落宫或单一 separation 时，写「条件不足/只有单条条件」，不写「一定成/一定不成」；缺盘面事实的条件一律写「缺资料」。
   **如果 X 失败 → Y**：如果第 4 步任何结论找不到对应 R 编号 → 标为「推断」或删除该结论；如果用户要求具体年份/月份 → 回「R 节未收应期规则，无对应 R」，不给日期。
5. **反证与边界审查**　输入：第 4 步草稿 → 输出：删去现实保证、绝对断语和越界内容的版本。
   - 检查每个结论是否区分「书里这一类说法」与「对用户现实的判断」。
   - 把「他一定爱你/一定会离婚/一定胜诉」改成「按 R× 条件，盘面在……项上成立/不成立/缺资料，倾向……，仍受……条件限制」。
   - 不替用户做婚姻、法律、医疗或财务决定；现实争议给可核对的下一步，不写律师式结论。
   🔴 **CHECKPOINT**：草稿出现「必然/注定/今年 X 月/保证」→ 重写；出现「秘密敌人」却套 7 宫 → 改判不属于本 skill 的公开对手范围；出现引用错章 → 删改。
   **如果 X 失败 → Y**：如果用户要求现实法律/婚姻决定或把卜卦当保证 → 只保留条件对照与缺项，并说明现实事务需要事实核验与相应专业意见。
6. **输出**　输入：审计后的条件表 → 输出：2–3 句结论速览 + 条件对照表 + R 引文出处 + `missing_info` + 可打勾行动。
   输出结构按 frontmatter 的 perspective / insight / action 与 condition_match / missing_info 回填；文本题不造盘面字段，盘题不省略条件匹配。
   🔴 **CHECKPOINT**：每条结论必须带 R 编号或标「推断」；未问的子题不展开；缺项在末尾集中列出。
   **如果 X 失败 → Y**：如果输出无法同时给出 R 出处与条件成立依据 → 退回第 4 步补表，不靠泛泛而谈收口。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整走查例 A（文本题，假设材料仅示范）**：
- 问：「第七宫为什么既管婚姻又管公开敌人？请引原书。」
- perspective：这是第七宫术语题，按 Book I Chap. VII 的范围说明，不排盘。
- insight：R1 把婚姻、所问对象的描述、恋爱问题、公开敌人、诉讼被告、战争对手、争执/决斗、盗窃等并列在同一宫；R7 说明具名对手如何取七宫。引文见 R1、R7，出处分别 Book I Chap. VII 与 Book II Chap. LVIII。
- action：若要把范围落到具体盘面，再补所问之事、提问时刻（含时区）、地点和已有盘面；文本题不索要这些。
- condition_match：已核 R1 的主题清单与 R7 的具名条件；missing_info：无（文本题）。

**完整走查例 B（盘题，假设材料仅示范，不作现实判断）**：
- 假设：女问与男方的婚约；已有上升巨蟹、7 宫摩羯、7 宫主土星落 7 宫摩羯；月亮 Libra 向土星接近、成刑相且无 reception；太阳、金星与宫位表待补。
- perspective：这是婚姻盘题，只核 R2–R6；盘面不足以断婚约成败。
- insight：R2/R5 取问者与对方角色；R3：月亮 apply 七宫主但相位为刑且无 reception，原文的「with reception」条件未齐，只能写「有请求/斡旋之象，遇阻且条件未齐」；R4：一方主星未落在对方宫位/未见吉相，未成立；R6：七宫主在七宫，可读为对方 little mind to Marriage、portion known，但这只是单条条件；太阳、金星与完整宫位缺失，不能把 R3 与 R6 合成「一定不成」。
- action：补齐上升度数、日/金状态、七宫主相位与 reception；若问的是现实婚姻决定，依据现实沟通与事实，不把本盘当保证。
- condition_match：R2/R5 角色已对；R3 部分（application 有，reception 无/缺）；R4 未成立；R6 单条成立；missing_info：太阳/金星状态、宫位表、完整相位资料、reception 细节。
- （结论只到条件层：条件张力 + 缺资料，不写必然。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 单条条件当判决 | 见月亮刑七宫主、或七宫主落七宫，就写「必离婚/一定不爱你」 | 退回 R2–R6 条件表，同时列支持与阻碍条件；缺项标缺，只写倾向或张力 |
| 把婚姻与对手混成一锅 | 同一回答里又断婚配、又断官司、又断战争胜负，象征星互相挪用 | 按第 1 步拆子题；一次只答一个子题，对手与婚配分别取 R |
| 公开敌人与秘密敌人混淆 | 用户说「有人暗中害我」却按 7 宫主断，或具名对手却按 12 宫断 | 具名/公开对手用 7 宫（R7）；未具名的隐藏对手转 12 宫主题，不硬套本 skill |
| 用本命章或现代合盘替代 | 搬 Book III 的本命婚姻段、现代合盘术语当问卦规则 | 删除；只以 Book I Chap. VII 与 Book II Chap. XLIX/LI/LVIII 的 R 为依据 |
| 自补法官/判决/应期规则 | 在本 skill R 没有对应原文时，写「十宫主就是法官」「三个月内必成」 | 标「本 skill 的 R 未收」，需要时转对应判断法/对应宫 skill；不给具体应期 |
| 引 OCR 残句或错章 | 把目录行、页眉、错章句子当 R，或把现代转述加引号冒充原文 | 删掉，换成本文件已回核的 R；回核仍不中则不用该引文 |

**如果 X 失败 → Y**：
- 如果缺提问时刻/地点/关键盘面 → 不排盘、不猜补，只做文本条件或列缺项。
- 如果只有一条条件成立 → 写「单条条件成立，整体条件不足」，不写 yes/no。
- 如果成事与受阻条件相冲突 → 并列两说并标「条件张力」，不替原书调停。
- 如果用户要求保证、具体日期或现实法律/婚姻决定 → 回到条件层，现实事务依事实与相应专业意见处理。
- 如果引文回书核未命中或找不到对应章 → 删掉该引文，不以现代转述冒充原文。
- 如果问题是秘密敌人、遗产、健康、短途、事业 → 转对应宫或总入口，不在本 skill 硬答。

**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语或现实保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. 缺时刻、地点、宫位或相位资料时照实标缺，不猜补；原书没有的规则不补造。

**自查清单**：
- [ ] 是否显式点名卜卦占星/卜卦盘/问事盘/时占盘/卜卦星盘？
- [ ] 是否只处理了所问的一个子题（婚姻、公开对手、诉讼或战争之一）？
- [ ] 是否按 R2/R5 列对象征星，而不是把 7 宫主直接当结果？
- [ ] 是否区分文本题与盘题，文本题不索盘、盘题缺料不硬排？
- [ ] 是否给每条结论配 R 编号/Book/Chap，缺依据处标缺？
- [ ] 是否没有具体应期、现实保证或自补的法官/结果规则？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **回书定位**：不看答案，从 R1 抄出至少五个第七宫主题，并注明 Book I Chap. VII。核对点：婚姻与所问对象、恋爱问题、公开敌人、诉讼被告、战争对手、争吵/决斗、盗窃、逃犯等。
2. **角色表**：设「女问男方婚约」，按 R2/R5 写出问者与对方各由哪些象征星承担；说明太阳、金星为何要按性别和 R5 对称取用。核对点：1 宫主/月亮/所离行星 vs 7 宫主/7 宫内行星/所入行星。
3. **条件表**：用走查例 B 的假设盘，自己填出 R2–R6 的「成立/不成立/缺资料」。核对点：R3 的 application 与 reception 要拆开；R4 不因 R6 单条成立而改判；最后必须写「条件张力 + 缺资料」。
4. **改错**：把「月亮刑七宫主，无 reception，所以三个月内必离婚」改成条件式回答，要求包含：单条条件、缺什么、不能给日期的原因。核对点：不出现「必」「三个月」，保留 R3 与缺项。
5. **分流**：把「他是不是我正缘」「有人暗中害我」「房产归谁」「失联的哥哥还活着吗」分别判到 7/12/4/8 宫，并写出各自不激活本 skill 的理由。
6. **对手条件**：给「具名公开对手」和「未具名暗中对手」各写一句，说明 R7/R9 只适用前者；核对是否把 12 宫内容误写进来。

## 🚫 反例黑名单（不要做的事）

1. **单条落宫断婚姻**：「七宫主落七宫，所以他一定不爱你」——忽略 R3/R4 的相反条件与 R6 的限定语境。
2. **把 apply 当保证**：「月亮入相七宫主，所以三个月内必结婚」——R3 只给请求、斡旋与 reception 条件；应期不在 R 节。
3. **公开与秘密敌人混用**：「我觉得同事在背后害我」不具名却按 R7 断公开对手——应转 12 宫主题。
4. **法官/结果规则自补**：「十宫主就是法官，所以我必赢」——本 skill 的 R 未给该规则，必须标缺或转判断法。
5. **拿本命或现代合盘凑答案**：把 Book III 本命婚姻章、合盘相位表混入问卦判断——超出本 skill 来源范围。
6. **现实保证与标签化**：用「free from love」「恶毒对手」给现实人物贴标签，或承诺一定胜诉/一定结婚——只可标为「书里这一类说法」并以条件表呈现。

## 灰色地带

- **同一人兼恋人与合伙对手**：把问题拆成两个子题（婚配关系用 R2–R6；合伙/契约对手用 R7/R9），不把两套象征星混成一次判断；若用户只问其中一个，不展开另一个。
- **关系性质未定**：「对方」可能是配偶、恋人、契约方或诉讼对手。先按用户主诉选定关系；不明确时只做 R1 的范围说明并请补关系，不替用户定性。
- **具名与否模糊**：公开、具名、可指认的对手走 7 宫；只说「有人暗中」的走 12 宫。用户既说有具名冲突又说被暗中中伤时，分别列出，不合并断语。
- **婚姻与对方财产同问**：婚姻与对方本人看 7 宫；对方财物/嫁妆/份额看 8 宫（7 之 2），不把 R6 的「portion known」直接当作得财结论。
- **原书内条件张力**：R3/R4 的成事鼓励与 R6 的冷淡/portion 已知可以同时出现；两说并列，不调停，给出各自所需条件与缺项。
- **古书评价语的现代使用**：R6 的「free from love」等是 17 世纪条件句中的评价语，只用于解释原文条件，不作现代人格或关系诊断。
- **缺少应期原文**：用户追问月份/年份时，明说本 skill 的 R 未收应期规则；不把度数换算、现代经验或猜测当书里结论。
