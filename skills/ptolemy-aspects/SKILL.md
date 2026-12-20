---
name: ptolemy-aspects
description: 星座与行星间关系（相位）读法。用户问两颗行星或两点是对冲、三分、四分、六分还是隔绝，或问“统辖/服从”“互视等力”“隔绝”及“三分六分为什么和谐、四分对冲为什么是异类”时使用；盘题再给出生信息。落盘前先用 tools/paipan.py 取真实黄经与宫位，缺数据只答原则；只按《Tetrabiblos》Book I 第16–19章读关系，不作事件、健康或命运预言。
input_schema:
  required: [birth_info, two_points, aspect_or_relation]
  optional: [sign_pair, orb_or_distance, topic]
output_schema:
  primary: {aspect_name: string, harmony_or_discord: string, relation_read: string}
  secondary: [commanding_obeying, beholding_equal, inconjunct_flag]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 星座间的关系：四个相位、统辖/服从、互视等力与隔绝

**来源**：`sources/tetrabiblos-ashmand.txt`《Tetrabiblos》BOOK THE FIRST, CH. XVI–XIX（Ashmand 英译）｜证据等级：firsthand｜计算表与关系对照见 [references/ptolemy-aspects.md](references/ptolemy-aspects.md)。

## 触发条件

**应该触发**：
- 给了出生信息，问两颗行星或上升/中天等两点“是不是对冲/三分/四分/六分”“差多少度”。
- 问“三分六分是不是都和谐、四分对冲是不是都不和，为什么”。
- 问两个星座是否“统辖/服从”“互视等力”“隔绝”，或“隔一个宫算不算有关系”。
- 问“半四分/五分/七分按托勒密算不算”，或要把某两个点之间的关系并入关系、合作、冲突主题的文本读法。

**不应触发**：
- 问单个星座冷热干湿、单个行星性质 → `ptolemy-sign-natures`、`ptolemy-planet-natures`。
- 问某星在某星座的庙旺/界/面 → `ptolemy-dignities`；问入相位/出相位、速度、顺逆 → `ptolemy-planet-condition`。
- 要“会不会出事/一定分开/健康如何”的事件结论 → `ptolemy-prescience-frame` 或对应主题；本 skill 只读关系。
- 只问合相（同宫/同度） → 合相不在本章四相位内，按合相与行星处境主题另读。

**数据前提**：原则题（“三分为什么和谐”）不需要出生信息；落盘题必须有两点真实星座/黄经。只有出生日期、没有时刻地点时，不报上升、宫位或依赖宫位的结论。

## R：原文锚点

1. "This mutual configuration attaches to all parts diametrically distant from each other, containing between them two right angles, or six signs, or a hundred and eighty degrees"（BOOK THE FIRST, CHAPTER XVI）
2. "it also exists in all parts at the triangular distance from each other, containing between them one right angle and a third, or four signs, or a hundred and twenty degrees"（BOOK THE FIRST, CHAPTER XVI）
3. "also, in all parts at the quadrate distance from each other, containing between them exactly one right angle, or three signs, or ninety degrees"（BOOK THE FIRST, CHAPTER XVI）
4. "and, also, in all parts at the hexagonal distance from each other, containing between them two-thirds of a right angle, or two signs, or sixty degrees."（BOOK THE FIRST, CHAPTER XVI）
5. "Of these configurations, the trine and the sextile are each called harmonious, because they are constituted between signs of the same kind; being formed between either all feminine or all masculine signs."（BOOK THE FIRST, CHAPTER XVI）
6. "The opposition and quartile are considered to be discordant, because they are configurations made between signs not of the same kind, but of different natures and sexes."（BOOK THE FIRST, CHAPTER XVI）
7. "Any two signs configurated with each other at an equal distance from the same, or from either equinoctial point, are termed commanding and obeying, because the ascensional and descensional times of the one are equal to those of the other, and both describe equal parallels."（BOOK THE FIRST, CHAPTER XVII）
8. "The signs in the summer semicircle are commanding; those in the winter semicircle, obeying: for, when the Sun is present in the former, he makes the day longer than the night; and, when in the latter, he produces the contrary effect."（BOOK THE FIRST, CHAPTER XVII）
9. "Any two signs, equally distant from either tropical sign, are equal to each other in power"（BOOK THE FIRST, CHAPTER XVIII）
10. "All signs, between which there does not exist any familiarity in any of the modes above specified, are inconjunct and separated."（BOOK THE FIRST, CHAPTER XIX）
11. "All parts which are distant from each other in the space of one sign only are considered inconjunct, because they are averted, as it were, from each other"（BOOK THE FIRST, CHAPTER XIX）
12. "all parts distant from each other in the space of five signs are also considered inconjunct, because they divide the whole circle into unequal parts"（BOOK THE FIRST, CHAPTER XIX）

## I：核心解释

1. **四相位是黄道距离的四种名称**：对冲＝六宫/180°，三分＝四宫/120°，四分＝三宫/90°，六分＝两宫/60°（R1–R4）。本章只认这四种彼此配置的距离，不把半四分、五分等后来相位混入。
2. **和谐/不和看同类还是异类**：三分、六分在同性别（全阳或全阴）星座间构成，故称和谐；四分、对冲在异类星座间构成，故称不和（R5、R6）。阳/阴星座表：白羊、双子、狮子、天秤、射手、水瓶为阳；金牛、巨蟹、处女、天蝎、摩羯、双鱼为阴。这里的“不和”只表示性质相异、较难调和，不等于灾祸。
3. **统辖/服从是附加关系，不是第五种相位**：两宫距同一分点等距时，升起与落下用时相等；夏半圆（白羊至处女）的宫统辖，冬半圆（天秤至双鱼）的宫服从（R7、R8）。整宫读法下，成对关系是：金牛统辖双鱼、双子统辖水瓶、巨蟹统辖摩羯、狮子统辖射手、处女统辖天蝎；白羊与天秤为起算的分点宫，不成对。
4. **互视等力（beholding / equal power）也是附加关系**：两宫距同一至点等距，昼夜与时辰长度相应相等，故力量相等、彼此互视（R9）。整宫读法下成对为：白羊–天秤、金牛–处女、双子–狮子、天蝎–双鱼、射手–水瓶。它与“相位”可同时成立，例如金牛–处女既是三分，也是互视等力。
5. **隔绝**：不在上述任何熟悉关系内的两宫，为隔绝、分离（R10）；一宫之隔与五宫之隔是本章的典型（R11、R12）。同宫（0 宫距）不归本章处理，属于合相问题。
6. **先宫位关系，后精确度数**：先按星座序号差定四相位或“一宫/五宫隔绝”，再用真实黄经差核对精确相位。`tools/paipan.py` 的六度容许是计算工具口径，不改写成原书教条；超出容许时只说“整宫层面属某类，容许度内未成精确相位”。

## A1：来源应用 — 书里的取法

- **量宫数**：把两点各自落座的序号相减取最小周距；2＝六分、3＝四分、4＝三分、6＝对冲（R1–R4）。1 或 5 → 隔绝（R11、R12）。
- **判和谐**：三分、六分 → 和谐；四分、对冲 → 不和（R5、R6）。要用书里的理由“同类/异类”，不能只说“好/坏”。
- **判统辖/服从**：先看是否在上述五对整宫配对中；再按夏半圆/冬半圆定谁统辖（R7、R8）。
- **判互视等力**：看是否在上述五对“距至点等距”的整宫配对中（R9）。
- **精确相位**：有真实黄经时，算最小角距 Δ，和 0°/60°/90°/120°/180° 比；本章不处理 0°合相。
- **落盘只作关系读法**：用“偏和谐/偏不调和/彼此隔绝”等关系词，不补写“必然发生什么”。

## A2：典型触发场景

1. “我太阳天蝎、月亮水瓶，是不是四分？这意味着什么？”
2. “三分六分是不是都好？四分对冲是不是都坏？书里的道理是什么？”
3. “我的两颗星一个在金牛、一个在双鱼，谁统辖谁？是不是六分？”
4. “这两个宫只隔一个宫，算不算有关系？我看别人用半四分，能用吗？”
5. “金牛和处女又三分又互视等力，是两条依据还是一条？”

## E：执行步骤

**输入→输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分诊 | 用户原话 | 原则题/盘题/越界题；缺项 |
| 2 取数 | 出生日期时刻地点，或用户给的两点黄经/星座 | paipan 原表或两点值 |
| 3 量距 | 两点的星座序号与黄经 | 宫位周距与精确角距 Δ |
| 4 定相位与和谐 | 周距、Δ、两宫阴阳 | 四相位/非相位；和谐/不和 |
| 5 附加关系 | 两宫配对 | 统辖/服从、互视等力、隔绝标记 |
| 6 收口 | 以上字段 | 带 R 依据的关系读法；不作事件预言 |

1. **分诊**　输入：用户原话 → 输出：原则题/盘题/越界题；缺项。只问定义或原则 → 直接读 R/I，不索要出生信息；问“我的盘/这两个点” → 进入取数；问“一定出事/健康” → 只作关系读法，直接转 `ptolemy-prescience-frame`。
   🔴 **CHECKPOINT**：盘题却无出生信息，也无用户给的两点星座/黄经 → 只给原则说明，不报个人盘面。
2. **取数**　输入：出生日期时刻地点，或用户给的两点黄经/星座 → 输出：paipan 原表或两点值。有出生资料时，按 [references/ptolemy-aspects.md](references/ptolemy-aspects.md) 在包根目录运行：
   ```bash
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ --lat LAT --lon LON --place "PLACE"
   ```
   读取“上升/中天/七政”的黄经与星座；从“主要相位”表取辅助核对。用户直接给两点黄经或星座时照用，并注明来源。**若 `pymeeus` 缺失 → 按 `docs/排盘与星历.md` 用清华镜像安装后重跑；若报编码错误 → 加 `-X utf8`；若时间只到时段 → 上升/宫位标“未校正”；若只有日期无时刻 → 不报上升/宫位。**
   🔴 **CHECKPOINT**：没有真实黄经或星座，不得填“某度某分”或“精确相位”。
3. **量距**　输入：两点的星座序号与黄经 → 输出：宫位周距与精确角距 Δ。星座序号按白羊=0、金牛=1……双鱼=11；周距 `m = min(|i−j|, 12−|i−j|)`。有黄经时算 `Δ = min(|λ1−λ2|, 360−|λ1−λ2|)`。**若两点同宫 → 记“合相，另章处理”，不硬塞进四相位；若 m=1 或 5 → 先记“无四相位，待第5步核隔绝”（R10–R12）。**
   🔴 **CHECKPOINT**：同宫只归合相，一宫/五宫不称“弱相位”；宫距以外不自行加戏。
4. **定相位与和谐**　输入：周距、Δ、两宫阴阳 → 输出：四相位/非相位；和谐/不和。按 R1–R4：m=2 六分、3 四分、4 三分、6 对冲。按 R5–R6 用两宫阴阳判和谐/不和：同性别为和谐的两类，异类为不和的两类；有精确 Δ 时核对是否在 6°容许内。**若整宫成相位但 Δ 不在容许内 → 只写“整宫关系，容许内未成精确相位”；若用户把“不和”说成“必受灾” → 改写成“性质相异、较难调和”，不接事件断言。**
   🔴 **CHECKPOINT**：相位名称必须同时能说出宫数和度数，不接受只贴“好相位/坏相位”标签。
5. **附加关系**　输入：两宫配对 → 输出：统辖/服从、互视等力、隔绝标记。查 [references/ptolemy-aspects.md](references/ptolemy-aspects.md) 的整宫配对表，按 R7–R9 标出统辖方/服从方、是否互视等力；m=1 或 5 且不在任何熟悉关系内 → 按 R10–R12 记隔绝。**若一对同时是相位与统辖/互视 → 两类依据都列，不重复计成“两个相位”；若用户采用精确度数法得到不同互视配对 → 先声明口径，不与整宫法混判。**
   🔴 **CHECKPOINT**：不得把统辖/服从或互视等力叫作第五、第六种相位。
6. **收口**　输入：步骤 1–5 全部字段 → 输出：带 R 依据的关系读法（不作事件预言）。按输出 schema 写 `aspect_name`（如“四分；同时为统辖/服从”）、`harmony_or_discord`（和谐/不和/非相位关系）、`relation_read`（只谈关系），并回填 `commanding_obeying`、`beholding_equal`、`inconjunct_flag`；给依据 R 编号与所用数据。**若用户追问“那我们会不会一定分开/出事” → 停在此处，说明本书只给关系读法，事件判断另行核实。**
   🔴 **CHECKPOINT**：没有 `tools/paipan.py` 原表或用户提供的两点数据，不输出个人化字段。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**实测走查（非真人结论，仅演示取数）**：上饶 1994-11-10 07:30 的 paipan 表给出太阳天蝎 17°20′（λ=227.3390°）、月亮水瓶 13°54′（λ=313.8985°）。`m=3`（天蝎→水瓶），Δ=86.56°，距 90° 为 3.44°；在工具的 6°容许内，相位表列“太阳—月亮 四分”。按 R5、R6：四分属异类、不和；这只是一项关系字段，不是事件判断。

## B：边界与失败模式

| 失败模式（X） | 长什么样 | 退回动作（→ Y） |
|---|---|---|
| 原则题硬索出生信息 | 问“三分为什么和谐”，却先要生辰 | → 直接按 R5/R6 答文本，不索盘 |
| 盘题缺数据却报度分 | 无时刻也报上升或精确相位 | → 只答原则或完全盘，不编位置 |
| 星历工具失败 | `pymeeus` 缺失、GBK 编码报错 | → 清华镜像安装或加 `-X utf8` 重跑；仍失败则退回无盘读法 |
| 宫位关系与精确相位混说 | 只说“四分”却不说 86.56°是否在容许内 | → 分开写整宫关系与精确Δ，标容许口径 |
| 把同宫当四相位 | 日月同宫却称“四分” | → 另列合相，不归本章四相位 |
| 引入新相位 | 用半四分、五分下判断 | → 本章只认 R1–R4 四种；其他体系明确不混入 |
| 不和＝灾祸 | “四分，所以你必出事/必分” | → 改说“性质相异、较难调和”；事件问题转校准类 |
| 附加关系当相位 | “这是第五相位”“统辖比三分更强” | → 统辖/服从、互视等力另列标签，不排名成新相位 |
| 缺宫位依据 | 无生时也判统辖/互视 | → 只用用户给的两宫或两点；缺则不判 |

**如果 X 失败 → Y**：
- **如果缺少出生信息/两点黄经或 `tools/paipan.py` 运行失败 → 退回文本原则层，只讲 R1–R12 的定义与配对规则，不编盘面度数。**
- **如果用户偏题到单星性质、庙旺、入出相位或事件命运 → 停止越界展开，路由至 `ptolemy-planet-natures` / `ptolemy-dignities` / `ptolemy-planet-condition` / `ptolemy-prescience-frame`。**
- **如果用户询问半四分/五分等后来相位或引文核验未命中 → 以 `sources/tetrabiblos-ashmand.txt` 及 [references/ptolemy-aspects.md](references/ptolemy-aspects.md) 为准，明示本章仅认 R1–R4 四相位，不混入后世体系。**
- **如果用户将“不和/隔绝”解读为灾祸、分手或健康风险 → 立即改写为“性质相异、较难调和”，涉及健康/危机转安全兜底。**

**边界规则**：
1. 只处理点与点之间的黄道关系；单点性质、庙旺、速度、宫位强弱不在本 skill。
2. 需要落盘时必须有真实数据；无则只答文本原则。
3. 相位“和谐/不和”是关系性质，不是好坏吉凶、事件保证或人格评价。
4. 使用整宫读法时须说明；若改用精确度数法读“互视”，两套结果分开列，不混判。

**用户自查清单**：
- [ ] 我分清这是原则题还是盘题，盘题是否用上了真实数据？
- [ ] 我是否同时核对星座宫距和（有数据时的）精确黄经差？
- [ ] 我是否用“同类/异类”解释和谐与不和，而非只说好坏？
- [ ] 我是否把统辖/服从、互视等力写成附加标签，没当作新相位？
- [ ] 我是否把结论停在关系层，没有延伸到事件、健康或寿命？

## 📖 练习手册

1. **四相位换算**：写出 60/90/120/180 度对应的宫数、名称、和谐/不和，并各配一对星座。
2. **整宫关系找不同**：给出金牛–双鱼、白羊–双鱼、双子–狮子三对，分别判四相位、统辖/服从、互视等力、隔绝；说明哪一对依赖“整宫读法”。
3. **用真盘走一遍**：用 `tools/paipan.py` 排一张你有权使用的盘，任取两颗星，按 E 的六步填参考文件计算表；没有数据的一栏写“缺”，不补造。

## 🚫 反例黑名单

1. 用户没给数据，却报“你太阳四分月亮，所以必发生某事”。
2. 把 150°、72°、45° 等后来相位混进本章，或把合相当四相位。
3. 用“好相位/坏相位”替代“同类/异类”的解释。
4. 把“不和”读成灾祸、分手、疾病或必然失败。
5. 把统辖/服从、互视等力冒充第五种相位，或把两套等距配对混读。
6. 看到整宫成相位，就宣称容许度内一定精确成相。

## 灰色地带

- **整宫 vs 精确度数**：原书以“宫”表述；后世有按至点/分点的精确度数重算“互视”的做法，会得到与整宫配对不同的结果。本 skill 默认整宫配对；用户指定精确法时，需标“精确读数”，两套不混判。
- **统辖/服从的起算宫**：原句说“距同一分点等距”；白羊、天秤是分点宫，通常不列入五对配对。若用户的体系把白羊/天秤也配对，须说明是另一套读法。
- **合相**：本章只谈“彼此之间”的宫，合相在本章之外，不能因“不是四相位”就判无关系。
- **现代新相位**：原书注脚已有人采用半四分等；若用户坚持使用，说明这是后世体系，另开一套，不借《Tetrabiblos》名义。
- **“和谐”是否等于吉**：原书只说配置的构成方式；现实吉凶还涉及行星状态、主题与整体盘，不能由单一相位推出。
