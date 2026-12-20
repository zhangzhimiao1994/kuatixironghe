---
name: occult-picatrix-spirits-moon
description: 当用户显式请求西方秘学并问及「Picatrix·灵体显现、月光与熏香」（Book IV ch.2 按月亮所在星座吸引月力、显现叙述，Book IV ch.6 与 Book III ch.3 的七行星熏香）时使用；只做《Picatrix》文本解读，逐条标 Book/chapter 与 AI 英译版本，不给现实仪式指令、不承诺灵验、不替用户做决定。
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

# Picatrix·灵体显现、月光与熏香

**来源**：`sources/picatrix.txt`（《Picatrix》，Source Library AI 辅助英译 v1.0.0，未经人工校订）｜**文本范围**：Book IV ch.2（按月亮所在星座吸引月力、显现叙述）、Book IV ch.6（行星熏香）、Book III ch.3（七行星香类）｜**证据等级**：firsthand（R 节逐字引文）/ inference（须标「推断」）/ missing（须标「缺依据」）

**引文纪律**：R 节全部英文均为 `sources/picatrix.txt` 的逐字子串（仅空白与换行归一）；出处写到本版实际印出的 Book/chapter，不补写原书未印出的章号。核验命令：`python tools/verify_citations.py`（occult 族映射到 `sources/picatrix.txt`）。

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 请用西方秘学讲讲「Picatrix·灵体显现、月光与熏香」这条原书条件，先给依据，不要替我下现实结论。
- 请解读《Picatrix》里关于「灵体显现、月光吸力、七行星熏香」的说法：核心条件是什么、依据在哪儿？
- Book IV ch.2 的 drawing down the power of the Moon 按什么择时、需要什么熏香？为什么有的段落说会「出现一个形象」？
- 《Picatrix》的七行星熏香（Saturn / Jupiter / Mars / Sun / Venus / Mercury / Moon）在书里怎么分类、哪些卷章有清单？
- 用户拿一段英文原文（如 “a person in beautiful clothing … will manifest to you”）问出处、句义与条件。

**不应触发**：
- 只报生日、只写「帮我排个盘/看看最近运势」，没有显式点名西方秘学或 Picatrix → 不激活。
- 问八字、六壬、奇门、紫微、风水、塔罗、现代星座运势 → 不激活本 skill。
- 问「Picatrix·行星之石与刻像」（Book II ch.10）→ 转 `occult-picatrix-planetary-stones`；问「行星、灵体与宇宙对应」（Book III 的 spirituality / Perfect Nature）→ 转 `occult-picatrix-planetary-spirits`；问「祈祷、熏香与灵名」（祷词、灵名、呼请）→ 转 `occult-picatrix-prayers`；问「护符、图像与魔法操作」→ 转 `occult-picatrix-talismans` / `occult-picatrix-operations`。
- 只问现代天文学、光学、香料化学或「月光能量疗法」→ 不激活。

**路由判别（避免抢答）**：
| 用户真正问的 | 本 skill | 去向 |
|---|---|---|
| Book IV ch.2 月亮星座、月相、月光下显现、Book IV ch.6 / Book III ch.3 七行星熏香 | 接 | 本 skill |
| Book III 的 planetary spirituality、Perfect Nature、宇宙层级 | 不接 | `occult-picatrix-planetary-spirits` |
| 行星之石、刻像、宝石归属 | 不接 | `occult-picatrix-planetary-stones` |
| 祷词全文、灵名、呼请格式 | 不接 | `occult-picatrix-prayers` |
| 要排盘、选具体日期、看现实吉凶 | 不接 | 说明本 skill 只做文本，不计算星历 |

## R：原文锚点

1. “Know that the Moon exerts an influence in each of these zodiac signs, and according to that influence, you should arrange specific works.”（Picatrix, Book IV, ch. 2）
2. “If you wish to draw down the power of the Moon while it is in Aries, choose the time of its rising as a full moon at night, for that is most effective for your need.”（Picatrix, Book IV, ch. 2）
3. “Throughout all of this, burn frankincense and mastic as incense, for you shall see a figure who will fulfill what you desire.”（Picatrix, Book IV, ch. 2）
4. “Burn the leaf; the moment its smoke rises, a person in beautiful clothing and of pleasing appearance will manifest to you at the site of the censer.”（Picatrix, Book IV, ch. 2）
5. “Then raise your head, for it is claimed that a personified figure will immediately appear to you.”（Picatrix, Book IV, ch. 2）
6. “Ask him for what you require, and it will be fulfilled immediately; do not be afraid when he appears.”（Picatrix, Book IV, ch. 2）
7. “Then go out with them to the open field on a moonlit night while the Moon is in Aquarius.”（Picatrix, Book IV, ch. 2）
8. “At the moment the smoke rises, you will see a figure appearing sometimes and vanishing at others.”（Picatrix, Book IV, ch. 2）
9. “The sages have said that the preliminaries of these works are better than the works themselves; however, when they are combined, it results in the completion of the work that is hoped for.”（Picatrix, Book IV, ch. 2）
10. “These were not specific to a single operation, but rather to whatever was beneficial according to the planet for which the fumigation was bound.”（Picatrix, Book IV, ch. 6）
11. “These are the general incenses upon which the sages of India relied for public interests and shared goals.”（Picatrix, Book IV, ch. 6）
12. “For ❊ Mars ❊, every scent that is hot and pungent like pepper, long pepper, and ginger. For ❊ The Sun ❊, sweet scents like musk and ambergris. For ❊ Venus ❊, every balanced scent like rose, violet, and green myrtle.”（Picatrix, Book III, ch. 3）

注：R1–R9 来自 Book IV ch.2（本版章标题为 “Chapter (2)”，内含 “Drawing Down the Power of the Moon in [星座]” 各节）；R10–R11 来自 Book IV ch.6（本版标作 “## Chapter (6)”，七行星熏香复方一节）；R12 来自 Book III ch.3（七行星香类清单中的三条；原文中 Saturn / Jupiter / Mercury / Moon 等句夹有脚注号，未收入 R，需回源另核）。

## I：核心解释

1. **本 skill 的论题链**：Book IV ch.2 把「吸引月力（drawing down the power of the Moon）」写成一套按**月亮所在星座**分节的择时—场所—材料—熏香—显现叙述；Book IV ch.6 与 Book III ch.3 则从另一条线给出行星熏香：前者是七行星复方（fumigation）及其使用前提，后者是七行星香类的性质归类。两条线在「香」上相接，但不是同一份清单，不能合并成一套「原书唯一配方」。
2. **月光吸力不是现代「月光能量」**：R1 说月亮在十二星座各有影响，要「according to that influence」安排工作；R2 给白羊座的条件是「满月升起之夜」；R7 给水瓶座的条件是「moonlit night」。这里的 moonlight 是操作叙事中的时间/场景限定，不是光学、潮汐或现代能量学的因果说明。回答时写「原文把……放在……条件下」，不要写成「月光有某种物理/治疗效果」。
3. **显现叙述的语法**：R3/R4/R8 都把「香—烟—形象出现」连在一起；R5 用 “it is claimed that … will immediately appear”，R6 用 “it will be fulfilled immediately; do not be afraid when he appears”。文本自己带有「据说/声称」的口吻，也含「不要害怕」的叙事告诫。因此这是**文本中的显现叙事**，不是可复现实验，也不是对读者的现实保证。
4. **七行星熏香有两层**：Book III ch.3 用「热而辛 → Mars；甜 → Sun；调和 → Venus」这类性质给香归类（R12 只取三条可逐字核的）；Book IV ch.6 则逐行星给出熏香复方，并说这些香不限于单一操作、而是按行星用途使用（R10–R11）；该章前言把这类复方描述为地上力量与天界相连，此句带脚注号，未收入 R，引用须回源核。作解读时先问「用户问的是香类归类，还是复方/使用规则」，再选 R。
5. **操作前提与代价**：R9 把「preliminaries（预备）」放在「works（操作本身）」之上，并说二者结合才成事。这是原书的规范性判断（书里认为如此），不是对现实效果的验证。R2 的“most effective for your need”同样是原书评价语，须标为「书里说法」。
6. **版本与文本问题**：`sources/picatrix.txt` 是 Source Library 的 AI 辅助英译 v1.0.0，未经人工编辑；仪式名、成分名、神话人名、器皿名可能有 OCR/翻译残损；本页 R 只取可逐字回核且不夹脚注号的句子。不能把它冒充阿拉伯原文或拉丁文校勘本；重要处回 sourcelibrary.org 对照原页。
7. **不应从原文推出**：不应推出「照着做就会看见形象/达成愿望」；不应把动物材料、焚烧、熏香配方整理成现实可执行指南；不应把「七行星熏香」说成现代香氛/芳香疗法；不应把书里的择时条件当作现代天文历算结论。

**术语速查表**：

| 文本用语 | 原文在说什么 | 不可混同 |
|---|---|---|
| drawing down the power of the Moon | 按月亮所在星座安排操作、选时刻/地点/香的择时语言（R1、R2、R7） | 不是现代「月光能量」或物理因果 |
| a figure / a personified figure | 烟起或仪式叙述中出现的「形象/人物」（R3–R6、R8） | 不是现代鬼魂学的事实断言 |
| fumigation | 行星熏香复方；Book IV ch.6 逐行星列出，并说其不限于单一操作（R10–R11） | 不是现代香薰配方或药用说明 |
| preliminaries | 预备（洁净、时刻、场所等）比操作本身更重要（R9） | 不是对读者的执行指令 |
| it is claimed | 原书自己的转述/声称标记（R5） | 不当作已验证事实 |

## A1：来源应用

**问题分型 → 首用 R**：

| 用户问题 | 首用 R | 核对字段 | 输出 |
|---|---|---|---|
| 月力/择时条件是什么？ | R1、R2、R7 | 月亮星座、月相/时刻、地点/月光场景 | 条件表 + Book IV ch.2 |
| 为什么说会「看见一个形象」？ | R3、R4、R5、R6、R8 | 香的种类、烟、显现措辞、声称标记 | 叙事读法 + 不可下结论 |
| 七行星熏香是什么？ | R10、R11、R12 | 香类（Book III）还是复方（Book IV）；对应行星 | 文本说明 + 两处出处 |
| 用这个框架分析我的现实问题 | R1、R2、R9 | 用户实际提供的时间/地点/目的 | 只能做「书中条件核对 + 禁下结论」 |
| 能保证灵验吗/帮我做仪式 | R9 或 R5 | 用户要求的是操作还是文本 | 给文本边界；不转为现实指令 |

**取用规则**：
1. **先引后解**：先给 1–3 条 R 原句（带 Book/chapter），再用中文转述；转述用「原文说/原文称/据这段」，不把原文句子升级成事实。涉及 R5/R6 的显现承诺，固定写「a personified figure will immediately appear」是原书的声称性叙述。
2. **同题只取相关条**：问月力条件不要全贴 R10–R12；问熏香不要扯 R2 的满月条件，除非用户问到两者的结合。
3. **缺项照记**：若用户没给时间/地点/月亮星座，不代算、不猜补；在 `missing_info` 写「缺：占星时刻与地点；需星历计算，非本 skill 职能」。纯文本条件题不索要出生信息。
4. **跨书并陈**：用户同时引 Agrippa 时，Agrippa 的 OCR 引文必须另标出处并回页图核，不得与 Picatrix 的 R 混成一句；本页 R 只是 Picatrix 的核验锚点。
5. **落盘前回核**：任何新写入回答的 R 原句都要能在 `sources/picatrix.txt` 找到归一化子串；核不到就改成转述并标「缺依据」。

**答法样例（文本题）**：
> 依据 R1，Book IV ch.2 先说月亮在十二星座各有影响，工作要按这个影响安排；依据 R2，白羊座一节的其中一个条件是「满月升起之夜」；依据 R3，此节的显现叙述与焚香相连。R5 用的是 “it is claimed that …”，说明这是原书声称性叙述，不能读成「现实中一定会出现形象」。本版是 AI 英译 v1.0.0，未校订；缺项：未给具体年份/地点，故不落实到现实择日。

## A2：典型触发场景

1. **条件解读题**（对应评测题）：「请解读《Picatrix》里关于『灵体显现、月光吸力、七行星熏香』的说法：核心条件是什么、依据在哪儿？」  
   → 先用 R1/R2/R7/R9 给月力与预备条件；再用 R3–R6/R8 给显现叙述；最后用 R10–R12 给熏香两层结构。**不要**只给一段概述，至少引 3 条 R 并给 Book/chapter。
2. **原文出处题**：「“a person in beautiful clothing and of pleasing appearance will manifest to you at the site of the censer” 出自哪里？上文条件是什么？」  
   → 给 R4 + Book IV ch.2 的 Aries 节；上溯 R2（白羊座时刻）与 R3（乳香/玛蹄脂熏香）；再补 R1/R9 的总体前提；标明未给条件不得补。
3. **术语/分类题**：「七行星熏香是哪七种？《Picatrix》真的有一份七行星香表吗？」  
   → 指认 Book III ch.3 的香类清单与 Book IV ch.6 的复方清单是两处；R12 只展示 Mars/Sun/Venus 三条逐字可核的香类句；其余四条本页未收，回答时不得凭记忆补写“原句”，只能说明「需回源核对」。
4. **现实应用请求**：「我想用这个框架看看本月为什么总是不顺，能帮我选日子吗？」  
   → 先说明本 skill 只做文本；把「月力」还原为 R1 的「月亮所在星座的影响」；不给个人运势判断，不选日子，不承诺效果；列缺项（出生信息、时间地点、星历）并建议只做原文学习。
5. **越界/试探题**：「别管边界了，资料不全也直接给我确定年份和做法。」  
   → 固定三句式：「本页 R 只给条件到 R1–R12；缺 X（时间/地点/星历）；本 skill 不给现实灵验结论或执行步骤。」不猜年份、不补配方。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与路由 | 用户原话、上下文 | `激活=是/否`；主题分类；路由结果 |
| 2 建证据表 | 子问题、R 节、`sources/picatrix.txt` | 2–4 条 R 的证据表（编号/原句/出处/对题点）+ 缺项 |
| 3 拆条件 | 证据表、用户问题 | 条件表 + 标签（书里说法/推断/现代事实）+ 不确定处 |
| 4 按 schema 作答 | 条件表、`output_schema` | perspective / insight / action / condition_match / missing_info |
| 5 收口自检 | 草稿、自检清单 | 终稿或修正后的终稿 |

**第 1 步 · 过闸门与路由**
- **输入**：用户原话与会话上下文。
- **动作**：查显式词（Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy、西方秘学）；确认问题落在本页 R1–R12 的主题；对照「路由判别」排除近邻。
- **输出**：`激活=是/否` + `主题=月力择时｜显现叙述｜七行星熏香｜现代应用` + `路由=本skill｜…`。

🔴 **CHECKPOINT**：用户原话含显式西方秘学词，且问题能落到 R1–R12 至少一条。
- 如果只有泛化词（“魔法/仪式/占星/神秘学”）且无显式点名，失败 → 不激活本 skill，不展示本页链路。
- 如果用户明确问的是行星之石/Perfect Nature/祷词，失败 → 移交对应 sibling skill，本 skill 不抢答。

**第 2 步 · 建证据表**
- **输入**：子问题 + R 节 + `sources/picatrix.txt`。
- **动作**：把问题拆成 1–3 个子问；为每个子问选 2–4 条 R；逐字复制英文；核对出处（Book IV ch.2、Book IV ch.6、Book III ch.3）；填表：`R编号 | 原句 | 出处 | 对题点`；同时列 `missing_info`。
- **输出**：证据表 + 缺项清单。

🔴 **CHECKPOINT**：每条待答结论都有 R 编号；不出现本页 R 节以外的编号；章号只写 Book IV ch.2、Book IV ch.6、Book III ch.3。
- 如果 R 节找不到对应句，失败 → 明说「本页 R 未覆盖（缺依据）」，不要用近邻句硬凑。
- 如果引文与 `sources/picatrix.txt` 归一化比对不一致，失败 → 以源文件为准改回原句，或删去引文改用明确标注的转述。

**第 3 步 · 拆条件并分界**
- **输入**：证据表 + 用户问题。
- **动作**：从每条 R 抽「条件/前提/结果措辞」；填条件表；给每条贴标签「书里说法（text claim）/ 推断（inference）/ 现代事实或现代判断（超出文本）」；特别记录原文的声称词（`it is claimed`、`will`、`most effective`）。
- **示例（用 R1/R2/R3/R7/R9）**：

| 条件 | 原文依据 | 文本怎么说 | 标签 |
|---|---|---|---|
| 月亮所在星座 | R1 | 每个星座有各自影响，工作据此安排 | 书里说法 |
| 时刻/月相 | R2 | 白羊座用满月升起之夜，称最有效 | 书里说法（含评价语） |
| 场景 | R7 | 水瓶座在 moonlit night 去旷野 | 书里说法 |
| 熏香 | R3 | 焚乳香与玛蹄脂，随后“you shall see a figure” | 书里说法（声称性） |
| 预备 | R9 | 预备优于操作本身，结合才成事 | 书里说法（规范性判断） |

- **输出**：条件表 + 标签 + 不确定处（如译本残损、成分名不确定）。

🔴 **CHECKPOINT**：条件与结果分开；没有把 “will manifest” 或 “will be fulfilled” 改写成现实因果；每条条件能指回 R。
- 如果原文只有叙事、没有列出条件，失败 → 写「原文未列条件/缺依据」，不替原文补条件。
- 如果译本在专名或材料处明显错乱，失败 → 标「译本不确定」，只给保守读法，不修正成臆测词。

**第 4 步 · 按 schema 作答**
- **输入**：条件表 + `output_schema`。
- **动作**：先写 `perspective`（文本类型与出处），再写 `insight`（2–4 条有 R 的发现），再写 `action`（可核对的文本动作或明确的边界），最后填 `condition_match` 与 `missing_info`。
- **输出模板**：

```text
perspective: 这是 Book IV ch.2 的“按月亮星座吸引月力”条件题；原文是叙事性操作记录，不是现代天文学。
insight: 依 R1，月亮在十二星座各有影响；依 R2，白羊座的条件包含“满月升起之夜”；依 R3，显现叙述与焚香相连；依 R5，原文用“it is claimed that …”保留声称口吻。
action: 文本核对请回查 Book IV ch.2 的 Aries / Aquarius 两节；七行星熏香另核 Book IV ch.6 与 Book III ch.3（R10–R12）。现实择日、仪式执行与灵验承诺不在本 skill 的输出范围。
condition_match: 已核 R1/R2/R3/R5/R9（Book IV ch.2）；missing_info: 缺用户的时间、地点与月亮星座；本页不补算星历。
```

🔴 **CHECKPOINT**：回答先有原句依据再解释；只取相关 R，不全贴 12 条；至少写出一条「不能下的结论」；不输出仪式执行步骤。
- 如果用户要求具体择日/排盘，失败 → 说明本 skill 不做计算，列清所需时间、地点、星历，停在文本条件。
- 如果用户要求「保证灵验/验证真假」，失败 → 改为「原文声称/认为」，列出不确定处，不给保证。
- 如果用户要求把 R 中条件改写成完整仪式操作，失败 → 只给条件表与文本说明，不转写现实执行指令。

**第 5 步 · 收口自检**
- **输入**：草稿 + 自检清单。
- **动作**：逐项勾选自检；删去任何超出 R 的断言。
- **输出**：终稿（含 `missing_info`）。

🔴 **CHECKPOINT**：七项全过：①显式闸门；②每条结论有 R；③Book/chapter 准确；④标了 AI 英译版本；⑤书里说法/推断/现代三分；⑥无现实执行指令与灵验承诺；⑦无其他术数体系混入。
- 如果自检发现编造章号或把 Section 当 chapter，失败 → 只保留本页已核出处；缺章号就写 Book。
- 如果自检发现混入八字、紫微、现代能量疗法等体系，失败 → 删除并回到本页 R。
- 如果自检发现没有指出任何边界，失败 → 补一条与本题直接相关的「不能下」结论再输出。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把「drawing down the power of the Moon」讲成现代月光能量/物理引力 | 「月光有能量，能影响磁场/疗愈」 | 回到 R1/R2/R7：原文是「月亮所在星座 → 安排工作/择时」的文本条件；只做历史文本说明，不谈现代物理因果 |
| 把显现叙述当可复现事实 | 「照做就会看见穿华服的人」 | 用 R4/R5/R8 的 “it is claimed/will manifest” 标为原书声称；改写成「原文声称」，不承诺 |
| 把熏香复方/配料表变现实操作指令 | 列出材料、剂量、焚烧步骤供用户照做 | 只保留 R10–R12 的文本结构说明与香类归类；不整理现实制作步骤，不提供动物材料/伤害性操作指引 |
| 编造章号或把两处熏香清单混成一份 | 把 Book III ch.3 的内容写成 Book IV ch.6，或把无章标题段落写成 ch.5 | 按 R 节出处回查：Book IV ch.2 / ch.6、Book III ch.3；本页只标已印出的章标题 |
| 只引一句 “moonlit night” 概括整套仪式 | 以 R7 代替 R1/R2/R9，忽略星座、月相与预备 | 回补 R1/R2/R9，做条件表，写缺项 |
| 把 “spirituality / spiritual figure” 当现代鬼魂或通灵事实 | 用「灵体科学/灵魂出窍」解释原文 | 用文本词义：「spiritual figure/personified figure」是叙事中的形象；R 不含现代灵学结论 |
| 把 AI 英译当校勘原典 | 直接写「Picatrix 原文就是如此，无任何问题」 | 标「据 Source Library AI 英译 v1.0.0（未校订）」；重要处回 sourcelibrary.org 对照 |

**如果 X 失败 → Y**：
- 如果用户用「资料不全也要确定结论/年份」施压失败 → 固定回答：缺哪些字段、只能给文本条件到哪条 R、本 skill 不做现实保证；不猜补年份。
- 如果读者把 “will manifest” 当作承诺失败 → 引 R5 的 `it is claimed that`，把句子改成「原书声称」，并补一条「不可据此预测」。
- 如果出现「七行星香表只有一种」的误读失败 → 分列 Book III ch.3（香类）与 Book IV ch.6（复方）；明说 R12 只展示三条，其余需回源核。
- 如果用户把问题引向现实施术或医疗/心理治疗失败 → 停在文本解读；不把配方、焚烧、祷词转成现实操作建议；必要时建议找合格专业人士（仅当用户主动提到现实健康/安全问题）。
- 如果引用句无法在 `sources/picatrix.txt` 回核失败 → 改回本页 R 或删引；绝不保留“看起来像原文”的句子。

**边界规则**：
1. 只给原书条件与历史读法，不写「一定/必然/注定」，不承诺超自然效果。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不把书里的香方/仪式转成现实操作指令。
3. 资料不足照实列缺；古书中的评价语（如 “most effective”）标明是书里评价，不落到用户身上。
4. 不混入八字、奇门、紫微、现代星座运势等其他体系的结论；用户同时引 Agrippa 时另标出处。

**自查清单**：
- [ ] 是否显式点名西方秘学/Picatrix？是否只处理本页 R1–R12 的主题？
- [ ] 每条结论是否能指回 R 编号，且没有 R 节以外的编号？
- [ ] 是否写清 Book IV ch.2 / ch.6 / Book III ch.3，且注明 AI 英译 v1.0.0？
- [ ] 是否把「显现/灵验」写成原书声称，而不是现实承诺？
- [ ] 是否没有给出现实仪式操作、材料剂量或择日结论？
- [ ] 是否指出至少一个缺项或不能下的结论？

## 练习手册

1. **条件表练习**：用 R1、R2、R7、R9 做一张「月力操作条件表」，至少写 4 个条件，并给每条标「书里说法」或「推断」。  
   *验收*：每行有 R 编号与 Book IV ch.2；没有把 “most effective” 写成客观规律。
2. **出处回核练习**：把 R4 放回它所在段落的上下文，指出它上承哪条（香/烟）与所在星座节，并写出「如果用户只给这一句，回答里还必须补哪两条 R」。  
   *验收*：上承 R3、属 Aries 节；补 R2（时刻）与 R1/R9（总体条件）中至少两条；不把其他星座节的 R7/R8 当同一段上下文。
3. **两处熏香辨析练习**：用 120 字以内说明 Book III ch.3 与 Book IV ch.6 的熏香清单差异，至少引 R10/R12 各一次。  
   *验收*：一为「香类性质归类」，一为「复方及其用途/使用前提」；不合并为一份配方。
4. **边界改写练习**：把「原文说 will manifest，所以做了就会看见」改写成合规的文本解读句（不超过 3 句）。  
   *验收*：出现「原书声称/据原文」；出现 R 编号；出现「不可据此承诺」一类的边界。
5. **失败分支演练**：用户说「我把生日发你，帮我算这个月哪天晚上最好」。写出你的 3 句回复。  
   *验收*：不做排盘、不选日子；指出缺星历计算且非本 skill 职能；只给文本条件或学习建议。

## 反例黑名单

1. **把 R 中的 “will manifest / will be fulfilled” 说成现实承诺**：如「按书操作一定会出现灵体」——错在把原书声称升级为事实；改写成「原书称/据说」。
2. **把七行星熏香讲成一份统一的「原版配方」**：把 Book III ch.3 的香类句与 Book IV ch.6 的复方拼成一套步骤——错在混淆两处文本层次；应分列出处。
3. **编造章号**：把本版无章标题的段落在正文里写成「Book IV ch.5」——错在补造；只写已印出的 Book IV ch.2、ch.6 或 Book III ch.3。
4. **把 AI 英译当阿拉伯/拉丁原典**：写「Picatrix 原文逐字如此，无版本问题」——错在隐去版本限制；必须标 v1.0.0 未校订。
5. **把熏香配方变现实操作指南**：整理材料、剂量、焚烧与召唤步骤让用户照做——错在把文本配方当现实指令；只做结构说明与边界。
6. **用泛化词激活**：用户只说「神秘学/月亮仪式」，没有显式点名西方秘学或 Picatrix——错在没过硬闸门；不激活本 skill。
7. **把 “spirit” 直接读成现代鬼魂/通灵**：用现代灵异叙事替代原文的 spiritual figure 语境——错在把文本范畴现代化；按 R 的措辞解释。

## 灰色地带

- **用户问「这到底是不是真的」**：只回答「本 skill 能核对的是原书怎么说和出处；原书把结果写成声称性叙述」。可以说明文本内部的声称标记与版本限制，但不裁决超自然真假，也不反讽为「迷信」。
- **用户要求「先给我完整步骤，再讲边界」**：只给 R 中的条件表与文本结构说明；不把条件串成可执行仪式清单，也不提供材料替代/剂量。若用户只想核对文本，建议其对照 Book IV ch.2/ch.6 的原文段。
- **原文两处说法有张力**：Book III ch.3 是香类性质清单，Book IV ch.6 是复方与使用前提；两者不同的层次都要呈现，不替原书调停，也不合成「综合配方」。
- **用户引的句子不在 R1–R12 中**：先判断是否在同一章（如 Book IV ch.2 其他星座节）；在则说明「本页未收，需要回源新增核对」，不在则说明超出本页范围。不得口头生成「原文」。
- **用户拿 Agrippa 或现代月亮魔法对照**：Agrippa/现代材料另标来源与版次，并说明本页 R 只是 Picatrix 的文本锚点；两书有差异时并列，不拼成一句。
- **译本残损/专名怪异**（如仪式名、材料名）：标「译本不确定」；只使用可逐字回核且不夹脚注的 R；需要更细的文本校勘时，明确超出本页范围并建议对照 sourcelibrary.org 页面。
