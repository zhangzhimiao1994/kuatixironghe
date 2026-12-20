---
name: ptolemy-birth-circumstances
description: 托勒密论出生当时的情形。用户研究《Tetrabiblos》Book III 第7–10章，问“古典占星里出生性别怎么判”“双胞胎/多胎有什么盘面条件”“古代所谓畸形/缺陷出生怎么判”“能否养育与寿命为何分开”时使用。盘面字段一律由 tools/paipan.py 取得；只讲解古代文本的判法与条件，不对现实胎儿、婴儿作性别、健康、存活或死亡断言，不替代产科与儿科。
input_schema:
  required: [birth_datetime, birth_place, chart_positions]
  optional: [conception_datetime, twin_context, known_outcome, day_or_night]
output_schema:
  primary: {sex_reading: string, twin_reading: string, defect_reading: string, nurture_reading: string}
  secondary: [significators, sect_note, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 出生当时：性别、孪生、畸形与能否养育（古代文本的条件读法）

**来源**：`sources/tetrabiblos-ashmand.txt`《Tetrabiblos》BOOK THE THIRD, CH. VII–X（Ashmand 英译）｜证据等级：firsthand｜字段表、盘面清点与计算表见 [references/ptolemy-birth-circumstances.md](references/ptolemy-birth-circumstances.md)。

> **健康与生命边界（先读）**：这四章讨论的是古代占星家的分类与条件，不是对任何真实胎儿、婴儿或成人的医学判断。对现实中的怀孕、胎儿性别、超声结果、畸形筛查、新生儿健康或存活问题，一律以产科、儿科和医生为准；本 skill 不预测、不诊断、不替代就医，也不参与任何以此为由的生育决定。若出现围产期危机或丧亲之痛，只做陪伴与支持：中国大陆可拨心理援助 12356，紧急情况拨 120 / 110。

## 触发条件

**应该触发**：
- 用户明确以**古典文本研究/知识理解**为目的，问 Book III 第7–10章如何判性别、孪生、古代所谓畸形/缺陷、能否养育。
- 用户拿来一张**有权使用的历史人物或本人成年的出生盘**，只要求演算“古代文本的盘面条件是否命中”，并接受不作现实断言。
- 用户只问概念，如“为什么把能否养育和寿命分开”“双体星座在孪生命中起什么作用”。

**不应触发 / 转为现实医疗**：
- 怀孕者或家属想靠星盘判断胎儿性别、是否双胞胎、是否畸形、能否存活 → 不进入盘面预测，只讲医学检查与医生意见；若对方只要文本知识，可作纯文本说明，但不套其真实胎儿。
- 问本人寿命/死亡时间 → `ptolemy-lifespan-prorogation`（那里也只作古代文本记录）；问身体/疾病 → `ptolemy-body-and-disease`；问亲属/心智 → 对应主题。
- 想把盘面结果用于产检、去留、抚养或任何现实决定 → 不进入该用途。

**数据前提**：要报具体盘面条件，必须有出生日期、准确时刻或可标不确定度的时段、时区、经纬度，并用 `tools/paipan.py` 实算；受孕数据另给时才排受孕盘。纯文本题不需要出生信息。

## R：原文锚点

1. "the first and most obvious inquiry is whether the said native will be male or female."（BOOK THE THIRD, CHAPTER VII）
2. "it depends, on the contrary, upon the several situations of the two luminaries and the ascendant, and upon such planets as possess any prerogatives in the places of those situations"（BOOK THE THIRD, CHAPTER VII）
3. "all these circumstances should be specially observed at the time of conception, and, in a general manner also, at that of birth."（BOOK THE THIRD, CHAPTER VII）
4. "it must be seen whether all, or most of them, may be constituted masculinely or femininely"（BOOK THE THIRD, CHAPTER VII）
5. "When two, or all three, of the said places may be situated in bicorporeal signs, births of this kind will occur"（BOOK THE THIRD, CHAPTER VIII）
6. "The number of children, however, to be produced at the birth, is to be inferred from the planet which exercises the right of determining the number"（BOOK THE THIRD, CHAPTER VIII）
7. "the luminaries are either cadent from the ascendant, or else not in any manner configurated with it"（BOOK THE THIRD, CHAPTER IX）
8. "the birth will then be monstrous"（BOOK THE THIRD, CHAPTER IX）
9. "the birth will in that case not be human."（BOOK THE THIRD, CHAPTER IX）
10. "the question, whether the native will or will not be reared, belongs to cases wherein some exuberance of evil influence threatens speedy destruction, and where life is not likely to endure throughout a whole year"（BOOK THE THIRD, CHAPTER X）
11. "the child, then born, will not be susceptible of nurture, but will immediately perish."（BOOK THE THIRD, CHAPTER X）
12. "If malefics should cast their rays to parts preceding the luminaries, and benefics to parts following them, the child will be abandoned at its birth; but will afterwards meet with adoption, and will live."（BOOK THE THIRD, CHAPTER X）

## I：核心解释

1. **性别不是“看一颗星定男女”**：书里先问男/女，但方法要同时看两个发光体与上升三处，以及在这些位置有主权的行星；在三处分别看清偏阳还是偏阴，再取多数（R1、R2、R4）。这三处及主管星在**受孕时**要特别看，在**出生时**则作一般性观察（R3）。单看太阳星座或上升星座，不构成本章的方法。
2. **阴阳判断的几条口径**：可行口径包括所在星座的阴阳、相对位置、对太阳的晨出/昏没、对地平的东西位置等；书里明说不是一条依据就够。`paipan.py` 能直接给星座阴阳、晨出/东出与昏见/西没，但不能给出“相对地平东西位置”的独立字段；缺项要标。
3. **孪生/多胎**：看同一组三处（两发光体 + 上升）。两个或三个落双体星座（双子、处女、射手、双鱼）时，书里说会出多胎；主管这些位置的行星也同处双体，则更强化；数量由“定数的那颗星”推，性别由与日、月、上升相配置的星推（R5、R6）。中天而非上升与发光体相连时，书里说几乎总是孪生。
4. **古代所谓“畸形/缺陷”的两层条件**：第一层是两发光体从上升退落（cadent）或与上升完全不相连，同时凶星占角（R7、R8）。进一步还要看：发光体之主、月亮与水星所在，是否与出生前最近的朔望及其主星完全不相连；若又落四足/兽形星座且两凶星占角，书里说“非人”（R9）；若落人形星座，仍属人但有某种缺陷；吉星是否相助会改变书里的描述。此章是古代把身体差异道德化、奇观化的分类，**只能作为观念史/文本结构讲解**，不能贴到任何真人身上。
5. **“能否养育”是另一道题**：书里把它和“寿命”分开：寿命章处理至少可有一年时间的情形；“能否养育”只处理生命可能不足一年的极端凶险格局，因此采用更概括的判法（R10）。这不表示现实婴儿的存活可由星盘判定。
6. **“不受养育”的文本格局**：一个发光体在角宫，某凶星与它合相，或与两发光体等距、恰成等腰三角形的顶点；同时无吉星参与、两发光体主星又落在凶星地盘 → 书里称“不能养育、随即死亡”（R11）。还有两凶星逼近/续宫/对冲等变体；反过来，凶星先、吉星后时，书里说孩子先被弃、后得收养而存活（R12）。这些句子的性质是**古代文本断言**，不是可验证结论，也不是对现实婴儿的预测。

## A1：来源应用 — 书里的取法

- **性别清点**：对上升、太阳、月亮三处逐一记录星座阴阳与主星；主星按自然性别（太阳、木星、土星、火星为阳；月亮、金星为阴；水星随晨昏转）记录；多数字 → 该书所说“男/女”倾向。盘面字段不足或票数相当时，按书里的条件写“不决/缺项”，不强行二选一。
- **分受孕/出生两层**：有受孕时刻地点则另排受孕盘，按 R3 重点看；只有出生盘时，只作出生层的概括读法并标明缺受孕数据。
- **孪生条件**：数上升、太阳、月亮中有几个在双体星座（双子、处女、射手、双鱼）；再看其主星与中天连接。数量主星未定则只报文本条件，不报具体数目。
- **缺陷/“非人”条件链**：逐项核对发光体是否退落/不与上升相连、凶星是否占角；能算的写命中/未命中/缺数据；需要“出生前朔望及其主星”才能继续的层，未算就停在该层。
- **养育章**：只作文本讲解，不把其中的“随即死亡”“不能养育”用于任何真实婴儿。

## A2：典型触发场景

1. “古典占星里，出生是男是女在盘上到底看哪几处？为什么不是只看上升？”
2. “双胞胎的盘有什么条件？书里说双体星座要几个才够？”
3. “托勒密所谓‘畸形出生’的条件分几层？我只想理解文本，不是问我孩子。”
4. “‘能否养育’和‘寿命’为什么分开？第10章的判断适合什么情况？”
5. “这张历史人物盘能不能演示一下第7章的阴阳清点？只作文本研究。”

## E：执行步骤

**输入→输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全门与题型 | 用户身份/语境、问题 | 文本题/历史演算/现实医疗题；允许范围 |
| 2 取盘 | 出生日期时刻时区经纬度；可选受孕资料 | `paipan.py` 原表；数据缺口 |
| 3 性别清点 | 上升/太阳/月亮星座与各自主星 | 三处阴阳票数与结论/不决 |
| 4 孪生条件 | 三处是否双体、主星、中天连接 | 文本条件命中数；不报现实诊断 |
| 5 缺陷与养育 | 发光体-上升关系、凶星角宫、主星；第X章条件 | 文本条件表；养育章仅说明 |
| 6 收口 | 以上字段与边界 | 四字段文本读法 + cautions |

1. **安全门与题型**　输入：用户身份/语境、问题 → 输出：文本题/历史演算/现实医疗题；允许范围。先问清是“文本研究”还是“现实怀孕/新生儿问题”。**若是现实怀孕、胎儿性别、畸形筛查、能否存活、是否继续妊娠 → 不给盘面预测，转向产科/儿科与陪伴；若对方仍要文本知识，只讲古代分类，不套其胎儿。**
   🛑 **CHECKPOINT**：对象是现孕胎儿或新生儿且问题涉及健康/生死 → 停止排盘判读，不做任何肯定或否定的预测。
2. **取盘**　输入：出生日期时刻时区经纬度；可选受孕资料 → 输出：`paipan.py` 原表与数据缺口。按 [references/ptolemy-birth-circumstances.md](references/ptolemy-birth-circumstances.md) 在包根目录运行：
   ```bash
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ --lat LAT --lon LON --place "PLACE"
   ```
   读上升、太阳、月亮、七政星座与整宫位、东出/西没。若另有受孕日期时刻地点，按同法另排一张并标明“受孕盘”。**若缺出生资料 → 仅文本；`pymeeus` 缺失 → 国内镜像安装后重跑；GBK 报错 → 加 `-X utf8`；只有日期无时刻 → 不报上升/宫位；只给时段 → 上升/中天标“未校正”；没有受孕资料 → 只作出生层概括，并写“未按受孕时精查”。**
   🔴 **CHECKPOINT**：没有真实运行结果，不填写三处星座、宫位或任何具体度数。
3. **性别清点（仅文本/历史演算）**　输入：上升/太阳/月亮星座与各自主星 → 输出：三处阴阳票数与结论/不决。按 R1–R4 用 [references/ptolemy-birth-circumstances.md](references/ptolemy-birth-circumstances.md) 表格给三处星座阴阳；记录各自主星的自然阴阳，水星按 `paipan.py` 的“晨见/东出＝阳、昏见/西没＝阴”处理；数票并列出缺项（如缺地平东西位置）。**若票数相等或关键主星未定 → 输出“文本不决”，不强行四舍五入成男/女；若用户拿此问现实胎儿性别 → 不给预测，转超声/医生。**
   🔴 **CHECKPOINT**：必须逐项显示票数来源；不能只写“偏男/偏女”。
4. **孪生条件**　输入：三处是否双体、主星、中天连接 → 输出：文本条件命中数（不报现实诊断）。数上升、太阳、月亮中落在双体星座（双子、处女、射手、双鱼）的个数；若≥2，按 R5 记“文本条件命中”；再看中天与发光体是否相连、主星是否也在双体（R6）。**若只有0或1个 → 不宣称本章支持多胎；若用户问现实是否双胎 → 以产科超声为准，不给盘面诊断；数量主星算不出 → 不报具体胎数。**
   🔴 **CHECKPOINT**：R5 的“出生多胎”是文本条件，不是医学诊断。
5. **缺陷与养育条件**　输入：发光体-上升关系、凶星角宫、主星；第X章条件 → 输出：文本条件表；养育章仅说明。核对两发光体是否退落或与上升不相连（整宫 3/6/9/12 宫可作退落代理；与上升星座非相位为不相连）；土/火是否在角宫（1/4/7/10 宫）；仅此两项时按 R7、R8 记“第一层文本条件命中”。若要继续第IX章后段（R9），需要出生前最近朔望及主星，工具不产出 → 标“未算”，不得补。养育章（R10–R12）**只做文本说明，不对现实婴儿演算“随即死亡/不受养育”**。**若用户把“命中条件”当成自己或孩子的畸形/生死结论 → 立即收回，改说“这只是古代文本的条件链，不是医学或事实判断”，并回到医疗边界。**
   🛑 **CHECKPOINT**：不得把“monstrous”“not human”“immediately perish”用于任何真实的人（包括历史盘中的本人）；只可作为被引述的古代术语。
6. **收口**　输入：步骤 1–5 字段与边界 → 输出：四字段文本读法 + cautions。填 `sex_reading`（票数 + 文本倾向/不决）、`twin_reading`（双体计数 + 条件命中/缺项）、`defect_reading`（已核到哪一层 + 未算字段）、`nurture_reading`（第X章文本说明，不作个人判断）；`significators` 列上升/日月/主星，`sect_note` 记晨昏与缺项，`cautions` 写“古代文本、非医学、未预测现实胎儿”。**若用户要求预测生死/健康或据此做生育决定 → 不进入该用途，提供现实医疗与支持资源。**
   🛑 **CHECKPOINT**：最终答复须能看出“这是文本条件”，而不是对真人的判决。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式（X） | 长什么样 | 退回动作（→ Y） |
|---|---|---|
| 用星盘预测现实胎儿性别/健康 | “这盘说是男孩/畸形/保不住” | → 停止预测，说明以产科/儿科为准，不给盘面结论 |
| 只凭上升或太阳一颗定性别 | “上升双子所以男/女” | → 回到三处与主星清点；单条不作结论 |
| 票数相当仍强判 | 选一个字段凑成男/女 | → 输出“文本不决”，列缺项 |
| 缺受孕资料却称精查 | 只排出生盘，却按受孕层下结论 | → 标“出生层概括、未按受孕时精查” |
| 只有日期却报宫位 | 无时刻仍报上升/角宫 | → 只读行星星座层；不报上升与宫位 |
| 工具失败仍报位置 | 缺 `pymeeus` 或编码报错，手写盘面 | → 镜像安装/`-X utf8`；仍失败退文本 |
| 把古代“缺陷/非人”贴到真人 | 对某人或某婴儿使用这些词 | → 只作文本分类史讲解，停止对号入座 |
| 把养育章当死亡通知 | “盘上说不受养育，所以活不了” | → 宣告这是古代断言，不作个人预测；给陪伴与医疗支持 |
| 缺朔望数据仍算完整缺陷链 | 没有出生前朔望却声称完成第IX章 | → 停在第一层，标“未算” |
| 用户据此做生育决定 | “那我不生了/换一个” | → 不参与决定，回到医生与家庭支持 |

**如果 X 失败 → Y**：
- **如果涉及现实怀孕、胎儿性别、超声筛查、新生儿健康或存活问题 → 立即停止占星预测，转向产科、儿科与现实陪伴（围产期危机 12356 / 120）。**
- **如果缺少出生时刻/经纬度/受孕数据或 `tools/paipan.py` 运行失败 → 退回纯文本读法，只讲 R1–R12 的章节条件并标缺项，不虚构盘面。**
- **如果用户偏题到个人寿命、身体疾病或亲属 → 停止越界展开，路由至 `ptolemy-lifespan-prorogation` / `ptolemy-body-and-disease` / `ptolemy-kin-significations`。**
- **如果出生前朔望、定数星或引文核验未命中 → 以 `sources/tetrabiblos-ashmand.txt` 及 [references/ptolemy-birth-circumstances.md](references/ptolemy-birth-circumstances.md) 为准，停在可核层并标「未算」，不补造。**

**边界规则**：
1. 不作寿命、死亡、存活时间、畸形、性别或健康诊断断言；不对任何真实个体使用“monstrous/defect/non-human”等标签。
2. 需要盘面时以 `paipan.py` 真实输出为唯一数据源；缺时刻、受孕资料、出生前朔望等字段，如实标缺。
3. 受孕层与出生层分开；不能用出生盘代替受孕盘，也不能用出生盘“修正”受孕层。
4. 与相邻主题分工：寿命 → `ptolemy-lifespan-prorogation`；身体与疾病 → `ptolemy-body-and-disease`；亲属 → `ptolemy-kin-significations`。
5. 安全兜底：产科/儿科问题以医生为准；围产期悲伤、焦虑或自伤念头，只做陪伴，提供 12356（中国大陆心理援助）与 120/110 紧急渠道。

**用户自查清单**：
- [ ] 我确认了这是文本研究，还是现实胎儿/新生儿问题？
- [ ] 我没有对任何真人作性别、健康、畸形或存活预测
- [ ] 盘面字段来自真实的 `paipan.py` 输出，缺时刻/受孕数据已标注
- [ ] 性别按三处及主星清点，不决时没有硬判
- [ ] 养育章只作文本说明，没有把它当死亡通知

## 📖 练习手册

1. **三处清点表**：用 `paipan.py` 排一张有权使用的盘，填上升/太阳/月亮三行的星座阴阳、主星自然性别、主星晨昏；数票并写“若票数相等怎么答”。（只作文本练习。）
2. **双体计数**：给三组“上升/太阳/月亮”星座，数双体星座个数，判断 R5 的文本条件是否命中；说明为什么这不能回答“现实是否双胎”。
3. **两层区分**：拿 R10、R11 各写一句“这是古代文本的条件句，不是对现实婴儿的预测”；再写一句现实场景中应转向医生的话。
4. **盘面缺失演练**：只给出生日期、无时刻，列出哪些字段不能报，哪一层文本问题仍可回答。

## 🚫 反例黑名单

1. 对现实胎儿或新生儿说“盘上显示是男/女、是双胎、有畸形、不能存活”。
2. 因为上升或太阳落一个星座，就单凭一颗定性别。
3. 缺时刻仍报上升/宫位，或没受孕资料却声称做了受孕层精查。
4. 把古代“monstrous / not human / immediately perish”当作对真人或历史人物的医学/人格判决。
5. 用本章的养育格局去宣告某个婴儿会死，或据此劝人放弃/改变生育决定。
6. 把“能否养育”和寿命混成一章，或把第X章的条件套到所有孩子身上。
7. 让 `paipan.py` 输出以外的位置、朔望或“定数星”凭空出现。

## 灰色地带

- **研究者 vs 当事人**：研究者需要完整文本结构与条件链；当事人需要医疗边界与情感支持。先判角色，再决定讲多深；当事人若只要现实答案，直接转医疗。
- **历史人物或本人成年盘**：可以作为文本条件演算，但仍不把“monstrous”“不能存活”作为该人的事实标签；尤其避免对已故者作死因或寿命推断。
- **性别词的古代语境**：原文只分男/女，并带明显的古代性别形上学；讲解时说明这是历史分类，不延伸为对现实性别认同或胎儿性别的断言。
- **受孕日期不确定**：受孕时刻常难确知；不自行用“出生日减 273 天”等固定算法补造，只标注数据缺失。
- **多胎与“定数星”**：R6 把数量交给“定数星”，但本章没有给出可机械套用的单星算法；没有明确数据时不报胎数。
- **古代“缺陷”与现代医学**：原文把身体差异与灾异、道德评价混在一起；现代讲解应明确区分历史观念与医学事实，避免污名化。
