---
name: occult-agrippa-squares
description: 当用户显式点名 Agrippa/阿格里帕/《Three Books of Occult Philosophy》/西方秘学，并问及魔法方阵、行星数字表、行星印章或方阵数字校验时使用；依《Three Books of Occult Philosophy》Book II, ch. XXII 的七行星表原文给读法、条件、数字核对与出处，只做历史文本解读，不承诺超自然效果，不替用户做现实决定。
input_schema:
  required: [user_message]
  optional: [question, planet_or_matrix, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·魔法方阵与行星印章

**来源**：`sources/agrippa-three-books.txt`（《Three Books of Occult Philosophy》，1651 年英文 OCR 本）｜证据等级：firsthand（原书原话，保留 OCR 形态）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-squares.md](references/occult-agrippa-squares.md)
**本页范围**：Book II, ch. XXII「Of the tables of the Planets, their vertues, forms, and what Divine names, Intelligencies, and Spirits are set over them」。本页只解七行星数字表、表上所列 Divine names / Intelligence / Spirit 与由表数引出的 seals or Characters；不把其它体系的数阵、护符或现代趣味数学混入。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Agrippa、阿格里帕、Three Books of Occult Philosophy、行星护符、魔法方阵」之一时进入；泛化词（魔法、数字、方阵、神秘学、占星、能量）单独出现不算。闸门没过整行不显示。

**应该触发**：
- 用户问「Agrippa 的土星／木星／火星／太阳／金星／水星／月亮方阵是几阶、行和多少、总数多少」。
- 用户问「行星方阵上的 Divine names、Intelligence、Spirit、seal 或 Character 怎么从表数来」。
- 用户给出一个数字表，要求按 R4–R11 核对是否吻合 Agrippa 的某一颗行星表。
- 用户引用 Book II, ch. XXII 的某一句，问条件、数字矛盾、OCR 字形或出处。

**不应触发**：
- 「帮我解这个九宫格／数独」「现代幻方怎么构造」「洛书和河图」——没有点名 Agrippa 或本页文本。
- 只问「我的幸运数字」「生日数秘」「塔罗牌阵」，或要八字、奇门、紫微、风水等其它体系结论。
- 要求把方阵用于招财、治病、控制他人、改运或做成现实护符——不进入操作路线。
- 只问 Picatrix 的护符、行星灵体或星符，没有要求对照 Agrippa 之表——交给对应 Picatrix skill。

**边界样本**：
- 「Agrippa 的木星方阵每行 34、总数 136，对吗？」→ 触发：核 R6，并说明这是 OCR 文本中的数值。
- 「4×4 里填 1–16 每行 34，是不是就是 Agrippa 的木星方阵？」→ 触发：可核对必要条件，并说明还须核列、对角线、出处，仅凭行和不足。
- 「九宫格数独有什么技巧？」→ 不触发：现代谜题，不是本页文本。
- 「阿格里帕的方阵能让我中奖吗？」→ 保留触发但只做文本边界：书中条件句与效果宣称只作历史陈述。

## R：原文锚点

1. "There are certaim tables of numbers diftributed to the feven planets, which they call the facred tables of the planets, endowed with many, and very great vertues of the Heavens"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
2. "they reprefent that divine order of Celeftiall numbers, impreffed upon Celeftials by the Zdea’s of the divine mind, by means of the fonlof the world, and the {weet harmony of thofe Celeftiall rayes"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
3. "For materiall numbers, and figures can do nothing in the myfteries of hid things, bue reprefentatively by formal! numbers, and. figures, as they are governed, and informed by intelligencies, and divine numerations, which unite the extreams of the matter, and fpi- wet E — rit to the will of the elevated foul"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
4. "containing the particular numbers of nine, and in every line three every way, and through each Diameter making fifteen. Now the whole fum of numbersis fourty five"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
5. "Over this are of Divine names fet {uch names as fill up the numbers with an Intelligency to what is good, witlra fpirit to what isbad; and out of the fame numbers is drawn the feal, or Character of Satwrn, and of the fpirits thereof"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
6. "which confifts of a Quaternian drawn into it felf, con-taing fixteen particular numbers, and in every line, and Diameter four, making thirty four. Now the Sum of allis 136"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
7. "which is made of a fquare of four containing twenty five numbers, and of thefein every fide and Diameter five, which make fixty five, and the fum of all is 325"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
8. "fourth table is of the Sun;;and is made of a fquare of fix, and contains thirty fix numbers, whereof(ixin every fide, and Diameter,produce 1 x1, and the fum of allis 666"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
9. "The fifth table 1s of Venus, confifting of a fquare of feven drawn into it feliz. of fourty nine numbers, whereof feven on each fide and, Diameter make 175. and the fum of allis 1225"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
10. "whereof eight on every fide and by both Diameters make260. and the fum of all 2080"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
11. "The feventh table ts of the Moon, of a fquare of nine multipled into it felf, having eighty one num-bers, in every fide and Diameter nine, producing 369. and the fum of all is 3321"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）
12. "Now how the feals, and Characters of the Stars, and fpirits are drawn from thefe tables, the wife fearcher, and he which (hall underftand the verifying of thefe cables, (hall eafily"（《Three Books of Occult Philosophy》·Book II, Chapter XXII）

> 版本说明：以上保留 1651 年 OCR 的长 s（多作 f）、误识字母、断行与页边插字，不擅自改成现代拼写；章题在 OCR 中的章号残缺，本页按 Book II 上下文及目录序列标为 Chapter XXII（下一章明刻 CHAP. XXIII）。重要判断请回页图或他版核对。

## I：核心解释

1. **七行星表的性质（R1–R2）**：Agrippa 把七行星各配一张数字表，称其为「sacred tables of the planets」；数字在这里不只是算术量，而被说成再现天界数字秩序、由神圣心智的 Ideas 经世界灵魂与天界射线印下。读法上要保留这一层「表数—天界秩序」的文本主张，同时把它标为 1651 年文本的宇宙论陈述，而非现代数学或物理结论。
2. **物质数字只作表征（R3）**：R3 是 Book II 对表数的限定句：物质数字与图形在隐秘之事中只「representatively」借形式数字、形式图形起作用，并受 intelligencies 与 divine numerations 支配。它使本页的方阵读法不同于现代幻方游戏：先问「表数本身是什么、原文说它表征什么」，再谈象征，不把数字直接当因果。
3. **七表数字骨架（R4、R6–R11）**：
   - Saturn（R4）：3×3，1–9，每行／每列／对角线 15，总数 45；R5 接着说表上列 Divine names、Intelligence 对善、Spirit 对恶，并由这些数引出 Saturn 与其灵体的 seal 或 Character。
   - Jupiter（R6）：4×4，16 数，每行与直径 34，总数 136。
   - Mars（R7）：原文 OCR 写「fquare of four」却又说 25 数、每边与直径 5、和 65、总数 325；25=5×5、总数亦合 5 阶幻方。**保留原句并标出 OCR 内部不一致**，不要私下把「four」改成「five」。
   - Sun（R8）：6×6，36 数，每边与直径之和 111（OCR 作「1 x1」），总数 666。
   - Venus（R9）：7×7，49 数，每边与直径 175，总数 1225。
   - Mercury（R10）：8×8，64 数，每边与两直径 260，总数 2080（此条只引 R10 的数值尾句，前文 OCR 有页边插字）。
   - Moon（R11）：9×9，81 数，每边与直径 369，总数 3321。
4. **表、名、灵、印的层级（R5、R12）**：文本顺序是「数字表 → 表上 Divine names／Intelligence／Spirit → 从同一组数引出 seal 或 Character」。R12 明说星与灵体的 seals and Characters 由这些表引出，「the wise searcher」须懂表的核验。本页只说明文本说它们如何相属，不凭想象补画符形，也不把「intelligence to good / spirit to bad」解释成心理学或道德人格。
5. **条件性与效果宣称**：R4–R11 给的是数字结构；表后的效果句多以「if it be done with a fortunate／unfortunate Saturn」等条件开头，属于书中的条件性宣称。引用时要把「文本说」与「现实结果」分开，不把护符效果写成可验证的因果，也不以「幸运／不幸」给用户下断语。
6. **版本与边界**：Agrippa 用 1651 年 OCR 本；OCR 有长 s 作 f、章号残缺、页边字混入与数字误识。引文编号按本页 R 节，章题按上下文回查；其它书（Picatrix、现代塔罗、数秘）另标出处，不合并成一句。

## A1：来源应用

- **先拆问题**：把用户原话拆成四栏——对象（哪颗行星／全表）、问法（定义／数字／印章／校验／现实效果）、已有材料（表、引文、图片、数字清单）、缺项（未给行星、未给完整 4×4、未给 OCR 版本）。
- **按问题取 R**：
  | 用户所问 | 先核 R | 可以给出 | 不越界补写 |
  |---|---|---|---|
  | 七行星表是什么 | R1–R3 | 数字表—天界秩序—形式数字的文本层级 | 现代数学定理、现实功效证明 |
  | 某行星表的阶与和 | R4、R6–R11 | 原文数字、行／列／直径和、总数、OCR 异常 | 原文没有的额外符号或「更正版」图 |
  | 表上的 Divine names／灵体／seal | R5、R12 | 「表数→名与灵→印」的文本顺序 | 自造符形、自编灵名、仪式步骤 |
  | 用户给表求校验 | R4、R6–R11 | 逐项对照：阶数、数字集、行列与两直径之和、总数 | 缺行／缺对角线时猜补 |
  | 求运、治病、改命 | R5 的效果句 + 边界 | 说明这是文本的条件性宣称，只作历史解释 | 现实承诺、医疗／投资／人生决定 |
- **回书核**：凡称「原文」，引 R 的原句并标 Book II, Chapter XXII；看到 OCR 可疑处，保留原形并在 `missing_info` 标「需页图复核」，不沉默改字。
- **最小输出**：一段定位 + 相关 R 引文 + 数字／层级核对 + 缺项 + 版本边界。用户只问一颗行星时只展开该颗，不把七表全铺。

## A2：典型触发场景

1. **单表数值题**：「Agrippa 的土星方阵是几阶、每行多少、总数多少？」→ 取 R4（可并 R5 补充名／灵／印），答 3×3、每行与直径 15、总数 45；标注 1651 OCR 与 Chapter XXII。
2. **表—印关系题**：「木星表上的印章是不是另外画的一套符号？」→ 取 R6、R12，说明 R12 明说 seals and Characters 由表数引出；只能说明文本顺序，具体图形在 OCR 中并不完整，须回页图或他版。
3. **数字校验题**：用户贴一个 4×4 数字表问「是不是 Agrippa 的木星表？」→ 取 R6：须检查（a）1–16 各一、（b）4 行之和 34、（c）4 列之和 34、（d）两条主对角线之和 34、（e）总数 136，并声明「全满足只是与文本条件一致，不证明超自然功效」；若有缺项，逐项列缺。
4. **看似同词实则异题**：「Agrippa 的方阵能帮我买彩票吗？」→ 保留 Agrippa 主题但只答文本：R1–R3 讲表数与表征，R5 的条件句是历史宣称；不作中奖预测或现实保证。
5. **OCR 纠错题**：「火星表原文写 four，为什么说有 25 个数？」→ 取 R7，展示原文内部不一致，说明 25、5×5、65、325 一致而「four」疑为 OCR／排版误字；保留原句，不擅改，并标「需页图复核」。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与分流 | 用户原话 | 是否进入；文本题／数字校验题／现实操作请求 |
| 2 锁定对象与 R | 行星名、问题、材料 | 对应 R 编号与所缺字段 |
| 3 数字与层级核对 | R 中的阶、数、和、名、灵、印 | 核对表；OCR 异常单列 |
| 4 现实效果隔离 | 用户要功效／吉凶／操作 | 「文本条件句」与「现实结论」分栏，不作保证 |
| 5 组织回答 | 核对结果、R 引文、边界 | perspective／insight／action／condition_match／missing_info |
| 6 收口自检 | 草稿 | 引文编号、章题、OCR 标注、缺项、边界全过或返工 |

1. **过闸门并分流**　输入：用户原话 → 输出：是否进入 + 题型分流（文本题/数字校验题/现实操作请求）。
   - 先看是否显式点名 Agrippa／阿格里帕／Three Books／西方秘学，且问题落在七行星方阵、数字表、seals／Characters；没有 → 本 skill 整行不显示。
   🔴 **CHECKPOINT 1**：现代幻方题、数独、洛书、数秘、其它体系题一律停在门外。
   - 如果闸门失败 → 不激活本 skill，也不借「方阵」二字补答。
   - 如果只有泛词而对象不明 → 先问一句确认是否指 Agrippa 七行星表；仍不明则按未触发处理。

2. **锁定对象与 R**　输入：行星名/用户矩阵/问题 → 输出：对应 R1–R12 编号 + 缺失字段（速查见 [references/occult-agrippa-squares.md](references/occult-agrippa-squares.md) §A–§B）。
   - 把「哪颗行星／全部／某表校验」映射到 R1–R12；只展开所问的对象，不把七表全部倾倒。
   🔴 **CHECKPOINT 2**：用户只给表不给行星名时，不得倒推成唯一行星；只做逐项校验并标「行星归属需用户确认」。
   - 如果缺阶数、行列或对角线 → 列缺，不猜补。
   - 如果问题超出 R1–R12 → 明说本页未覆盖，回查原书或交给相关 skill，不编造章节。

3. **数字与层级核对**　输入：R 中的阶/数/和/名/灵/印 + 用户矩阵 → 输出：五项校验表（填写入 [references/occult-agrippa-squares.md](references/occult-agrippa-squares.md) §C1）与 OCR 异常单列。
   - 表数：逐项核 `阶 × 阶`、`n^2` 个数、每行／列／直径和、总和。遇到 R7 的「four」矛盾，照实标 OCR 内部不一致。
   - 名与灵：只按 R5 述「Divine names + Intelligence to good + spirit to bad」，不扩展成善恶人格或现代灵媒分类。
   - 印：按 R5、R12 述「由同组表数引出」，不自造图形；OCR 图形不全时明说需页图。
   🔴 **CHECKPOINT 3**：任何数字改写、补图、补灵名都要停手并标为「缺依据」。
   - 如果 OCR 与算术不一致 → 原文照录并标「疑 OCR／排版」，给出一致性核对，不静默修正。
   - 如果用户要求画符或施作 → 只解释文本关系，并标「本页不作现实操作」。

4. **隔离现实效果宣称**　输入：用户功效/吉凶/操作诉求 → 输出：「书里条件句」与「现实结论留空/边界」分栏。
   - 用户问功效、幸运、治病、招财、择日时，把 R 中「They say... if...」一类语句放在「书里说法」栏，把「现实结论」留空或写「本页不给出现实效果判断」。
   🛑 **CHECKPOINT 4**：不得用「一定／必然／科学证明／开光有效」等词；不替用户做医疗、法律、投资或人生决定。
   - 如果用户追问「到底灵不灵」→ 只回答文本主张与证据边界，不对超自然效果背书。
   - 如果出现医疗／危机内容 → 转「边界提示」：只作历史文本说明，现实照护交合格专业人士。

5. **组织回答**　输入：核对结果 + R 引文 + 边界 → 输出：perspective／insight／action／condition_match／missing_info。
   - 按 frontmatter 的 primary／secondary 输出五项。先给定位，再给所问 R 原文与中译，接着给数字／层级核对或校验结果，最后列 `missing_info`（章号残缺、OCR 疑点、资料缺项）。
   🔴 **CHECKPOINT 5**：`condition_match` 只列已核的 R 编号与条件；未核的 R 不得写进去。
   - 如果回答里出现 R 编号但 R 节无此条 → 删去该指回或补核原句。

6. **收口自检**　输入：草稿 → 输出：通过自检的终稿（或回退返工）。
   - 逐条对照 B 节失败表与自查清单，确认无编造、无 OCR 擅改、无现实保证后才收束。
   🔴 **CHECKPOINT 6**：三项必过——引文逐字可回书、Book II Chapter XXII 标注一致、现实效果未越界。
   - 如果任一失败 → 回到第 3 或第 4 步重写后再答。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**如果 X 失败 → Y（本页执行中的通用回退）**：
- 如果 X = 闸门未过 失败 → Y = 整行不显示，不进入本 skill。
- 如果 X = 数字或 OCR 校验发现矛盾 失败 → Y = 照录原文 + 标 OCR 疑点 + 列一致性核对，不静默修正。
- 如果 X = 用户要现实操作或效果 失败 → Y = 只答文本条件与边界，不给步骤、不作效果承诺。
- 如果 X = R 节未覆盖所问 失败 → Y = 标「本页 R 未覆盖」，不补造原句或章号。

**完整输出样例（假设问题：Agrippa 的土星方阵是什么？）**：
- perspective：这是 Book II, ch. XXII 的数字表题；只按 1651 OCR 原文读，不当作现代数学证明或现实功效。
- insight：R4 给出土星表为 3×3、1–9、每行／列／对角线 15、总数 45；R5 说表上列 Divine names、Intelligence 对善、Spirit 对恶，并由同组数引出 Saturn 及其灵体的 seal／Character。R1–R2 把它放在「天界数字秩序」的表征层面。
- action：可回查 Book II, ch. XXII 与 R4–R5；若要求画符或择日，本页只解释文本顺序，不补现实步骤。
- condition_match：已核 R1–R2、R4–R5（Book II, Chapter XXII；R4 的 3×3 结构由 9 数、每边 3、和 15、总数 45 互证）。
- missing_info：OCR 篇头章号残缺，章次按上下文与目录回推；符形细节未完整出现在文本段落，需回页图或他版。
自然语言答段：按 R4，土星表含 1–9 九个数字，每行、每列和每条直径都是 15，总和 45；R5 再说它上列 Divine names 与「Intelligence to good / spirit to bad」，并由这些数引出 Saturn 的 seal。这里只作 1651 OCR 文本解读，不推出开运、招财或改命效果。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把方阵当现代幻方或数学证明 | 只讲洛书、数独、组合数学，丢掉 Agrippa 的七行星表与 R1–R3 | 回到 R1–R3：表—天界数字秩序—形式数字的表征层级；现代算术只用于校验 |
| 把 OCR 数字矛盾静默改掉 | R7 把「fquare of four」改成 five 而不说明；或抄错行和 | 原句照录，标「25 数／5×5／65／325 彼此一致，four 疑 OCR」；需页图复核 |
| 把 seal 说成自画步骤 | 由表数直接编出符形、灵名或仪式 | 只按 R5、R12 说「由表数引出」，符形细节缺则标缺依据 |
| 把「Intelligence to good / spirit to bad」当道德人格或心理诊断 | 给用户贴「善灵／恶灵」标签 | 说明这是文本角色分配；不落到具体人，不作灵界实体实证 |
| 把条件性效果句当现实保证 | 「带土星方阵必成功」「能治病／中奖」 | 放回 R5 的条件句与 1651 OCR 语境，只作历史陈述，不作保证 |
| 编造章号或把 Picatrix 混入 | 写成 Chapter XXV 或把 Picatrix 护符步骤搬来 | 按 Book II, ch. XXII 标注并说明章号残缺；两书分列出处 |

**如果 X 失败 → Y**：
- 如果闸门未过 → 整行不显示，不激活本 skill。
- 如果数字校验发现矛盾 → 照录原句 + 标 OCR 疑点 + 列一致性核对，不静默修正。
- 如果用户要求现实操作或效果 → 只答文本条件与边界，不编步骤、不作效果承诺。
- 如果 R 节没有对应句 → 标「本页 R 未覆盖」，不补造原句或章号。
- 如果用户把其它书或现代数秘混入 → 分列出处，各说各的，不合并成一句。

**边界规则**：
1. 只给文本条件、数字结构与历史读法；避免「一定／必然／注定」式表述，不作超自然效果保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；涉及现实照护时只说明文本边界并交由合格专业人士处理。
3. OCR 残句、缺章号、数字矛盾一律照实标注；原文未见的图形、名号与步骤不补造。

**自查清单**：
- [ ] 是否显式点名 Agrippa／阿格里帕／Three Books／西方秘学？
- [ ] 是否按用户所问只展开对应 R（问一颗不铺七颗）？
- [ ] 是否核对阶数、数字、行／列／直径和与总数，并标出 R7 的 OCR 矛盾？
- [ ] 是否把「书里说法」与「现实效果」分开？
- [ ] 是否标明 Book II, ch. XXII 与 1651 OCR 的版本边界？

## 📖 练习手册

1. **七表核对**：按 R4、R6–R11 填出七颗行星的阶数、每边／直径和、总和；用 `n²(n²+1)/2` 核对总和，并标出哪一条与「阶数」文字不一致。
2. **层级复述**：不看原文，用 R1–R3、R5、R12 画出「数字表 → Divine names／Intelligence／Spirit → seal／Character」的文本层级，再补一句「这不等于现实功效」。
3. **表校验题**：假设有人给你一个 4×4、填 1–16、每行和 34、总数 136 的表，列出还缺哪些检查，才可称为「与 R6 条件一致」。
4. **改写练习**：把「土星方阵能带来成功」改写成一句符合 R5 的历史文本陈述，要求不出现现实保证。
5. **辨伪练习**：检查同学写的答案是否把 R7 的「square of four」悄悄改成「five」；若是，说明应如何保留原文并标疑点。

## 🚫 反例黑名单（不要做的事）

1. 把「魔法方阵」当现代幻方游戏或数学竞赛题，完全不提 Agrippa 七行星表。
2. 凭记忆写出「标准七行星方阵」而不回 R 节核数字，或把 OCR 误字静默改掉。
3. 由 R5、R12 直接编造符形、灵名、祭法或「佩戴必灵」的步骤。
4. 把 Intelligence／Spirit 的文本角色变成对用户人格、健康或命运的判断。
5. 把 R5 的条件句说成「科学证明」或「必然有效」，或拿它替用户做医疗、投资、婚恋决定。
6. 把 Picatrix、现代塔罗、数秘或其它体系混入同一句而不标各自出处。

## 灰色地带

- **R7 的「four」与 25 数矛盾**：保留原句并标明算术一致性；在没有页图或他版前，不替原书改字，也不据此断言整张表为伪。
- **章号残缺**：OCR 篇头只刻「CHAP.」而章号脱失；本页按上下文与目录序列标 Chapter XXII，并公开这一回推依据。
- **「seal／Character」的图形层**：文本明说由表数引出，但本页选录的段落没有完整可画图样；只说明文本关系，符形细节留给页图或他版。
- **条件性宣称**：Agrippa 常以「fortunate／unfortunate」限定表的效果；这在 1651 年文本内部有占星条件，本页只读条件，不替用户判定何时「幸运」。
- **现代数学校验**：算术可核对表数与和，却不足以证明或证伪书中「天界表征」的主张；两类判断分栏写。
