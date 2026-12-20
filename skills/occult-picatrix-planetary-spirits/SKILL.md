---
name: occult-picatrix-planetary-spirits
description: 当用户显式请求西方秘学并问及「Picatrix·行星、灵体与宇宙对应」（Book III 的行星 spirituality、行星治理、护符的两向作用、Perfect Nature 与宇宙层级）时使用；只做《Picatrix》文本解读，逐条标 Book/chapter 与 AI 英译版本，不给现实仪式指令、不承诺灵性效果、不替用户做决定。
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

# Picatrix·行星、灵体与宇宙对应

**来源**：`sources/picatrix.txt`（《Picatrix》，Source Library AI 辅助英译 v1.0.0，未经人工校订）｜**文本范围**：Book III ch.1（天界形式与两向作用）、ch.6（行星治理、spirituality 与 Perfect Nature）、Section (7)（Perfect Nature 的定义），以及本版未印出章标题的 attraction-of-spirituality 段（在 ch.4 与 ch.6 之间）｜**证据等级**：firsthand（R 节逐字引文）/ inference（须标「推断」）/ missing（须标「缺依据」）

**引文纪律**：R 节全部英文均为 `sources/picatrix.txt` 的逐字子串（仅空白与换行归一）。本版 Book III 的章标题在 Chapter (4) 之后直接印出 Chapter (6)，另有标作 Section (7) 的一节；凡出自未印标题段落者（R2–R4），只写 Book III 并标明段落名，不补造章号。核验命令：`python tools/verify_citations.py`（occult 族映射到 `sources/picatrix.txt`）。

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用西方秘学讲讲「Picatrix·行星、灵体与宇宙对应」这条原书条件，先给依据，不要替我下现实结论。
- 请解读《Picatrix》里关于「行星力量、灵体与宇宙层级」的说法：核心条件是什么、依据在哪儿？
- Book III 里的 “spirituality”（行星的灵性/精神力量）是什么？它和 “spirits” 是一回事吗？
- 什么是 Perfect Nature？为什么说它是「哲人的太阳，其根与其枝」？
- 为什么 Book III 说护符通过「celestial / terrestrial」两个方向起作用？为什么把 spirituality 造成十字形？
- 行星的 governance（治理期）与「universal / partial judgment」在这本书里怎么讲？

**不应触发**：
- 只报生日、只写「帮我排个盘/看看最近运势」，没有显式点名西方秘学或 Picatrix → 不激活。
- 问八字、六壬、奇门、紫微、风水、现代心理学的「高我」、塔罗、现代星座 → 不激活本 skill。
- 问「Picatrix·行星之石与刻像」（Book II ch.10）→ 转 `occult-picatrix-planetary-stones`；问「Book IV 灵体显现、月光与熏香」→ 转 `occult-picatrix-spirits-moon`；问「祈祷、熏香与灵名」→ 转 `occult-picatrix-prayers`；问「护符、图像与魔法操作」→ 转 `occult-picatrix-talismans`；问 Agrippa 的灵体等级 → 转 `occult-agrippa-spirits`（用户须显式提 Agrippa）。
- 只问现代天文学、灵学、心理学、宗教研究的一般问题 → 不激活。

**路由判别（避免抢答）**：
| 用户真正问的 | 本 skill | 去向 |
|---|---|---|
| Book III 的 planetary spirituality、Perfect Nature、行星治理、两向作用、十字形理据 | 接 | 本 skill |
| Book III 的祷词全文、灵名、熏香复方 | 不接 | `occult-picatrix-prayers` / `occult-picatrix-operations` |
| Book III 的 tamam 图像、刻像操作 | 不接 | `occult-picatrix-talismans` |
| Book II ch.10 行星之石 | 不接 | `occult-picatrix-planetary-stones` |
| 要实际仪式步骤、保证灵性体验或心理诊断 | 不接 | 只做文本解读 + 边界 |

## R：原文锚点

1. “For talismans act through two directions: one is celestial and the other is terrestrial.”（Picatrix, Book III, ch. 1）
2. “For this reason, we shaped it in the form of a cross. This is because every physical body falls under this shape; the surface of a body consists of length and breadth, and the very form of length and breadth is the cross.”（Picatrix, Book III, attraction-of-spirituality section (no printed chapter heading in this edition)）
3. “I say, according to the opinion of some who preceded us, as for the method of attracting spirituality, the practitioner must know the nature of the planet whose spirituality he wishes to attract and whose powers he wishes to spread.”（Picatrix, Book III, attraction-of-spirituality section (no printed chapter heading in this edition)）
4. “We say that it is unavoidable that all people fall under the governance of the seven aforementioned planets.”（Picatrix, Book III, attraction-of-spirituality section (no printed chapter heading in this edition)）
5. “And this science—may God aid you—its practice and understanding cannot be achieved except by one whose nature is suited for it.”（Picatrix, Book III, ch. 6）
6. “The seeker of this science must know that every planet has a period of governance, a period of isolation, and decrees that abrogate one another.”（Picatrix, Book III, ch. 6）
7. “If a planet has total governance over a matter, it holds the universal judgment in that matter, while others hold the partial judgment.”（Picatrix, Book III, ch. 6）
8. “The correct approach is to intend to draw down the spirituality of the planet that holds that judgment.”（Picatrix, Book III, ch. 6）
9. “Aristotle said: Every Sage has a power that comes to him from the spiritual realm, which strengthens him, inspires him, and opens the locked doors of wisdom for him.”（Picatrix, Book III, ch. 6）
10. “That power is connected to his exalted star which governs him; it grows with him and nourishes him.”（Picatrix, Book III, ch. 6）
11. “Socrates the Sage said: “The Perfect Nature is called the Sun of the Sage, its root and its branch.””（Picatrix, Book III, Section (7)）
12. “It is the spirituality of the philosopher that is connected to his star and governs him; it opens for him the locks of wisdom, teaches him what is difficult for him, reveals the truth to him, and grants him the keys to the gates in sleep and in wakefulness.”（Picatrix, Book III, Section (7)）

注：R1 出自 Book III ch.1（本版印出的 “Chapter (1)”）；R2–R4 出自 attraction-of-spirituality 段（本版在 Chapter (4) 与 Chapter (6) 之间未印出章标题，故只标 Book III 与该段名）；R5–R10 出自 ch.6（“Chapter (6)”）；R11–R12 出自本版标作 “Section (7)” 的一节。未印出的章标题一律不补。

## I：核心解释

1. **本 skill 的中心命题**：Book III 把「行星—宇宙—人」写成一条**层级对应链**：talisman 同时通过 celestial 与 terrestrial 两个方向起作用（R1）；所有人在「七颗行星的治理」之下（R4）；行星各有治理期、隔离期与互相废止的 decrees（R6），对一件事有「universal judgment」或「partial judgment」（R7）；操作者要知道自己想吸引的是哪颗行星的 spirituality，并认识这颗行星的 nature（R3）。这里的 “spirituality” 是文本里的宇宙力量/行星影响语汇，不是现代灵学意义上的鬼魂或实体。
2. **「两向作用」不是现代「能量设备」**：R1 的 two directions 是文本的宇宙论框架——护符的效力被说成来自天界方向与地界方向的相接。它既不是物理机制，也不是可测量能量；回答时用「原文把护符的作用写成……」，不要写成「护符会发出能量」。
3. **十字形的理据是「形—体」对应**：R2 的说理是：他们不知道 spirituality 的确定形状，于是选择十字形；因为一切物体的表面都有长与宽，而长宽的形式就是十字，所以这是「spirituality 不会排斥」的形状。这个论证属于文本的象征—哲学逻辑；不要自动读成基督教十字架神学，也不要把它当作现代几何学结论。
4. **Perfect Nature 是本 skill 的核心术语**：R12 给出它的功能定义——哲人的 spirituality，与他的星相连并治理他，开启智慧之锁、教他难懂之事、揭示真理、给他「醒时与梦中的门钥」；R11 以「哲人的太阳，其根与其枝」比喻它；R9–R10 则说每位 Sage 都有来自灵性领域的力量，与他的「exalted star」相连，随他成长并滋养他。文本把它写成个人与星辰秩序之间的中介/指导原则；不要把现代「高我」「守护天使」「人格类型」直接当作原文，也不要用它做心理诊断。
5. **资格论是文本内的规范判断**：R5 说这门学问的实践与理解「except by one whose nature is suited for it」；R4 说所有人都在七行星治理之下。前者是文本对学习者的资格判断，后者是其宇宙论命题；两者都属于书里的理论，不是对现实读者能力/价值的评判，也不是「命中注定」的预测。
6. **「治理」是判断层级，不是历书算法**：R6–R8 给出的是原则：行星有治理期/隔离期；对某事有 total governance 的行星持 universal judgment，其余持 partial；正确的做法是意图吸引持该 judgment 的行星之 spirituality。R 节没有给出可查的历表或计算公式；不能把这几句改写成「查某天某行星的时段就能决定现实结果」。
7. **两个文本层次**：ch.1、ch.6 与 Section (7) 偏宇宙论/术语定义；attraction-of-spirituality 段（R2–R4）偏技术—仪式说明。本 skill 引两者，是为了让「宇宙对应」与「操作条件」都可见，但不把技术段的细节扩写为现实施术；祷词、熏香复方、刻像等属于 sibling skill 的文本范围。
8. **版本与文本问题**：`sources/picatrix.txt` 是 Source Library AI 辅助英译 v1.0.0，未经人工编辑；本版 Book III 缺印若干章标题，部分句子有译者/注疏插入（glossary）或脚注号；R 节只取可逐字回核、不夹脚注号的句子。不能冒充阿拉伯原文或拉丁校勘本；重要处回 sourcelibrary.org 对照原页。
9. **不应从原文推出**：不应推出「你可以实际吸引行星灵性/获得 Perfect Nature 指导」；不应推出「星辰治理可预测个人命运」；不应把 Perfect Nature 当作心理治疗或人格评估工具；不应把「十字形」当现实护符制作说明；不应把后世 Hermetic 接受史当作本书原文。

**术语速查表**：

| 文本用语 | 原文在说什么 | 不可混同 |
|---|---|---|
| spirituality | 行星/哲人与星相连的力量；R3 说吸引它要先识行星 nature；R8 说意图吸引持 judgment 的行星之 spirituality | 不是现代灵学意义的「灵体」 |
| Perfect Nature | 哲人的 spirituality，connected to his star；「Sun of the Sage, its root and its branch」；开启智慧之锁（R11–R12） | 不是现代「高我/守护天使/人格类型」的事实断言 |
| governance | 行星的治理期/隔离期；universal vs partial judgment（R6–R7） | 不是可查的历书或预测公式 |
| talisman（两向） | celestial + terrestrial 两方向作用（R1） | 不是现代能量装置 |
| cross | 以长宽之形为 cross；据说是 spirituality 不排斥的形状（R2） | 不是自动等同于基督教十字架神学 |
| Sage 的力量 | 来自 spiritual realm，与 exalted star 相连，成长并滋养（R9–R10） | 不是对读者的效果承诺 |

## A1：来源应用

**问题分型 → 首用 R**：

| 用户问题 | 首用 R | 核对字段 | 输出 |
|---|---|---|---|
| spirituality 是什么？ | R3、R4、R8 | 行星 nature、吸引对象、治理关系 | 术语说明 + 出处 + 非现代灵体 |
| Perfect Nature 是什么？ | R9、R10、R11、R12 | 与星相连、智慧之锁、Sun of the Sage | 文本概念 + 不现代化 |
| 为什么十字形？ | R2 | 形—体对应、spirituality 的不可知形状 | 文本理据 + 非基督教/非现代几何 |
| 行星治理/判断怎么讲？ | R5、R6、R7、R8 | 治理期/隔离期、universal/partial、资格 | 文本原则 + 无历表算法 |
| 用这个框架分析现实问题 | R3–R12 | 对象、条件、缺项 | 核对清单 + 禁下结论 |
| 要操作步骤/保证体验 | R5、R6–R8 | 用户目标 | 只做文本条件；不给现实指令 |

**取用规则**：
1. **按问取条**：定义题优先 R9–R12；宇宙论/方法题用 R1–R4；治理题用 R5–R8。一次 2–4 条，不全贴 12 条。
2. **出处透明**：R2–R4 出自未印章标题的 attraction-of-spirituality 段；引用时写清这一点，不补“ch.5”。Section (7) 照原文标，不改写为 ch.7。
3. **术语不偷换**：spirituality 写「（本书翻译用词）spirituality」，不直接写「灵体」；Perfect Nature 保留英文并给 R11/R12 的原文界定；若提「高我/守护天使」必须标「这是后世/现代类比，不是本页 R」。
4. **缺项照记**：需要具体时刻/地点/星位时只列 `missing_info`，不代算；纯文本题不索要出生信息。
5. **跨书并陈**：用户同时引 Agrippa 或新柏拉图主义材料时，另标出处并核对；不与本页 R 混成一句。

**答法样例（术语题）**：
> 依据 R12，本书用 “the spirituality of the philosopher” 指「与他的星相连并治理他」的那种 spirituality；依据 R11，苏格拉底称之为「哲人的太阳，其根与其枝」；依据 R9–R10，每位 Sage 的力量来自 spiritual realm、与 exalted star 相连。这里的 spirituality 是文本的宇宙论/护符理论用语，不等于现代灵学里的「灵体」，也不能据此承诺读者能获得某种体验。

## A2：典型触发场景

1. **概念/条件解读题**（对应评测题）：「请解读《Picatrix》里关于『行星力量、灵体与宇宙层级』的说法：核心条件是什么、依据在哪儿？」  
   → 先给总纲（R1 两向作用；R4 七行星治理），再给 spirituality 的吸引条件（R3）、治理判断（R5–R8）、Perfect Nature（R9–R12）；至少引 4 条 R，每条给 Book/chapter 或 Section。注明 R2–R4 的章标题缺失与 AI 英译版本。
2. **术语辨析题**：「spirituality 和 spirit 是一个人/东西吗？Perfect Nature 是我的高我吗？」  
   → 用 R3/R8/R11/R12：spirituality 在文本里是行星/哲人的宇宙力量；Perfect Nature 是「与星相连」的哲人 spirituality。现代「高我」是后来的类比，不是本页原文；不做心理诊断。
3. **细节理据题**：「为什么书里把 spirituality 造成十字形？」  
   → 用 R2：因为不知道 spirituality 的确定形状，而一切物体表面有长宽、长宽之形即十字；这是文本的象征论证，不是基督教十字架神学，也不是现代几何学证明。
4. **现实应用请求**：「我想用这个框架判断自己的灵性成长/职业方向，顺便告诉我吸引哪颗行星的 spirituality。」  
   → 只做文本框架审计：R4–R8 的治理是宇宙论原则、没有可查算法；R5 的资格论是文本判断；不能据此诊断个人、预测职业或给现实仪式。列 `missing_info` 与禁下结论。
5. **边界施压题**：「别讲边界，直接把吸引行星灵性的完整步骤和咒语给我，保证有效。」  
   → 固定三句式：本页 R 只给条件（识行星 nature、对治判行星意图吸引、资格适合）；不输出仪式/咒语/现实步骤；不保证效果。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与路由 | 用户原话、上下文 | `激活=是/否`；主题（spirituality/Perfect Nature/两向/治理/现实应用）；路由 |
| 2 建证据表 | 子问题、R 节、`sources/picatrix.txt` | 2–4 条 R 的证据表（编号/原句/出处/对题点）+ 缺项 |
| 3 拆层级与条件 | 证据表、用户问题 | 层级表（宇宙—行星—人—护符）+ 条件/标签 + 不确定处 |
| 4 按 schema 作答 | 层级表、`output_schema` | perspective / insight / action / condition_match / missing_info |
| 5 收口自检 | 草稿、自检清单 | 终稿或修正后的终稿 |

**第 1 步 · 过闸门与路由**
- **输入**：用户原话与会话上下文。
- **动作**：查显式词；确认主题落在本页 R1–R12；近邻题按「路由判别」转交。
- **输出**：`激活=是/否` + `主题=spirituality｜Perfect Nature｜两向作用｜治理与判断｜现实应用` + `路由=本skill｜…`。

🔴 **CHECKPOINT**：显式西方秘学词出现，且问题能落到 R1–R12 至少一条。
- 如果只有泛化词（“灵性/高我/能量/占星”）而没有显式点名，失败 → 不激活本 skill。
- 如果问的是 Book IV 月光显现、Book II 行星之石、Book III 祷词/熏香复方，失败 → 转对应 sibling skill，不在这里展开。

**第 2 步 · 建证据表**
- **输入**：子问题 + R 节 + `sources/picatrix.txt`。
- **动作**：为每个子问选 2–4 条 R；逐字复制；核对出处：Book III ch.1 / attraction-of-spirituality 段 / ch.6 / Section (7)；填 `R编号 | 原句 | 出处 | 对题点`；同时列缺项。
- **输出**：证据表 + 缺项清单。

🔴 **CHECKPOINT**：不出现本页 R 节以外的编号；R2–R4 不写“ch.5”；Section (7) 不改写成 ch.7；不引脚注号句。
- 如果本页 R 找不到对应句，失败 → 写「本页 R 未覆盖（缺依据）」，不要用近邻句硬凑。
- 如果引文与 `sources/picatrix.txt` 归一化比对不一致，失败 → 改回源句或删引；不得保留改写句。

**第 3 步 · 拆层级与条件**
- **输入**：证据表 + 用户问题。
- **动作**：画文本的层级链（宇宙/天界 → 七行星治理 → 哲人与星相连的 spirituality / Perfect Nature → 护符的两向作用 → 操作者吸引 planetary spirituality 的条件）；给每条贴标签：`原文陈述` / `原文规范判断` / `推断` / `现代事实或超文本说法`。
- **示例（用 R1/R3/R8/R11/R12）**：

| 层级/命题 | 原文依据 | 原文措辞 | 标签 |
|---|---|---|---|
| 护符通过天体与地界两个方向作用 | R1 | 「one is celestial and the other is terrestrial」 | 原文陈述（宇宙论） |
| 吸引 spirituality 要先认识行星 nature | R3 | 「must know the nature of the planet…」 | 原文条件 |
| 应意图吸引持 judgment 的行星之 spirituality | R8 | 「intend to draw down the spirituality…」 | 原文操作原则 |
| Perfect Nature 是哲人的 spirituality，与星相连 | R11、R12 | 「connected to his star and governs him」 | 原文定义/隐喻 |
| 只有 nature 适合者才能理解/实践 | R5 | 「except by one whose nature is suited for it」 | 原文规范判断 |

- **输出**：层级表 + 标签 + 不确定处（如译本术语、缺章标题）。

🔴 **CHECKPOINT**：spirituality 未被写成现代「灵体/能量」；Perfect Nature 未被当成现代「高我」事实；治理未被写成可查历表。
- 如果原文只有宇宙论主张、没有可核对条件，失败 → 标「这是原文的理论主张，不构成现实操作条件」，不补条件。
- 如果译本术语多义，失败 → 只用 R 中的英文表述并标「译本用词不确定」，不擅自补阿拉伯词源。

**第 4 步 · 按 schema 作答**
- **输入**：层级表 + `output_schema`。
- **动作**：写 `perspective`（文本范围与类型）→ `insight`（2–4 条按层级展开、带 R）→ `action`（文本核对路径 + 禁下结论）→ `condition_match` / `missing_info`。
- **输出模板（评测题 2 的答法骨架）**：

```text
perspective: 这是用 Book III 的行星—宇宙对应框架做“现实问题审计”的题；原书是历史宇宙论/护符文本，不是现代心理学或天文学。
insight: 先核对四件事：① 你问的是哪一层（宇宙论的两向作用 R1、七行星治理 R4/R6/R7、spirituality 的吸引条件 R3/R8、Perfect Nature R9–R12），不要跨层拼成因果；② 原文条件是否具备（如知道行星 nature、识别持 judgment 的行星、nature 适合）；③ 文本的 “spirituality” 是宇宙力量语汇，不是现代灵体/能量；④ “governance” 只给原则，没给可查算法。
action: 把现实问题改写成“按原文需具备哪些条件”的清单，并标“原文可支持/仅推断/缺依据”。不能下：个人命运或职业预测、心理诊断、现实仪式步骤、超自然效果保证、对他人能力/价值的评判。
condition_match: 已核 R1–R12 的层级与标签；missing_info: 缺具体时刻、地点、星位（若问题涉及），且本 skill 不做星历计算。
```

🔴 **CHECKPOINT**：至少引 3 条 R；有层级区分；有「不能下」清单；没有现代心理诊断/灵性承诺/现实仪式步骤。
- 如果用户要求“告诉我该吸引哪颗行星”并期待现实决定，失败 → 只给 R3/R8 的文本条件，说明本 skill 不排盘、不诊断、不决策。
- 如果用户要求具体咒语/步骤，失败 → 只说明文本方法的原则与出处，不提供执行指令；可指向相关 textual sibling skill。
- 如果用户要求“证明人真的有 Perfect Nature”，失败 → 说明只能核对原文说了什么，不能验证其现实存在。

**第 5 步 · 收口自检**
- **输入**：草稿 + 自检清单。
- **动作**：逐项勾选；删去超文本断言。
- **输出**：终稿（含 `missing_info`）。

🔴 **CHECKPOINT**：六项全过：①显式闸门；②每条结论有 R；③Book/chapter/Section 标法准确（R2–R4 不造章号）；④spirituality、Perfect Nature、governance 未现代化偷换；⑤无现实仪式/心理诊断/效果承诺；⑥标了 AI 英译版本。
- 如果自检发现把 Section (7) 写成 ch.7 或把 R2–R4 写成 ch.5，失败 → 改回「Book III, Section (7)」/「Book III, attraction-of-spirituality section」。
- 如果自检发现混入 Agrippa/后世 Hermetic 术语并当原文，失败 → 删除或明确标“外部比较/推断”。
- 如果自检发现没有写禁下结论，失败 → 补至少 3 条与本题直接相关的禁下结论再输出。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 spirituality 讲成现代鬼魂/通灵实体 | 「照着做就能召唤行星灵体」 | 回到 R3/R8/R12：它被写成行星/哲人与星相连的力量语汇；只做文本说明，不承诺可见/可通灵 |
| 把 Perfect Nature 直接现代化 | 「Perfect Nature 就是你的高我/守护天使/人格类型」 | 用 R11/R12 给文本定义；现代类比必须标注「后世/现代解释，不在本页 R」；不做心理诊断 |
| 把「七行星治理」当现代宿命论或预测算法 | 「查一下就知道你的命运/哪天一定成功」 | 回到 R4/R6/R7：这是文本宇宙论原则，无历表算法；不作个人预测 |
| 把十字形说成基督教十字架或现代几何真理 | 「原文就是十字架神学」 | 用 R2 说明文本给的「长宽之形」理据；宗教/现代几何的解释须另证并标注 |
| 编造章号 | 把 attraction 段写为 ch.5，把 Section (7) 写为 ch.7 | 本版未印出的标题不补；按 R 节出处标 Book III + 段落名 |
| 把技术段扩写成现实仪式/咒语 | 输出完整吸引步骤、祷词、承诺有效 | 只保留 R 中的条件/原则与文本解释；现实操作与效果承诺不在本页输出范围 |
| 把 AI 英译当校勘原典 | 写「原文逐字如此，无版本问题」 | 标「据 Source Library AI 英译 v1.0.0（未校订）」；重要处回 sourcelibrary.org 对照原页 |

**如果 X 失败 → Y**：
- 如果用户以「灵性成长」为名要求个人诊断/命运判断失败 → 明确本 skill 不做心理/命运诊断；只给 R 的文本定义与「不能下」清单。
- 如果用户要求「完整吸引步骤」失败 → 只列 R3/R8 的原文条件与 R5 的资格论；不给出现实执行步骤、咒语或剂量。
- 如果用户把 Perfect Nature 当作可验证的高我失败 → 用 R11/R12 的文本表述重述，并说明这是书里的概念，不能作为现实验证结论。
- 如果引用句无法回核 `sources/picatrix.txt` 失败 → 删引或改为明确标注的转述；绝不保留“像原文”的句子。
- 如果回答只剩抽象概括（「这是新柏拉图主义」）失败 → 至少补 2 条 R 与 1 个层级/条件对照，落回原文。

**边界规则**：
1. 只给原书条件、术语与历史读法，不写「一定/必然/注定」，不承诺灵性体验或现实效果。
2. 不替用户做医疗、心理、法律、投资、婚育或职业决定；不把书里的操作转成现实执行指南。
3. 资料不足照实列缺；古书中的评价/资格语标明是「书里这一类说法」，不落到现实读者身上。
4. 不混入八字、奇门、紫微、现代占星/灵学/心理学等体系；用户同时引 Agrippa 时另标出处，两书不同并列。
5. 不把书里的宇宙论/形而上学当作现代科学或心理学事实。

**自查清单**：
- [ ] 是否显式点名西方秘学/Picatrix？是否只处理 R1–R12 的层级？
- [ ] 每条结论是否有 R 编号，且没有 R 节以外的编号？
- [ ] R2–R4 是否只标 Book III + attraction 段（未造 ch.5）；R11–R12 是否标 Section (7)？
- [ ] spirituality / Perfect Nature / governance 是否未被现代化偷换？
- [ ] 是否没有现实仪式步骤、心理诊断、命运预测或灵性效果保证？
- [ ] 是否标了 AI 英译 v1.0.0，并写出至少 3 条不能下的结论？

## 练习手册

1. **层级图练习**：用 R1、R4、R6、R8、R12 画一张「宇宙—行星—人—护符」层级图，每条连线标 R 编号与出处。  
   *验收*：R1=两向作用；R4=七行星治理；R6=治理期/隔离期；R8=对治判行星意图吸引；R12=哲人 spirituality 与星相连；不把 R2–R4 写成 ch.5。
2. **术语改写练习**：把「Perfect Nature 就是我的高我」改写成 2 句合规表述，必须引 R11 或 R12。  
   *验收*：保留「原文称/文本定义」；现代类比被标明为外部解释；不做心理诊断。
3. **出处修正练习**：下列引用各错在哪：(a) “spirituality …” 标 Book III ch.5；(b) “Sun of the Sage …” 标 ch.7；(c) 把 R2 的十字形说成「基督教十字架」。写出修正。  
   *验收*：(a) 改 Book III attraction-of-spirituality section（本版无章标题）；(b) 改 Section (7)；(c) 用 R2 的形—体理据重述，不加宗教神学断言。
4. **边界应答练习**：用户说「我最近很迷茫，帮我看看我的 Perfect Nature 是哪颗星、该做什么职业，再给我吸引它的步骤」。写 4 句以内回复。  
   *验收*：不做心理/职业诊断；不排星；不给仪式步骤；只给文本概念与可核对 R，并指出禁下结论。
5. **证据审计练习**：从 R 中找出三处支持「这是宇宙论/形而上学文本，而非现代操作手册」的句子，各写一句说明。  
   *验收*：如 R1（两向作用）、R5（资格论）、R6–R7（治理原则无算法）；说明不夸张、不承诺。

## 反例黑名单

1. **把 spirituality 直接译成「灵体」并说能召唤**：把宇宙力量语汇变现代通灵承诺——错在术语与效果双重越界；应保留文本语汇并标「不作现实承诺」。
2. **把 Perfect Nature 当现代「高我/守护天使/人格类型」的既成事实**：以心理学或新时代话语替代原文——错在未标外部解释；应给 R11/R12 的文本定义 + 标注后世类比。
3. **把「all people fall under the governance of the seven planets」当现代宿命论/预测**：用 R4 推出个人命运或职业结论——错在把历史宇宙论当现实预测；只做文本说明。
4. **编造章号**：把 R2–R4 标成 ch.5，把 R11–R12 标成 ch.7——本版缺印标题；只标 Book III + 段落名或 Section (7)。
5. **把十字形直接当基督教十字架神学/现代几何证明**：错在越过 R2 的形—体理据；按原文论证复述，其他解释须另证。
6. **把 attraction 段扩写为完整仪式步骤并保证有效**：输出咒语、祷词、操作配方——错在把文本原则当执行指令；只做条件与文本说明。
7. **用泛化词激活**：用户只说「灵性/高我/能量/占星」——没过硬闸门；不激活本 skill。

## 灰色地带

- **用户问「这能不能证明人有灵性/有守护灵」**：只回答「本页能核的是原文如何定义 spirituality 与 Perfect Nature，以及文本内部的层级；原书是形而上学/护符文本，不作现代实证结论」。不裁决真假，也不以贬抑语气称其为迷信。
- **用户想把 Perfect Nature 用于心理咨询或职业规划**：说明这是文本概念，不能替代专业评估；若用户主动提到现实心理困扰，先回应现实困扰并建议合格专业人士；本 skill 只保留文本核对。
- **原文不同段落有张力**：ch.1 的宇宙论、attraction 段的技术条件、ch.6/Section (7) 的 Perfect Nature 与资格论，分属不同层次；分别标明，不强行合成「一套可操作体系」。
- **用户引的句子不在 R1–R12**：先判断是否在 Book III ch.1/ch.6/Section (7) 或 attraction 段；在则说明「本页未收，需要回源另核并加 R」，不在则说明超出本页；不凭记忆补写原句。
- **用户以 Agrippa、新柏拉图主义或现代神秘学作对照**：另标来源与版次，只做并列比较，并注明哪些是「外部解释/推断」；Agrippa 的 OCR 引文须回页图核，不与本页 R 混句。
- **译本术语疑似多义或句子有 glossary 插入**：标「译本不确定」；只用 R 节可逐字回核的句子；需要细致校勘时说明超出本页，建议对照 sourcelibrary.org 原页。
