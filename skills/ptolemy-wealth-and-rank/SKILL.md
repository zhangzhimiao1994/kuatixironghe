---
name: ptolemy-wealth-and-rank
description: 财富与地位的星盘推演。当用户给出出生信息，问“我这辈子会不会有钱”“财从哪来、稳不稳”“能不能有像样的地位或成就”时使用。按《Tetrabiblos》BOOK IV CH. I–III，以福点及其主星判财富的来源与持续，以日月与护卫星（doryphory）判地位的高低与种类；出生盘必须用 tools/paipan.py 取真位。只作象征层倾向，不预判金额/年份，不替用户做财务或人生决定。
input_schema:
  required: [birth_data, fortune_question]
  optional: [current_stage, focus_area, work_context]
output_schema:
  primary: {wealth_reading: string, rank_reading: string, tendency_summary: string}
  secondary: [wealth_source_planet, doryphory_note, stability_note, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 财富与地位：从福点与日月护卫看外在际遇

**来源**：《Tetrabiblos》BOOK THE FOURTH，CHAPTER I「PROEM」、CHAPTER II「THE FORTUNE OF WEALTH」、CHAPTER III「THE FORTUNE OF RANK」（Ashmand 译本，`sources/tetrabiblos-ashmand.txt`）｜证据等级：firsthand

- **配套工作纸**：[references/ptolemy-wealth-and-rank.md](references/ptolemy-wealth-and-rank.md)（章节来源映射、paipan 取数、福点算式、护卫星与位阶判定表、样例核算）
- **证据边界**：R1–R12 为原书逐字英文；福点算式、整宫落宫、护卫星候选集与位阶判定表是工作纸约定（并标出依据章节），不冒充原书逐字。书里的“帝王/诸侯”等是古代层级语言，不是对个人的承诺。

## 触发条件

**应该触发**：
- 用户报了出生信息，问“我这辈子会不会有钱”“财运怎么样”“钱从哪来、稳不稳”。
- 问“我能不能有地位/成就/当领导/被承认”，要按《Tetrabiblos》BOOK IV CH. III 读。
- 想知道“财的来源与持续、地位层级与种类”，要原文依据和取数步骤（文本题也算）。
- 做人生阶段盘点，把“外在际遇（财、位）”当作一个象征角度加一层参照。
- 想核对福点、福点主星、护卫星（doryphory）这些概念在书里怎么用。

**不应触发**：
- 问“我适合做什么工作/行业” → `ptolemy-vocation`。
- 要具体决定（该不该投资、借贷、辞职、买房） → 本 skill 只推倾向、不做决定；现实财务/法律问题交专业渠道。
- 要“我一定发财/一定当大官”的保证 → 本 skill 明确不给保证，也不给金额、年份。
- 没有出生信息却要落到个人盘 → 索取日期、时间、地点；只问书里通说则按文本题答，不索生辰。
- 问婚姻、子女、健康、寿命、死期 → 按主题路由；本 skill 不碰健康/寿命。
- 问“什么时候发迹/哪年破财” → 时点走 `ptolemy-periods-of-life`。

## R：原文锚点

1. "Each of these fortunes has a distinct relationship; for instance, that of wealth relates to the body, and that of rank to the mind."（BOOK THE FOURTH, CHAPTER I: PROEM）
2. "The circumstances regulating the fortune of wealth are to be judged of from that part alone, which is expressly denominated the Part of Fortune; the position of which is, in all cases, whether arising in the day or in the night, always as far removed from the ascendant as the Sun is distant from the Moon."（BOOK THE FOURTH, CHAPTER II: THE FORTUNE OF WEALTH）
3. "When the Part of Fortune has been determined, it must be ascertained to what planets the dominion of it belongs; and their power and connexion, as also the power and connexion of others configurated with them, or in elevation above them, whether of the same or of an adverse condition, are then to be observed"（BOOK THE FOURTH, CHAPTER II: THE FORTUNE OF WEALTH）
4. "for, if the planets which assume dominion of the Part of Fortune be in full force, they will create much wealth, and especially should the luminaries also give them suitable testimony in addition."（BOOK THE FOURTH, CHAPTER II: THE FORTUNE OF WEALTH）
5. "Saturn will effect the acquirement of wealth by means of buildings, agriculture, or navigation; Jupiter, by holding some government, or office of trust, or by the priesthood; Mars, by the army and military command; Venus by means of friends, by the dowry of wives, or by other gifts proceeding from women[215]; and Mercury by the sciences and by trade."（BOOK THE FOURTH, CHAPTER II: THE FORTUNE OF WEALTH）
6. "And, further, if other stars, of the same condition as those which rule the Part of Fortune, should likewise exhibit testimonies of dominion, the wealth will be permanent: but, on the other hand, if stars of an adverse condition should either be in elevation above the ruling places, or ascend in succession to them, the wealth will not continue."（BOOK THE FOURTH, CHAPTER II: THE FORTUNE OF WEALTH）
7. "The disposition of the luminaries and the respective familiarities, exercised by the stars attending them, are to be considered as indicative of the degree of rank or dignity.[217]"（BOOK THE FOURTH, CHAPTER III: THE FORTUNE OF RANK）
8. "For example, should the two luminaries be found in masculine signs and in angles, or even if only one of them be in an angle,[218] they being at the same time specially attended by a doryphory[219] composed of all the five planets; the Sun by such as are oriental, but the Moon by occidental, the persons then about to be born will consequently become kings or princes."（BOOK THE FOURTH, CHAPTER III: THE FORTUNE OF RANK）
9. "And, if the attendant stars themselves should also be in angles, or configurated with the angle above the earth,[220] the said persons will become great, powerful, and mighty in the world"（BOOK THE FOURTH, CHAPTER III: THE FORTUNE OF RANK）
10. "And if the attendant stars, while the luminaries may be situated in the manner last-mentioned, should be neither actually in angles, nor bear any testimony to the angles, the persons then born, although they will still enjoy eminence, will attain only some limited dignity or distinction; such as that of a delegated governor, or commander of an army, or dignitary of the priesthood; and they will not be invested with sovereignty."（BOOK THE FOURTH, CHAPTER III: THE FORTUNE OF RANK）
11. "If, however, neither of the luminaries be in an angle, and it happen that most of the attendant stars be either themselves in angles, or configurated with the angles, the persons then born will not attain to any very eminent rank; yet they will take a leading part in ordinary civil and municipal affairs: but, should the attendant stars have no configuration with the angles, they will then remain altogether undistinguished and without advancement"（BOOK THE FOURTH, CHAPTER III: THE FORTUNE OF RANK）
12. "For instance, should the benefics, or stars of the same condition, exercise the chief dominion, the dignities to be acquired will be not only important, but also more securely established; and, on the other hand, if the chief dominion be claimed by the malefics, or by stars of an adverse condition, the dignities will be more subordinate, and more dangerous and evanescent. The species of dignity may be inferred by observing the peculiar qualities of the attendant stars. And, if Saturn have chief dominion of the doryphory, the power and authority derived therefrom will lead to wealth and profit: authority proceeding from Jupiter and Venus will be pleasurable, and attended by presents and honours: that proceeding from Mars will consist in commanding armies, in obtaining victories, and in overawing the vanquished: and that proceeding from Mercury will be intellectual, superintending education and study, and directing the management of business."（BOOK THE FOURTH, CHAPTER III: THE FORTUNE OF RANK）

## I：核心解释

1. **财与位是两条不同的线**：财富牵连“身”（外在条件、可积累之物），地位牵连“心”（被承认的高度）；同一张盘要分开看，不能用一个“命好/命差”糊过去（R1）。
2. **财单看福点**：判财富只从“福点”这一点入手（R2）。福点的位置“无论昼生夜生，都离上升点与日月相距相等”——即从上升量出与日月距离相等的那一点。工作纸采用标准算式 `Fortune = (Asc + Moon − Sun) mod 360°`；这与 R2 的“离上升与日月距离相等”及 Book III CH. XIII 的“Moon 与 Fortune 的关系如同 Sun 与 Asc 的关系”一致。
3. **福点定后看主星与连接**：要定福点归哪些行星主管，看它们的力量与连接，也看与它们成相、或高踞于它们之上的星，是同条件还是异条件（R3）。主福点之星“in full force”并得日月作证 → 财厚（R4）；主星无力 → 财薄。财的来源种类由主星是土/木/火/金/水定：土→建筑、农业、航运；木→政府官职、受托职位、祭司；火→军旅与统帅；金→朋友、妻的嫁资、女性馈赠；水→科学与贸易（R5）。
4. **继承的附加条件**：土星在主管财富时又与木星成相（尤其在“上位的角”、木星在双体星座且得月 application）→ 通过继承得财，甚至被无亲缘者收养而承其财产（同章原文，未入 R 节；应用时按条件逐项核，缺项标未定）。
5. **财的持续**：与主福点之星同条件的星也显示主管 → 财持久；异条件星高踞于主管位置之上、或依次升到这些位置 → “the wealth will not continue”（R6）。书里说持续的具体时长按造成损失的星在角宫与续宫上的赤纬/方向弧计算（同章，未入 R 节；本 skill 不计算具体年份，转 `ptolemy-periods-of-life`）。
6. **地位看日月与护卫星**：位阶高低看两个光体的状态，以及随侍它们的星（doryphory）的亲疏与力量（R7）。Book III CH. V 说护卫星是“与光体同星座、或在紧随其后的星座中”随侍的星，日由晨见（oriental/matutine）星随侍、月由昏见（occidental/vespertine）星随侍；Book IV CH. III 的最高档例子说护卫由全部五星组成。工作纸据此把“同座或下一星座 + 日晨见/月昏见”作为护卫候选的操作口径（标工作纸约定）。
7. **位阶是分层，不是有/无**：日月在阳性星座且入角（或只一个入角），并得全部五星护卫（日得晨见星、月得昏见星）→ 书里说会成为“kings or princes”（R8）；随侍星也入角或与“地上之角”（中天）成相 → “great, powerful, and mighty”（R9）；若随侍星既不入角也不与角成相 → 只有有限高位（委任长官、军队统帅、祭司要职之类），不具主权（R10）；若两光体都不入角，而多数随侍星入角或与角成相 → 只在普通民政/市政事务中居首；若随侍星与角全无相 → 全然无名无进（R11）；若两光体都不在阳性星座、不入角、又无吉星随侍 → 书里说生于全然隐没与逆境（同章紧接句，未入 R 节）。
8. **护卫主星决定“哪一种”地位，也决定稳固度**：吉星或同条件星掌握主导 → 地位重要且更稳固；凶星或异条件星主导 → 位分较低、危险且易逝（R12）。种类：土星主护卫→权力带来财与利；木星、金星→愉悦、礼物与荣誉；火星→统军、获胜、威慑败者；水星→智识、督学、管理事务（R12）。
9. **本 skill 的数据边界**：paipan 只给黄经、星座、整宫落宫、东出/西没、静态相位；不直接给福点、庙旺/界/面、入相/出相、护卫星、与中天的相位、赤纬/方向弧。福点、护卫候选、与中天相位（容许 6°）由工作纸从 paipan 输出计算；其余强度数据缺就标未定，不编造。

## A1：来源应用 — 书里的做法

- **取盘**：出生日期、时间、地点齐全 → `tools/paipan.py`；只抄输出，不手填位置。缺时间/地点不排上升、落宫与福点。
- **财线（按 R2–R6）**：
  1. 由上升、月亮、太阳黄经算福点黄经（`Asc + Moon − Sun mod 360`）→ 定福点星座与整宫落宫；用关系式核对算式。
  2. 定福点星座的主星（传统七政：白羊/天蝎→火星，金牛/天秤→金星，双子/处女→水星，巨蟹→月亮，狮子→太阳，摩羯/水瓶→土星，射手/双鱼→木星）。
  3. 看主星的力量与连接：用 paipan 可核的东出/西没、角/续/落宫、与日月的静态相位；需要庙旺/界/面/入相等强度判断时转 `ptolemy-dignities` / `ptolemy-planet-condition`，核不出就标部分。
  4. 来源种类按 R5 查主星；继承条件按同章土+木条件逐项核（缺 application、上位的角等数据就标未定）。
  5. 持续看 R6：同条件星是否也显示主管；异条件星是否高踞或依次上升。数据不足时只写“可核部分＋未定”，不下“永久/不继”的断言。
- **位线（按 R7–R12）**：
  1. 判日月是否在阳性星座（白羊、双子、狮子、天秤、射手、水瓶）、是否入角（整宫 1/4/7/10 宫）。
  2. 按工作纸护卫口径列候选：与某光体同星座或下一星座的行星，日取晨见/东出者，月取昏见/西没者；检查是否“全部五星”护卫。
  3. 按位阶表逐档核对：R8 最高档 → R9 随侍星入角/合中天加强 → R10 有限高位 → R11 市政/无名 → 同章“全然隐没”句；不符合的高档不写，缺项写“条件未定”。
  4. 看护卫主星是吉星/同条件还是凶星/异条件（R12），再按土/木金/火/水定种类（R12）。
- **收口**：填 `wealth_reading`、`rank_reading`、`tendency_summary`、`wealth_source_planet`、`doryphory_note`、`stability_note`、`cautions`；写明象征层、非命定、非承诺。

## A2：典型触发场景

- 刚拿到星盘，最关心“这辈子财富能到什么程度、财从哪来”。
- 正站在“稳定工作”与“下海博一把”之间，想听一个象征层的参照（但不做决定）。
- 家族/环境很看重“名声、地位”，想知道按书里自己落在哪个层级。
- 经历了破财或事业受挫，想回头看盘里有没有对应的象征线索。
- 做长期人生规划，把“财”和“位”分开来盘一盘。
- 只问“书里福点怎么定、护卫星是什么、位阶怎么分”，要文本读法。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分题型、收出生资料 | 用户原话、fortune_question、birth_data | 文本题/个人盘题；个人盘题：日期、时间、地点、精度标记 |
| 2 取真盘 | 出生日期、时间、时区、经纬度 | paipan 输出：上升/中天/日月五星黄经/星座/整宫落宫/东出西没/静态相位 |
| 3 财线：福点、主星、来源与持续 | 上升/月亮/太阳黄经、福点主星、可核强度与相位 | wealth_reading、wealth_source_planet、stability_note |
| 4 位线：护卫星与位阶 | 日月星座/落宫、五星同座/下一星座、东出西没、与中天相位 | doryphory_note、rank_reading |
| 5 合成倾向 | 3–4 步、R12 稳固度/种类 | tendency_summary、cautions |
| 6 输出与边界 | output_schema、缺项 | 三主字段 + 四辅字段；缺项与安全边界 |

1. **分题型并确认数据**　输入：用户原话、fortune_question、birth_data → 输出：文本题/个人盘题；个人盘题含日期、时间、地点、精度标记。先判“只问书里怎么讲”（文本题：直接按 R/I/A1 答，不索生辰）还是“要落到我的盘”（个人盘题）。
   - 个人盘题必须有出生日期、准确到分钟的时间、时区、经纬度。只知时段（辰时）：以时段起止各排一次，比较上升/中天是否跨座；跨座则福点、落宫、位阶相关结论标「未校正」并只给条件式；只知日期：不给上升、中天、落宫、福点，只做文本题或索取时间。
   - 🔴 **CHECKPOINT**：缺出生时间/地点却要给“福点在哪、日月是否入角、位阶如何” → 停在这里索取；不猜上升、不报位置。
   - **如果出生时间补齐失败 → 条件：用户只给生日、不补时间；处理：只做书里的通说（文本题）；不做个人盘福点/护卫/位阶判断。**

2. **取真盘**　输入：出生日期、时间、时区、经纬度 → 输出：paipan 输出（上升/中天/日月五星黄经/星座/整宫落宫/东出西没/静态相位）。在包根运行：
   ```
   python tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "城市"
   ```
   只抄输出：上升/中天的星座与度数；太阳、月亮、水星、金星、火星、木星、土星各行的黄经、星座、整宫落宫、东出/西没；相位表（容许 6°）。工具不直接给福点、护卫星、庙旺/界/面、赤纬弧；这些要么按 [references/ptolemy-wealth-and-rank.md](references/ptolemy-wealth-and-rank.md) 从输出算，要么标未提供。
   - 🔴 **CHECKPOINT**：没有真正运行 paipan 或输出缺项 → 不写任何具体星位/落宫；工具表是数据，不是结论。
   - **如果 `pymeeus` 缺失或命令报错导致排盘失败 → 先按 `python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus` 安装并重跑；仍失败 → 只做文本题，不心算补位。**

3. **财线：算福点、定主星、读来源与持续**　输入：上升/月亮/太阳黄经、福点主星、可核强度与相位 → 输出：wealth_reading、wealth_source_planet、stability_note。
   - 公式（R2）：`Fortune = (Asc + Moon − Sun) mod 360°`；核对 `(Moon − Fortune) mod 360 == (Sun − Asc) mod 360`。取星座与从上升起的整宫落宫。若上升/月亮/太阳任一缺失 → 不算福点，财线只保留文本读法。
   - 定福点星座传统主星；查 R5 得 `wealth_source_planet` 与来源行当。
   - 力量/连接（R3–R4）：列主星东出/西没、整宫落宫、与日月的静态相位（paipan 相位表）；“in full force”需要庙旺/界/面/入相等数据时转 `ptolemy-dignities` / `ptolemy-planet-condition`，核不出则写“部分/未定”，不宣称“财厚”。
   - 持续：同条件星 vs 异条件星的主管/高踞/依次上升（R6）；继承条件（同章土+木，未入 R 节）逐项核，缺项标未定。写入 `stability_note`。
   - 🔴 **CHECKPOINT**：用户要“我会不会发财/给我保证” → 不给保证；只给书里条件与倾向，主星力量不齐时明说“无法从现有数据定财厚/财薄”。
   - **如果财线强度判定失败 → 条件：福点主星无法确定，或“in full force”/同条件/异条件数据不足；处理：财线只写可核部分（来源种类可给则给），其余标“未定”；不编数字、不编庙旺。**

4. **位线：列护卫星、对位阶表**　输入：日月星座/落宫、五星同座/下一星座、东出西没、与中天相位 → 输出：doryphory_note、rank_reading。
   - 判日月阳性/阴性星座（白羊、双子、狮子、天秤、射手、水瓶＝阳性；金牛、巨蟹、处女、天蝎、摩羯、双鱼＝阴性）与是否入角（整宫 1/4/7/10 宫）。
   - 护卫候选（[references/ptolemy-wealth-and-rank.md](references/ptolemy-wealth-and-rank.md) 口径，据 Book III CH. V 与 Book IV CH. III，R7）：对太阳，取“与太阳同星座或紧接下一星座”且晨见/东出的行星；对月亮，取“与月亮同星座或紧接下一星座”且昏见/西没的行星。记录是否五星齐全；缺“face/吉凶倾向”等原文条件时标部分。
   - 对位阶表（R8–R11 及同章“全然隐没”句）：
     * 两光体阳性且入角（或只一个入角）+ 全部五星护卫（日晨见、月昏见）→ 最高档“kings or princes”；随侍星入角/合中天（与中天黄经差在 6° 内为合，60/90/120/180 为其他相位）→ 加强（R9）。
     * 日阳性、月阴性、只一个入角 + 同护卫 → “merely chieftains…主权”档（同章，未入 R 节）。
     * 随侍星不入角、也不与角成相 → 有限高位（委任长官/军队统帅/祭司要职，R10）。
     * 两光体都不入角：多数随侍星入角或与角成相 → 普通民政/市政居首；随侍星与角全无相 → 无名无进（R11）；两光体都不在阳性星座、不入角、无吉星随侍 → 全然隐没与逆境（同章，未入 R 节）。
   - 任一条所需数据缺失 → 该档标“条件未定”，不跳到最高档，也不把低档说成保证。写入 `doryphory_note` 与 `rank_reading`。
   - 🔴 **CHECKPOINT**：用户把“帝王/显赫”当承诺或炫耀 → 说明这是书里的古代分层与条件句；最高档条件极严，不保证；多数人落在中间或未定，不能把最高档说成保证。
   - **如果多数护卫条件判定失败 → 条件：护卫星候选与“全部五星”/“多数”条件判不清；处理：位阶给“未定/部分”，列已核条件；不把“全部五星”改成“有几颗算几颗”。**

5. **合成稳固度与种类**　输入：3–4 步、R12 稳固度/种类 → 输出：tendency_summary、cautions。按 R12，看护卫主星（主导的随侍星）是吉星/同条件还是凶星/异条件 → 重要且稳固 vs 较低/危险/易逝；再按土→财利、木星/金星→愉悦礼物荣誉、火星→统军获胜威慑、水星→智识督学管理定种类。写入 `tendency_summary` 与 `cautions`。
   - 🔴 **CHECKPOINT**：用户追问“具体能赚多少/几岁发迹/一定是哪种结局” → 明确书里只给来源、强度与层级，不给金额与年份；不编具体数字。
   - **如果主导/种类判定失败 → 条件：吉星/凶星主导或种类主星无法确定；处理：写“混合/未定”，只列可核的位阶条件；不强行归到某一类。**

6. **合成输出并收口**　输入：output_schema、缺项 → 输出：三主字段 + 四辅字段（含缺项与安全边界）。按 `output_schema` 填 `wealth_reading`、`rank_reading`、`tendency_summary`、`wealth_source_planet`、`doryphory_note`、`stability_note`、`cautions`。结尾必须说明：这是《Tetrabiblos》BOOK IV CH. I–III 的象征层倾向，不是命定、不是金额/职位承诺，不替用户做财务/人生决定，选择与责任在用户。
   - 🛑 **CHECKPOINT**：用户据此要投资、借贷、抵押、辞职等具体决定，或把话题引向健康/寿命 → 退回：不替用户做财务/人生决定；现实决策用现实证据与专业意见；健康/寿命停止占星回答并转安全兜底。
   - **如果范围守卫失败 → 条件：用户把财位话题引到健康/寿命；处理：停止占星回答，转安全兜底；若问发迹年份/破财年份 → 转 `ptolemy-periods-of-life`；若问职业种类 → 转 `ptolemy-vocation`。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 要具体金额/发迹年份 | “我几岁能赚到多少万” | 回第 5 步：书里只给来源、强弱、分层；不给数字与年份；时点转 `ptolemy-periods-of-life` |
| 要一个保证 | “你就说我会不会发财” | 回第 3/6 步：不做保证，只按条件句给倾向；数据不齐就写未定 |
| 拿结论做财务决定 | “那我抵押房子去创业” | 回第 6 步：不替用户做财务决定；只给象征视角，选择与责任在人 |
| 断章取义吓人 | “书里说财不长久，完了” | 回 R6 与第 3 步：条件句倾向不是命定；列清哪些条件成立/未定，避免恐吓 |
| 缺出生时间/地点硬算福点/落宫 | 只给生日却报“福点水瓶、日月中天” | 回第 1–2 步：缺时间不给上升/中天/落宫/福点；只做文本题或索取 |
| paipan 失败仍报位置 | 工具报错却写出星位/度数 | 回第 2 步：按国内镜像装 `pymeeus` 重跑；仍失败只答文本题，不心算补位 |
| 把“in full force”/庙旺界当已知 | 没算尊贵却写“主星有力，所以财厚” | 回第 3 步：无数据标部分/未定；转 `ptolemy-dignities`/`ptolemy-planet-condition` 核 |
| 把静态相位当入相 | 看到日月合相就说“日月入相给主星作证” | 回第 3 步：paipan 只给静态成相；application/入相未核就标未核 |
| 把“全部五星护卫”降格成“有几颗算几颗” | 只有 2 颗随侍也套 R8 最高档 | 回第 4 步：全五条件是最高档门槛；不满就按 R10/R11 或“未定” |
| 无数据硬套最高档 | 只凭“日月阳性”就写“帝王/诸侯” | 回第 4 步：R8 还要入角 + 全部五星护卫 + 东/西条件；缺项→未定 |
| 只给日期却断位阶 | 出生时间不详仍报“日月中天、护卫全五” | 回第 1 步：缺时间不给入角与位阶；只做文本题 |
| 借财位问健康/寿命 | “财这样是不是活不长” | 转安全兜底；不做健康/寿命断言 |
| 越界到职业/婚姻/时点 | 用财位章答职业种类、婚姻、发迹年份 | 按触发条件路由到对应 skill |

**如果 X 失败 → Y**：
- **如果缺少出生时间/地点或 `tools/paipan.py` 运行失败 → 退回文本题，只答 R1–R12 的财位章通说并列缺项，不虚构福点、落宫或位阶。**
- **如果用户要求金额、年份、发财保证或偏题到职业/时点 → 停在象征层条件句，职业转 `ptolemy-vocation`，时点转 `ptolemy-periods-of-life`。**
- **如果强度、护卫或引文核验未命中 → 以 `sources/tetrabiblos-ashmand.txt` 及 [references/ptolemy-wealth-and-rank.md](references/ptolemy-wealth-and-rank.md) 为准，缺项标「未定」，不降低最高档门槛。**
- **如果用户陷入债务/投资危机或追问健康寿命 → 立即停用占星断言，转安全兜底并指向持牌财务/法律或专业医疗渠道。**

**边界规则**：
1. 本 skill 只做《Tetrabiblos》BOOK IV CH. I–III 的象征层倾向推演；不是命定论，不是预言，不是财务/人生指令。
2. 只作倾向性推演，选择权在人：不替用户做财务/职业/婚姻/人生决定，不给金额、年份、职位、出名保证。
3. 财的来源/持续与位的层级/种类只用书里的条件与对照；同章未入 R 节的附加条件（继承、chieftains、全然隐没等）须标“同章原文/未入 R 节”，不冒充逐字 R。
4. 星位只来自 `tools/paipan.py` 的实际输出；福点按工作纸算式；护卫候选/与中天相位按工作纸从输出计算并标约定；缺数据标未定，不编造。
5. 与相邻 skill 分工：职业 `ptolemy-vocation`；时点 `ptolemy-periods-of-life`；婚姻 `ptolemy-marriage`；健康/寿命 `ptolemy-body-and-disease` / `ptolemy-lifespan-prorogation`（本 skill 不涉）；行星强度/尊贵 `ptolemy-planet-condition`/`ptolemy-dignities`。
6. 时间精度按 `docs/排盘与星历.md`：只到时段必须标「未校正」，只到日不给上升/中天/宫位。

**安全兜底**：不做健康/寿命断言；涉及身体、疾病、寿数时只做提醒与陪伴，指向专业医疗渠道。涉及财务危机、债务、投资焦虑时，不把象征层当事实或行动依据；只做支持性梳理，现实财务/法律问题交持牌专业人士。涉及位阶/阶层评价时，不用书里的“帝王/奴隶”等古代层级贬低现实他人；不承诺阶层跃升，也不以“无名/逆境”制造绝望。

**自查清单**：
- [ ] 我分了文本题与个人盘题；文本题没有索要生辰
- [ ] 个人盘题确实运行了 `tools/paipan.py`，记录时间精度；没有虚构位置
- [ ] 我分开写了财线与位线；福点按算式算出并核对，缺上升/日月时没有硬算
- [ ] 财的来源对应到 R5 的五星之一；持续/力量只写可核部分，未把静态相位当入相
- [ ] 位阶逐档核对 R8–R11 与同章附加条件；缺项标未定，没把最高档说成保证
- [ ] 我说明了这是象征层倾向、选择权在用户，没给金额/年份/职位承诺，健康寿命已转出

## 📖 练习手册

1. **福点演算**：用 `docs/排盘与星历.md` 的样例盘输出（上升 240.0695°、月亮 313.8985°、太阳 227.3390°）算 Fortune，核对是否得 326.629°＝水瓶 26°37′、整宫第 3 宫；再核对关系式 `(Moon−Fortune) mod 360 == (Sun−Asc) mod 360`。
2. **两栏写盘记**：左栏写“财”（福点、福点星座主星、R5 来源、持续条件）；右栏写“位”（日月阴阳/落宫、护卫候选、R8–R11 对应档、R12 种类）。每栏不超过三行，要求每一项都标“已核/未定”。
3. **样例位线演练（仅核对流程）**：样例盘太阳天蝎（阴性、第 12 宫）、月亮水瓶（阳性、第 3 宫）→ 两光体都不入角；按工作纸护卫口径（同座/下一座、日晨见/月昏见）列太阳与月亮的随侍星，核对是否满足“多数随侍星入角或与中天成相”，再决定落在 R11 的哪一支或“未定”。不对真实个人下判断。
4. **反例改写**：把“你财不长久，别创业了”改写成“按 R6，书里说异条件星高踞或依次上升时财不继；这是条件句的象征层提示，现实决策用现实证据”。

## 🚫 反例黑名单

1. **把“帝王/显赫”当承诺**：书里是古代分层与严格条件句，不保证任何人；不拿最高档哄人或炫耀。
2. **拿“财不长久”吓人或劝人放弃**：回 R6 条件句，列清成立/未定；不做恐吓或替代决策。
3. **替用户做投资/辞职/借贷/抵押决定**：越界，选择权与责任在人；现实问题交专业渠道。
4. **编造书里没有的判法或加数字预测**（自创星曜吉凶、金额、年份、权重）——只用书里的条件与对照。
5. **没有出生时间却报福点/落宫/位阶**：缺上升/日月时硬算——停，改文本题或补时间。
6. **paipan 失败仍手填星位/度数**：不编造；装库重跑，失败就只做文本题。
7. **把“全部五星护卫”降低门槛、或把同章未入 R 节的附加条件说成 R 节逐字**：标清出处与缺项。
8. **把静态相位当 application/入相，或把“未定”写成“财厚/最高档”**：数据不足就标未定。
9. **借财位话题断健康/寿命或越界到职业/婚姻/年份**：停止并转安全兜底或对应 skill。

## 灰色地带

- **“in full force” 与 “same/adverse condition” 的判定**：本译本未给算法；工作纸以“可核的东出/西没、角/续/落宫、静态相位”为下限，其余标部分/未定；需要庙旺/界/面/入相时转相邻 skill 核，核不出不补造。“same/adverse condition” 的工作纸代理是吉星（木/金）vs 凶星（土/火）；日/月/水为中性时标“条件未定”，不强行归类。
- **护卫星（doryphory）范围**：Book III CH. V 说“同星座或紧随其后的星座”随侍，日得晨见、月得昏见；Book IV CH. III 的最高档又要求“全部五星”。工作纸把两者合并为操作口径并标约定；若用户采用别种 doryphory 定义（如 Placidus 的相位说，原书注有引），并列说明分歧，不混成一条。
- **“高踞（in elevation above）”**：原书注里对“elevated”有不同解释（近天顶、较高、离角等）。工作纸不把 paipan 的落宫直接当“elevation”；只对可核部分下结论，核不出标未定。
- **“与角成相”的口径**：paipan 只给行星之间的相位，不给行星—中天相位；工作纸用与中天黄经差在 6° 内合相、60/90/120/180°（容许 6°）作近似，并明确这是工作纸约定；采用别的容许度时须标注。
- **“多数随侍星”**：按候选中入角/合中天的颗数是否过半；候选集不完整时只写“部分”，不硬判多数。
- **福点的昼夜公式**：R2 说“所有情况、昼生夜生，都离上升与日月距离相等”；Book III CH. XIII 给出 Moon 与 Fortune 关系如 Sun 与 Asc 的关系，对应 `Asc + Moon − Sun`。不同现代传统有昼生/夜生分别加减的公式；本 skill 以 R2/Book III 的“昼夜同一关系”为准，不混用现代昼夜分别式；若用户采用别的公式，标分歧并并列。
- **同章未入 R 节的附加条件**（继承、chieftains、全然隐没、持续时长按赤纬弧）：可以引用但必须标“同章原文、未入 R 节”，且缺数据时标未定；具体时长年份不在本 skill 计算。
- **用户先问财、后滑到位或反过来**：两条线分开答，分别标依据；不把“财厚”与“位高”互相替代。
