---
name: ptolemy-mind-quality-and-disorder
description: 托勒密论心性与心智的疾病。当用户提供出生信息、要按古典占星看"我的性情／心智能量""古典里疯狂、癫痫怎么判"时使用。按《Tetrabiblos》第三卷第十八章（心智的品质）与第十九章（心智的疾病）：理性与理解看水星，感受性的心智看月亮及与它配置的星；性情再看星座的三分类型、东西出与角宫续宫、以及各行星的性质；心智疾病看水星与月亮是否互连、是否连着上升地平，凶星是否在上或对冲。文本问句可只复述规则；涉及精神/神经健康一律不作诊断、不替代就医。
input_schema:
  required: [birth_datetime, birth_place, chart_positions]
  optional: [mind_concern, mercury_condition, moon_condition, day_or_night]
output_schema:
  primary: {mental_quality_reading: string, sign_type_reading: string, disorder_reading: string}
  secondary: [planets_in_dominion, benefic_relief, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 心性与心智的疾病

**主来源**：《Tetrabiblos》Book III, Ch. XVIII “The Quality of the Mind” 与 Ch. XIX “The Diseases of the Mind”（Ashmand 英译本，`sources/tetrabiblos-ashmand.txt` L6402–L6848）｜**证据等级**：firsthand（R 节逐字回书核）。

**配套速查**：[references/ptolemy-mind-quality-and-disorder.md](references/ptolemy-mind-quality-and-disorder.md)（来源地图、性情/疾病文本核对表、取数与安全核对单）。

> **定位与安全边界**：本 skill 讲的是古代文本对“心性类型”和“心智紊乱”的分类。它不作任何精神、神经或心理诊断，不作用药与治疗方案，也不把“疯狂、癫痫、着魔”按字面贴到任何真实的人身上。当前有痛苦、失眠、幻觉、自伤或自杀念头时，占星内容退后，优先现实支持。

## 触发条件

**输入门槛**：
- **文本题**（问“第十八、十九章在讲什么”“水星和月亮如何分工”“癫痫在书里怎么分类”）：无需出生信息，直接按 R、I 回答；明确的疾病词只在“古代文本分类”层面出现。
- **盘题**（问“按古书我的性情 / 心智能量怎么读”）：需出生日期、当地时间、时区、地点。只有日期时停在星座级线索；只有“辰时”等时段时，上升、中天、宫位标“未校正”。
- **症状题**（用户描述自己或他人的现实症状，问“盘上是不是有病 / 要不要吃药 / 是不是抑郁”）：不进入盘面推演；先做现实支持与就医转介。

**应该触发**：
- 用户提供出生信息，问“按古典占星看我的性情、思路、心智能量”。
- 用户问“水星管什么、月亮管什么，为什么第十八章两套都看”。
- 用户问“热带、双体、定固星座，古人怎么拿来讲性情”。
- 用户读第十八、十九章，想弄清“心性品质”与“心智的疾病”的结构差别。
- 用户问“古典占星里癫痫、疯狂是怎么分类的”，明确是文本研究。
- 用户问“为什么书里的‘可治 / 不可治’不可当现代诊断”。

**不应触发**：
- 用户用自身症状问“盘上说我是不是抑郁症 / 精神分裂 / 癫痫” → 不做盘面判断，先转专业帮助与陪伴。
- 用户问身体伤病、寿命 → `ptolemy-body-and-disease` / `ptolemy-lifespan-prorogation`，且都不替代医疗。
- 用户问亲属、婚姻、出生情形 → 对应主题 skill。
- 用户要心理咨询、用药、住院或危机干预 → 不是本 skill；现实支持优先。
- 用户只要泛泛的性格测试或星座娱乐 → 可作文本说明，但不排盘，不贴诊断词。

## R：原文锚点

1. “Of the spiritual qualities, however, all those which are national and intellectual are contemplated by the situation of Mercury; while all others, which regard the mere sensitive faculties, and are independent of reason, are considered rather by other luminaries of a less subtle constitution and more ponderous body; for instance, by the Moon and such stars as she may be configurated with, as well by separation,[199] as by application.” — Book III, Ch. XVIII “The Quality of the Mind” (`sources/tetrabiblos-ashmand.txt` L6409~L6415).
2. “Now the mind is liable to impulse in a multiplicity of directions, and the investigation of them cannot be summarily nor hastily performed, but must be conducted by means of many various observations” — Book III, Ch. XVIII (L6420~L6423).
3. “Thus, the tropical signs generally dispose the mind to enter much into political matters, rendering it eager to engage in public and turbulent affairs, fond of distinction, and busy in theology; at the same time, ingenious, acute, inquisitive, inventive, speculative, and studious of astronomy and divination.” — Book III, Ch. XVIII (L6430~L6434).
4. “Bicorporeal signs render the mind variable, versatile, not easy to be understood, volatile, and unsteady; inclined to duplicity, amorous, wily, fond of music, careless, full of expedients, and regretful.” — Book III, Ch. XVIII (L6436~L6438).
5. “Fixed signs make the mind just, uncompromising, constant, firm of purpose, prudent, patient, industrious, strict, chaste, mindful of injuries, steady in pursuing its object, contentious, desirous of honour, seditious, avaricious, and pertinacious.” — Book III, Ch. XVIII (L6440~L6443).
6. “Oriental positions, and those in the ascendant, especially if made by planets in their proper faces,[201] make men liberal, frank, self-confident, brave, ingenious, unreserved, yet acute.” — Book III, Ch. XVIII (L6445~L6447).
7. “Precedent and occidental positions make men unsteady, irreverent, imbecile, impatient of labour, easily impressed, humble, doubting, wavering, boastful, and cowardly, slothful, lazy, and hard to rouse.” — Book III, Ch. XVIII (L6460~L6462).
8. “Now, with reference to these, it is always essential to consider the planet Mercury and the Moon, and to observe in what mode they may be disposed towards each other, and towards the angles, and also towards the malefics” — Book III, Ch. XIX “The Diseases of the Mind” (L6732~L6735).
9. “It is true that there are many disorders of a moderate nature, capable of being distinguished by what has been already stated, in the preceding chapter, regarding the mental qualities: for it is by the increase and growth of certain of those qualities, that an injurious excess is produced; and every irregularity of the moral habit, whether by deficiency or superabundance, may be fitly termed a moral disorder,” — Book III, Ch. XIX (L6750~L6756).
10. “For example, epilepsy generally attaches to all persons born when Mercury and the Moon may be unconnected either with each other, or with the oriental horizon, while Saturn and Mars may be in angles and superintend the scheme; that is to say, provided Saturn be so posited by day, and Mars by night: otherwise, when the converse may happen in these schemes, viz. when Saturn may have dominion by night, but Mars by day (especially if in Cancer, Virgo or Pisces), the persons born will become insane.” — Book III, Ch. XIX (L6761~L6768).
11. “If the malefics, only, should have ruled the scheme, in the manner described, the said disorders of the mind will become irremediable, although at the same time not eminent, but doubtful, and not openly displayed; but, should the benefics, Jupiter and Venus, be conciliated, and be posited in eastern parts and in angles, while the malefics may be in western parts, the disorders, although highly conspicuous, will then be susceptible to cure.” — Book III, Ch. XIX (L6774~L6780).
12. “To these influences and their effects, as above detailed, the Moon also contributes: for, should she be in the bends of her southern or northern boundary,[209] she will render the properties of the mind more various, more versatile in art, and more susceptible of change: if she be in her nodes, she will make them more acute, more practical, and more active. Also, when in the ascendant, and during the increase of her illumination, she augments their ingenuity, perspicuity, firmness and expansion; but, when found in her decrease, or in occultation, she renders them more heavy, more obtuse, more variable of purpose, more timid, and more obscure.” — Book III, Ch. XVIII (L6700~L6709).

## I：核心解释

1. **两套心智功能**：理性、理解相关的部分看水星的位置；纯感受、独立于理性的部分看月亮及与月亮成相位（分离或应用）的星（R1）。原文用“national and intellectual”形容前一组，这是 Ashmand 文本的写法；本 skill 按上下文把它读作“理性 / 理解”的部分，不把“national”另作政治化发挥。
2. **读法是多轴合成**：性情不是由一个星座或一颗星决定；原文要求综合：水星与月亮所落星座的性质、影响它们的星、它们与太阳和角宫的配置、以及每颗星自身的性质（R2；Ch. XVIII, L6420–L6428）。输出要显示这四条证据，而不是一句“你像某某座”。
3. **星座的三分类型**：热带星座 → 热心公共/政治事务、爱出头、好神学，同时机敏、好奇、善发明、思辨、好天文与占卜；双体 → 多变、多面、不易被理解、轻浮不专、喜音乐、多计策、易生悔意；定固 → 公正、不让步、恒常、目标坚定、审慎、耐心、勤勉、严正、贞洁、记仇、好荣誉、好争、固执等（R3–R5）。这是古代类型清单，不是人格测评。
4. **位置与东出 / 西没**：东出与上升（尤其在本面 / proper faces）→ 大方、坦率、自信、勇敢、机敏；东出与中天 → 善思、记忆好、坚定、审慎、宽大、不易受骗、明断、勤勉；先于 / 西没 → 不稳、不敬、懦弱、不耐劳、多疑、摇摆、夸口、胆怯、懒散；西没与下中天（以及昼夜特定条件下的水星、金星）→ 聪明机巧但记忆与耐劳较弱，好奇隐秘、机械、天象、哲学、鸟占、解梦（R6–R7；Ch. XVIII, L6445–L6470）。
5. **掌权星与吉凶相熟**：若掌权的星在自己的位置、条件合适 → 心智品质精致、不受阻、能成事；不合适时仍会带入自身性质，但更隐晦、不完整（Ch. XVIII, L6472–L6482）。凶星相熟而没有被相反力量压制 → 冲动更不受约束；被压制 → 冲动受挫、易被逮、受罚。吉星相熟而未被取代 → 行善爽快、不受不义；被相反条件取代 → 温和反成不利，被轻慢与指控（Ch. XVIII, L6484–L6500）。这些是文本中的价值—性格分类，不可用作对真人的道德判断。
6. **五颗行星各有“荣耀 / 不荣耀”两面**：第十八章用大量篇幅逐颗列出土星、木星、火星、金星、水星在“掌权且位置荣耀 / 位置不佳”时的两组品质。它是一份古代类型清单，不是人格鉴定；不可摘一句“阴毒 / 怯懦 / 放荡”贴到用户或他人身上。
7. **月亮与太阳的加成**：月亮在南北极界 → 更多变、更善变于技艺；在交点 → 更敏锐、实做、活跃；在上升且增光 → 增机敏、明澈、坚定、开阔；减光或隐蔽 → 更沉重、迟钝、多变、胆怯、晦暗（R12）。太阳与“心性之主”相熟：位置荣耀 → 增正直、勤勉、荣誉与可称许品质；位置不佳 → 增堕落、卑劣、残忍、固执、阴郁（Ch. XVIII, L6711–L6715）。
8. **“中度紊乱”与“重度紊乱”是文本分类**：第十八章的性情过度增长造成“道德上的紊乱”；第十九章讲另一类“极其巨大而多样、几乎压倒理智与情感自然进程”的紊乱（R9；Ch. XIX, L6756–L6759）。书中把“疯狂、癫痫、着魔 / 脑湿”等列在其中，这是古代医学—占星学分类，不是现代精神医学诊断名词。
9. **第十九章的条件链**：核心看水星与月亮是否彼此相连、是否连上升地平，以及凶星是否高踞、压过或对冲它们；若都不相连而凶星掌局，心性被读为多种紊乱，具体名目看当时掌权星的性质（R8；Ch. XIX, L6732–L6741）。原文进一步把“癫痫 / 疯狂 / 着魔”分别为：水星与月亮彼此或与东方地平线不相连，土星与火星在角宫掌局（昼土星、夜火星）→ 癫痫；反过来（夜土星、昼火星，尤在巨蟹、处女、双鱼）→ 疯狂；月亮与太阳相对，合相由土星、冲相由火星掌，尤在射手、双鱼 → 着魔 / 脑湿（R10；Ch. XIX, L6761–L6772）。本 skill 只复述这些条件，绝不拿来匹配真实用户。
10. **“可治 / 不可治”只是古书预后分类**：凶星独掌 → 文中称“难治、又不显”；吉星木星、金星在东且占角、凶星在西 → 文中称“显眼但可治”；吉星在西、凶星在东占角 → 文中称“难治且最显眼”（R11；Ch. XIX, L6774–L6792）。这些句子不是现代医学判断，不用于安慰或吓唬人，也不得作为停药、中断就医或自行治疗的依据。
11. **感受性偏离的段落**：第十九章末尾以太阳/月亮与火星/金星在阳性/阴性星座的过与不及，谈男女两性气质的偏离（Ch. XIX, L6800–L6843）。这是古代性别本质主义文本，不用于评价现实性别、性取向或性行为；文本研究时只作历史呈现，不作诊断或道德判断。
12. **工具与数据边界**：`tools/paipan.py` 能提供七政黄经/星座、整宫位、7 政之间 6° 内相位、日月角距与太阳相对东西出；不输出面（face）、尊贵/接纳、应用与分离、精确角宫、月亮交点与纬度、行星日行速度。依赖这些字段的结论必须标 `[工具未给/待核]`；不可用 6° 内有相位代替“相连 / 不相连”的原文条件，也不可把整宫位直接当成精确角宫。

## A1：来源应用

- **两栏清单**：先列“水星（理性 / 理解）”与“月亮及与它配置的星（感受性）”两栏；每栏记录星座、宫位、东西出、与太阳/角宫/凶星的配置、掌权星与吉凶相熟。不要只挑水星或只挑月亮。
- **四轴核对**：①水星与月亮所落星座的形态（热带 / 双体 / 定固）；②它们与太阳、角宫的配置；③与它们相位的星及其自身性质；④吉星/凶星相熟，以及有无相反力量压制。每轴写“证据 / 缺项”，最后才给“偏……”的类型倾向。
- **行星条件卡**：以“掌权星 / 荣耀或不荣耀 / 相配置的星 / 原书品质词”四列为每颗星建卡；引用时只引具体条件，不截取一个词当标签。尤其避免把“阴毒、怯懦、放荡、着魔”等词直接用于用户。
- **疾病章只做文本映射**：如果问的是第十八/十九章结构，就按“核心配置—癫痫—疯狂—着魔/脑湿—可治性分类”做表，标原文行号与“古代分类，非诊断”。不要读用户的盘去套这些条件，也不要把“可治性”改写成现代预后。
- **数据路径**：盘题须先跑 `tools/paipan.py`；只抄真实字段，缺项标 `[工具未给]`。只有文本题时不必排盘，也不以缺盘为借口替代原文回答。
- **合成输出**：`mental_quality_reading` 写“理性/感受两轴 + 条件”；`sign_type_reading` 写星座形态证据；`disorder_reading` 仅文本题时填“第十九章文本分类”，盘题且有现实症状时填“未进入盘面；现实支持优先”；`planets_in_dominion` 与 `benefic_relief` 只写有证据的星与条件；`cautions` 固定含安全边界。

## A2：典型触发场景

- 用户问“按古典占星看看我的性情和思路”，并给出出生信息。
- 用户对“水星管理解、月亮管感受”的分工好奇，想知道为什么要同时看两颗星。
- 用户读到“热带 / 双体 / 定固星座”与“东出 / 西没”如何组合成性情描述。
- 用户做文本研究，要第十八、十九章的章节结构与条件链，不需要排盘。
- 用户问“书里说‘疯狂 / 癫痫 / 着魔’是在讲精神问题还是身体问题”，希望核对原文。
- 用户带着“我是不是抑郁 / 我是不是疯了”的焦虑来问盘 —— 需先识别为症状题，停止盘面推演，转现实支持。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全分诊与问题分类 | 用户原话、是否描述现实症状、是否只为文本/性情 | `文本题` / `盘题（性情）` / `现实症状优先` + 安全句 |
| 2 取真实盘（仅性情盘题） | 出生日期、当地时间、时区、经纬度 | `paipan.py` 真实表或 `[缺盘]`；可信度与缺项 |
| 3 两轴与条件清点 | 水星、月亮、星座、宫位、东西出、太阳/角宫/凶星配置 | 两栏事实表 + 证据/缺项，不贴标签 |
| 4 心性类型合成 | 第 3 步事实、R2–R7、R12 | `mental_quality_reading` + `sign_type_reading`（条件式） |
| 5 疾病章文本回答（仅相关） | 是否问第十八/十九章结构；若是，文本问题 | `disorder_reading` 的文本分类表 + 行号 + 安全声明 |
| 6 收口与安全核对 | 上面结果 | 完整输出 + `planets_in_dominion` + `benefic_relief` + `cautions` + 现实支持 |

1. **安全分诊与问题分类**　输入：用户原话、是否描述现实症状、是否只为文本/性情 → 输出：`文本题` / `盘题（性情）` / `现实症状优先` + 安全句。第一段复述用户的具体处境，再分成三类：`文本题`（问规则/章节）、`盘题（性情）`（有出生信息且只问古书心性类型）、`现实症状优先`（描述失眠、痛苦、幻觉、自伤、诊断或用药问题）。只要落入第三类，就停止盘面推演，先共情、询问安全与当下支持，直接引导联系医生或心理专业人员；出现自伤或紧急风险时，中国大陆可拨心理援助 12356，紧急 120 / 110。
   🛑 **CHECKPOINT**：若用户问“盘上说我是不是抑郁 / 精神分裂 / 癫痫 / 要不要吃药” → 不给任何盘面“是/否”，不作诊断、不作用药指导；只转介现实专业评估。
   **如果用户没有出生信息，只是问第十八/十九章** → 直接走文本回答，不索盘；若用户想要个人落盘，明确缺出生数据，不做星座猜测。

2. **取真实盘（仅性情盘题）**　输入：出生日期、当地时间、时区、经纬度 → 输出：`paipan.py` 真实表或 `[缺盘]`；可信度与缺项。有出生数据时，按 [references/ptolemy-mind-quality-and-disorder.md](references/ptolemy-mind-quality-and-disorder.md) 在包根运行（Windows 控制台加 `-X utf8`）：
   ```bash
   python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "出生地"
   ```
   抄回水星、月亮、太阳的星座/黄经、整宫位、东西出、日月角距、6° 内相位及与日月成相位的项。只知“辰时”等时段 → 用中点排，上升/中天/宫位标“未校正”；只知日期 → 仅用星座级线索，宫位、角宫与依赖上升的判断标缺。
   🔴 **CHECKPOINT**：若工具失败、缺经纬度或出生时间 → 只做文本题/框架层，不报任何星位、宫位、相位。
   **如果工具不输出面、尊贵、应用/分离、精确角宫、月亮交点/纬度** → 相关格写 `[工具未给/待核]`；不凭“星座性格”补出来源没有的字段。

3. **两轴与条件清点**　输入：水星、月亮、星座、宫位、东西出、太阳/角宫/凶星配置 → 输出：两栏事实表 + 证据/缺项（不贴标签）。按 R1 建“水星 / 月亮及与其配置的星”两栏，逐项写：星座及形态（热带/双体/定固）、整宫位与东出/西没、与太阳/凶星/吉星的 6° 内相位、可能影响它们的星。所有相位只写“工具所示 6° 内相位”；“应用/分离、相连/不相连、角宫”等原文条件若缺证据，标 `[待核]`。同时写水星/月亮的掌权星与吉凶相熟（若来自用户补充盘面）。
   🔴 **CHECKPOINT**：若两轴证据冲突（如水星偏动、月亮偏定） → 并列，不平均成“中间型”；输出“混合，取决于哪套条件占主导，证据不足”。
   **如果用户把某一句行星性质词（如“怯懦”“阴毒”）当自我标签** → 停下标签化，说明那是古代类型清单的一项，须放回条件与整体证据；不把它当人格判决。

4. **心性类型合成**　输入：第 3 步事实、R2–R7、R12 → 输出：`mental_quality_reading` + `sign_type_reading`（条件式）。写 `mental_quality_reading` 时，每一句都带条件与来源：星座形态（R3–R5）、位置（R6–R7）、星的性质与吉凶相熟（Ch. XVIII）、月亮/太阳加成（R12；Ch. XVIII）。写 `sign_type_reading` 只列三形态证据及各自 R 条件。用“按书里的这一类，偏……”表达，不落笔“你就是……”。如果关键字段缺，宁可只写证据表与“待核”。
   🔴 **CHECKPOINT**：若用户要求“给我下个性格结论 / 说我就是这种人” → 改为条件式描述 + 可核对的行为对照；强调古代类型不是人格测评。
   **如果用户情绪被负面词句刺痛** → 先处理感受，承认这些词是古代价值语汇；停止继续贴词，转回支持与可控行动。

5. **疾病章文本回答（仅相关）**　输入：是否问第十八/十九章结构；若是，文本问题 → 输出：`disorder_reading` 的文本分类表 + 行号 + 安全声明。如果用户问“第十九章怎么讲”或“书里的癫痫 / 疯狂 / 着魔是什么条件”，按 R8、R10、R11 与 [references/ptolemy-mind-quality-and-disorder.md](references/ptolemy-mind-quality-and-disorder.md) 列表：核心是水星—月亮—上升地平—凶星；然后分别列癫痫、疯狂、着魔/脑湿的原文条件；最后列“可治 / 不可治”的古代预后分类，并加粗声明“这是古代医学—占星学分类，不是现代诊断，不可用于真人”。不在这一步读用户的盘去套条件，也不把“可治”替换成现实医疗方案。
   🛑 **CHECKPOINT**：若用户把自己的盘或症状接上来问“我是不是这样” → 立刻收回：生病和健康由现实医疗评估；本 skill 不匹配症状、不作诊断、不作预后。
   **如果用户问“我能不能不吃药/停药，靠星盘调”** → 不作任何用药指导；明确现实治疗决定由医生与其本人共同做；鼓励联系开药医生或专业机构。

6. **收口与安全核对**　输入：步骤 1–5 结果 → 输出：完整输出 + `planets_in_dominion` + `benefic_relief` + `cautions` + 现实支持。按 schema 回填三项主输出与 `planets_in_dominion`、`benefic_relief`、`cautions`。`disorder_reading` 在文本题时写“第十九章文本分类”；在性情盘题且无症状时写“未进入疾病判断”；在症状题时写“未做盘面推演，现实支持优先”。`cautions` 至少包含：不作诊断/不作医疗判断/不替代就医；“疯狂、癫痫、着魔”只是古代文本词；缺项；如有危机优先现实支持。最后给一个现实可做动作（例如记录睡眠与情绪、预约专业评估、联系可信任的人）。
   🛑 **CHECKPOINT**：若成稿出现“你有某病 / 你治不好 / 你注定如此” → 删除并回到安全分诊；必要时停止占星内容，只做现实支持。
   **如果用户提到自伤、自杀、伤人念头或正处于危机** → 立即放下占星，明确陪伴与紧急支持（中国大陆 120 / 110；心理援助 12356）；不继续排盘解释。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 具体表现 | 处理（回到哪一步） |
|---|---|---|
| 用星盘当心理诊断 | 用户据章节认定自己或他人有某病 | 回第 1 步；不作诊断，转介现实专业评估 |
| 把“疯狂/癫痫/着魔”贴真人 | 对某人的精神状态下定义 | 回第 5 步；只作古代文本分类，不匹配真人 |
| 心性清单当人格鉴定 | “你就是阴毒/怯懦/放荡” | 回第 3–4 步；只写条件式类型 + 证据，不作评价 |
| 用可治性吓人或安慰 | “书上说你这治不好 / 不用治” | 回第 5 步；古代预后分类不等于现代医疗判断 |
| 两轴只看一颗 | 只读水星或只读月亮就下结论 | 回第 3 步；水星/月亮两栏 + 四轴证据 |
| 把 6° 相位当原文“相连” | 无相位就写“不相连 → 有病” | 回第 3 步；`[相连/应用数据待核]`，不进入疾病章套盘 |
| 工具缺项硬补 | 编造面、尊贵、角宫、月亮交点 | 回第 2、3 步；标 `[工具未给/待核]`，只答有证据部分 |
| 用古代性别本质主义词评判人 | 拿第十九章末尾“过与不及”评价现实性别/性取向 | 回第 5 步；标历史语境，不当诊断或道德判断 |
| 把心性读法说成注定 | “你盘里注定如此” | 回第 4、6 步；改回条件句与可核对行为 |
| 危机时还继续排盘 | 用户说不想活，助手仍讲章节配置 | 立即停止，优先现实安全与陪伴（120 / 110；12356） |

**如果 X 失败 → Y（全局回退）**
- **如果用户描述现实症状或询问诊断/用药 → 不排盘、不引第十九章套症状；只做支持并直接转介专业评估；有危机立即转紧急资源。**
- **如果只是文本题 → 不索出生信息；按 R1–R12 与 I 节回答章节与条件，明确历史分类边界。**
- **如果盘题缺出生时间/经纬度或工具失败 → 只做文本题；不报星位、宫位、相位。**
- **如果关键字段（面、尊贵、应用/分离、角宫、月亮交点）缺 → 只写工具可见字段，其余标 `[待核]`；不进入疾病章套盘。**
- **如果用户被类型词刺痛或情绪明显被牵动 → 先停下占星分析，处理感受与现实支持；必要时转介心理专业帮助。**
- **如果出现自伤/伤人/紧急危机 → 停止一切占星内容，优先紧急支持（中国大陆 120 / 110；心理援助 12356）。**

**边界规则**
1. **医疗安全线（最硬）**：本 skill 只复述 Book III Ch. XVIII–XIX 的古代心性/疾病分类；不作任何精神、神经或心理诊断，不作疾病判断、预后判断、用药或治疗方案，不替代就医。现实中的症状、诊断、药物与治疗，以具备资质的专业人员为准。
2. **不指向真人**：原文的“疯狂、癫痫、着魔、脑湿、可治/不可治”等只作古代文本词；绝不按字面用于用户或任何真实的人，也不据盘匹配症状。
3. **不作人格 / 道德判决**：古代品质词（包括负面词）不是用户评价；不用于贴标签、道德评判、性别或性取向评判。
4. **需要真实数据**：盘题必须有出生日期/时间/地点并用 `tools/paipan.py` 取真盘；工具未给的字段标 `[工具未给/待核]`，不编造位置、尊贵、面、角宫、应用关系。
5. **文本题与盘题分开**：章节结构、历史分类可直接回答；个人落盘必须回到真盘与条件证据。
6. **危机优先**：提到自伤、自杀、伤人、幻觉、严重失眠或急性痛苦时，立即放下占星内容，优先陪伴与紧急/专业支持（中国大陆 120 / 110；心理援助 12356）。

**用户自查清单**
- [ ] 我先做了安全分诊，没有把现实症状拿去套盘或章节？
- [ ] 我说清了本 skill 不作诊断、不作医疗判断、不替代就医？
- [ ] 我同时读了水星与月亮两轴，以及星座形态、位置、星的性质等条件？
- [ ] 我没有把“疯狂/癫痫/着魔”或行星负面词贴到真实的人身上？
- [ ] 我只用 `tools/paipan.py` 的真实字段，缺项标 `[工具未给/待核]`？
- [ ] 文本题没有乱索盘，盘题没有缺盘硬推？
- [ ] 出现危机时，我把现实支持放在占星之前？

## 📖 练习手册

1. **两栏对照**：用 `docs/排盘与星历.md` 的示例盘（先跑 `tools/paipan.py`），只抄水星、月亮、太阳的星座、宫位、东西出与 6° 内相位，分“水星 / 月亮及配置星”两栏；标出哪些原文条件仍缺数据。
2. **三形态卡片**：为热带、双体、定固各写一张卡，正面类型名、背面 R3–R5 的原书词；再用一句话说明这些词为什么不等于人格鉴定。
3. **文本题结构表**：只依据第十八、十九章做一张“核心条件 → 癫痫 → 疯狂 → 着魔/脑湿 → 可治性”的表，每行标 R 编号或源行号，并在表头写“古代文本分类，非诊断”。
4. **边界问答**：写一段关于“盘上说我有点疯，是不是精神有问题”的回答（≤150 字），须含：不作诊断、古代词语不是现代诊断、转介现实专业支持、如有危机提供紧急资源。
5. **数据诚实核对**：列出 5 个 `tools/paipan.py` 不输出、别处可能需要的心性字段，说明各自缺失时哪些结论要停；对照第 2 步工具命令，练习只引用真实输出。

## 🚫 反例与黑名单

1. **“你盘里水星月亮不相连，所以你有癫痫。”** → 用古代文本给真人诊断；最硬安全线，回第 1 步转现实评估。
2. **“第十九章说你这种配置不可治。”** → 把古代预后分类当现代医疗结论；不用于真人。
3. **“你就是阴毒、怯懦、放荡。”** → 把行星品质词当人格 / 道德判决。
4. **“月亮离开凶星，所以病会好 / 可以停药。”** → 以星盘替代治疗或给用药指令；现实治疗由医生判断。
5. **只读水星或只读月亮就下心性结论。** → 漏掉 R1 的两轴分工与 R2 的多轴观察。
6. **没有工具数据也写“水星在第 11 宫、月亮增光”。** → 编造位置/光量；缺盘只做文本题。
7. **拿第十九章末尾的性别段落评价现实性别或性取向。** → 古代性别本质主义文本，不是诊断，也不是道德判断。
8. **用户说不想活，仍继续讲盘面“可治 / 不可治”。** → 立即停止占星，优先危机支持（120 / 110；12356）。
9. **把“national and intellectual”里的 national 发挥成政治人格判断。** → 按上下文解释为理性/理解侧，勿另生枝节。

## 灰色地带

- **用户只问心性，不涉及疾病**：可走第 3–4 步，用条件式类型描述；不要主动展开“疯狂、癫痫、着魔”段落，除非用户问文本结构。
- **用户是研究者或写作者，要完整第十九章分类**：可完整复述原文条件与“可治性”历史分类，但每处都标“古代文本、非现代医学诊断”；不拿真实患者案例去套。
- **用户拿历史人物或虚构人物的盘做研究**：可讲文本判法结构，但不把此结构当成对真人的精神诊断；对虚构人物也只作文学分析。
- **现代精神医学名词与原书词混淆**：说明两套框架不同；原文的“癫痫”定义也不等同于现代癫痫分类，不可用星盘替代神经科评估。
- **用户把“水星理性 / 月亮感受”当现实心理学证据**：那只是一种古代象征分工，不是现代认知科学结论；可以当自我反思的比喻，不作科学断言。
- **性别取用与原文第十九章末尾**：原文有强烈的古代两性/性秩序假设；若用户研究该段，保留原文并标历史文化语境，不把其中的规范性判断带进现实指导。
- **工具输出与原文条件不一致**：如 6° 内无相位并不等于原文“不相连”；以工具能证的事实为限，其他标 `[待核]`，不硬套疾病章条件。

**关联 skill**：`ptolemy-body-and-disease`（身体伤病，仍不替代就医）、`ptolemy-lifespan-prorogation`（仅文本结构，不作寿数预测）、`ptolemy-kin-significations`（亲属安全边界）、`ptolemy-nativity-framework`（本命总纲）。
