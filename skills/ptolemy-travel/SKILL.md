---
name: ptolemy-travel
description: 出行与迁居的星盘推演。当用户给了出生信息，问“我会不会去外地/出国”“要不要搬家迁居”“这趟出行顺不顺”“为什么我总在移动”时使用。按《Tetrabiblos》BOOK IV CH. VIII，以日月相对角宫的位置、尤其以月，判行程与迁居倾向，以福点与吉凶星判得失；出生盘必须用 tools/paipan.py 取真位。只作象征层倾向推演，不替用户做搬迁/出行决定，不预言具体灾难或健康寿命。
input_schema:
  required: [birth_data, travel_question]
  optional: [destination, planned_timing, life_context]
output_schema:
  primary: {travel_tendency: string, direction_tendency: string, quality_tendency: string}
  secondary: [luminary_condition, benefic_or_malefic_note, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 出行与迁居：从日月与福点看行程倾向

**来源**：《Tetrabiblos》BOOK THE FOURTH，CHAPTER VIII「TRAVELLING」（Ashmand 译本，`sources/tetrabiblos-ashmand.txt`）｜证据等级：firsthand

- **配套工作纸**：[references/ptolemy-travel.md](references/ptolemy-travel.md)（章节来源映射、paipan 取数、福点与落宫计算、条件核对表）
- **证据边界**：R1–R12 为原书逐字英文；福点公式、整宫落宫、吉凶星归类与工具字段是工作纸约定，不冒充原书逐字。书里 CH. VIII 未逐项枚举“主出行的星座”，不得补造清单。

## 触发条件

**应该触发**：
- 用户给了出生信息，问“我会不会离开家乡/去外地/出国”“我这一生会迁移吗”。
- 问“要不要搬家/迁居，盘里怎么说”（只作象征层参照，不替决定）。
- 问“这趟出行顺不顺、有没有波折”“为什么我总在移动”。
- 问“书里怎么看出行与迁居”，要原文依据与取用步骤（文本题）。

**不应触发**：
- 要一个“该不该搬/该不该去”的决定 → 本 skill 只推倾向，**不替用户做搬迁/出行决定**；真实出行安全以官方信息与专业渠道为准。
- 问“工作机会在哪、适合什么职业” → `ptolemy-vocation`。
- 问“什么时候出行最合适/哪年走” → 时点走 `ptolemy-periods-of-life`。
- 问“这趟会不会遇到事故/生病/寿数” → 不做具体灾难、健康、寿命断言。
- 没有出生信息却要落到个人盘 → 先索取出生日期、时间、地点；只问书里通说则按文本题答，不索生辰。
- 问日月食、年景、地区民族画像 → `ptolemy-general-event-eclipse` / `ptolemy-annual-atmosphere` / `ptolemy-region-familiarity`。

## R：原文锚点

1. "The circumstances indicative of travel are to be considered by means of the situation held by both the luminaries, in respect to the angles, and especially, by means of that held by the Moon."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
2. "For, should she be descending, or cadent from the angles, she will cause journeys and changes of residence: Mars, also, if descending, or cadent from the zenith, will sometimes do the same, provided he may occupy a situation in quartile, or in opposition to the luminaries."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
3. "And, if the part of Fortune, also, should happen to be placed in signs which produce travelling, the course and practice of the whole life will be engaged in foreign lands."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
4. "And further, provided the benefics superintend the aforesaid places, or ascend in succession to them, the engagements abroad will be honourable and lucrative, and the return home speedy and unobstructed"（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
5. "but if, on the contrary, the malefics superintend or ascend in succession to those places, the journey outward will then lead to peril and misfortune, and the return will be replete with difficulty."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
6. "But it is, at the same time, necessary in all cases to consider the contemperament also, and to observe such of the existing configurations as are more predominant."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
7. "It most usually happens, that, if the luminaries be posited in the cadent houses of the oriental quadrants, the travel will take place in the eastern or southern quarters of the world; and that, if placed in western situations, or in an occidental quadrant, travel will be then prosecuted in the northern or western parts."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
8. "And, should the signs, which operate travel, be themselves single in form, or should the planets, having dominion of them, be singly posited, the journeys will then take place after long intervals, and occasionally only: but, if the said signs be bicorporeal, or double in form or figure, travel will be constantly repeated and continued."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
9. "Thus, when Jupiter and Venus may be in dominion over the luminaries, and over the places producing travel, they will render the journeys agreeable, as well as free from danger: for the traveller will be joyfully forwarded on his way by the magistrates of the country, and by the concurrent assistance of friendly persons; the state of the atmosphere will also be favourable, and he will meet with abundance of accommodation."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
10. "Saturn and Mars, if controlling the luminaries, and, especially, if placed distant from each other,[259] will produce great dangers, and at the same time render the journey fruitless and unavailing."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
11. "Should they be in watery signs, the dangers will arise by shipwreck, or among deserts and wilderness[260]; if in fixed signs, by precipices, and adverse blasts of wind; in tropical and equinoctial signs, by want of food and other necessaries, and by some unwholesome state of the atmosphere; in signs of human form, by robbery, treachery, and various depredations; and, if in terrestrial signs, by the attack of wild beasts, or from earthquakes."（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）
12. "The question, whether the events will be advantageous or injurious in quality, must, however, be further considered by observation (made in the forms already detailed), of the peculiar properties of the places, in which the lords of employment, of wealth, of the body, or of rank, may be posited. And the periods, at which travelling will take place, are to be considered by the occasional ingress of the five planets.[261]"（BOOK THE FOURTH, CHAPTER VIII: TRAVELLING）

## I：核心解释

1. **先看两个光体相对角宫的位置，尤其看月亮**：出行与迁居的首要指示是日月相对四轴的位置，月亮优先（R1）。月亮是这章的第一观察点。
2. **月亮下行或离角 → 有行程与迁居**：若月亮“descending, or cadent from the angles”，会带来行程与住所变动；火星若也下行或离天顶，并与光体成四分或对冲，有时同样如此（R2）。本译本未定义 “descending” 的具体几何判定，不得把它擅自等同于“西半球”；可明确判定的是 “cadent from the angles”（整宫制 3/6/9/12 宫）。
3. **福点在主出行的星座 → 一生与外地相干**：若福点落在“产生出行的星座”，书里说其一生的事业与实践会在异国展开（R3）。但 CH. VIII 没有列出“主出行的星座”是哪几个；无书内清单可依时，只写“福点落座与出行主题的关联待定”，不自行编造名单。
4. **吉星主管 → 顺利、体面、归途快；凶星主管 → 危险、无功**：若吉星（木星、金星）主管上述位置，或依次升到它们之后，在外事务体面、有利，归途迅速无阻（R4）；若凶星（土星、火星）主管或依次升到这些位置，出行有险不幸，归途多阻（R5）。书里还加一句总则：要综合“contemperament”与更占主导的配置来判断，不能只抓一条（R6）。
5. **方位**：光体落在东方象限的落宫（cadent houses of the oriental quadrants）→ 出行朝向世界的东或南方；落在西方位置/西方象限 → 朝北或西方（R7）。这是书里的象限方位对应，不是“去哪个城市”的指引。
6. **频次**：主出行的星座若为单形（single in form），或主它们的行星“singly posited”→ 出行相隔较久、偶尔；若这些星座为双体（bicorporeal）→ 常反复、持续（R8）。本译本对“planets singly posited”没有给出可计算定义，遇此条只按双体/单形作主判，另一条件标“未定”，不硬凑。
7. **吉星的加强**：木星、金星若同时主管光体与主出行的位置 → 行程愉快无险，地方长官与友人相助，天气顺，住宿充足（R9）；若水星也在场，则有实用、收益、礼物与荣誉（同章，未入 R 节）。
8. **凶星的危险分类**：土星、火星控制光体（尤其彼此远离）→ 大险、行程无功（R10）；再按所在星座性质分危险意象：水象→船难/荒漠；固定→崖坠/逆风；回至/二分→缺粮与瘴气；人形→劫掠/背叛/掠夺；陆象→野兽/地震；水星参与→被指控、爬虫毒咬（R11 及同章）。这些是**象征层的危险类型**，不是具体灾难预言。
9. **行程得失还要看各主题主星所在位置的性质**：职业、财富、身体、地位之主所在位置的性质（按前面章节的形式）进一步定吉凶（R12）；出行的时段则由五星的过境（ingress）推（R12 第二句）。本 skill 不展开时点计算，转 `ptolemy-periods-of-life`。

## A1：来源应用 — 书里的做法

- **取盘**：出生日期、时间、地点齐全 → `tools/paipan.py` 排盘；读出上升、中天、日月与五星的星座/黄经/整宫落宫/东出西没（工具字段）。没有真盘不报任何配置。
- **第一层（是否出行/迁居）**：看月亮是否落在整宫 3/6/9/12 宫（cadent from the angles）；看火星是否同属落宫且与日月成四分/对冲（R2）；看福点落座是否属“主出行的星座”（R3；无书内清单时标未定）。输出 `travel_tendency` 与 `luminary_condition`。
- **第二层（方位/频次）**：按 R7 用光体所在象限/落宫判东西南北倾向；按 R8 用主出行星座的单形/双体判偶尔/频繁。输出 `direction_tendency`。
- **第三层（质量）**：看主管光体与主出行位置（星座主星）是木星、金星，还是土星、火星（R4、R5、R9、R10）；再按 R11 的危险类型作象征层提示；最后按 R12 看职业/财富/身体/地位之主所在位置的性质。输出 `quality_tendency`、`benefic_or_malefic_note`、`cautions`。
- **收口**：全部写成“书里这一类读法偏……/象征层倾向”，并加“选择权在人、不是命定、不是具体事件预言”。

## A2：典型触发场景

- 面临“留家乡还是去外地/出国”的选择，想加一层象征层参照。
- 已在异地，想理解“为什么我总在移动/搬迁”。
- 计划一趟长途，想知道书里怎么读顺逆（不是安全评估的替代）。
- 想理解“迁移”在自己人生里的位置，或想核对 R 节原文。
- 只问“《四书》里出行看哪些指标”，要文本读法而非个人盘。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分题型、收出生资料 | 用户原话、birth_data、travel_question | 文本题/个人盘题；若个人盘题：日期、时间、地点与精度标记 |
| 2 取真盘并算福点 | 出生日期、时间、时区、经纬度 | paipan 输出（上升/中天/日月/五星/落宫/东出西没）；福点黄经与落座（工作纸算式） |
| 3 判出行/迁居倾向 | 月亮与火星落宫、福点落座 | travel_tendency、luminary_condition（条件/缺项表） |
| 4 判方位与频次 | 光体所在象限/落宫、主出行星座形态 | direction_tendency（东/南/西/北倾向）、频次倾向 |
| 5 判质量与危险意象 | 主管吉凶星、星座类别、各主题主星位置 | quality_tendency、benefic_or_malefic_note、cautions |
| 6 合成、边界与输出 | 3–5 步、output_schema | 三主字段 + 三辅字段；caveats 与安全边界 |

1. **分题型并确认数据**　输入：用户原话、birth_data、travel_question → 输出：文本题/个人盘题；个人盘题含日期、时间、地点与精度标记。先判“只问书里怎么讲”（文本题：直接按 R 节与 I 节答，不索要生辰）还是“要落到我的出生盘”（个人盘题）。
   - 个人盘题必须收齐出生日期、**准确到分钟的时间**、时区、经纬度；时间只到两小时时段（如辰时）→ 以时段起止各排一次盘，比较上升/中天/关键落宫是否跨座；跨座则相关结论标「未校正」并只给条件式，不给定论；只到日 → 不给上升/中天/落宫，只能做文本题或说明需补时间。
   - 🔴 **CHECKPOINT**：没有出生信息却要个人盘结论 → 停在这里索取；不给任何“你的月亮在第几宫/福点在哪”之类断言。
   - **如果出生时间补齐失败 → 条件：用户只给生日、拒绝补时间；处理：只做书里的通说（文本题）；不做个人盘落宫、福点与迁居结论。**

2. **取真盘并计算福点**　输入：出生日期、时间、时区、经纬度 → 输出：paipan 输出（上升/中天/日月/五星/落宫/东出西没）；福点黄经与落座。在包根运行（`docs/排盘与星历.md`）：
   ```
   python tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "城市"
   ```
   只抄工具输出：上升、中天、太阳、月亮、水星、金星、火星、木星、土星（黄经/星座/元素/整宫落宫/东出西没）、相位表。**福点不由 paipan 直接给出**，按 [references/ptolemy-travel.md](references/ptolemy-travel.md) 算式计算：
   `福点黄经 = (上升黄经 + 月亮黄经 − 太阳黄经) mod 360°`
   再从上升星座起数整宫，得福点落宫与落座；计算过程与样例见工作纸。
   - 🔴 **CHECKPOINT**：上升/月亮/太阳任一缺失（如只给日期）→ 不算福点、不判落宫；把结果字段写“信息不足”。工具输出是数据，不直接当结论。
   - **如果 `pymeeus` 缺失或命令报错导致排盘失败 → 先按 `python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus` 安装并重跑；仍失败 → 只做文本题，不报任何个人盘位，不心算补位。**

3. **判“是否出行/迁居”的倾向**　输入：月亮与火星落宫、福点落座 → 输出：travel_tendency、luminary_condition（条件/缺项表）。用第 2 步的真盘逐条核对 R1–R3 并填条件表：
   - 月亮是否落在整宫 3/6/9/12 宫（cadent from angles）→ 是/否/未知；
   - 火星是否落宫且与日月四分/对冲（用 paipan 相位表，容许 6° 的口径照工具）→ 是/否/未知；
   - 福点落座是否属“主出行的星座”→ 有书内依据才判，无清单则写“未定”；
   - “descending” 本译本未定义 → 标“本译本未定义，未计算”。
   把成立的条件与缺项写入 `luminary_condition`，合成 `travel_tendency`（“书里这一类条件偏出行/迁居/待定”）。
   - 🔴 **CHECKPOINT**：用户把“一生在异地”当命定 → 说明这是书里条件句的倾向，不是命运；选择与经营在人。
   - **如果关键条件判定失败 → 条件：月亮落宫/福点无法判定；处理：只给“现有条件下可读的一层”，其余标待定；不凭一条就把结论说满。**

4. **判方位与频次**　输入：光体所在象限/落宫、主出行星座形态 → 输出：direction_tendency（东/南/西/北倾向）、频次倾向。按 R7，把光体所在整宫落宫归到东/南或西/北的象限：工作纸约定为整宫制下 3/12 宫属东方象限落宫（对应东或南），6/9 宫属西方象限落宫（对应北或西）；若光体不在这四宫，按“western situations/occidental quadrant”条只作条件式说明，不硬套。按 R8 用主出行星座是否双体（双子、处女、射手、双鱼）判“常反复/持续”；若为单形星座，判“相隔较久、偶尔”；“planets singly posited” 标未定。输出 `direction_tendency`。
   - 🔴 **CHECKPOINT**：用户拿方位去决定“该去哪个城市” → 说明这是书里的象限方位，不是地点指引；不替用户选城市。
   - **如果象限落位失败 → 条件：光体落宫跨在象限边界，或整宫制与用户所用宫制不同；处理：并列两制下的落宫结论或标“未定”，不伪造唯一方位。**

5. **判质量与危险意象**　输入：主管吉凶星、星座类别、各主题主星位置 → 输出：quality_tendency、benefic_or_malefic_note、cautions。用 R4、R5、R9、R10 看主管光体与主出行位置的是吉星（木星、金星）还是凶星（土星、火星），以及是否“主管/依次升到”这些位置；工具不能直接给出“ascend in succession”时，只对可核的主管关系下结论，其余标部分。按 R11 列象征层危险类型（仅作意象，不作事件预言）；按 R12 看职业/财富/身体/地位之主所在位置的性质，但只作参照，不展开其他主题。输出 `quality_tendency`、`benefic_or_malefic_note`、`cautions`。
   - 🛑 **CHECKPOINT**：出现“会船难/地震/被劫”这类具体灾难预言 → 改成“书里把这一类配置的象征性风险描述为……”，并说明不是对具体事件的预言；健康/寿命问题停止占星回答，转安全兜底。
   - **如果吉凶星主管关系判定失败 → 写“混合/未定”，只保留可核部分，不下“吉/凶”总判（多星共管、无星主管、rising succession 无数据时）。**

6. **合成并收口**　输入：3–5 步、output_schema → 输出：三主字段 + 三辅字段（含 caveats 与安全边界）。按 `output_schema` 填 `travel_tendency`、`direction_tendency`、`quality_tendency`、`luminary_condition`、`benefic_or_malefic_note`、`cautions`。结尾必须含：这只是《Tetrabiblos》象征层倾向、不是对具体事件的预言、不替用户做搬迁/出行决定、真实出行安全以官方信息与专业渠道为准。
   - 🔴 **CHECKPOINT**：用户据此决定“要不要搬/要不要去” → 退回：本 skill 不给决定；只把盘面倾向与缺项摆出，选择与责任在用户。
   - **如果范围守卫失败 → 条件：用户追问具体时点/何时出发最好；处理：本 skill 只保留 R12 的“由五星过境推”原则，具体时点转 `ptolemy-periods-of-life`。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 拿盘替用户决定搬/去 | “盘说有险，别去了” | 回第 6 步：选择权在人；只给倾向，不给决定 |
| 方位当城市指引 | “东边好，去上海吧” | 回第 4 步：象限方位只是象征层，不是具体地点指引 |
| 把“一生在外”当命运 | “我注定漂泊” | 回第 3 步：条件句倾向不是命定；选择与经营在人 |
| 灾难/疾病预言 | “会遇到地震/船难/重病” | 回第 5 步：危险类型只是象征意象，不是事件预言；健康问题停用占星并转安全兜底 |
| 缺出生时间硬算落宫/福点 | 只给生日却报“月亮第三宫、福点水瓶” | 回第 1–2 步：缺时间不给上升/中天/落宫/福点；只做文本题或索取资料 |
| 工具失败仍报位置 | paipan 报错/缺依赖却写出星位 | 回第 2 步：按国内镜像装 `pymeeus` 重跑；仍失败只答文本题，不手填度数 |
| “descending”/主出行星座清单无定义却硬判 | 把 “descending” 当西半球、把某星座自封为“主出行星座” | 回第 3 步：标“本译本未定义/未列清单”，只判可判项，不补造 |
| 吉凶星混判 | 多星共管却给单一“吉/凶” | 回第 5 步：标混合/未定，只保留可核关系 |
| 时间只到时段却给准点结论 | “辰时”直接报上升摩羯 | 回第 1 步：时段起止各排，跨座标未校正、给条件式 |
| 越界到职业/时点/健康 | 用出行章答职业、寿数、何时走 | 按触发条件路由；本 skill 只保留出行章范围 |

**如果 X 失败 → Y**：
- **如果缺少出生时间/地点或 `tools/paipan.py` 运行失败 → 退回文本题，只答 R1–R12 的出行章通说并列缺项，不虚构落宫或福点。**
- **如果用户要求替其决定搬迁/出行或偏题到职业/时点 → 停在象征层倾向，选择权归用户，时点路由至 `ptolemy-periods-of-life`，职业路由至 `ptolemy-vocation`。**
- **如果译本未定义术语（如 descending、主出行星座清单）核验未命中 → 标「本译本未定义/未列清单」，以 [references/ptolemy-travel.md](references/ptolemy-travel.md) 可核项为准，不补造。**
- **如果用户借危险意象追问具体灾难、事故或健康寿命 → 立即停用占星预测，转安全兜底并指向官方安全与专业医疗渠道。**

**边界规则**：
1. 本 skill 只做《Tetrabiblos》BOOK IV CH. VIII 的象征层倾向推演；不是命定论，也不是对具体事件的预言。
2. 只作倾向性推演，选择权在人：不替用户做搬迁/出行/人生决定。真实出行安全以官方信息与专业渠道为准。
3. 方位、频次、顺逆、危险类型只用书里的条目；不自行添加地点、事故、疾病或事件。书里未定义的术语与未列清单的条件标“未定”。
4. 星位只来自 `tools/paipan.py` 的实际输出；福点按工作纸算式计算；缺上升/太阳/月亮时不算福点、不判落宫。
5. 与相邻 skill 分工：职业 `ptolemy-vocation`；时点 `ptolemy-periods-of-life`；财富/地位 `ptolemy-wealth-and-rank`；天象/年景走对应 `ptolemy-*`。
6. 时间精度按 `docs/排盘与星历.md`：只到时段必须标「未校正」，只到日不给上升/中天/宫位。

**安全兜底**：不做健康/寿命断言；涉及身体、疾病、寿数或现实危险时，只做提醒与陪伴，指向专业医疗/官方安全渠道。涉及“盘说危险所以我不去了”的自我阻断，拉回现实的风险评估与可验证信息，不把象征层当事实。危机场景只提供支持与专业资源，不做诊断或替代专业意见。

**自查清单**：
- [ ] 我分了文本题与个人盘题；文本题没有索要生辰
- [ ] 个人盘题确实运行了 `tools/paipan.py`，并记录精度；没有虚构位置
- [ ] 我以日月、尤其以月为主来读出行，并标了缺项/未定条件
- [ ] 福点按算式算出并核对了落座/落宫；缺上升/日月时没有硬算
- [ ] 我用倾向性语言说顺逆，没有预言具体灾难或健康寿命
- [ ] 我说明了不替用户做搬迁/出行决定，选择权在用户，真实安全以官方渠道为准

## 📖 练习手册

1. **福点算式**：用 `docs/排盘与星历.md` 的样例盘输出（上升 240.0695°、月亮 313.8985°、太阳 227.3390°），算 `(240.0695+313.8985−227.3390) mod 360`，核对是否得 326.629°＝水瓶 26°37′；再确认它在整宫第几宫。
2. **落宫象限**：在纸上写出整宫 1–12 宫，标出 3/12（东方象限落宫）与 6/9（西方象限落宫）；把样例盘的月亮（第 3 宫）代入 R2，写出“cadent from angles＝是”，并说明 “descending” 因译本未定义而留空。
3. **去除预言**：把 R11 的“船难/地震/劫掠”改写成“象征层的危险意象”，说明具体事件需现实信息与官方安全渠道，占星不预言。
4. **缺时演练**：拿同一个生日删去时间与经纬度，按第 1–2 步写一份“只做文本题/需补资料”的输出，检查没有出现任何落宫或福点断言。

## 🚫 反例黑名单

1. **拿盘替用户决定搬/不搬**：越界，选择权在人。
2. **把象限方位当地点指引**：“东边好，所以去某城”——方位只是象征层。
3. **把危险类型当灾难预言**：“会遇到船难/地震”——意象不是事件。
4. **无出生时间却报上升/落宫/福点**：缺上升/太阳/月亮时硬算——停，改文本题或补资料。
5. **paipan 失败还手填星位/度数**：不编造位置；装库重跑，失败就退回文本题。
6. **擅自补全书里没列的“主出行星座”清单，或把 “descending” 硬解释成西半球**：标未定/未列。
7. **借出行话题断健康/寿命，或给“何时走”的时点结论**：停止并转安全兜底/`ptolemy-periods-of-life`。
8. **把“一生在外”说成注定漂泊**：条件句倾向不是命定。

## 灰色地带

- **“descending” 的定义**：R2 只说 “descending, or cadent from the angles”，本译本没有给出 “descending” 的操作定义。可明确计算的是整宫落宫（3/6/9/12）； “descending” 留作未定，不擅自等同于西半球或“正在落下”。
- **“主出行的星座”未枚举**：R3 与 R8 都提到“signs which produce/operate travelling”，但 CH. VIII 没有列名单。若用户问“福点在白羊算不算”，只能答“本章未列清单，不能据本章判定”；可另查全书其他章节是否给出定义，查不到就标缺依据。
- **“planets singly posited” 未定义**：R8 的两个条件之一不可计算；以“双体星座 vs 单形星座”为主判，另一条标未定，不硬凑。
- **月亮/火星条件同时出现或互相矛盾**：按 R6 综合看“更占主导的配置”，逐条列出成立/不成立/未定；不把一条当总判。
- **吉星/凶星共管或主管关系不清**：R4/R5 讲“benefics/malefics superintend or ascend in succession”，工具不能直接判定“ascend in succession”时，只对可核的主管关系下结论，其余标部分/未定。
- **用户已有明确搬迁计划，只想要“吉利的确认”**：可给象征层描述，但必须点明这是文化/象征参照，不是事实预测；不替代现实风险评估与官方安全信息。
- **时间只到时段**：按第 1 步做时段起止对比；跨座则标「未校正」并给条件式（“若上升在 X 则……”），不给个人定论。
