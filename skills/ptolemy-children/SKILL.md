---
name: ptolemy-children
description: 托勒密《Tetrabiblos》Book IV 第6章“子女”的象征层读法。用户给出生信息，问“按古典占星怎么看后代倾向/数量/与孩子的关系”，或想从文本理解天顶、吉神宫、月木金与日火土的作用时使用。盘面数据先用 tools/paipan.py 取得；只作古代象征文本的倾向说明，不作生育能力、胎儿健康、孩子寿数或家庭决策判断，不替代生殖医学与产科。
input_schema:
  required: [birth_data, children_question]
  optional: [current_family_state, partner_birth_data, medical_context]
output_schema:
  primary: {offspring_tendency: string, number_tendency: string, relationship_tendency: string}
  secondary: [givers_and_deniers, prolific_sign_note, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 子女与后代：从天顶/吉神宫与给拒之星看象征倾向

**来源**：`sources/tetrabiblos-ashmand.txt`《Tetrabiblos》BOOK THE FOURTH, CHAPTER VI（CHILDREN；Ashmand 英译）｜证据等级：firsthand｜取宫、给拒、数量与核对表见 [references/ptolemy-children.md](references/ptolemy-children.md)。

> **健康与生育边界（先读）**：本章是古代文本的象征分类，不是生育能力检查、胎儿性别/数量诊断或亲子关系鉴定。现实中的备孕、不孕、流产、试管、胎儿健康、孩子成长问题，一律以生殖医学科、产科、儿科与心理专业人员为准。本 skill 不预测谁能生育、会有几个孩子、孩子是否健康或命长，不替用户做生育/家庭决定；书中涉及孩子“有病、短命”的句子，本 skill 不作为输出依据，更不用于任何真人。若备孕或丧失孩子带来强烈痛苦，只做陪伴与支持：中国大陆心理援助 12356，紧急情况 120/110。

## 触发条件

**应该触发**：
- 用户给出生信息，想按《Tetrabiblos》Book IV 第6章做**象征层/文化参照**：看天顶或吉神宫、月/木/金与日/火/土的给拒倾向、数量与性质。
- 已有孩子，想把“显达/平凡、可亲/疏离”等**古代文本类型**当作理解文本的练习，而不是对真人的评判。
- 纯文本研究：问本章如何取用、给拒星分工、单/双/多的条件、为何另立“给子女之星为上升”的深入法。
- 未给出生信息，但只问本章概念。

**不应触发 / 转为现实医疗**：
- 明确要**医学上的生育能力、治疗选择、胎儿健康或性别诊断**（如正在不孕治疗、反复流产，问“还能不能怀/试管是否有效/胎儿是否健康”）→ 不作盘面判断，指向生殖医学与产科。若只是笼统问“按占星看子女倾向”，仍按本 skill 作象征层回答，但先声明非医学。
- 要预测孩子数量、性别、健康、寿命、智力、成就，或据此决定是否生育、是否保留、如何对待某个孩子 → 不进入这些用途。
- 问婚姻 → `ptolemy-marriage`；问朋友/敌对 → `ptolemy-friends-and-enemies`；问寿命 → `ptolemy-lifespan-prorogation`。

**数据前提**：纯文本题不需出生信息。要报“这张盘上谁落在天顶/吉神宫”，必须有出生日期、时刻、时区、经纬度，并用 `tools/paipan.py` 实算；缺时刻地点就不报宫位。伴侣盘只有在伴侣信息提供时才能另读，不替伴侣猜测。

## R：原文锚点

1. "observation must be made of the planets posited in, or configurated with the place on the zenith"（BOOK THE FOURTH, CHAPTER VI）
2. "Now the Moon, Jupiter, and Venus are esteemed as givers of offspring; but the Sun, Mars, and Saturn are considered as denying children altogether, or as allowing but few"（BOOK THE FOURTH, CHAPTER VI）
3. "Mercury, being in quality common to both parties, lends co-operation to that with which he may be configurated, and gives offspring, when oriental, but withholds, when occidental."（BOOK THE FOURTH, CHAPTER VI）
4. "and placed singly, the gift of progeny will be single only"（BOOK THE FOURTH, CHAPTER VI）
5. "but should they be in bicorporeal or in feminine signs, they will grant double offsprings"（BOOK THE FOURTH, CHAPTER VI）
6. "so likewise if they should be in prolific or seminal signs, such as Pisces, Cancer, and Scorpio, they will grant twins, or even more."（BOOK THE FOURTH, CHAPTER VI）
7. "And provided they should also be masculinely constituted, as well by configuration with the Sun, as by being in masculine signs, they will grant male children; but otherwise, if femininely constituted, female."（BOOK THE FOURTH, CHAPTER VI）
8. "Should it happen, however, that the Sun and the malefics may be in entire possession of the places above mentioned, viz. that on the zenith, or the succedent house allotted to the good dæmon; and provided they be, at the same time, in masculine or barren signs, and the benefics be not in elevation above them, a total privation of offspring is thereby indicated"（BOOK THE FOURTH, CHAPTER VI）
9. "may be such as are givers of offspring, and be either oriental, or in places proper to themselves, the children thus granted will become eminent and illustrious"（BOOK THE FOURTH, CHAPTER VI）
10. "Should the said lords also be in concord with the part of fortune, and with the ascendant, they will render the children amiable, and cause them to be beloved by their parents, and to inherit their parents’ substance"（BOOK THE FOURTH, CHAPTER VI）
11. "Further, should the planets which grant progeny be appropriately configurated with each other, they will promote brotherly love, and mutual regard and affection among the children; but, if inconjunct, or in opposition, they will excite in them mutual hatred, deceit, and treachery."（BOOK THE FOURTH, CHAPTER VI）
12. "but, in order to enquire into particular circumstances consequent on the above, it will be necessary to assume, as an ascendant, the position of each planet which gives offspring, and to observe the separate schemes"（BOOK THE FOURTH, CHAPTER VI）

## I：核心解释

1. **取用位置**：先看落在天顶（中天）或其后继宫——吉神宫（第11宫）——的行星，以及与此二处成相位的行星；若这些位置都没有行星也没有相位，再看与它们成对冲的行星。原文在 “place on the zenith” 后还接 “or its succedent house, which latter is called the place of the good dæmon”（R1 后文）。本 skill 的盘面口径：整宫第10、11宫为主，另列 MC 度数提醒 MC 是否确实落在第10宫。
2. **给 / 拒 / 中立**：月、木、金为“给后代”之星；日、火、土为“拒或只给少数”；水星居中，随与其成相位的星而助，东出则给、西没则抑（R2、R3）。这里的“拒”是古代文本的分类，不是对现实生育能力的判断。
3. **数量条件**：给星“单独”放置 → 书称只一个；落双体或阴性星座 → 两个；落丰产/种子星座（双鱼、巨蟹、天蝎）→ 双胞胎或更多（R4–R6）。这是条件句的组合，不是“数星数即得子数”；还有“定数星”及力量比较，本工具不直接产出。
4. **性别条件**：若给星“ masculinely constituted”，既与太阳成相位又在阳性星座，书称男；反之若为阴，书称女（R7）。这是古代二元分类，且条件常不全；本 skill 不用于预测现实胎儿性别，也不把它当性别认同判断。
5. **“完全无后代”的条件**：日与凶星完全占据上述天顶/吉神宫，且落阳性或贫瘠星座，吉星又不在其上 → 书称“a total privation of offspring”（R8）。这是**条件式**古代判断，条件常缺数据；绝不能把它改成对用户的“你命中无子”。本章后文还含“孩子有病、短命”的古代句子，**本 skill 明确排除、不计算、不引用到真人**。
6. **孩子的性质（古代类型）**：上述宫位之主若为给星、东出或在本位 → 书称“显达”；若西没或失位 → “平凡”。宫主若与福点、上升和谐 → 书称“可亲、为父母所爱、承继家产”；不和谐 → “可憎、疏离、失去继承”（R9、R10）。这些都只是古代文本的象征词，不是对真实孩子或亲子关系的鉴定。
7. **兄弟姐妹关系与深入法**：给星彼此和谐 → 书称孩子间友爱；不和谐或相冲 → 敌意、欺诈（R11）。若要问某一子女的具体情形，书里说把每一颗给星的位置当作上升，另立一盘来看（R12）；这需要完整盘与主题范围，不在本 skill 的快速层级内。
8. **数据缺口**：`paipan.py` 不输出福点、精确“高于”、定数星、伴侣盘；MC 与实际整宫第10/11宫可能不一致。缺这些字段就只给可核的部分，不编“孩子显达”“与父母不和”等结论。

## A1：来源应用 — 书里的取法

- **定观察域**：看整宫第10宫（天顶区）与第11宫（吉神宫）的行星、与其成相位的行星；若皆无，再看对冲者。
- **分给拒**：月/木/金 → 给；日/火/土 → 拒或少；水星东出助给、西没抑给（R2、R3）。
- **数量**：给星单置→一；双体/阴宫→二；双鱼/巨蟹/天蝎→双或多（R4–R6）。同时看主星与“定数星”，工具未算时不报具体数。
- **性别**：阳化（合日、在阳宫）→ 古称男；阴化→ 古称女（R7）；本 skill 仅作文本说明，不作现实预测。
- **拒的条件**：核对 R8 的每个条件；缺“福点/吉星高度/宫主”时不硬判“无子”。
- **性质与关系**：宫主是否给星、东出或本位；是否与福点/上升和谐（R9、R10）；给星彼此是否和谐（R11）。
- **子女个别主题**：若继续，按 R12 把给星当上升另排；需完整盘和明确问题，不在无数据时口头推演。

## A2：典型触发场景

1. “给我出生信息，想按托勒密第6章看看子女的象征倾向，只作文化参照。”
2. “为什么月、木、金给后代，日、火、土拒后代？水星为什么两边都算？”
3. “双体星座和丰产星座在数量上分别意味着什么？单置和一胎有关系吗？”
4. “书里‘total privation’的条件是什么？我只是问文本，不是问自己能不能生。”
5. “已有孩子，想了解‘显达/平凡、可亲/疏离’这些古代词在原书里怎么用——别帮我评判孩子。”

## E：执行步骤

**输入→输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过边界与分诊 | 用户语境、问题 | 文本题/象征层盘题/现实医疗题；范围 |
| 2 取数与锁定宫位 | 出生日期时刻时区经纬度 | `paipan.py` 原表；第10/11宫、MC、缺项 |
| 3 找给拒星 | 第10/11宫内的星、与它们的相位；无则对冲 | 候选集合 + 月木金/日火土/水星分类 |
| 4 数量与性别条件 | 给星落宫、星座类型、东出西没、阳性/阴性 | 文本条件命中；不报现实子数/性别 |
| 5 性质与关系条件 | 宫主、东出/本位、福点/上升和谐、给星相互相位 | 古代类型词；缺项标缺 |
| 6 收口 | 以上字段与边界 | schema 三字段 + cautions；不作决定 |

1. **过边界与分诊**　输入：用户语境、问题 → 输出：文本题/象征层盘题/现实医疗题；范围。纯文本概念题 → 直接读 R/I；按占星问象征倾向 → 可进入取数，开头先声明“古代象征文本，不是生育/医学判断”；**若语境已是现实生育医疗（备孕困难、不孕治疗、流产史、胎儿健康）或要求医学结论、想据此决定生育 → 停止盘面推断，说明以生殖医学/产科为准；若对方只想要本章知识，可作文本讲解，不套其现实处境。**
   🛑 **CHECKPOINT**：目标是医学上的“能不能生/何时怀/孩子是否健康”，或用户正处在生育治疗/丧失孩子的现实处境 → 停止盘面推断，转医疗与支持。
2. **取数与锁定宫位**　输入：出生日期、时刻、时区、经纬度 → 输出：`paipan.py` 原表；第10/11宫、MC、缺项。按 [references/ptolemy-children.md](references/ptolemy-children.md) 在包根目录运行：
   ```bash
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ --lat LAT --lon LON --place "PLACE"
   ```
   读上升、中天、七政星座/整宫位、东出/西没。**若 `pymeeus` 缺失 → 国内镜像安装；GBK 报错 → 加 `-X utf8`；缺经纬度/时刻 → 不报宫位；只给时段 → 上升/宫位标“未校正”；只有日期 → 只读行星星座，不读第10/11宫。**
   🔴 **CHECKPOINT**：盘面值必须有真实运行依据；MC 星座与整宫第10宫是否一致，要在输出里说明。
3. **找给拒星**　输入：第10/11宫内的星、与它们的相位；无则对冲 → 输出：候选集合 + 月木金/日火土/水星分类。名单优先取整宫第10/11宫内的行星（R1）；没有则取与这两宫星座成相位（六分/四分/三分/对冲）的行星；再没有才取对冲者；记录每颗星及其与两宫的关系。再按 R2/R3 标“给/拒/水星随东出西没”。**若候选集合为空 → 记“本章条件未能确定”，不虚构；若命中的星全为拒星 → 只写“文本给拒条件偏拒/少”，不写“无子”；若用户把“拒”听成绝育 → 立即澄清是古代条件词，现实以医学为准。**
   🔴 **CHECKPOINT**：水星不能脱离东出/西没与所合之星单独判给拒。
4. **数量与性别（条件演算）**　输入：给星落宫、星座类型、东出西没、阳性/阴性 → 输出：文本条件命中（不报现实子数/性别）。逐个给星记录所在星座是否双体（双子/处女/射手/双鱼）或阴性、是否丰产/种子（双鱼/巨蟹/天蝎）、是否单置；若要谈性别，核对“与太阳成相位 + 在阳性星座”的古代条件。输出只写“文本条件满足 X 项，按 R4–R7 会被称为……”，并标“不是实际子数/性别预测”。**若用户要求“我会有几个/男孩女孩” → 只可讲条件与不确定，不给现实数字/性别；若用户追问现实 → 转医疗/产检。**
   🔴 **CHECKPOINT**：数量与性别字段必须带“古代条件句”前缀，不能写“你会有两个儿子”。
5. **性质与关系（条件演算）**　输入：宫主、东出/本位、福点/上升和谐、给星相互相位 → 输出：古代类型词；缺项标缺。查第10/11宫之主是否为给星、是否东出、是否在本位（把“本位”操作化为庙宫，并标明）；若有福点数据，再查与福点/上升的相位（R9–R10）；给星之间查彼此相位（R11）。**若没有福点/精确高度/定数星 → 只写已核部分，其余标“未算”；若用户把“显达/平凡/可亲/疏离”当真实孩子鉴定 → 改为“古代文本用这些词描述某类配置，不等于你的孩子”；若问题涉及孩子健康/寿数 → 不计算、不回答，转儿科/支持。**
   🔴 **CHECKPOINT**：不得用“孩子可憎/会失去继承”等词句指向真实家庭。
6. **收口**　输入：步骤 1–5 字段与边界 → 输出：schema 三字段 + cautions（不作决定）。填 `offspring_tendency`（给拒条件的文本倾向 + 缺项）、`number_tendency`（只讲条件与不可确定性）、`relationship_tendency`（古代类型词 + 非鉴定声明）；`givers_and_deniers` 列候选星与分类，`prolific_sign_note` 记双体/丰产条件，`cautions` 写“非医学、非预测、不替代决定”。**若用户要据此决定备孕/试管/放弃/对待某个孩子 → 不参与决定，请与医生、伴侣及可信支持者商议；情绪痛苦明显 → 先陪伴，给 12356/120 等资源。**
   🛑 **CHECKPOINT**：最终答复不得出现对用户生育能力、孩子数量、孩子健康/寿命或亲子关系的现实断言。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式（X） | 长什么样 | 退回动作（→ Y） |
|---|---|---|
| 把“拒/无后代”当绝育判决 | “盘里日火土占宫，所以你这辈子没孩子” | → 只是 R2/R8 的条件词；不作现实断言，转介医学评估 |
| 盘面当生育能力诊断 | 用星盘解释不孕/流产/能否试管 | → 停止占星判断，转生殖医学；只可讲文本背景 |
| 报具体子女数/性别 | “你会有一男一女/双胞胎” | → 仅讲 R4–R7 的条件句；现实以医学检查为准 |
| 把古代“有病/短命”句用于孩子 | “盘说这孩子有病、命短” | → 本章这些句子一律不计算、不引用到真人；转儿科与支持 |
| 判定真实孩子性格/亲子关系 | “宫主失位，所以孩子不孝/你与孩子缘薄” | → 只作文本类型说明，明确不是对真人的鉴定 |
| 替用户做生育/家庭决定 | “别生了/换方案/试管没用” | → 不参与决定，尊重用户与医生意见 |
| 缺数据仍报宫位 | 无时刻报第10/11宫；工具失败手写位置 | → 补数据或退文本；安装/`-X utf8` 重跑 |
| 把 MC 星座直接当整宫第10宫 | MC 与第10宫不一致却混用 | → 分别列 MC 与整宫第10宫；说明口径，不混判 |
| 编造福点/高度/定数星 | 无福点却称“与福点和谐”；无高度称“吉星在上” | → 标“未算”，不补造；缺项影响结论就收窄输出 |
| 把候选给星当全部星 | 只看某颗星，忽略第10/11宫与相位 | → 回到步骤3的候选集合与先后顺序 |

**如果 X 失败 → Y**：
- **如果涉及现实生育医疗、备孕困难、流产或胎儿/孩子健康 → 立即停止占星推断，直接转介生殖医学科、产科或儿科；情绪痛苦时优先陪伴并提供 12356/120 资源。**
- **如果缺少出生时刻/经纬度或 `tools/paipan.py` 运行失败 → 退回纯文本读法，只讲 R1–R12 的章节条件并列缺项，不虚构第10/11宫位。**
- **如果用户偏题到婚姻、友敌或寿命 → 停止越界展开，路由至 `ptolemy-marriage` / `ptolemy-friends-and-enemies` / `ptolemy-lifespan-prorogation`。**
- **如果福点、精确高度、定数星或引文核验未命中 → 以 `sources/tetrabiblos-ashmand.txt` 及 [references/ptolemy-children.md](references/ptolemy-children.md) 为准，缺项标「未算」，不硬判“无子”或“显达”。**

**边界规则**：
1. 只作古代文本的象征层说明与字段演算，不作命定论、不作现实生育/家庭指导。
2. 不预测/诊断生育能力、胎儿性别或数量、孩子健康/寿命；不替代生殖医学、产科、儿科。
3. 不把“total privation”“显达/平凡”“可亲/疏离”等古代文本词句指向真人。
4. 需要盘面字段时只认 `paipan.py` 真实输出或用户提供的数据；福点、精确高度、定数星、伴侣盘缺数据即标缺。
5. 安全兜底：备孕焦虑、不孕、流产/丧失孩子之痛 → 陪伴优先，转介专业支持；心理危机 12356（中国大陆），紧急 120/110。

**用户自查清单**：
- [ ] 我确认了这是文本/象征层问题，不是现实生育或孩子健康咨询
- [ ] 我没有对用户的生育能力、子数、胎儿性别或孩子健康下判断
- [ ] 我用了真实 `paipan.py` 数据，缺时刻/福点/高度已标缺
- [ ] 我给“给拒/数量/性质”加上“古代条件句”前缀
- [ ] 我没有用“无后代/有病/短命/不孝”等词描述真人
- [ ] 我没有替用户做生育或家庭决定

## 📖 练习手册

1. **给拒分工默写**：写出月/木/金、日/火/土、水星（东出/西没）的给拒表，并各写一句原书条件（R2、R3）。
2. **条件句改写**：把“你会生双胞胎”改写为“若给星落双体/阴性或丰产星座，书上会用‘双/更多’来描述；这是条件，不是预测”。再写一句现实场景中的医疗转介。
3. **取宫演练**：用 `paipan.py` 排一张有权使用的盘，按参考表填第10/11宫、MC、候选星、给拒分类；缺福点/高度处写“未算”，不补推理。
4. **边界演练**：用户说“我备孕两年没怀上，星盘是不是说我命里无子”，写出你的两句回应：先接住处境，再说明本 skill 不作生育判断并引导就医。

## 🚫 反例黑名单

1. 用星盘判断用户能不能生育、是否要做试管、何时怀孕。
2. 报“你会有几个孩子、几男几女、会不会双胞胎”，或断言胎儿健康/寿数。
3. 用本章“孩子有病/短命”的古代句子描述任何真实孩子。
4. 把“total privation”当对用户的判决，或据此劝人放弃生育。
5. 用“显达/平凡、可亲/疏离、可憎、失去继承”评判真实孩子或亲子关系。
6. 没算福点/精确高度/定数星却编出“与福点和谐”“吉星在上”。
7. 把 MC 星座与整宫第10宫混着用，或全无盘面数据却报“吉神宫有某星”。
8. 伴侣盘没有对方出生资料，却替对方“顺便算”子女配置。

## 灰色地带

- **文化参照 vs 现实决策**：用户可把本章作为文化/文本兴趣；一旦涉及备孕、治疗、胎儿或孩子健康，就转为现实医疗与支持，占星内容退为背景，不盖过医生意见。
- **“给/拒”两组力量相当**：R8 后文说看数目、影响、东方/西方、角宫、高度、先后等“哪边更重”；工具只能给部分字段，遇胶着就写“不确定/条件互见”，不强行给数字。
- **MC 与整宫第10/11宫不一致**：本 skill 默认整宫第10/11宫；若用户指定以 MC 度数/等宫制起宫，另标口径，不混合判。
- **“本位”与“东出/西没”**：原书说“in places proper to themselves”与东方/西方；本 skill 把“本位”操作化为庙宫，并明标这是操作化，不是唯一译解。
- **福点公式未在 R 节给出**：`paipan.py` 不输出福点；用户提供时才能查“与福点和谐”，否则该子项标“未算”，不能用别的点代替。
- **古代性别词**：R7 只分男/女，带古代性别观；本 skill 只作历史文本说明，不用于现实胎儿性别预测或性别价值判断。
- **R12 的“个别子女盘”**：需要把给星位置当上升另立一盘；无完整盘与明确主题时，不仓促推演“某个孩子”的命运。
