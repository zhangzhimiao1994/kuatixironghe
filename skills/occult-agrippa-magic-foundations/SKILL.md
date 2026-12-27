---
name: occult-agrippa-magic-foundations
description: 当用户显式点名 Agrippa/阿格里帕/《Three Books of Occult Philosophy》/西方秘学，并问及魔法的定义、自然魔法／天体魔法／仪式魔法的分科、魔法师资格或《三书》三界基础时使用；依 Book I, ch. I–II 原句说明其历史含义、结构与限度，只做文本解读，不承诺效果，不替用户做现实决定。
input_schema:
  required: [user_message]
  optional: [question, topic_focus, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·魔法的定义、资格与基础

**来源**：`sources/agrippa-three-books.txt`（《Three Books of Occult Philosophy》，1651 年英文 OCR 本）｜证据等级：firsthand（原书原话，保留 OCR 形态）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-magic-foundations.md](references/occult-agrippa-magic-foundations.md)
**本页范围**：Book I, ch. I「How Magicians Collect vertues from the three-fold World…」与 ch. II「What Magick is, what are the Parts thereof, and how the Professors thereof must be qualified」的开篇定义、三界—三书结构、三科资格与作者自限。本页不展开具体仪式、灵体、方阵或择时；那些交给相应分题 skill。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Agrippa、阿格里帕、Three Books of Occult Philosophy、占星魔法、行星护符、魔法方阵」之一时进入；泛化词（魔法、神秘学、哲学、宗教、仪式）单独出现不算。闸门没过整行不显示。

**应该触发**：
- 用户问「Agrippa 的 Magick 是什么」「自然魔法／天体魔法／仪式魔法如何分」「三书各讲什么」。
- 用户问「学 Agrippa 的魔法要具备什么资格」「为何要懂自然哲学、数学、神学」「他的定义是科学还是宗教」。
- 用户引用 Book I, ch. I–II 的句子，要求核定义、三界来源、三科统一、作者对教会的自我限定。
- 用户把「Magick」误解为舞台魔术、现代科技或单纯法术条目，要求按原书文本辨明。

**不应触发**：
- 只问现代舞台魔术、魔术教学、奇幻作品设定、哈利·波特魔法体系。
- 只问「魔法是否存在」「现代科学怎么看魔法」而没有点名 Agrippa／Three Books／西方秘学。
- 只问具体仪式步骤、某颗行星护符、择时、方阵、灵名或宗教崇拜；这些交对应分题 skill。
- 要求给个人做能力诊断、收徒资格判定、改运或施法承诺。

**边界样本**：
- 「阿格里帕说的 Magick 是什么？是舞台魔术吗？」→ 触发：取 R3–R5，说明定义对象是 natural philosophy 的「Magick」，非现代娱乐魔术。
- 「自然魔法、天体魔法、仪式魔法怎么分？」→ 触发：取 R1–R2、R6–R7、R9。
- 「《三书》里怎么招灵？」→ 不触发本页主问：引导到 occult-agrippa-spirits 或 rites，不把基础定义当操作教程。
- 「只会星座、不懂神学，能学 Agrippa 的魔法吗？」→ 触发：取 R8–R10，只说原文资格条件，不对个人能力下评语。

## R：原文锚点

1. "a three-fold World, Ele. mentary, Celeftiall, and Intellectual"（《Three Books of Occult Philosophy》·Book I, Chapter I）
2. "Whereof the firft contains natu-rall Magick, the fecond Celeftiall, and the third Ceremoniall."（《Three Books of Occult Philosophy》·Book I, Chapter I）
3. "faculty of wonderfull vertue, full of moft high myfteries, containing the moft profound Con- templation of moft fecrec things, together with the nature, power, quality, fubftance, and vertues thereof"（《Three Books of Occult Philosophy》·Book I, Chapter II）
4. "knowledge of whole nature , and it doth inftru& us concern- ing the differing, and agreement of things amongft themfelves, whence it produceth its wonderfull effects, by uniting the ver- tues of things through the application of them one to the o- ther, and to their inferior futable fubje£ts, joyning and knit- ting them together throughly by the powers, and vertues of the fuperior Bodies."（《Three Books of Occult Philosophy》·Book I, Chapter II）
5. "This isthe moft perfect,and chief Science, that facred,and füblimer kind of Phylofophy, and laftly the moft abfolute perfe&ion of all moft excellent Philofophy."（《Three Books of Occult Philosophy》·Book I, Chapter II）
6. "Magick comprehends, unites, and à&uates"（《Three Books of Occult Philosophy》·Book I, Chapter II）
7. "they feck after the vertues of the Elementary world, through the help of Phyfick, and Na-turall Philofophy in the various mixtions of Naturall things, then of the Celeftiall world in che Rayes, and influences there-of, according to the rules of Aftrologers, and the doctrines of Mathematicians, joyning the Celeftiall vertues to the former : Moreover, they ratifie and confirm all thefe with the powers of divers Intelligencies, through thefacred Ceremonies of Reli-gions."（《Three Books of Occult Philosophy》·Book I, Chapter II）
8. "Whofoever therefore is defirous to ftudy in this Faculty, if he be not skilled in natural! Philofophy, wherein are difcovered the qualities of things, and in which are found the cccult pro- perties of every Being, and if he be not skilfull in the Mathe-maticks, and in the Afpects, and Figures of the Stars, upon which depends the fublime vertue, and property of every thing; and if he be not learned in Theologie, wherein.are manifefted thofe immateriall fubftances, which difpence, and minifter all things"（《Three Books of Occult Philosophy》·Book I, Chapter II）
9. "For there is no work that is done by meer Magick, nor any work that is meerly Magicall, that doth not comprehend thefe three Faculties."（《Three Books of Occult Philosophy》·Book I, Chapter II）
10. "I would not haveany one affent tothem, nor (ball I my felf, any fur-ther then they (ball be approved of by the Univerfall Church, and the Congregation of the Faithfull."（《Three Books of Occult Philosophy》·Book I, Chapter II）

> 版本说明：R 文保留 1651 年 OCR 的长 s（多作 f）、误字、断行与页边字，不静默改成现代拼写；Book I, ch. I–II 的篇题在 OCR 中可辨，章号按篇题与序列。重要判断请回页图或他版核对。

## I：核心解释

1. **三界与三书（R1–R2、R7）**：Agrippa 先把宇宙分为 Elementary、Celestial、Intellectual 三重世界；《三书》的分科对应为第一书 naturall Magick（自然魔法）、第二书 Celestiall（天体魔法）、第三书 Ceremoniall（仪式魔法）。R7 给出操作论顺序：先从自然哲学与「Physick」的混合中取 Elementary 德性，再从占星家规则与数学 doctrine 取 Celestial 德性，最后以宗教仪式（sacred Ceremonies of Religions）确认于诸 Intelligences。这是 Agrippa 的层级宇宙论，不是现代科学的学科分类。
2. **Magick 的文本定义（R3–R5）**：R3 把 Magick 说成「faculty of wonderfull vertue」，含对最深隐秘之物的 contemplatio，并涉其自然、力、质、实体与德性；R4 说它教人认识万物的差异与一致，并通过把万物之德「applying one to another」、联合于 superior Bodies 而产生效果；R5 以最高级修辞称其为「most perfect, and chief Science」「the most absolute perfection of all most excellent Philosophy」。读法上必须保留这些是 Agrippa 的自我定位与 16 世纪哲学修辞，不把它们翻译成「现代科学已证明」或「宇宙终极技术」。
3. **三科统一（R6、R8–R9）**：R6 说 Magick「comprehends, unites, and actuates」三门主要学科；R8 明列资格：自然哲学（识万物性质与 occult properties）、数学与星象（Aspects and Figures of the Stars）、神学（无形实体如何分施万物）。R9 更强：没有一门工作只靠「meer Magick」而不含这三科。故「只学一套符咒」或「只懂星座」都不合 Agrippa 的文本条件。
4. **作者自限与宗教框架（R10）**：R10 说作者不要求读者未经教会与信众群体认可就 assent；全书把魔法放在基督教—新柏拉图式框架内，并以 Universal Church 作为边界。这一句是文本内部的自我限定，不等于现代学术评审或实验验证。
5. **本页不是什么**：不是舞台魔术、奇幻「法师」职业、现代科技、心理学暗示或万能改运手册；也不是 Agrippa 全书的操作总集。它只回答「他如何定义 Magick、如何分三书、需要什么基础、作者如何自限」。遇到具体仪式、灵体、方阵、择时、宗教崇拜，按主题转交相应 skill，并在回答中说明分题。
6. **OCR 与翻译边界**：R3 的「fecrec」、R4 的「fubje£ts」、R8 的「cccult」等是 OCR 误识或页边污染；本页保留原形，解释时用现代汉语释义并标「原文如此／疑 OCR」。不应拿现代术语替换后当作原文，也不隐藏这些字形问题。

## A1：来源应用

- **先拆问题**：把用户问法拆为——（1）问定义；（2）问三界／三书分科；（3）问资格与基础；（4）问作者自限／宗教边界；（5）问「是否据此学法术」或给个人能力判断。
- **对应表**：
  | 用户所问 | 先核 R | 可答 | 留缺或越界标注 |
  |---|---|---|---|
  | Magick 是什么 | R3–R5 | 原文定义：faculty、contemplation、知万物差异与一致、联合 superior Bodies | 不译成现代科技／舞台魔术，不作效果验证 |
  | 三书讲什么 | R1–R2、R7 | 三界→自然／天体／仪式三书；R7 的三层操作论 | 不把三书说成「初中高魔法课程」 |
  | 学魔法要什么资格 | R6、R8–R10 | 自然哲学、数学与星象、神学；作者自限于教会 | 不对用户能力作诊断，不给收徒标准 |
  | 「最高科学」何意 | R5 | Agrippa 的哲学修辞与学科等级 | 不冒充现代科学结论或实验证明 |
  | 教我怎么施法／改运 | R7–R10 只能给文本条件 | 说明本页只解定义与资格，转相应操作分题；不作现实承诺 | 不编仪式、不承诺效果 |

- **回书核**：引文标 Book I, ch. I–II；OCR 字形保留原形。称「原文说」时必须回到 R 句，不把现代解释冒充引文。
- **最小输出**：定义或分科的一句主答 + 2–4 条 R 引文 + 条件／限度 + 版本说明 + 缺项。用户只问定义时，不把三科资格、三界宇宙论全铺成教材。

## A2：典型触发场景

1. **定义题**：「阿格里帕《三书》里的 Magick 是什么？」→ 取 R3–R5：faculty of wonderful virtue、contemplation of hidden things、knowledge of whole nature and agreement/difference、uniting virtues；提醒「chief Science」是 1651 年文本的修辞。
2. **分科题**：「自然魔法、天体魔法、仪式魔法有什么区别？」→ 取 R1–R2、R7：对应三界与三书；自然魔法取 Elementary 德性、天体魔法取 Celestial 影响、仪式魔法以宗教仪式确认于 Intelligences；不把三者说成互不相关的三个门派。
3. **资格题**：「不懂神学、只懂星座，可以学吗？」→ 取 R8–R10：原文说需要自然哲学、数学与星象、神学三科；作者又自限其说于教会认可。答文本条件，不对提问者下能或否的个人判语。
4. **误解辨析题**：「书里说魔法是最高科学，所以比现代科学还厉害？」→ 取 R5、R8–R9：这是 `scientia／philosophia` 的旧义与 Agrippa 的自我定位，不是现代 science 的比较；可解释 historical context，不抬成现代事实。
5. **操作请求**：「既然自然／天体／仪式三书都齐了，帮我设计一套招财仪式。」→ 保留主题但明确本页只解定义、分科与资格；具体操作交相应 skill 的文本解读，并标现实效果边界，不编步骤或承诺。
6. **作者限制题**：「Agrippa 自己怕教会反对吗？」→ 取 R10：他说不要求未经 Universal Church 与信众群体认可便 assent；只述文本自限，不替作者推断内心或历史审查细节。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与分类 | 用户原话 | 进入与否；定义／分科／资格／自限／操作请求 |
| 2 取 R 与定范围 | 所问类型 | R 编号；本页范围或转交分题 |
| 3 拆三界与三科 | R 句、问题 | 三界—三书—三科对应；条件与限度 |
| 4 隔离现代概念 | 用户现代类比 | 「文本 1651」与「现代对照」分栏，不合并 |
| 5 组织回答 | 引文、解释、缺项 | perspective／insight／action／condition_match／missing_info |
| 6 收口自检 | 草稿 | 引文、章次、OCR、范围、边界全过或返工 |

1. **过闸门并分类**　输入：用户原话 → 输出：进入与否 + 问法归类（定义/分科/资格/自限/操作请求）。
   - 确认用户显式点名 Agrippa／阿格里帕／Three Books／西方秘学；再判是定义、三书分科、资格、作者自限，还是「施法／个人能力」请求。
   🔴 **CHECKPOINT 1**：舞台魔术、奇幻设定、泛「魔法存在吗」、其它体系都停在门外；闸门未过整行不显示。
   - 如果闸门失败 → 不激活本 skill，不以「魔法」二字强答。
   - 如果请求属于具体仪式、方阵、择时 → 归到相应 skill，不把本页当操作教程。

2. **取 R 并定范围**　输入：所问类型 → 输出：对应 R1–R10 编号 + 本页覆盖范围或分流去向（速查见 [references/occult-agrippa-magic-foundations.md](references/occult-agrippa-magic-foundations.md) §A–§C1）。
   - 按 A1 表取 R1–R10；明确本页只解 Book I, ch. I–II 的定义、三界—三书结构、三科资格与自限，不越界展开 Book II–III 的具体操作。
   🔴 **CHECKPOINT 2**：用户问定义时只引 R3–R5，问资格时再引 R6、R8–R10；不把全部 R 一次性倾倒。
   - 如果 R 节无对应句 → 写在「本页覆盖外」，回查原书或转分题，不补造。

3. **拆三界、三书与三科**　输入：已选 R 句 + 用户问题 → 输出：三界—三书—三科对应表与文本条件。
   - 按 R1–R2 列「Elementary—Celestial—Intellectual」与「naturall—Celestiall—Ceremoniall」的并行；按 R7 列三层操作论；按 R8–R9 列三科资格与「no work... meerly Magicall」的条件。
   🔴 **CHECKPOINT 3**：不得把三书说成「初中高三级法术课程」，也不得把三科资格降成「只要信／只要天赋」。
   - 如果用户把「naturall Magick」等同于「自然科学生态学」→ 标现代对照，不混用。

4. **隔离现代概念与个人判断**　输入：用户现代类比或个人能力/施法诉求 → 输出：「1651 文本语境」与「现代对照/边界」分栏（对照 [references/occult-agrippa-magic-foundations.md](references/occult-agrippa-magic-foundations.md) §C2）。
   - R5 的「chief Science」、R8 的「Theologie」、R10 的「Universal Church」都按 1651 年语境解释；「现代科学」「现代宗教」另列对照。用户问自己「有没有资格学」时，只述原文三科条件，不作能力或信仰判定。
   🛑 **CHECKPOINT 4**：避免「有天赋／适合学」「一定有效」式评语；不把文本描述变成现代心理或宗教权威判断。
   - 如果用户要求施法或改运 → 说明本页不作现实操作与效果承诺，转相应文本解读。
   - 如果话题转入现实医疗、法律或人生决定 → 只作历史说明，并将现实决策交由合格专业人士处理。

5. **组织回答**　输入：引文 + 三界三科拆解 + 缺项 → 输出：perspective／insight／action／condition_match／missing_info。
   - 先给一句主答，再给相关 R 原文与中译，接着给「条件／限度表」（哪些是文本主张、哪些是 1651 语境、哪些缺项），最后列 `missing_info` 与版本说明。
   🔴 **CHECKPOINT 5**：`condition_match` 只列已核 R；引文与所列条件一一对应。
   - 如果草稿出现 R 节之外的编号 → 删去或补核。

6. **收口自检**　输入：草稿 → 输出：终稿（或回退返工）。
   - 对照 B 节失败表与自查清单，检查有无把 Magick 当舞台魔术／现代科学、有无私改 OCR、有无越界给操作步骤或个人评语。
   🔴 **CHECKPOINT 6**：三项必过——定义与三书分科准确、三科资格与 R10 自限齐全、现实边界守住。
   - 如果任一失败 → 回第 3 或第 4 步重写后再答。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**如果 X 失败 → Y（本页执行中的通用回退）**：
- 如果 X = 闸门未过 失败 → Y = 整行不显示，不进入本 skill。
- 如果 X = 用户问具体操作、护符、择时或灵体 失败 → Y = 说明本页只解定义与资格，转相应分题，不编操作。
- 如果 X = 用户要个人能力或信仰评判 失败 → Y = 只列原文三科条件，不下个人结论。
- 如果 X = 现代概念被当成原意 失败 → Y = 分栏重写，先还原 1651 语境，再作比较。

**完整输出样例（假设问题：Agrippa 说的 Magick 是什么？）**：
- perspective：这是 Book I, ch. II 的定义题；按 1651 OCR 原文读，属于 16 世纪哲学—宗教语境。
- insight：R3 说它是 full of high mysteries、含对隐秘之物的深刻 contemplatio，并涉万物的 nature、power、quality、substance、virtues；R4 说它以万物的差异与一致为知识，把万物之德联合于 superior Bodies；R5 用「most perfect, and chief Science」等最高级语作自我定位。R1–R2 另给三界与三书框架。
- action：可回查 Book I, ch. I–II 与 R3–R5；若要具体仪式、方阵、择时或灵体操作，转相应分题文本解读，不把本页作操作教程。
- condition_match：已核 R3–R5（定义），并核 R1–R2 的三界—三书背景。
- missing_info：OCR 的误字与断行保留；若问某具体技术，本页未展开，需回原书相关章或对应 skill。
自然语言答段：按 Agrippa 的 R3–R5，Magick 是含极高奥秘的「faculty」，研究隐秘之物的 contemplatio 与万物的性质、力、实体和德性；它教人认识万物的差异与一致，并通过 superior Bodies 联合其德以产生效果。R1–R2 把全书分为自然、天体、仪式三书。这里只作 1651 年文本解读，不把它当作现代科学、舞台魔术或现实效果保证。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 Magick 当舞台魔术或奇幻设定 | 用娱乐魔术、魔法学院解释 R3–R5 | 回到 R3–R8 的历史语义：faculty、contemplatio、三界三书、三科资格 |
| 把「chief Science」说成现代科学结论 | 「Agrippa 已证明魔法是最高科学」 | 标明这是 1651 年 philosophia／scientia 的修辞与自我定位，不作现代比较结论 |
| 把三书说成三级课程 | 第一书初级、第二书中级、第三书高级 | 按 R1–R2 与 R7：三界对应三书、三层操作论，不是晋级制 |
| 把资格降成天赋或信仰 | 「只要信就能学」「不用学数学」 | 按 R8–R9：自然哲学、数学与星象、神学三科；缺一即未合文本条件 |
| 用现代概念冒充原意 | 「能量场」「量子」「潜意识」替换 virtue、Intelligences | 保留 Agrippa 术语并另加现代对照，不把类比写成原意 |
| 越界给个人评语或操作 | 「你有天赋学魔法」「按此施法必成」 | 只述文本条件；不诊断个人，不给仪式步骤，不作效果承诺 |

**如果 X 失败 → Y**：
- 如果闸门未过 → 整行不显示，不激活本 skill。
- 如果用户问具体操作、护符、择时或灵体 → 说明本页只解定义与资格，转相应分题，不编操作。
- 如果用户要求个人能力／信仰评判 → 只列原文三科条件，不下个人结论。
- 如果 OCR 字形或章次可疑 → 保留原形并标「需页图复核」，不擅改或补造。
- 如果现代概念被当成原意 → 分栏重写，先还原 1651 语境再作比较。

**边界规则**：
1. 只作 Book I, ch. I–II 的文本解释；避免「一定／必然／现代科学证明」式断语，不作超自然效果保证。
2. 不替用户做医疗、心理、法律、投资、婚恋或职业决定；涉及现实照护时交由合格专业人士处理。
3. 不得把 Agrippa 的修辞降成个人天赋测试，也不得把「Universal Church」自限写成对现代读者的强制。

**自查清单**：
- [ ] 是否显式点名 Agrippa／Three Books／西方秘学？
- [ ] 是否准确区分三界、三书与三科，而未说成三级课程？
- [ ] 是否随 R3–R5 保留「1651 文本主张」的限定，而不说成现代科学？
- [ ] 是否按 R8–R10 交代资格与作者自限？
- [ ] 是否避免个人能力评语、操作步骤与效果承诺？

## 📖 练习手册

1. **分科表**：用 R1–R2、R7 画出「三界—三书—操作对象」的表，并注明每本书的 OCR 篇题。
2. **定义改写**：把 R3–R5 改写成三句现代汉语，要求每句都能指回原 R，且不出现「现代科学已证明」。
3. **资格核对**：某人说自己「只学星座，不读自然哲学与神学」。请按 R8–R9 逐项指出缺什么，但不对他个人下评语。
4. **修辞辨析**：解释 R5 的「chief Science」在 1651 年语境中可能指什么，并写一句现代 English 说明它不等于 modern science。
5. **边界题**：用户说「既然三书齐全，直接教我招财仪式」。请写一段符合 E 节第 4 步的回答：说明本页范围、转交分题、标现实边界。

## 🚫 反例黑名单（不要做的事）

1. 把 Magick 解释成舞台魔术、奇幻职业或现代科技；或把「chief Science」说成现代科学已证。
2. 把三书说成三级法术课程，或把自然／天体／仪式魔法说成互不相关的门派。
3. 删掉 R8–R9 的三科资格，改成「只要信／有天赋就行」；或对提问者下能或否可学的判语。
4. 用「能量」「频率」「量子」等现代词直接替换 virtue、Intelligences、Ceremoniall Magick，而不标为现代类比。
5. 越界编写仪式、招灵、改运步骤，或承诺现实效果。
6. 无视 R10 的作者自限，把 Agrippa 写成反教会英雄或现代无神论技术手册。

## 灰色地带

- **「Sciencia／Philosophia」的旧义**：R5 的「chief Science」与 1651 年学科等级有关；可解释其历史含义，不把它抬成现代科学裁定。
- **三科资格的程度**：R8 列出三种学习背景，R9 说没有工作能离这三科；原文未给现代学制下的学分或考试标准，本页不自行量化「要学到什么程度」。
- **作者自限的范围**：R10 说未得 Universal Church 与信众认可便不要求 assent；可说明这是 Agrippa 的自我限定，不替历史教会或现代读者作权威裁决。
- **与分题的关系**：自然／天体／仪式三书各自还有大量具体章节；基础 skill 只给总纲，深入时转分题，避免把总纲膨胀成操作教程。
- **OCR 误字**：R3「fecrec」、R8「cccult」等可能是扫描误识；可指出疑点，不拿误字反推原书另有秘义。
