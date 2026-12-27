---
name: occult-picatrix-science-images
description: 当用户显式点名「Picatrix／占星魔法／行星护符／西方秘学」并问及「Picatrix·获得此学、天象图像与行星影响」时使用；依据 sources/picatrix.txt 的 Book II 第1–3章核对获得此学的哲学门槛、两类天象图像/符号与日月/行星影响的原书读法、缺项与版本边界，不把书内宇宙论当现代科学结论、不承诺结果。泛泛的星座、占星、神秘学或未点名西方秘学的问句不触发。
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

# Picatrix·获得此学、天象图像与行星影响

**来源**：`sources/picatrix.txt`（《Picatrix》/ Ghāyat al-Ḥakīm，Source Library AI 英译 v1.0.0，未经人工审校）｜证据等级：firsthand（R 节原书原话）/ inference（本 skill 的推断，正文标明）｜全表速查与工作纸：[references/occult-picatrix-science-images.md](references/occult-picatrix-science-images.md)

**本册范围**：Book II, ch. 1（By what means one may attain this science）、ch. 2（On celestial images and references to their symbols in the movement of the spheres）、ch. 3（On the influences of the higher planets and the misfortune of the Sun and Moon）。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」之一时进入；术语问句算显式。若只说「西方秘学」但同时点名本 skill 的主题或卷章，可进入。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 用户直接问《Picatrix》Book II 第1–3章：如何获得「此学」、需要哪些学科基础、天象图像（celestial images）分几类、它们的符号指向什么。
- 用户问 Book II 里「images in the world of composition are submissive to celestial images」「the stars possess powers according to their natural habits」怎么读。
- 用户问 Book II 第3章的行星影响：是否只有日月起作用、其他行星是不是帮手、Moon 为何是中介、为何要看 Moon 的位置。
- 用户把「image/imaginary images/symbols/degrees」混着问，要求区分固定星图、面/旬图像、护符图像与符号编码。
- 用户要求核对文本里对日月影响的争论（热说、Chaldeans/Indians/Persians 等不同意见）。

**不应触发**：
- 只说「星座运势/今天水逆吗/帮我看看星盘」且未点名 Picatrix → 不进入。
- 只问具体黄道十二宫面/度的图像与效果 → 走 `occult-picatrix-zodiac-faces`（本册只答 Book II, ch. 2 的两类图像框架与 Hermes 句）。
- 只问行星石头、行星灵、月亮宿、护符实例 → 走 `occult-picatrix-planetary-stones`、`occult-picatrix-planetary-spirits`、`occult-picatrix-spirits-moon`、`occult-picatrix-talismans`。
- 只问「魔法是什么/智慧/天球结构」 → 走 `occult-picatrix-wisdom-magic`；本册不抢答其 Book I 主题。

**边界判定**：本册处理的是「如何获得此学 → 天象图像/符号 → 行星影响结构」这条 Book II 第1–3章线。用户要实际排盘、预测、选时或开运时，停在文本条件与缺项层，不承诺现实结果。

## R：原文锚点

> 版本说明：以下只录 `sources/picatrix.txt` 可逐字回查的英文原句。Book II, ch. 1 / ch. 2 / ch. 3 章号据源文本标题；不补造其他章号。

1. “The images in the world of composition are submissive to celestial images.”（《Picatrix》·Book II, ch. 1）
2. “The words of the sages testify by consensus that the stars possess powers according to their natural habits.”（《Picatrix》·Book II, ch. 1）
3. “namely mathematics, physics, and metaphysics. Whoever falls short in these will not reach the reality of his goal, because the foundations of his quest are taken from these three sciences.”（《Picatrix》·Book II, ch. 1）
4. “By necessity, then, no one truly knows this craft except one who knows its foundations.”（《Picatrix》·Book II, ch. 1）
5. “Know, my brother, that the images that rise within the zodiac signs are of two types.”（《Picatrix》·Book II, ch. 2）
6. “The first consists of the images and their forty-eight parts that exist in the celestial sphere.”（《Picatrix》·Book II, ch. 2）
7. “These are the “imaginary images” formed by the outlines of the fixed stars.”（《Picatrix》·Book II, ch. 2）
8. “the signals from some planets to others are only symbols to understand their actions and the wondrous deeds and strange influences within the gifts of the planets.”（《Picatrix》·Book II, ch. 2）
9. “The way of every planet is to have an action in every degree of the sphere when it aligns with it or is in it.”（《Picatrix》·Book II, ch. 2）
10. “They claimed that these resulting actions only proceed from the two luminaries, the Sun and the Moon, while the rest of the planets are mere helpers and strengtheners for them in their actions.”（《Picatrix》·Book II, ch. 3）
11. “It is necessary in all actions to look at the position of the Moon, which is the most beneficial of things, the most truthful in its effects, and the most indicative of what occurs in the world of generation and corruption”（《Picatrix》·Book II, ch. 3）
12. “It acts as the mediator because it receives the influences of the other planets and delivers them to this earthly world.”（《Picatrix》·Book II, ch. 3）

## I：核心解释

1. **三章是一条线**：Book II, ch. 1 问「此学如何获得、要什么基础」；ch. 2 问「天象图像指什么、符号怎样编码」；ch. 3 问「较高行星与日月如何作用于下界」。回答时先定问题落点，不能把三章压成一句「占星图像有魔力」。
2. **「science」的历史含义**：R1–R4 中的「this science/craft」是书内所说的星象—造像之学，不是现代实验科学。ch. 1 把 Ptolemy 的 aphorism（R1）与 sages 的共识（R2）并置，随后把门槛列为 mathematics、physics、metaphysics（R3），并以「no one truly knows this craft except one who knows its foundations」收束（R4）。因此「如何获得此学」的文本答案是先学基础，不是一套速成操作。
3. **天象图像至少分两层**：R5–R7 明说 zodiac signs 中升起的 images 有两类，先讲的第一类是固定星轮廓构成的 48 个图像/部分；ch. 2 随后讲第二类： Indians 所说的「imaginary images」，即黄道面/旬（decan）上的形象（源文举例：Aries 第一面升起红眼、大身、坚定心的人等）。回答时先说「固定星图/星座轮廓」，再说「面/旬图像」，不要把两者当同一张图。
4. **图像是符号，不是照片**：R8 说行星间的信号「are only symbols to understand their actions... within the gifts of the planets」；R9 引 Hermes 说每颗行星在每一度都有其 action（当其 aligned 或 in it）。这给出的是「符号—行动—度数/配置」的编码模型，不是现代图像学或物理因果。也不要把它扩大成「任意涂画都有同样效果」。
5. **行星影响的内部争论**：R10 报告「某些人」的主张：作用只来自日月，其余行星只是 helpers/strengtheners；作者随后把重点放到 Moon 的状态与中介作用（R11–R12）。所以 Book II, ch. 3 不是简单的「七星都很重要」或「只有日月重要」，而是先摆出一种意见，再给出 Moon 中心的读法。源文还列出 Chaldeans、Indians、Persians、Greeks、Egyptians 对 Moon 合日状态的分歧；回答时若涉及该点，要说明是并列意见，不替原书拍板。
6. **Moon 的位置不是装饰条件**：R11 用「necessary in all actions」把看 Moon 的位置列为行动前提；R12 说 Moon 是 mediator，接收其他行星影响并送到 earth。这里的「mediator」是书内宇宙论角色，不能直接换成现代天文学或心理学结论。
7. **版本与术语边界**：源文是未经审校的 AI 英译；`images` 一词至少可能指固定星轮廓、面/旬形象、护符图像/符号，回答必须指明是哪一层。章节号据源文本标题；不补造 ch. 4 以外未核章号，也不把 Book I（智慧/魔法本质/天球）的结论当作 Book II 第1–3章原句。

## A1：来源应用

| 用户问题落点 | 取用 R | 必答内容 | 不许推出 |
|---|---|---|---|
| 如何获得此学/需什么基础 | R1–R4 | Ptolemy 句＋sages 共识＋数学/物理/形而上学门槛＋「先懂 foundations」 | 现代学位/实验方法、速成操作 |
| 天象图像分几类 | R5–R7（＋ch. 2 第二类说明） | 第一类固定星轮廓/48 部分；第二类 Indians 的面/旬图像 | 把两类混为一类、把图像当实物照片 |
| 符号与行星行动怎样对应 | R8–R9 | symbols 用来理解 actions/gifts；每度 action 的 Hermes 句 | 符号本身有独立物理力、任意图都同效 |
| 行星影响与 Moon 角色 | R10–R12 | 先列「只有日月」意见；再说 Moon 的 mediator 角色与看月位 | 只背「七星影响」或「只有日月」、把 mediator 当现代事实 |
| Moon 与 Sun 合相/日月不幸 | R10–R12＋ch. 3 的并列意见说明 | 书中不同群体有不同说法，按文本并列 | 替原书选边、给现实占星预测 |
| 现实盘面/运势/择时 | 只给相关 R 的文本条件 | 文本陈述＋缺项＋边界 | 预测结果、选日结论、效果保证 |

应用规则：
- 每个结论后标 `（R#，Book II, ch. #）`；原文引述与作者按语分开，如「源文报告某群体主张（R10）」与「接着的 Moon 中介句（R12）」。
- 用户问「这是真的吗/科学吗」时，先标「这是书内宇宙论/历史文本主张」，再说明本 skill 只核对文本，不把现代科学实验或否认论证混进原书解释。

## A2：典型触发场景

1. **「此学」怎么获得**：「《Picatrix》Book II 说怎么获得这门 science？要学什么？」→ 取 R1–R4：先说明此学在书中的定位（Ptolemy 句、sages 共识），再列 mathematics、physics、metaphysics 与「knows its foundations」；补一句这不是现代学位/实验课程。
2. **两类图像**：「Book II, ch. 2 说 images 有两类，到底是哪两类？」→ 取 R5–R7：第一类是固定星轮廓的 48 图像/部分；第二类按源文是 Indians 的「imaginary images」（面/旬形象），并给源文 Aries 第一面的例子；提醒不要把护符图像混进来。
3. **符号编码**：「行星的 symbols/gifts 是什么意思？」→ 取 R8–R9：符号用来理解行星 actions 与 gifts；Hermes 句说每颗行星在每一度都有 action；解释这是象征编码，不是现代符号学定论。
4. **影响争论**：「到底只有日月有影响，还是七颗行星都有？」→ 取 R10–R12：先准确复述 R10 的「某些人」主张，再给 R11–R12 的 Moon 中心读法；补源文列出的多群体分歧，不简化成单一结论。
5. **跨册边界**：「Book II 的 zodiac faces 和 images 是一回事吗？」→ 本册给两类图像框架（R5–R7）；具体面/度图像与效果转 `occult-picatrix-zodiac-faces`，不在这里展开面/旬细节。
6. **现实请求**：「按 Book II 的 Moon 条件，帮我算下周哪天适合做护符」→ 停在文本条件层；只列 R11–R12 所说的「看 Moon 位置/中介」在书内的位置，不输出实际择时结论。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 进入/不进入；触发词与主问题 |
| 2 定位问题与取 R | 问题、已有引文/卷章、材料 | 问题类型（获得此学/图像/符号/行星影响）＋R 组＋缺项字段 |
| 3 回书核句 | 候选 R 句 | 逐字引文＋Book II/ch. 1–3 核对结果 |
| 4 标命题性质与分界 | 已核 R 句＋用户问题 | 命题表（原句/身份/能支持/不能推出）＋边界与缺项 |
| 5 生成输出 | 前四步产物 | perspective / insight / action / condition_match / missing_info |

1. **过闸门（输入：用户原话 → 输出：进入/不进入）**：确认用户显式点名 Picatrix/占星魔法/行星护符/魔法方阵/阿格里帕/Agrippa/Three Books of Occult Philosophy（或西方秘学＋本主题），并且主问题落在 Book II 第1–3章的获得此学、图像符号或行星影响。
   🔴 **CHECKPOINT·闸门**：只有「星座、占星、神秘学、能量、images」等泛词 → 不进入，整行不显示；若用户问「阿格里帕的图像/行星影响」→ 转阿格里帕对应册，不借本册作答。
   如果闸门未过 → 不输出分析，也不写「本轮不激活」。

2. **定位问题并取 R（输入：问题＋材料 → 输出：问题类型＋R 组＋缺项）**：把问题分为：① 获得此学的门槛（R1–R4）；② 两类天象图像（R5–R7，第二类配合 ch. 2 文本说明）；③ 符号/Hermes 句（R8–R9）；④ 行星影响争论与 Moon 角色（R10–R12）；⑤ 跨册边界（面/旬、护符实例、行星石等），详见 [references/occult-picatrix-science-images.md](references/occult-picatrix-science-images.md) §A–§B。纯文本题不索要出生信息；只有用户明确要求核对现实盘面时才记录 `time_and_place` 为所需字段。
   🔴 **CHECKPOINT·来源**：对应要点在 R 组无原句时，回 `sources/picatrix.txt` 查 `images`、`symbols`、`Moon`、`Mathematics`、`Ptolemy`；仍无 → 写「Book II 第1–3章无可核原句」，不拿 Book I 的句子顶替。
   如果问题实际落在 zodiac faces、行星石、行星灵或护符实例 → 转对应 `occult-picatrix-*` 册，不用本册的框架句冒充细节。

3. **回书核句（输入：候选 R 句 → 输出：逐字引文＋章号）**：按 `sources/picatrix.txt` 核对引文（空白归一后子串匹配），章号只写源文本实际标题中的 `Book II, ch. 1/2/3`；若引用第二类图像/多群体分歧的概述，明确它是 ch. 2/ch. 3 的「源文概述」而非 R 引句。
   🔴 **CHECKPOINT·引文**：多字、少字、脚注数字混入、把解释写进引号 → 缩到可核的完整子串或删条；不能确认章号 → 只标 `Book II` 并注「章号未显示」。
   如果用户给的英文句子不在 R 原句内但语义相近 → 只可作「转述」并标【非原文】；不得把它升格为 R 引文。

4. **标命题性质并做分界（输入：已核 R 句＋用户问题 → 输出：命题表＋边界）**：固定列 `命题 | 原句(R#) | 书中身份（作者陈述/引述他人/类比）| 能支持什么 | 不能推出什么`。特别标出 R1 是文中引 Ptolemy 的 aphorism、R10 是「They claimed」的他人意见、R12 是作者对 Moon 角色的说明；R3 是门槛清单而非完整课程表。
   🔴 **CHECKPOINT·现实/科学分界**：用户问「是否科学/能预测吗/帮我排盘」→ 先停住并确认只做历史文本核对；未确认则只输出文本命题表、缺项与边界，不做现实预测、不把现代实验当裁判。
   如果用户要求用本册条件核一个盘面 → 只列「原句提到的条件」和「用户材料是否给出」；缺字段列缺，不替用户补盘面、不保证结果。

5. **生成结构化输出（输入：前四步 → 输出：output_schema 五项）**：`perspective` 写问题类型（获得此学/图像/符号/影响）；`insight` 给 1–3 条原句依据＋解释；`action` 给 2–3 个文本核对动作；`condition_match` 写匹配的 R；`missing_info` 写缺章、缺概念层、缺现实材料或「书内未说」。
   🛑 **CHECKPOINT·交付**：自检：① 是否分清 Book II 第1–3章各自的问题；② 是否把第一类固定星图与第二类面/旬图像分开；③ 是否把「They claimed」误写成作者结论；④ 是否把书内宇宙论当现代科学或现实预测；⑤ 是否编造章号/跨册混引。任一失败 → 回对应步骤修正后再输出。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**如果 X 失败 → Y（速查）**：
- 如果闸门未过（泛词 activation）→ 不进入；按用户实际点名体系处理。
- 如果 R 组没有对应原句 → 回 `sources/picatrix.txt` 查关键词；仍无则写「Book II 第1–3章无对应原句」，不借 Book I/Agrippa 的句子。
- 如果引文与源文不一致 → 缩到可核子串或删条；用户给的近似句只标【转述】。
- 如果章号无法确认 → 只标 `Book II` 并写「章号未显示」，不补造。
- 如果用户把某群体意见当作者定论（如「只有日月」）→ 回 R10 的「They claimed」并补 R11–R12 的 Moon 读法；不替原书调停争论。
- 如果用户要从文本跳到实际预测/排盘/择时/科学证明 → 停在文本层，说明仅做条件/缺项核对，不承诺现实结果。
- 如果问题落到 zodiac faces、行星石、行星灵、护符实例 → 转对应 skill，不越册展开。
- 如果用户索要具体年份/应期或确定结论而资料不全 → 列【缺项：所缺时间地点/盘面/原句】，写「原文未给应期」；不猜补年份、不下确定结论。

**完整输出样例（假设问题：《Picatrix》Book II 里天象图像和行星影响是什么关系？）**：
- perspective：这是 Book II 第1–3章的综合题：先分「获得此学的门槛」（ch. 1）、「图像的两类与符号编码」（ch. 2）、「行星影响与 Moon 角色」（ch. 3）。
- insight：R1 把下界 composite 的 images 说成「submissive to celestial images」，R2 说 stars 按其自然习惯有 powers；R3–R4 把门槛落在 mathematics、physics、metaphysics 与 foundations。ch. 2 的 R5–R7 区分固定星轮廓的 48 图像/部分与「imaginary images」；R8–R9 把 images/degrees 读成 actions 与 gifts 的符号编码。ch. 3 的 R10 报告「只有日月、其余是 helper」的他人主张，R11–R12 则把 Moon 放在必要的观察位置与 mediator 角色。因此「关系」不是简单因果，而是符号—行动—天象配置的对应体系，且内部有争论。
- action：① 按三章顺序回查 R1–R12；② 若只问两类图像，展开 ch. 2 的第二类例子；③ 若问「哪颗行星影响最大」，先并列 R10 与 R11–R12，不压成单一答案。
- condition_match：R1–R12 均属 Book II 第1–3章；R10 属「引述他人」而非作者定论。
- missing_info：源文是 AI 英译；未审校术语与具体面/旬细节；若问实际盘面需 `time_and_place`，而本册仅核对文本条件，不给预测。
- （边界：书内宇宙论只作历史文本读法，不当作现代科学结论或现实运势保证。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把「science」当现代科学 | 用物理/天文实验证明或否定 Book II 的「此学」 | 回到 R1–R4：这是书内的星象—造像之学；标历史文本，不用现代科学作真假裁判 |
| 把两类图像混成一类 | 把固定星 48 图像与 Indians 面/旬图像都说成「十二星座图」 | 回 R5–R7：第一类固定星轮廓；第二类单独按 ch. 2 的 Indians 说明写，不合并 |
| 把 Ptolemy 引句当作者原创/现代定律 | 说「Picatrix 证明 images 服从 celestial images」 | 标明 R1 是文中引 Ptolemy 的 aphorism；只说「文本如此引述」，不说证明 |
| 把「They claimed」当作者结论 | 写「Picatrix 认为只有日月有影响」 | 回 R10：这是某些人的主张；补 R11–R12 的 Moon 中心读法与 ch. 3 多群体分歧 |
| 只背「七星影响」忽略 Moon 中介 | 回答「七颗行星各自直接作用」 | 回 R11–R12：原文强调看 Moon 位置、Moon 接收其他行星影响并送达下界 |
| 编造章号/安错章 | 把 ch. 2 的图像说成 ch. 4；或编 Book II ch. 13 | 只标源文本实际标题的 ch. 1/2/3；不知道就只标 Book II |
| 把符号编码当「任意图都有效」 | 说「画个符号就一定有同样效果」 | 回 R8–R9：符号是理解 actions/gifts 的编码，且系于 degree/alignment；不作效果保证 |
| 文本题乱索要出生/盘面 | 用户只问两类图像却先要出生时间 | 纯文本题用 R 组；只有用户明确要现实排盘核对才列 `time_and_place`，缺则列缺 |
| 把现代占星/心理学术语套进原文 | 用「潜意识和宇宙能量」替 R12 的 mediator 作解释 | 先给书内「receives influences... delivers to earthly world」的表述，再标现代词只是类比 |

**如果 X 失败 → Y**：
- 如果闸门未过（仅有泛化词）→ 不进入、整行不显示本 skill，按用户实际点名体系处理。
- 如果 R 组找不到对应原句或引文回书核未命中 → 回 `sources/picatrix.txt` 检索或缩到可核子串；仍无则写「Book II 第1–3章无对应原句」，不借 Book I/Agrippa 的句子。
- 如果用户把 R10「They claimed」当作者定论 → 回 R10 并补 R11–R12 的 Moon 中介读法与多群体分歧，不替原书选边。
- 如果用户要求实际预测、排盘、择时、科学证明或确定年份 → 停在文本层并列缺项，只核对文本条件与边界，不承诺现实结果。
- 如果问题落到 zodiac faces、行星石、行星灵或护符实例 → 转对应 `occult-picatrix-*` 子 skill，不越册展开。

**边界规则**：
1. 只给原书条件与文本解释，不写「一定/必然/科学证明/注定」，不承诺现实预测或效果。
2. 不替用户做医疗、法律、投资、职业或婚恋决定；不把文本的宇宙论当作现实操作依据。
3. 章节号、引文只取源文本可核处；缺项、无章、AI 英译歧义明说，不补造。

**自查清单**：
- [ ] 是否显式触发，且问题落在 Book II 第1–3章？
- [ ] 是否区分「获得此学」「两类图像」「符号编码」「行星影响/Moon 中介」？
- [ ] 是否标明 R1 是引 Ptolemy、R10 是他人主张，而非作者原创/定论？
- [ ] 是否不把书内宇宙论当现代科学或现实预测？
- [ ] 是否避免编造章号、跨册混引和过度概括？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做历史文本解释与边界说明，不做诊断或替代专业意见。

## 📖 练习手册

1. 用不超过 150 字回答「Book II 如何获得此学」，必须引 R2–R4 中的至少两条，并写明「不是现代实验科学课程」。
2. 列一张两列表：第一类图像（固定星轮廓）与第二类图像（Indians 的 imaginary images）；每列至少写 2 个源文特征，并标 R5–R7 能支持到哪一步。
3. 用「引述/作者」二分表处理 R10–R12：R10 是谁的主张？R11–R12 给出什么替代重点？再加一句 ch. 3 的多群体分歧，不得替原书选边。
4. 检查假引文：`“The Moon alone creates all properties.”（Book II, ch. 3）`——指出它为何不能作为 R 引文；若要用 R12，正确原文是什么，支持到哪一步？
5. 用户问「我想用 Book II 的方法预测下周行情」，写 3 句边界回复：引哪条 R、说明只做文本核对、拒绝把 mediator 当现实预测模型。

## 🚫 反例黑名单（不要做的事）

1. 用现代天文学、物理实验或「量子」话术证明/否证 R1–R12；把「science」当现代科学。
2. 把 R1 的 Ptolemy 引句写成作者原创，或把 R2 的 sages 共识说成跨文化一致事实。
3. 把固定星 48 图像与 Indians 面/旬图像混成一类，或把护符实例图像算进 R5–R7。
4. 把 R10 的「They claimed」当作者结论，简化成「只有日月」或「七颗行星都直接作用」。
5. 给 Book II 第1–3章编造不存在的章号，或把 Book I 的智慧/天球段当 Book II 原句。
6. 把 R12 的 Moon mediator 翻成现代心理学/能量学结论，或承诺按此可预测现实。
7. 用户只问泛化星座/占星，就激活并输出本册；或用户问阿格里帕图像时照搬本册。

## 灰色地带

- **两类图像是否互斥/如何对应**：源文先说 images 有两类，再分别说固定星轮廓与 Indians 的面/旬图像；它没有给现代式的统一分类表。处理规则：按 R5–R7 与 ch. 2 原文分述，不强行合并或说「其实只有一类」。
- **ch. 3 是作者观点还是报告**：R10 明用「They claimed」；R11–R12 是接着的 Moon 中心论述；同章又列多群体对 Moon 合日的分歧。处理规则：每句标「引述/作者按语/并列意见」，不替原书调停。
- **「images」的层级**：`images` 可能指固定星轮廓、面/旬形象、护符图像或符号；R8 的「symbols」也不是现代符号学。处理规则：先问/先判所指层级，答句里写「此处的 images 指……」，不跨层偷换。
- **固定星移动「one degree every hundred years」等说法**：这是书内古代天文观，不是现代天文学结论。处理规则：如涉及只标「书内说法」，不拿现代星表「纠正」或证明。
- **Ptolemy/Hermes 等归属**：R1、R9 是书内引述的传统权威，不等于现代校勘确认的作者原文。处理规则：写「文中引 Ptolemy/Hermes 说」，不写成已核实的原典。
- **AI 英译歧义**：technical terms（images、forms、spirits、gifts）在未审校 AI 英译中可能有多义；处理规则：以 R 短句为据，遇歧义标「此英译如此，需回原语言核」，不补造术语定义。
