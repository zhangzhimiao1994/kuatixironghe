---
name: ptolemy-sign-natures
description: 星座本身的性质读法。当用户问某星座“本性是热是冷、是湿是干、是阳是阴、是始动（回至）还是固定还是双体”，或问四季与年龄的对应、上升/中天/下降/下天四个关键点各带什么性质时使用。纯性质问句直接按书答；用户给了出生信息并要落到自己的太阳/月亮/上升/中天星座时，先用 tools/paipan.py 排盘取真位。只作《Tetrabiblos》的象征层性质说明，不判吉凶、寿命、病况，不替用户做决定。
input_schema:
  required: [birth_info, sign_or_angle, topic]
  optional: [season_context, age_stage, chart_context]
output_schema:
  primary: {sign_nature: string, seasonal_quality: string, polarity_read: string}
  secondary: [angular_quality, age_analogue, caveats]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 星座的性质：四季、四轴、分类与阴阳

**来源**：《Tetrabiblos（四书）》BOOK THE FIRST，CHAPTER XII「THE ANNUAL SEASONS」、CHAPTER XIII「THE INFLUENCE OF THE FOUR ANGLES」、CHAPTER XIV「TROPICAL, EQUINOCTIAL, FIXED, AND BICORPOREAL SIGNS」、CHAPTER XV「MASCULINE AND FEMININE SIGNS」（Ashmand 译本，`sources/tetrabiblos-ashmand.txt`）｜证据等级：firsthand

- **配套工作纸**：[references/ptolemy-sign-natures.md](references/ptolemy-sign-natures.md)（章节来源映射、paipan 取数步骤、性质判定表、核对清单）
- **证据边界**：R 节是原书逐字英文（R1–R12）；中文解释与工作纸表格是据原文的整理。凡本译本没有逐字列出的细节，一律标「工作纸约定」或「译本未列」，不冒充原文。

## 触发条件

**应该触发**：
- 问某个星座的本性：热/冷、湿/干、阳性（昼）/阴性（夜）、回至/二分/固定/双体。
- 问四季与星座、年龄阶段的对应，或问“为什么白羊是春分起点”。
- 问上升、中天、下降、下天这四个点各带什么性质。
- 给了出生信息，问“我的上升/太阳/月亮星座按书里是什么性质、属哪一类”。
- 问某星座“为什么固定宫更稳固”“双体宫为什么兼有两性”这类文本依据题。

**不应触发**：
- 问某颗行星本身的性质（热冷干湿、吉凶）→ `ptolemy-planet-natures`。
- 问行星在某星座的庙旺界、擢升、三分性 → `ptolemy-dignities`；问行星的状态强弱 → `ptolemy-planet-condition`。
- 问星座之间成什么相位、合相/刑冲 → `ptolemy-aspects`。
- 问“我这辈子是不是注定”“能活多久”“会得什么病” → `ptolemy-prescience-frame` / 安全兜底，不用星座性质作答。
- 只问“我的上升星座代表什么性格”并要求整盘判断 → 先给本 skill 的星座性质；整盘取用转 `ptolemy-nativity-framework`。

## R：原文锚点

1. "The year comprises four seasons; spring, summer, autumn, and winter; of these, the spring partakes chiefly of moisture, for on the dissipation of cold and recommencement of warmth, an expansion of the fluids takes place: the summer is principally hot, owing to the Sun’s nearest approach to the zenith: the autumn is principally dry, because the recent heat has absorbed the moisture: and the winter is chiefly cold, the Sun being then at his farthest distance from the zenith."（BOOK THE FIRST, CHAPTER XII: THE ANNUAL SEASONS）
2. "The beginning of the whole zodiacal circle (which in its nature as a circle can have no other beginning, nor end, capable of being determined), is therefore assumed to be the sign of Aries, which commences at the vernal equinox"（BOOK THE FIRST, CHAPTER XII: THE ANNUAL SEASONS）
3. "the final period of old age, hastening to dissolution, is principally cold, like the winter."（BOOK THE FIRST, CHAPTER XII: THE ANNUAL SEASONS）
4. "The angles are the four cardinal points of the horizon, whence are derived the general names of the winds. With respect to their qualities, it is to be observed that the eastern point, or angle of the ascendant, is chiefly dry in its nature; because, on the Sun’s arrival therein, the damps occasioned by the night begin to be dried up: and all winds blowing from that quarter, under the common name of east winds, are arid and free from moisture."（BOOK THE FIRST, CHAPTER XIII: THE INFLUENCE OF THE FOUR ANGLES）
5. "The southern point, or angle of the mid-heaven, is the most hot; because the Sun’s meridan position, which produces greater warmth and heat, declines (in this part of the earth) towards the south. The winds, therefore, which blow from that quarter, and are commonly called south winds, are hot and rarefying."（BOOK THE FIRST, CHAPTER XIII: THE INFLUENCE OF THE FOUR ANGLES）
6. "The western point, or occidental angle, is moist; because, when the Sun is there, the moisture, which had been overpowered during the day, recommences its operation: and the winds proceeding from thence, and commonly called west winds, are light and damp."（BOOK THE FIRST, CHAPTER XIII: THE INFLUENCE OF THE FOUR ANGLES）
7. "The northern point, or angle of the lower heaven, is the most cold; for the Sun’s meridian position in this part of the earth is far removed from it in declination: and all winds thence proceeding, under the common name of north winds, are cold and frosty."（BOOK THE FIRST, CHAPTER XIII: THE INFLUENCE OF THE FOUR ANGLES）
8. "Among the twelve signs, some are termed tropical, others equinoctial, others fixed, and others bicorporeal. The tropical signs are two: viz. the first thirty degrees after the summer solstice, which compose the sign of Cancer; and the first thirty degrees after the winter solstice, composing the sign of Capricorn."（BOOK THE FIRST, CHAPTER XIV: TROPICAL, EQUINOCTIAL, FIXED, AND BICORPOREAL SIGNS）
9. "There are also two equinoctial signs: Aries, the first after the vernal equinox; and Libra, the first after the autumnal equinox: they are so called, because the Sun, when in the first point of either, makes the day and night equal."（BOOK THE FIRST, CHAPTER XIV: TROPICAL, EQUINOCTIAL, FIXED, AND BICORPOREAL SIGNS）
10. "Of the remaining eight signs, four are fixed, and four bicorporeal. Those signs, which severally follow immediately after the two tropical and the two equinoctial signs, are termed fixed, because, during the Sun’s presence in them, the cold, heat, moisture or dryness, of the season, which commenced on his arrival in the preceding tropical or equinoctial sign, is then more firmly established: not, however, that the temperament of the season has in itself actually increased in vigour, but, having continued for some time in operation, it then renders all things more strongly affected by its influence."（BOOK THE FIRST, CHAPTER XIV: TROPICAL, EQUINOCTIAL, FIXED, AND BICORPOREAL SIGNS）
11. "The bicorporeal signs severally follow the fixed signs; and, being thus intermediately placed between the fixed and the tropical signs, they participate in the constitutional properties of both, from their first to their last degrees."（BOOK THE FIRST, CHAPTER XIV: TROPICAL, EQUINOCTIAL, FIXED, AND BICORPOREAL SIGNS）
12. "Again, among the twelve signs, six are called masculine and diurnal, and six feminine and nocturnal. They are arranged in alternate order, one after the other, as the day is followed by the night, and as the male is coupled with the female. The commencement, it has been already said, belongs to Aries; since the moisture of the spring forms an introduction for the other seasons. And, as the male sex governs, and the active principle takes precedence of the passive, the signs of Aries and Libra are consequently considered to be masculine and diurnal. These signs describe the equinoctial circle, and from them proceed the principal variation, and most powerful agitation, of all things. The signs immediately following them are feminine and nocturnal; and the rest are consecutively arranged as masculine and feminine, by alternate order."（BOOK THE FIRST, CHAPTER XV: MASCULINE AND FEMININE SIGNS）

## I：核心解释

1. **先定季节之质，再落到星座**：一年四季的性质是春湿、夏热、秋干、冬冷（R1）；黄道圆没有天然起点，所以把春分点起的白羊当作起点（R2）。据此，春的三宫（白羊、金牛、双子）以湿为本，夏的三宫（巨蟹、狮子、处女）以热为本，秋的三宫（天秤、天蝎、射手）以干为本，冬的三宫（摩羯、水瓶、双鱼）以冷为本。这是「星座本性的第一层」。
2. **四季同时是年龄的象征阶段**：春像初生（柔嫩、湿），夏像盛年（热、力盛），秋像盛年已过（干、衰败将临），冬像老境、趋向消散（冷）（R3 及 R1 同章上下文）。年龄对应是**象征类比**，不是寿命预测；书里说的是季节与人生阶段的相应，不是给个人开寿数。
3. **四轴各有一层方位之质，不等于星座之质**：上升（东）主干、中天（南）最热、下降（西）主湿、下天（北）最冷（R4–R7）。这四者是**方位/角度**的性质；星座的季节性质是另一层。两层可以并看，但不能直接相加成一个“更湿/更热”的分数，也不能拿上升的“干”去改掉白羊的“湿”。R 中保留原译本拼写 “meridan”，这是原文的排印，不改字。
4. **四类星座是时间结构，不是命运等级**：巨蟹、摩羯是回至宫（夏至/冬至后的前三十度），白羊、天秤是二分宫（春分/秋分后的前三十度）（R8、R9）；紧跟在回至/二分宫之后的四个是固定宫（金牛、狮子、天蝎、水瓶），固定宫的性质是“季节质量更加确立”，原文明说并不是季节本身变强（R10）；双体宫（双子、处女、射手、双鱼）跟在固定宫之后，兼具固定与回至两类的性质，从首度到末度渐变（R11）。因此“固定=命运稳定”是误读。
5. **阴阳按昼夜交替**：六宫为阳性/昼、六宫为阴性/夜，自白羊起交替；白羊与天秤为阳性/昼，紧随其后的金牛、天蝎为阴性/夜，其余依次交替（R12）。书里同时记下了另一种排法：以命宫（上升）为第一阳性宫，或把黄道分成四个象限来分阴阳。遇到用户采用另一排法，按原文把两种排法并列注明分歧，不改写原文。
6. **只做性质说明**：本 skill 只回答“这个星座/这个轴的本性是什么、书里为什么这样说”；不把它升级成“你一定会怎样”。固定宫的“更稳固”、双体宫的“兼具两性”、冬宫的“老境”都是性质描述，不是对具体人命运、健康、寿命的判断。

## A1：来源应用 — 书里的做法

- **第一步取季节**：按星座在黄道上的位置落到春/夏/秋/冬，先写湿/热/干/冷（R1、R2）。配套表见工作纸。
- **第二步判分类**：回至＝巨蟹、摩羯；二分＝白羊、天秤；固定＝金牛、狮子、天蝎、水瓶；双体＝双子、处女、射手、双鱼（R8–R11）。说明固定宫“季节质量更确立”而非“命运更稳”。
- **第三步判阴阳**：默认从白羊起阳性、金牛起阴性，依次交替（R12）。用户若用「上升为第一阳性」或「按象限分阴阳」的另说，照 R12 后半章提到的分歧并列，不擅自把用户的盘按另一种排法重算。
- **第四步看四轴**：上升干、中天热、下降湿、下天冷（R4–R7）。若用户给的是**上升星座**（如上升白羊），要同时标注「上升点的方位之质＝干」与「白羊座的季节性质＝湿」是两层；不可合成一句“又干又湿”。
- **第五步年龄类比**：春＝初年、夏＝壮年、秋＝盛年已过、冬＝老境（R1、R3 与同章上下文）。只作象征阶段的说明，不往寿命、病况、婚姻、职业上推。
- **有具体出生信息时**：用 `tools/paipan.py` 取太阳、月亮、上升、中天的真实星座与度数，再按上面五步逐项读出；不排盘就不报具体人的星座配置。工具路径与命令见 E 第 2 步与工作纸。

## A2：典型触发场景

- “我 1995 年生，白羊座的本性到底是湿还是热？为什么书上说它属春？”
- “上升点和中天各带什么性质？为什么占星里总强调上升？”
- “固定宫是不是比双体宫更稳？书里原话怎么说？”
- “我上升射手、太阳天蝎（已排盘），按《四书》这两个星座各属什么季节性质、哪一类、阴阳是什么？”
- “双体宫为什么说兼具固定与回至的性质？”
- “冬天出生是不是对应老境？这只是象征还是能断寿命？”

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分题型、过闸门 | 用户原话、是否给出生信息 | 文本性质题/个人盘题；本 skill 是否适用 |
| 2 取真位（仅个人盘题） | 出生日期、时间、时区、经纬度 | paipan 输出：太阳/月亮/上升/中天星座与度数；精度标记 |
| 3 定季节与年龄层 | 目标星座（或排盘所得星座） | 湿/热/干/冷 + 季节/年龄类比 |
| 4 定分类与阴阳 | 目标星座在黄道的位置 | 回至/二分/固定/双体 + 阳性/阴性（含排法说明） |
| 5 叠四轴性质（如问角度） | 上升/中天/下降/下天 | 干/热/湿/冷；与星座之质分开标注 |
| 6 合成并收口 | 3–5 步结果、输出字段 | sign_nature / seasonal_quality / polarity_read + angular_quality / age_analogue / caveats |

1. **分题型并过适用闸门**　输入：用户原话、是否给出生信息 → 输出：文本性质题/个人盘题；本 skill 是否适用。先判用户是在问星座/四轴/季节的**文本性质**，还是要把它落到**自己的出生盘**？
   - 文本性质题：直接走第 3–5 步，不索要出生信息（“白羊座本性是什么”不需要生辰）。
   - 个人盘题：走第 2 步；缺出生日期/时间/地点时，只说明“要落到你的盘需要这些资料”，不猜星座、不报上升。
   - 🔴 **CHECKPOINT**：用户问的是行星性质/庙旺/相位/整盘命运 → 停止本 skill，按触发条件路由。
   - **如果个人盘取位失败 → 条件：用户没给出生信息却要求“看看我的上升/太阳”；处理：只答书里的性质通说，并列出需要补的出生日期、时间、地点；不虚构任何星座配置。**

2. **取真位（只对个人盘题执行）**　输入：出生日期、时间、时区、经纬度 → 输出：paipan 输出（太阳/月亮/上升/中天星座与度数；精度标记）。按 `docs/排盘与星历.md` 与 [references/ptolemy-sign-natures.md](references/ptolemy-sign-natures.md)，在包根运行：
   ```
   python tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "城市"
   ```
   从输出表读取：太阳、月亮、上升、中天的星座与度数。出生时间只到“辰时”这类两小时时段时，以时段中点排盘，并在输出里写「上升/中天未校正」；出生信息只到日时，不给上升/中天与宫位，只读行星的星座级性质。
   - 🔴 **CHECKPOINT**：没有真正运行 paipan、或输出里没有上升/中天 → 不写任何人的具体星座位置与度数；工具结果只作数据，不把表直接当结论。
   - **如果排盘运行失败 → 先按 `python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus` 安装并重跑（`pymeeus` 缺失或命令报错时）；仍失败则退回文本性质题，不报个人盘位。**

3. **定季节之质与年龄类比**　输入：目标星座（或排盘所得星座） → 输出：湿/热/干/冷 + 季节/年龄类比。把目标星座代入 R1、R2：白羊—双子＝春（湿）、巨蟹—处女＝夏（热）、天秤—射手＝秋（干）、摩羯—双鱼＝冬（冷）。需要年龄层时，按 R3 与同章上下文写春＝初年、夏＝壮年、秋＝盛年已过、冬＝老境；标「象征类比」。
   - 🛑 **CHECKPOINT**：用户用“冬＝老境/消散”追问寿命或病况 → 立即改述为象征阶段，不外推寿数或病况；涉及身体与危机时只做提醒与陪伴，专业问题交给医疗渠道。
   - **如果单季归类失败 → 条件：同一星座被两种季节说法撕扯，如读者把回至宫当“换季当天”；处理：以 R8–R11 的宫位定义为准：回至宫是至点后的前三十度，固定宫紧随其后，双体宫再随其后；按原文分段，不自行改季。**

4. **定分类与阴阳**　输入：目标星座在黄道的位置 → 输出：回至/二分/固定/双体 + 阳性/阴性（含排法说明）。按黄道序号查 [references/ptolemy-sign-natures.md](references/ptolemy-sign-natures.md) 给星座标「回至/二分/固定/双体」（R8–R11）；按 R12 自白羊起阳性/阴性交替，并写清“这是书里的默认排法”。若用户明确采用“上升为第一阳性宫”或“四象限分阴阳”的另说，照 R12 记载并列，不替用户选边。
   - 🔴 **CHECKPOINT**：用户把“阴性宫”等同于女性低劣、或把“阳性宫”当成命运优越 → 更正为昼夜交替的配对名称，不做价值高低判断。
   - **如果性质边界守卫失败 → 条件：用户要断“固定宫＝一定稳定/双体宫＝一定多变”；处理：回 R10/R11：固定只是季节质量更确立，双体只是兼具两类性质；改写成性质倾向，不给人生保证。**

5. **叠四轴性质（仅在问题涉及四轴时）**　输入：上升/中天/下降/下天 → 输出：干/热/湿/冷（与星座之质分开标注）。输出上升＝干、中天＝热、下降＝湿、下天＝冷（R4–R7）。若用户的盘已有上升/中天星座，分别写出「方位之质」与「星座季节之质」，明确两层不合算。
   - 🔴 **CHECKPOINT**：出现“上升白羊所以又干又湿、所以性格如何”的合成句 → 退回分层：先写四轴之质，再写星座之质，最后才说两层并看，不把性质相加当结论。
   - **如果个人盘取位失败 → 条件：用户只问“上升重要吗”而没有出生信息；处理：只答 R4 的四轴定义与章节来源，不评个人盘。**

6. **合成并填 output_schema**　输入：3–5 步结果、输出字段 → 输出：sign_nature / seasonal_quality / polarity_read + angular_quality / age_analogue / caveats。依次填 `sign_nature`（季节之质+分类+阴阳的合成）、`seasonal_quality`（春湿/夏热/秋干/冬冷）、`polarity_read`（阳/阴与排法说明）；如涉及四轴填 `angular_quality`，如涉及年龄填 `age_analogue`，`caveats` 写明“象征层、非命运/寿命/病况断言；若为个人盘则标记时间精度”。用「偏向/属于/书里这样说」措辞，不用「一定/必然/注定」。
   - 🔴 **CHECKPOINT**：输出前回看是否有具体人的健康、寿命、婚育、职业结论 → 有则删去并改为性质说明；用户追问现实决定时，说明这是象征参照，选择与责任在用户。
   - **如果范围守卫失败 → 条件：用户要求用本 skill 做整盘命运判断；处理：路由到 `ptolemy-nativity-framework` / `ptolemy-prescience-frame`，本 skill 只保留星座与四轴性质部分。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把星座性质当命运 | “你冬天出生所以晚年凄凉、寿不长” | 回 R3 与第 3 步：年龄只是象征阶段；改写成倾向，删除寿命/病况断言，必要时转安全兜底 |
| 缺出生信息硬定个人星座 | 用户没给生辰却报“你的上升是……” | 回第 1 步 CHECKPOINT：只答通说，列出所需出生信息；不虚构盘位 |
| 四轴之质与星座之质混算 | “上升干 + 白羊湿，所以又干又湿” | 回第 5 步：分层写四轴方位之质与星座季节之质，不合算 |
| 把固定宫读成命运稳定 | “固定宫所以一辈子不变” | 回 R10：只是季节性质更确立，不是人生保证 |
| 把双体宫读成必然多变 | “双体宫所以一定三心二意” | 回 R11：兼具两类性质、从首度到末度渐变；不作道德/命运评价 |
| 阴阳=性别价值 | “阴宫所以弱/差” | 回 R12：阳性/阴性是昼夜交替的配对，不是价值判断 |
| 忽略排法分歧 | 把用户按“上升第一阳”的盘强行套白羊起算 | 按 R12 后半段列两种排法，标分歧，不替用户选边 |
| 工具失败仍报位 | paipan 报错或没装 pymeeus，却写出上升/中天 | 回第 2 步：按镜像装库重跑；仍失败就退回文本题，只给通说 |
| 时间精度被抹平 | 只知“辰时”却报准确上升/中天 | 以时段中点排盘并标「未校正」；只知日期则不给上升/中天/宫位 |
| 越界到整盘或他 skill | 用星座性质断职业、婚姻、财运 | 按触发条件路由到对应 `ptolemy-*`，本 skill 只保留性质说明 |

**如果 X 失败 → Y**：
- **如果缺少出生信息或 `tools/paipan.py` 运行失败 → 退回文本性质题，只答 R1–R12 的星座与四轴通说并列缺项，不虚构个人盘位。**
- **如果用户偏题到行星性质、庙旺、相位或整盘命运 → 停在性质层，并路由至 `ptolemy-planet-natures` / `ptolemy-dignities` / `ptolemy-aspects` / `ptolemy-nativity-framework`。**
- **如果引文或译本细节核验未命中 → 以 `sources/tetrabiblos-ashmand.txt` 及 [references/ptolemy-sign-natures.md](references/ptolemy-sign-natures.md) 为准，未列细节标「译本未列」，不补造。**
- **如果用户借年龄类比追问寿命、病况或危机 → 立即停用占星解释，转安全兜底并指向专业医疗/危机援助渠道。**

**边界规则**：
1. 本 skill 只回答星座与四轴的性质、分类、季节/年龄类比；不判行星尊贵、相位、宫位主题、具体事件。
2. R 节全为 `sources/tetrabiblos-ashmand.txt` 的逐字英文；星体位置只来自 `tools/paipan.py` 的实际输出，不手填、不“心算成盘”。
3. 一切结论是象征层性质；不用“一定/必然/命中注定”。固定/双体/阴阳都不是人的价值高低。
4. 做个人盘题必须先有出生日期、时间、地点；时间精度不足时按 `docs/排盘与星历.md` 标注，不越过限制报宫位。
5. 与相邻 skill 分工：行星性质 `ptolemy-planet-natures`；庙旺/界 `ptolemy-dignities`；相位 `ptolemy-aspects`；整盘 `ptolemy-nativity-framework`；命运立场 `ptolemy-prescience-frame`。

**安全兜底**：涉及寿命、重病、危机、自伤他伤时，停用占星解释，只做陪伴与提醒，指向当地急救/心理援助等专业渠道；不给诊断、用药、寿数判断。涉及性别/价值贬低时，更正为象征分类，不做歧视性评价。

**自查清单**：
- [ ] 我分清了文本性质题与个人盘题；个人盘题确实运行了 `tools/paipan.py` 并取了真位
- [ ] 我给出季节之质（湿/热/干/冷）并说明依据 R1–R2
- [ ] 需要时我判了回至/二分/固定/双体，且没有说成命运稳定/多变
- [ ] 我判了阴阳并写明排法；遇另说时并列分歧
- [ ] 我把四轴方位之质与星座季节之质分开，没有直接相加
- [ ] 我没有做寿命、病况、婚育、职业断言，也没有用“注定/必然”

## 📖 练习手册

1. **四季表**：把十二星座按白羊—双鱼排成四组三宫，分别写春湿、夏热、秋干、冬冷；再标出每组里回至/二分/固定/双体的位置，回 R8–R11 核对。
2. **四轴核对**：不看原文默写上升干、中天热、下降湿、下天冷，再回 R4–R7 逐条核对；补写“这是方位之质，不是星座之质”一句。
3. **阴阳交替**：从白羊开始写出十二宫的阳性/阴性序列，并标出 R12 的另一种排法（上升为第一阳性/四象限）与分歧点。
4. **样例盘演练**：用 `tools/paipan.py` 排 `docs/排盘与星历.md` 的样例（1994-11-10 07:30，江西上饶），读出上升与中天星座；分别写出「上升点的方位之质」与「上升星座的季节性质」，检查自己没有把两层混算。此练习只核对取数流程，不对真实个人下判断。

## 🚫 反例黑名单

1. **用季节/年龄类比断寿命、断病**：“冬生主老，寿不长”——停止，改述为象征阶段。
2. **四轴之质 + 星座之质直接相加**：“上升干 + 白羊湿 = 又干又湿”——分层写，不合算。
3. **没有出生信息也硬定个人星座/上升**：虚构盘位——只答通说，列缺项。
4. **把固定宫说成命定稳定、双体宫说成必然善变**——回 R10/R11 的性质定义。
5. **把阴宫/阳宫当成性别或人格高低**——回 R12 的昼夜交替说明。
6. **把 `tools/paipan.py` 的输出表直接当命判断语**——工具只给星座/度数/宫位/相位数据，判读按本 skill 的性质层级走。
7. **把某一种阴阳排法当唯一正统**——按 R12 并列分歧，不擅自改写。

## 灰色地带

- **两种阴阳排法**：R12 明列“自白羊交替”为正说，又记下“以命宫为第一阳性”“按四象限分阴阳”的另说。用户若拿后一种排法来问，照原文并列、注明分歧；不替原书调停，也不把两种混算。
- **双体宫的渐变**：R11 说双体宫兼具固定与回至两类性质，“from their first to their last degrees”。读具体度数时可以说明它更靠近哪一端，但不要把“前段/后段”说成新增的固定规则（书里没有给出逐度算法）。
- **四轴之质与星座之质的并用**：用户若问“上升点落白羊怎么读”，给出两层各自的性质并说明层次；不合成一个“综合分数”，也不发明权重。
- **出生时间只到时段**：按 `docs/排盘与星历.md` 用时段中点排盘，上升/中天标「未校正」；如果用户据此追问性格定论，只给“若上升在此星座则性质如何”的条件式，不给个人定论。
- **书里的“男性/女性”用词**：R12 是古代文本的昼夜/主动被动配对；翻译成“阳性/阴性（昼/夜）”并说明历史语境，不用作现实性别评价。
