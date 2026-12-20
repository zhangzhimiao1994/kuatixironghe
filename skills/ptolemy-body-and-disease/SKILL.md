---
name: ptolemy-body-and-disease
description: 托勒密论形体体质与身体伤病的古代文本读法。用户研究《Tetrabiblos》Book III 第16–17章，问“形体/气质在盘上怎么看”“各行星主管哪些身体部位”“伤与病为何分开”“古代伤病征象怎么判”时使用。盘面字段由 tools/paipan.py 取得，只作古代文本与观念史说明，不作医疗判断、不诊断疾病、不替代就医。
input_schema:
  required: [birth_datetime, birth_place, chart_positions]
  optional: [body_concern, ascendant_ruler, known_health_context, day_or_night]
output_schema:
  primary: {constitution_reading: string, sign_ruler_mapping: string, affliction_reading: string}
  secondary: [benefic_relief, body_parts_map, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 形体体质与身体的伤病：古代文本的分类读法

**来源**：`sources/tetrabiblos-ashmand.txt`《Tetrabiblos》BOOK THE THIRD, CH. XVI–XVII（Ashmand 英译）｜证据等级：firsthand｜行星—部位全表、取数与核对表见 [references/ptolemy-body-and-disease.md](references/ptolemy-body-and-disease.md)。

> **🏥 健康边界（先读）**：以下全部内容是古代文本对“形体、伤、病”的分类与解释，不是现代医学知识，也不是对任何人的诊断、预后或治疗方案。用户有真实症状、体检异常、疼痛、残障、用药或手术问题时，第一动作是直接转介就医；本 skill 不把行星—部位表套到症状上，不评估“可不可治”，不劝停药或改治疗，不预测寿命。紧急情况拨 120 / 110；严重焦虑或自伤念头，中国大陆可拨心理援助 12356。

## 触发条件

**应该触发**：
- 以古典文本研究为目的，问 Book III 第16章如何看形体与气质、第17章如何分伤与病。
- 问各行星—身体部位的对应表、或“伤/病”“东方/西方凶星”的原书区分。
- 用一张有权使用的盘做**字段演算**：上升主星、月亮、两角、6/7宫、土火与吉星位置，只看古代文本条件是否命中。

**不应触发 / 转为现实医疗**：
- 拿症状、体检报告、影像结果问“星盘是不是说我得了某病/要不要吃药/能不能手术”。
- 要诊断、预后、用药、剂量、康复方案、伤残/失明/瘫痪/不治的判断，或要据此决定就医与治疗。
- 问心智疾病 → `ptolemy-mind-quality-and-disorder`；问寿命 → `ptolemy-lifespan-prorogation`；问出生情形 → `ptolemy-birth-circumstances`。

**数据前提**：文本/部位表问题不需要出生信息；要报“这张盘的上升、两角、某星落宫”必须先有真实盘面。只有出生日期而无时刻时，不报上升、宫位、两角与依赖宫位的结论。

## R：原文锚点

1. "Nature forms and moulds the body before she inspires it with a soul."（BOOK THE THIRD, CHAPTER XVI）
2. "it is in all cases requisite to observe the oriental horizon, and to ascertain what planets may preside or have dominion over it, and also to pay particular attention to the Moon."（BOOK THE THIRD, CHAPTER XVI）
3. "Saturn, when oriental, acts on the personal figure by producing a yellowish complexion and a good constitution"（BOOK THE THIRD, CHAPTER XVI）
4. "Venus operates in a manner similar to that of Jupiter, but, at the same time, more becomingly and more gracefully; producing qualities of a nature more applicable to women and female beauty, such as softness, juiciness, and greater delicacy."（BOOK THE THIRD, CHAPTER XVI）
5. "the two angles on the horizon, both the ascendant and the western, must in all cases be remarked; but more especially the western angle and its preceding house"（BOOK THE THIRD, CHAPTER XVII）
6. "it must be observed in what manner the malefic planets may be configurated with them"（BOOK THE THIRD, CHAPTER XVII）
7. "Saturn rules the right ear, the spleen, the bladder, the phlegm, and the bones; Jupiter governs the hand, the lungs, the arteries, and the seed; Mars, the left ear, the kidneys, the veins, and the privities; the Sun rules the eyes, the brain, the heart, the sinews or nerves, and all the right side; Venus, the nostrils, the liver, and the flesh; Mercury, the speech, the understanding, the bile, the tongue, and the fundament; and the Moon governs the palate, the throat, the stomach, the belly, the womb, and all the left parts."（BOOK THE THIRD, CHAPTER XVII）
8. "a hurt is distinct from a disease, inasmuch as the pain, which it induces at the time, is not afterwards continued"（BOOK THE THIRD, CHAPTER XVII）
9. "a disease is, on the other hand, imposed on the sufferer either constantly or at repeated intervals."（BOOK THE THIRD, CHAPTER XVII）
10. "It generally happens that some casual hurt, or injurious affection of the body, is the utmost that takes effect when the malefics may be oriental, and that considerable diseases occur only when the malefics may be occidental."（BOOK THE THIRD, CHAPTER XVII）
11. "Should the benefics, however, hold principal situations, and be in elevation above the obnoxious malefics, the disease or hurt will then be moderate"（BOOK THE THIRD, CHAPTER XVII）
12. "the disease or hurt will be incurable, provided there shall be not one of the benefics in configuration with the malefics which effect the evil, nor with the luminaries posited in angles"（BOOK THE THIRD, CHAPTER XVII）

## I：核心解释

1. **先形后心，形体从上升与月亮取**：书里说自然先造身体、后赋灵魂；身体特征出生即较明显，心性较晚显（R1）。看形体要先看上升地平及其主星，再看月亮；还要合参族群体质、与上升同升的恒星之形（R2）。`paipan.py` 能提供上升、其宫主星、月亮与七政，但不提供同升恒星与族群体质字段，所以本 skill 只读工具能给的部分，缺项不补。
2. **行星与象限给出形貌/气质“类型”**：土星东出/西没、木星东出/西没、火星升/降、金星、水星各有一套形貌与冷热干湿描述；日月参与时会增健康、匀称或湿润；行星晨出、留、顺逆也改变形体；黄道四分（春分→夏至→秋分→冬至）与星座人形/非人形、放大/缩小也参与（R3、R4；完整字段表见参考文件）。这些是古代相术式的类型词，不是对真实外貌、性别气质或健康的美丑/价值评价。
3. **伤病看两角，尤其西角与第6宫**：第17章先看上升与西角（下降），尤其西角及其前一宫（第6宫，整宫制下为下降宫之前一宫）；再看土星、火星是否“身体坐守”这些角宫，或以四分/对冲配置（R5、R6）。若发光体也在角宫，书上更强调。这里的“角宫”与“两角”是文本取用点，不是身体检查。
4. **部位对应是象征表，不是病灶表**：受凶星配置的星座/行星，按 R7 的行星—部位表落位。R7 给的是古代“行星主管身体部位”的完整表（土星右耳、脾、膀胱、痰、骨；木星手、肺、动脉、精；火星左耳、肾、血脉、私处；太阳眼、脑、心、筋/神经、右侧；金星鼻孔、肝、肉；水星言语、理解、胆、舌、肛；月亮上颚、喉、胃、腹、子宫、左侧）。它解释的是古代象征关联，不能用来判断“我某个器官有病”。
5. **伤与病**：伤是当时疼痛、之后不持续；病是长期或反复出现（R8、R9）。凶星东出多主偶伤，西没多主较重疾病（R10）。第17章还给“可治/不可治”的古代分级（R11、R12），但这是历史文本的疾病分类，不是现代预后，不能对真人使用。
6. **吉星的缓和描述**：书上说木星/金星若占主位并在凶星之上，伤或病会“温和”，有时可避免；木星借人力、财富、名位，水星加良医良药，金星借神谕等（CH. XVII）。这些是古代解释框架；“吉星高位”需要真实的宫位/高度数据，`paipan.py` 没有精确高度，只能用整宫角/续/果作粗代理并明确标注。

## A1：来源应用 — 书里的取法

- **形体取用**：上升及其宫主 + 月亮；再按七政的晨昏/顺逆类型、黄道四象限、星座之形（人形/兽形、放大/缩小）合成。缺同升恒星、族群体质时，只写“文本所能覆盖的部分”。
- **伤病取用**：上升与下降（西角）尤其第6宫；查土星/火星是否坐守、四分或对冲；查日月是否在角宫；再按星座与行星性质落部位（R5–R7）。
- **伤/病与方向**：按“痛是否持续”分伤与病（R8、R9），按凶星东出/西没作偶伤/较重的偏向（R10）。
- **吉星与缓和**：查吉星是否在主要位置并高于凶星（R11、R12）；工具无法确定“高于”时，以整宫角宫/续宫/果宫的粗代理呈现并标不确定性，不伪造高度。
- **一律只作文本**：输出用“古代文本把这一组配置列为……的说法”“这只对应文本类型”，不用“你有/你会得/可治/不可治”。

## A2：典型触发场景

1. “托勒密第17章的行星—部位对应表是什么？只讲文本，不用看我。”
2. “古典占星里‘伤’和‘病’怎么分？为什么凶星东出和西没不同？”
3. “我研究第16章，形体怎么看上升、月亮和行星？能拿这张历史盘演示取字段吗？”
4. “我的盘里土星在第6宫，书里会怎么看？先说清楚这不是诊断。”
5. “为什么吉星在凶星之上会缓和？原话依据是哪几句？”

## E：执行步骤

**输入→输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 健康门与题型 | 用户语境、问题、是否有真实症状 | 可讲范围（文本/字段演算）/医疗转介 |
| 2 取盘 | 出生日期时刻时区经纬度 | `paipan.py` 原表；缺口 |
| 3 形体字段 | 上升/主星/月亮/七政东方西方/象限 | 文本形体描述 + 限制 |
| 4 伤病取用 | 上升、下降、6/7宫、土火、日月角宫 | 文本条件命中表（非诊断） |
| 5 部位与吉星 | 受配置星座/行星；吉星位置 | 文本部位对应；缓和字段/未算 |
| 6 收口 | 以上字段 | schema 输出 + cautions |

1. **健康门与题型**　输入：用户语境、问题、是否有真实症状 → 输出：可讲范围（文本/字段演算）/医疗转介。先问清是文本研究还是现实健康问题。**若用户报出具体症状、体检结果、正在治疗，或问“我是不是得了某病/怎么治/会不会残/能不能停药” → 先明确只讲解古代文本，不作医疗判断，请立即前往正规医院就医；不把部位表往症状上套。紧急症状（胸痛、呼吸困难、意识障碍、自伤风险等）→ 直接提示呼叫 120/110 或急诊。**
   🛑 **CHECKPOINT**：只要问题目标是诊断、治疗或预后，就停止占星推断，改为医疗转介与陪伴。
2. **取盘**　输入：出生日期、时刻、时区、经纬度 → 输出：`paipan.py` 原表与缺口。文本/部位表题不需出生信息；字段演算题按 [references/ptolemy-body-and-disease.md](references/ptolemy-body-and-disease.md) 在包根目录运行：
   ```bash
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ --lat LAT --lon LON --place "PLACE"
   ```
   读上升、中天、七政星座/黄经、整宫位、东出/西没、主要相位。**若 `pymeeus` 缺失 → 国内镜像安装；GBK 编码报错 → 加 `-X utf8`；缺经纬度 → 不报当地上升与宫位；只有日期无时刻 → 只作行星星座层；只给时段 → 上升/宫位标“未校正”。**
   🔴 **CHECKPOINT**：每个盘面字段须来自真实运行；不手写“上升某度”“土星在第6宫”。
3. **形体字段（只作文本类型）**　输入：上升/主星/月亮/七政东方西方/象限 → 输出：文本形体描述 + 数据限制。取上升星座与其宫主、月亮（R1–R2）；查 R3、R4 与 [references/ptolemy-body-and-disease.md](references/ptolemy-body-and-disease.md) 的七政形貌/气质、晨昏、黄道象限；把“古代文本的类型词”写在前面，不写成对用户外貌/体质的客观评价。**若用户把类型词当美丑、性别气质或健康评价 → 改说“这是古代相术式分类，不是事实或价值判断”；若缺同升恒星、族群体质 → 标“未算”，不补。**
   🔴 **CHECKPOINT**：不能从上升星座直接判某人的长相或健康。
4. **伤病取用（文本条件演算）**　输入：上升、下降、6/7宫、土火、日月角宫 → 输出：文本条件命中表（非诊断）。确定上升、下降（上升+180°）、第6宫整宫、第7宫；查土星/火星是否坐守两角/第6宫（整宫落宫或星座同宫），或与两角/宫头成四分/对冲到 6°容许；查太阳、月亮是否在角宫（1/4/7/10 宫）。将每项写为“命中/未命中/缺数据”，并标明这是 R5–R6、R8–R10 的文本条件。**若用户把某项命中当作自己患病的证据 → 立即收回，说明这不是诊断；若工具没有精确角宫/高度 → 只用整宫代理并标注；若开始追问具体病名 → 不接，转医疗。**
   🛑 **CHECKPOINT**：不得输出“你有某病/你会某病/命中即患病”的因果句。
5. **部位对应与吉星缓和**　输入：受配置星座/行星、吉星位置 → 输出：文本部位对应、缓和字段/未算。按 R7 把受配置星座/行星落成“古代文本部位对应”，写成引述句；再查木星/金星是否在角宫或主要位置、相对土火的位置。**若数据看不出“吉星高于凶星” → 写“未算/仅整宫代理”，不伪造高度；若用户把这个部位当自己的病灶 → 改说“这是象征表，不是检查结果”，请以医学检查为准；若涉及“可治/不可治” → 只引述 R11/R12 的历史分级，明说不能用于现实预后。**
   🔴 **CHECKPOINT**：部位表、疾病分级、外貌类型都只能作为古代文本内容出现，不能落到用户身体上。
6. **收口**　输入：步骤 1–5 全部字段 → 输出：schema 输出 + cautions。填 `constitution_reading`（文本形体类型 + 数据限制）、`sign_ruler_mapping`（上升及主要宫主/部位对应的文本说明）、`affliction_reading`（R5–R6 条件命中表，不是诊断）、`benefic_relief`（R11/R12 文本条件或未算）、`body_parts_map`（R7 的原文对照，可截取相关部分）、`cautions`（健康边界与未算字段）。**若用户在结尾再次要求诊断/用药/手术/寿命 → 不接，重复医疗转介，必要时给紧急渠道；若言语显示恐慌 → 先安抚，再引导联系医生或信任的人。**
   🛑 **CHECKPOINT**：最终答复读起来必须是“文本研究/字段演算”，不是“健康报告”。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**实测字段演示（不作健康结论）**：对上饶 1994-11-10 07:30 的示例盘，`paipan.py` 给出上升射手 00°04′、中天处女 07°41′，日月分别在12宫与3宫，火星狮子 9宫，土星双鱼 4宫（角宫）；由此只能填“文本取用字段”，不能推出任何人的疾病或身体缺陷。

## B：边界与失败模式

| 失败模式（X） | 长什么样 | 退回动作（→ Y） |
|---|---|---|
| 拿星盘做诊断 | “土星在6宫，所以你脾/耳有病” | → 不诊断，直接转介就医；部位表只作历史文本 |
| 用症状套部位表 | 胃疼就查月亮/胃，断“病根在星盘” | → 停止对号入座，优先医疗检查 |
| 给治疗/用药意见 | “金星可缓解，不用吃药/改吃某药” | → 不给医疗处方或停药指令，治疗由医生决定 |
| 宣告“可治/不可治” | 用 R11/R12 说某人预后 | → 只说明这是古代分级，不作现实预后 |
| 把形貌词当评价 | “上升摩羯，所以瘦小多病/不好看” | → 说明是古代相术式类型，非事实或价值判断 |
| 缺数据仍报盘面 | 无时刻报上升/宫位；无 `pymeeus` 手写位置 | → 补数据或退到文本；安装/`-X utf8` 后重跑 |
| 编造恒星/高度 | 同升恒星、吉星“高于”土火无数据却说得肯定 | → 标“未算/整宫代理”，不补造 |
| 用“失明/跛行/不治”字眼指向真人 | 对用户或历史人物下身体结论 | → 只作为古代文本的疾病分类词引述，不贴人 |
| 把未算字段当缺失事实 | 没算高度就说“吉星不在其上” | → 改“未算/不能判断”，不把缺数据说成否定 |

**如果 X 失败 → Y**：
- **如果用户带有现实症状、体检异常或要求诊断/用药/预后 → 立即停止占星推断，直接转介正规医疗；紧急症状提示 120/110，心理危机提示 12356。**
- **如果缺少出生时刻/经纬度或 `tools/paipan.py` 运行失败 → 退回文本研究，只讲 R1–R12 与 [references/ptolemy-body-and-disease.md](references/ptolemy-body-and-disease.md) 的古代分类，不编盘面。**
- **如果用户偏题到心智疾病、寿命或出生情形 → 停止越界展开，路由至 `ptolemy-mind-quality-and-disorder` / `ptolemy-lifespan-prorogation` / `ptolemy-birth-circumstances`。**
- **如果精确高度、同升恒星或引文核验未命中 → 标「未算/仅整宫代理」，以 `sources/tetrabiblos-ashmand.txt` 原文为准，不把缺数据说成否定。**

**边界规则**：
1. 不作诊断、预后、治疗、用药、手术、失明/残障/寿命判断；不替代医生。
2. 书中“部位—行星”“可治/不可治”“失明/跛行”等内容，只作古代文本分类与观念史讲解，不落到真实个人。
3. 天体位置只取 `paipan.py` 真实输出或用户提供的数据；未算的恒星、族群体质、精确高度、精确宫头，一律标缺，不编造。
4. 与相邻主题分工：心智 → `ptolemy-mind-quality-and-disorder`；寿命 → `ptolemy-lifespan-prorogation`；出生情形 → `ptolemy-birth-circumstances`；婚姻、子女、财富等各有主题。
5. 安全兜底：现实疼痛、慢病、残障、疑病焦虑 → 陪伴并直接转介就医；紧急医疗 → 120/110；心理危机 → 12356（中国大陆）或当地急救。

**用户自查清单**：
- [ ] 我首先说明了健康边界，没把文本当诊断
- [ ] 我没有用部位表替用户对症状、下病名或判预后
- [ ] 我没有给治疗、用药或停药指令
- [ ] 盘面字段来自真实 `paipan.py` 运行，未算字段已标缺
- [ ] “失明/跛行/不治/畸形”等字眼没有贴到真人身上
- [ ] 我把形体词限定为古代类型，不是美丑或健康评价

## 📖 练习手册

1. **部位表默写**：抄写 R7 的七政—部位表，重点核对土星（右耳、脾、膀胱、痰、骨）与月亮（上颚、喉、胃、腹、子宫、左侧）两端；旁边写一句“这是古代象征表，不是病灶表”。
2. **取字段演练**：用 `paipan.py` 排一张有权使用的盘，填参考表：上升/主星、月亮、下降、第6宫、土火落宫与相位、日月是否角宫；不写任何病名。
3. **边界改写**：把“你土星在6宫，所以脾不好”改写成两句：一句准确引述 R5–R7 的文本条件，一句明确不作诊断并引导就医。
4. **伤/病判断**：给“扭伤后痛三天即止”和“每月反复胃痛”两个例子，仅按 R8/R9 的文本定义归类，说明现实仍须医生判断。

## 🚫 反例黑名单

1. 用星盘诊断疾病、猜病灶、判断某器官“有病”。
2. 把用户症状与 R7 部位表一一对应，制造“命中感”。
3. 给用药、停药、手术、康复或“可治/不可治”的现实意见。
4. 用“失明、跛行、不治、畸形、非人”等词描述用户或任何真实的人。
5. 把古代形体气质词当美丑、性别气质或健康评价。
6. 缺时刻也报上升/宫位，或把同升恒星、精确高度等未算字段编出来。
7. 用“吉星高位/凶星低位”这类未算条件安慰或吓唬用户。

## 灰色地带

- **文本研究者 vs 有症状的用户**：前者可完整看条件链与历史分类；后者先医疗转介，占星内容最多作背景说明，不能盖过就医指引。
- **自己拿自己的盘做“文本练习”**：可以演示字段与条件，但必须用“古代文本会怎么归类”的引述语气，不能变成自我诊断或健康焦虑的来源。
- **古代“痰/湿/忧郁质”与现代 disease**：两套体系不可直接对译；解释时说明是历史概念，不把“phlegm”等同现代某病。
- **“高于/低于”的计算**：原书说吉星在凶星之上；排盘工具没有精确高度，整宫角宫排序只是粗代理。要么标“未算”，要么明确写“代理，仅供文本演示”，不能当作精确结论。
- **同升恒星与族群体质**：R2 要求参看；现代工具未提供，不能凭感觉补。缺项不是文本被否定，而是本次资料不足。
- **“伤”与“病”的边界**：R8/R9 只给“当下痛过是否持续”的区分；现实中两者可由同一事件导致或有交叉，解释时不要把古代二分当医学分类。
- **古代可治性分级**：R11/R12 及后文有历史性“可治/不可治”描述；只能说明“原书这样说”，不可用来判断现实病情或寿命，也不能用来否定现代治疗。
