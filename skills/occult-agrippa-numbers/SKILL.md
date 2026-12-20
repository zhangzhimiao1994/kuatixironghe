---
name: occult-agrippa-numbers
description: 当用户显式请求阿格里帕（Agrippa）西方秘学，并问及「数、比例、和谐」——数为万物之根、形式数与口说数之分、行星方阵（magic squares）的阶数与和数、Diapason/Diapente/Diatessaron 等音程、人体与宇宙的数比——时使用；依据《Three Books of Occult Philosophy》Book II 的原文，给出处、条件、算例与边界，把书里的效果声称标为书内说法。
input_schema:
  required: [user_message]
  optional: [question, number_or_square, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·数、比例与和谐

**来源**：`sources/agrippa-three-books.txt`（Henry Cornelius Agrippa《Three Books of Occult Philosophy》1651 年英译 OCR）｜证据等级：firsthand（R 节原句）/ inference（凡推断均标「推断」）｜速查表与工作纸：[references/occult-agrippa-numbers.md](references/occult-agrippa-numbers.md)

## 触发条件

⛔ **硬闸门（先看这条）**：只有用户显式点名「阿格里帕 / Agrippa / Three Books of Occult Philosophy / 西方秘学」，或直接问本 skill 的主题词（Agrippa 数论、行星方阵 magic square、数的力量、diapason/diapente/diatessaron、人体与宇宙的数比）时才进入；术语问句算显式。泛化词（数字、能量、频率、和谐、平衡、魔法、占星、神秘学）单独出现不算；其他体系（八字、紫微、风水、塔罗、星座运势、数字命理）不算。**闸门没过，整行不显示。**

**应该触发**：
- 「Agrippa 为什么说数是万物的根？Book II 哪一章讲的？」
- 「《Three Books of Occult Philosophy》里数、比例、和谐是什么关系？给我原文和出处。」
- 「阿格里帕的行星方阵怎么排？土星方阵每行和是多少？」
- 「解释这句：Harmony alfo, and voices have their power by, and confift of numbers, and their proportions.」

**不应触发**：
- 「只报生日，帮我算生命灵数 / 排个盘。」——没有点名 Agrippa 或西方秘学，属泛化数字命理或其他体系。
- 「用塔罗 / 八字 / 风水 / 星座运势看这段关系。」——其他体系结论。
- 「量子频率共振改运是不是真的？」——泛化神秘学/现代玄学话术，没点名原书。
- 「阿格里帕的天使等级怎么排？」——主题是灵体，交给 `occult-agrippa-spirits` 的闸门判。

**与相邻主题的分界**：本 skill 只管「数—比例—和谐—方阵算术」的文本与可核对计算。择时本命盘、行星时刻属 Book II ch 29–34 的择时题；符印/图像属 images；神名属 divine-names；天使/魔鬼等级属 spirits。混合问题拆开答，不把别题结论塞进数论。

## R：原文锚点

说明：以下 12 条是 `sources/agrippa-three-books.txt` 的连续 OCR 原文（只把换行折叠为空格；长 s 印作 f、断行连字符、页眉噪声与替换符照录），引文后的「— Book … chap. …」是该段所在卷章。中文解释一律放在 I 节，不混入引文。另：凡标 Book II, chap. 22（行星表章）的引文，该章标题在本 OCR 正文里缺章号、书末目录又把章号误作 chap. 25；本 skill 按正文前后章序（ch 21→ch 23）与通行章题定作 Book II, chap. 22。

1. Everinus Boethius faith, that all things which were firft made by the nature of things in its firt Age, feem to be formed by the proportion of numbers, for this was the princi: pall pattern in the mind of the Creator. — Book II, chap. 2
2. Again, all things that are, and aremade, fubfift by, and receive their vertue from numbers. — Book II, chap. 2
3. Harmony alfo, and voices have their power by, and confift of numbers, and their proportions, — Book II, chap. 2
4. all fpecies of naturall things, and of thofe things which are above nature, are joyned together by certain numbers : which Pythagoras fecing, faith , that number is that by which all things confift , and diftribures each vertue to each number. — Book II, chap. 2
5. By it is there a way made for the fearching out,and underftanding of all things knowable. — Book II, chap. 2
6. there lyes wonderfull efficacy, and vertue in num- bers,as well to good asto bad, not only moft eminent Philofephers do unanimoufly teach, but alío Catholike Doctors, and efpecially Hierom, Aujftin, Origen, Ambrofe, Gregory of Nazianzen , Athanafins ; Bafilius, Hilarins, Ru- banus, Bede, and many more confirm. — Book II, chap. 3
7. neither is the maturall number here confidered, but the formal! confideration that isin the number. And let that which we fpake before, alwaies kept in mind, vx. that thefe powers are not in vocall, 'or numbers of merchants buying, and felling, but in rationall, formall,and naturall ; — Book II, chap. 3
8. Harmony alfo is not deftitute of the gifts of the - Stars ; for itis a moft powerful imaginer of all things, which whilft ic follows opportunely the Celeftial bodies, doth wonderfully allure the Celeftial influence, — Book II, chap. 24
9. we fhall not deny, that there isin Sounds a vertue to receive the heavenly gifts ; if with Pythagoras and Plato. we thought the heavens to confift by an Harmonial compofition, and to rule and caufe all things by Harmonia! Inftrument, — Book II, chap. 25
10. man is themoft beautifull and perfecteft work of God, and his Image, and alfo the leffer world; therefore he by amore perfect compofition, and fweet Harmony, and more füblime dignity doth contain and maintain in himfelf numbers, meafures, weights, motions, Elements, and all other things which are of hiscompofition ; — Book II, chap. 27
11. Moreover God himfelf taught. ZVo45 to build the Arke according to the meafure of mans body, and he made the whole fabrick of the world proportionableto mans body; — Book II, chap. 27
12. The wife Ancients therefore knowing that the Harmonious difpofitions: the complexions of men, did not in vain ufe Mufical. founds and fingings,as to confirm the health of the body;and reftore it being loft, fo to bring the minde to wholfome manners, untill they make a man futable to the Celeftial Harmony, and make him wholly Celeftial. — Book II, chap. 28

## I：核心解释

1. **数的位置（R1、R2、R4、R5）**：这里说的 number 不是现代算术对象，而是造物秩序里的形式性中介。R1 引 Boethius（OCR 作 Everinus Boethius）说万物按数的比例受造，数是造物者心中的首要范型（R1 原文 OCR 作 pall pattern）；R2 说万物由数维系、从数得德性；R4 说自然物与超自然物由特定数目相连，数把各自的德性分给每个数；R5 把数说成通往「一切可知之物」的路。这四句合起来才是原书的数论，单取一句容易读成「数字有魔力」的口号。
2. **关键区分：形式数 vs 口说数（R7）**：R7 自己划了界——被考察的不是「vocall」的数，不是商人买卖的数，而是「rationall, formall,and naturall」的数。R3 把和声与声音也收进「数与比例」的链条。解释任何「数有力量」的问题，先问清用户说的是哪一层；把 Book II 的 formal number 直接套到生命灵数、数字能量、价格数字上，是跨框架误用。
3. **数—比例—形体—和声（R3、R4、R8、R9、R12）**：R3 说和声与声音的力来自数及比例；R4 说万物靠数相连；R8 说和声若适时追随天体，会「wonderfully allure the Celeftial influence」；R9 明确把「声音能接收天赐」挂在条件上（「if with Pythagoras and Plato…」）；R12 说古人用音乐与歌唱调身、调心，把人调到与天体和谐。注意 R9 是条件句，R8、R12 是原书对和声效力的陈述，不是无条件的现代声学结论。
4. **宇宙—人体的比例（R10、R11）**：R10 说人是上帝最美、最完美的作品、是小世界，自身包含数、量、重量、运动、元素；R11 说上帝按人体比例造方舟，整个世界也「proportionableto mans body」（R11 原文 OCR 连写）。这是对应论（correspondence）的文本表述，不是现代人体测量学或宇宙学；引用时保留「书中说 / 古人说」的归属。
5. **音程与天体的对应（不在 R，属 Book II, chap. 26）**：ch 26 把行星与音程/音色相配：Saturn、Mars、Moon 偏「voice」而非 harmony，Saturn 低沉迟滞、Mars 粗厉、Moon 居中；Jupiter、Sol、Venus、Mercury 属和声，Jupiter 得八度加五度，Sol 得八度，Venus 得五度，Mercury 得四度。这是 R8、R9、R12 的上下文；要引用就标 Book II, chap. 26，不要塞进 R 节冒充原句。
6. **行星方阵可核对的部分（Book II, chap. 22，非 R）**：七行星各有方阵：Saturn 3×3（每行/对角线 15，总和 45）、Jupiter 4×4（34 / 136）、Mars 5×5（65 / 325）、Sun 6×6（111 / 666）、Venus 7×7（175 / 1225）、Mercury 8×8（260 / 2080）、Moon 9×9（369 / 3321）。阶数 n 的方阵用 1…n² 填满时，每行和 = n(n²+1)/2，总和 = n²(n²+1)/2，这些数值可直接算术复核。ch 22 同时说：这些表意在表现「神圣数序」的像，其上列 divine names，配一个 Intelligence（向善）与一个 spirit（向恶），并由这些数画出 Saturn 及其灵体的 seal/Character；**物质数字与图形本身只「reprefentatively」（即 representatively）起作用，真正起作用的是它们所指的形式数、智性与神圣 numerations**（Book II, chap. 22）。所以「方阵算术对」与「功效被证」是两件事。
7. **证据等级**：R6 是「许多哲学家与教父都说数有力量」的历史陈述，并夹有病案式轶闻；R8、R9、R12 是古人的和声/身心修炼说法。可核对的是：原文说了什么、章号、方阵算术、书里自设的条件与限制。不可核对的是超自然效力与现代疗效——涉及健康只作「书中说法」转述，现实决定交回专业意见。
8. **版本与 OCR**：本 skill 以这份 1651 年英译 OCR 为准；长 s 作 f、断行连字符、页眉页脚混入正文、� 替换符是源文本现状。章号据正文标题与书末章节表；R 只标能在这份 OCR 里定位的章。若用户引现代译本或不同章号，两说并列并各标版本，不悄悄替原书改号。

## A1：来源应用

先把问题落到「问的是哪一种数」：定义/命题、术语辨义、和声与音程、方阵计算、择时应期。再按下表取原文、做能核的动作：

| 用户题型 | 先取哪条 R | 具体应用动作 | 交付物 |
|---|---|---|---|
| 数为什么重要 / 原书数论 | R1、R2、R4、R5 | 用 2–3 条拼出「形式性中介」的论证链 | 原句 + 中译 + Book/chapter |
| 「数有力量」到底指什么 | R3、R7；用 R6、R8、R12 作语境 | 先判 formal vs vocal；把「善/恶」读成功效方向，不读成道德善恶 | 两类数的对照 + 条件 |
| 和声为什么能影响人 | R8、R9、R12 + ch 26 音程表 | 先抄 R9 的 if 条件，再给 ch 26 的行星—音程对应 | 条件句 + 对应表 + 书内归属 |
| 行星方阵的数值 | Book II, chap. 22（非 R） | 用公式算每行和与总和，再与书中数值对照；另标「书中对表的用法声称」 | 算式 + 数值表 + 证据等级 |
| 具体应期 / 哪年发生 | 本 skill 无对应 R | 明说数论不决定择时；择时条件在 Book II ch 29–34，缺时刻/地点/盘面就列缺 | 缺项清单 + 章号线索 |

**示例（假设问题：土星方阵为什么每行是 15、总和是 45？）**
- perspective：这是 Book II, chap. 22 的方阵算术题，先回答数值，再区分书里的用法声称。
- insight：ch 22 说 Saturn 的表是 3×3 方阵，含 9 个数，每行、每列、每条对角线都为 15，总和 45。算术核验：1+…+9 = 45；45 ÷ 3 = 15。同章说这类表上列 divine names，配一个 Intelligence（向善）与一个 spirit（向恶），并由这些数画出 Saturn 及其灵体的 seal；又说物质数字与图形只表象性地起作用。
- action：写出 3×3 方阵与两条算式；标出处 Book II, chap. 22；把「佩带/刻板有什么效果」归为书内声称，不作现实承诺。
- condition_match：用户问的数值对得上 ch 22 的 Saturn 表；missing_info：若要问具体某天的择时，需补时间、地点与行星时计算。

## A2：典型触发场景

1. **文本定义题**：用户拿着中译或英文问「Agrippa 说数是万物由之维系者，怎么理解？」→ 取 R4（Pythagoras 句）、R2，按「形式因/秩序」解释，标 Book II, chap. 2。
2. **术语核对题**：用户问「他说 numbers 有力量，是不是数字命理？」→ 取 R7 划清 vocal/formal；再引 R6 的古代权威清单说明原书语域，指出与数字命理不是同一套框架。
3. **方阵计算题**：用户要给 Mars 或 Sun 方阵验证数值 → 用 ch 22 的阶数、每行和、总和，列出公式逐步算；顺带说明与行星择时、符印制作的分界。
4. **误读纠偏题**：用户说「Agrippa 已证明音乐能治病」→ 用 R12 的「古人并非徒然使用音乐与歌唱」这一归属与 R9 的条件句，改成「书中转述古人说法」；医疗决策不按文本下判。
5. **混合题**：用户问「我的出生盘和行星方阵怎么配？」→ 先答方阵部分（ch 22 算术），再说明本命盘与择时属别的条件集，缺出生时间、地点与宫位资料就列缺，不硬配。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入；命中的显式词 |
| 2 分题型 | 问题 | 题型（定义/术语/和声/方阵/择时）+ 所需章节 |
| 3 取原文 | 题型 | 1–4 条 R 编号 + Book/chapter；无对应 R 时给章号线索 |
| 4 拆条件 | R 原文 | 「书中断言 / 前提 / 未说 / 现代事实状态」四栏 |
| 5 计算或解释 | 条件表 + 用户数字/句子 | 算式或中译解释；条件化表述 |
| 6 收口 | 以上全部 | perspective / insight / action + condition_match / missing_info |

1. **过闸门**　输入：用户原话 → 输出：是否进入 + 命中的显式词。
   - 确认用户显式点名阿格里帕/Agrippa/Three Books of Occult Philosophy/西方秘学，或直接问本主题词；确认问的是数、比例、和谐、方阵或数比。
   🔴 **CHECKPOINT**：只有「数字、能量、频率、平衡、和谐、魔法、神秘学」这类泛化词吗？是 → 本 skill 整行不显示。
   **如果泛化词单独出现 → 不激活，不输出任何「按阿格里帕」的答复。**

2. **分题型与范围**　输入：用户问题 → 输出：题型归类（定义/术语/和声/方阵/择时）+ 所需章节范围。
   - 把问题归入五类之一；若含择时、命盘、符印、神名、灵体，拆出本 skill 的部分，其余只标章号范围与缺项。
   🔴 **CHECKPOINT**：这是纯文本题吗？纯文本题只给问题与文本范围，不索要出生时间、地点或盘面。
   **如果用户要求「直接给一个确定结论和年份」→ 先列缺（时间、地点、盘面/文本依据），明说本 skill 的原文条件不足以定年份，不给猜测值。**

3. **取原文**　输入：题型归类 → 输出：1–4 条 R1–R12 编号 + Book/chapter（速查见 [references/occult-agrippa-numbers.md](references/occult-agrippa-numbers.md) §A1–§B）。
   - 从 R 节选 1–4 条最贴近的原句；逐条抄 R 编号与卷章，不现场改写英文，不补引文。R 节没有的句子（如某行星专章、方阵构造细节）只给「Book II, chap. X」的章号线索与查法。
   🔴 **CHECKPOINT**：引文是否是 R 节的逐字内容（含 OCR 的 f、断词与符号）？章号是否与 R 条尾一致？
   **如果找不到对应 R → 明说「本 skill 的 R 节未收该句」，只给章号范围与还缺什么，不造英文句、不造章号。**

4. **拆条件**　输入：已选 R 原文 → 输出：四栏条件拆解表（填写入 [references/occult-agrippa-numbers.md](references/occult-agrippa-numbers.md) §C1）。
   - 每条 R 写成四栏：①书中断言（用「书中说」起句）；②前提/条件（R9 的 if、R7 的 formal 限定、R8 的 follows opportunely 条件）；③书中未说（例如没有给出现代实验、剂量、诊断）；④现代事实状态（未证/历史陈述）。把 R6 的「as well to good asto bad」写成「对善对恶两类效果都声称有效」，不作道德二元读法。
   🔴 **CHECKPOINT**：有没有把「书中声称」写成「事实是」？有没有把 formal number 与口说数字混用？
   **如果用户要求证明超自然效力 → 把回答限定为「可核对部分（原文+章号+算术）」与「书内声称（未证）」两栏，并给出书中自设的条件，不签效果保证。**

5. **计算或解释**　输入：条件表 + 用户数字/句子 → 输出：方阵算式（对照 [references/occult-agrippa-numbers.md](references/occult-agrippa-numbers.md) §A2）或中译条件化解释。
   - 方阵题用公式 n(n²+1)/2 与 n²(n²+1)/2 逐步算，并列出书中数值；单个数字（1–12）题先定位 Book II ch 4–14 的专章（Seven=ch 10、Eight=ch 11、Nine=ch 12、Ten=ch 13、Eleven/Twelve=ch 14），只转述该章实际内容，不凭印象补象征。和声题先复述 R9 的条件，再给 ch 26 的行星—音程对应。
   🛑 **CHECKPOINT**：数值是否真的算出并复核？是否标了「算术可核」与「效力声称」的差别？
   **如果是医疗/健康问题 → 只转述 R6、R12 的书中说法并标历史语域，具体诊断、用药与治疗交回合格专业人士；文本本身不构成医疗处方。**

6. **收口**　输入：条件表 + 计算/解释结果 → 输出：perspective / insight / action + condition_match / missing_info。
   - 按 output_schema 输出——**perspective** 一句说明是文本题/计算题与所用卷章；**insight** 2–4 条，每条带（R编号，Book/chapter）；**action** 1–3 个可核对动作（回查原文、算方阵、列缺项）；**condition_match** 写哪条条件对上；**missing_info** 写缺什么。最后过自查清单。
   🔴 **CHECKPOINT**：是否只用了 R 节 12 条与标注的章号？是否给了具体年份/终身断语/效果保证？是否把 OCR 当校勘本？
   **如果收口时出现效果保证、具体应期或终身断语 → 整段删去，改成「按书中条件，…；现实效果未证；缺项为…」。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 formal number 当成随便什么数字 | 用生命灵数、价格、门牌号套 R1–R5 | 回到 R7：原书排除 vocall / 商人买卖的数；先问是 formal 还是 vocal |
| 把「数有力量」写成现代科学或医疗承诺 | 「数能治病，所以每天念七遍…」 | R6、R12 只作历史转述；可核对的是算术与文本，不签疗效 |
| 把方阵算术当成魔法效力证据 | 「Sum=45，所以必然改运」 | 分开两栏：算术可核；效力属 ch 22 的书内声称，未证 |
| 把 R9 的条件句读成无条件断言 | 「Agrippa 说声音一定能接收天赐」 | 保留 if 从句与「with Pythagoras and Plato」归属，改成条件式 |
| 把「good / bad」读成道德善恶 | 「数字分善数恶数」 | 原文 as well to good asto bad 指效果方向，不是道德分类；用 R6 原文说明 |
| 引文写成现代英文或自行补句 | 「Agrippa says numbers rule all things.」 | 只引 R 节 OCR 原句；现代英文只作翻译并标「译」 |
| 章号/版本乱标 | 把 ch 26 的音程写成 Book III，或给不存在的章 | 用 R 条尾章号；R 未收的只给可核章号；版本冲突两说并列 |
| 忽视 OCR 质量 | 把 f 当拼写错误直接改成 s 并称校勘 | 照录原文并说明 OCR；需校勘时标「需页图/他本另核」 |

**如果 X 失败 → Y**：
- 如果用户拿数字命理/能量学框架来问 → 先区分两套框架，再用 R7 的原书分类说明 formal number 的范围；不把两套术语合成一句。
- 如果用户要求判定某人命数 → 本 skill 不做个人命数判读；改为「原文条件 + 缺项」，并把命盘问题交回择时/命盘部分。
- 如果用户要求「保证有效」的方阵用法 → 只给 ch 22 的表结构与算术，把效果声称标为书内说法；不给操作承诺。
- 如果引文在 R 节找不到 → 只给章号范围，标「R 节未收」，不造引文。
- 如果问题超出数论（择时、图像、神名、灵体）→ 标出主题边界与对应卷章，不硬答。
- 如果数据不全又要确定年份 → 列缺并停在边界；不给年份或终身结论。

**边界规则**：
1. 只给原书文本条件、算术与读法；不作「一定/必然/科学证明/已灵验」的断言，不承诺超自然效果或现代疗效。
2. 不替用户做医疗、用药、法律、投资、婚育或职业决定；涉及当下健康与安全风险时，把话题落回专业意见与陪伴。
3. 缺数据照实列缺；不补章号、引文、数值或出处；OCR 与校勘问题照实标。
4. 用户自带的现代框架（数字能量、量子、频率）不冒充 Agrippa 原书内容；如要比较，单列「用户框架」与「原书框架」。

**自查清单**：
- [ ] 是否显式点名了 Agrippa/西方秘学或本主题词？
- [ ] 是否先分了 formal vs vocal number（R7）？
- [ ] 所引英文是否逐字来自 R 节、章号与 R 条一致？
- [ ] 是否把「算术可核」与「效果声称」分栏？
- [ ] 是否避免具体年份、终身断语、疗效与效果保证？
- [ ] 是否按 output_schema 给出 perspective/insight/action 与 condition_match/missing_info？

## 📖 练习手册

1. 不看 I 节，写出 R7 区分的两类数，并解释为什么「商人买卖的数」被排除在「效力」讨论之外。
2. 用公式算出 Mars 5×5 方阵的每行和与总和，再对照 Book II, chap. 22 的数值；把你的算式写成两行，标明哪一步是算术、哪一步是原书声称。
3. 把 R9 改写成一个「如果…那么…」的现代中文条件句，并写出它的前提来自谁。
4. 找出一句把 R8 或 R12 说成「音乐一定能治病」的误读，改写成带「书中说/古人说」与证据等级的版本。
5. 若用户只给「我生日是某月某日」并要求按本 skill 给结论，写出你的第一步响应（应含闸门判断与缺项）。

**参考要点**：1 → R7 的 vocall vs rationall/formall/naturall；2 → 65 与 325，公式 n(n²+1)/2、n²(n²+1)/2；3 → 前提是 Pythagoras 与 Plato 的「天体由和谐构成」假定，不是 R9 自己证明的；4 → 改为「R12 记载古人如此使用音乐」并标未证；5 → 未点名 Agrippa/西方秘学，闸门不过，不激活。

## 🚫 反例黑名单（不要做的事）

1. 把现代「数字能量/量子频率/吸引力法则」词汇贴到 Agrippa 头上，说原书讲同一件事。
2. 只抓 R1 或 R2 一句，就下「数字决定命运／改运必定有效」的结论。
3. 把 Book II, chap. 22 的方阵和数当作超自然效力的实验证明。
4. 把 R6 的 as well to good asto bad 读成「善数/恶数」的道德分类。
5. 把 R9 的 if 条件删掉，改写成无条件科学断言。
6. 把 R 节的 OCR 拼写（f、断词、大小写）按现代英文润色后仍称「原句」。
7. 给出生资料不全的人硬报年份、应期或终身结论。
8. 把其他体系（八字、塔罗、风水）的结论混进来充当 Agrippa 的解释。

## 灰色地带

- **原书与 OCR 的张力**：R 节保留 OCR 原貌；若同一句在现代译本读法不同，并列两版本与章号，不悄悄合并。需要校勘时标注「需页图或他本另核」。
- **章号与版本差异**：以这份 OCR 的正文标题与卷章为准；用户若引别的版本给出不同章号，两说并列、各标版本，不替原书调停。
- **书内张力**：R6 说数对善对恶都有力量；R7 又把口说数排除。可解为「formal number 有力量，vocal number 只是表象」，但这是解释；若解释不足以服人，就把两句并列并说明张力。
- **现代数学的边界**：方阵和数公式、音程比例是可直接核的数学；「天体影响」「灵魂调和」是原书的形而上学声称。两者可以并排陈述，不互相证明。
- **跨主题交界**：方阵上的 divine names（名号）、从方阵画出的 seals（图像）、行星择时（ch 29–34）各有自己的条件集；遇到混合题只答数论部分，其余给章号线索或交由对应主题。
- **用户只要「一句话结论」**：可给一句带限定的结论（「按书中，数是万物由之维系的形式秩序」）加一条依据与缺项，不为了简短删掉归属。
