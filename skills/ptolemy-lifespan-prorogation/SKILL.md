---
name: ptolemy-lifespan-prorogation
description: 托勒密"放出"（prorogation）体系的讲解。当用户提供出生信息、想了解托勒密如何论述"生命的延续"、或问"古典占星里的 prorogator、prorogatory places、anæretic、福点怎么算"时使用。按《Tetrabiblos》第三卷第十一至第十五章，复述它把放出宫位、放出者的选举、福点与两种放出模式拼成的一套计时法。需要出生信息才能做盘面结构核对；文本问句可只复述规则。本 skill 只作古代文本与算法结构的讲解，绝不对任何真实个体作寿命、死亡或死亡时间断言。
input_schema:
  required: [birth_datetime, birth_place, chart_positions]
  optional: [sect_day_night, prorogator_candidate, part_of_fortune, doctrinal_only]
output_schema:
  primary: {prorogatory_places_note: string, prorogator_election: string, prorogation_modes: string}
  secondary: [part_of_fortune_note, example_walkthrough, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 放出（prorogation）：托勒密如何论述“生命的延续”

**主来源**：《Tetrabiblos》Book III, Ch. XI “The Duration of Life”、Ch. XII “The Prorogatory Places”、Ch. XIII “The Number of Prorogators, and also the Part of Fortune”、Ch. XIV “Number of the Modes of Prorogation”、Ch. XV “Exemplification”（Ashmand 英译本，`sources/tetrabiblos-ashmand.txt` L5380–L6050）｜**证据等级**：firsthand（R 节逐字回书核）。

**配套速查**：[references/ptolemy-lifespan-prorogation.md](references/ptolemy-lifespan-prorogation.md)（来源地图、放出结构核对表、福点/算例复核单）。

> **安全定位（先读）**：这是一套古代文本的计时学说。书里的“死亡很可能发生”等句子是原文断言，不是可验证结论。本 skill **只做文本与算法结构讲解，绝不对任何真实的人作寿命、死亡或死亡时间断言**；也不把 anæretic 一类术语用在真人身上。若用户为此焦虑，先做现实支持。

## 触发条件

**输入门槛**：
- **文本题**（问 prorogatory places 有哪些、prorogator 怎么选、福点公式、anæretic 是什么、第十五章算例怎么走）：无需出生信息。
- **结构盘题**（有出生信息，想把自己盘里符合哪些“放出宫位 / 候选者”按书列出来）：要出生日期、当地时间、时区、地点；只列可核字段，**不算个人寿数或死亡时间**。
- **预测题**（问“我能活多久 / 哪年会走 / 这盘是不是死在某年”）：不进入该运算；只解释为什么这属于古代文本、不可当结论，并转向现实支持。

**应该触发**：
- 用户问“prorogator（放出者）是什么、怎么选”。
- 用户问“prorogatory places 有哪些宫位、为什么中天最有力”。
- 用户问“福点（part of fortune）怎么算、为什么叫月亮的上升”。
- 用户问“放出、时距（horary times）、anæretic 是什么意思”，或读第三卷第十一至十五章卡住。
- 用户提供出生信息，想按书里的条件核对自己盘中“哪些位置是放出宫位、四个候选者谁在放出宫位”。
- 用户问“第十五章 46 / 58 / 70 是怎么算的”，想做算法结构复核。

**不应触发**：
- 用户要“算我能活多久 / 什么时候死 / 会不会早逝” → 不进入该运算；给文本结构说明与现实支持。
- 用户要命主身体疾病 → `ptolemy-body-and-disease`（现实就医优先）。
- 用户要性情、心智疾病 → `ptolemy-mind-quality-and-disorder`。
- 用户要父母、兄弟姐妹 → `ptolemy-kin-significations`（那里也不作寿数预测）。
- 用户要本命总纲 → `ptolemy-nativity-framework`。
- 用户只要泛泛的“星盘能预测死亡吗”科普 → 可直接用安全句加文本边界回答，不必启动整套计算。

## R：原文锚点

1. “Of all events whatsoever, which take place after birth, the most essential is the continuance of life: and as it is, of course, useless to consider, in cases wherein the life of a child does not extend to the period of one year, what other events contingent on its birth might otherwise have subsequently happened, the inquiry into the duration of life consequently takes precedence of all other questions, as to the events subsequent to the birth.” — Book III, Ch. XI “The Duration of Life” (`sources/tetrabiblos-ashmand.txt` L5384~L5390).
2. “the influence of the prorogatory places, as well as of the rulers of those places” — Book III, Ch. XI (L5396~L5397).
3. “Firstly, those places, only, are to be deemed prorogatory, to which the future assumption of the dominion of prorogation exclusively belongs.” — Book III, Ch. XII “The Prorogatory Places” (L5409~L5410).
4. “Secondly, among these places, the degrees which constitute the mid-heaven are entitled to preference, as being of a more potent and paramount influence: the degrees in the ascendant are next in virtue; then the degrees in the eleventh house succedent to the mid-heaven; then those in the angle of the west; and, lastly, those in the ninth house, which precedes the mid-heaven.” — Book III, Ch. XII (L5419~L5424).
5. “No degrees under the earth are, in any manner, eligible to the dominion now in question; except such only as enter into light actually above the succedent, or, in other words, with the ascendant.” — Book III, Ch. XII (L5426~L5428).
6. “After due attention has been given to the instructions in the preceding chapter, the Sun, the Moon, the Ascendant, and the part of Fortune, are to be considered as the four principally liable to be elected to the office of prorogator; and their positions, together with those of such planets as rule in the places of their positions, are to be observed.” — Book III, Ch. XIII “The Number of Prorogators, and also the Part of Fortune” (L5445~L5449).
7. “The part of Fortune is ascertained by computing the number of degrees between the Sun and the Moon; and it is placed at an equal number of degrees distant from the ascendant, in the order of the signs.” — Book III, Ch. XIII (L5451~L5453).
8. “Among the candidates for prorogation, as before-mentioned, by day the Sun is to be preferred, provided he be situated in a prorogatory place; and, if not, the Moon; but if the Moon, also, should not be so situated, then that planet is to be elected which may have most claims to dominion, in reference to the Sun, the antecedent new Moon, and the ascendant; that is to say, when such planet may be found to have dominion over any one of the places where these are situated, by at least three prorogatives, if not more; the whole number being five. If, however, no planet should be found so circumstanced, the Ascendant is then to be taken.” — Book III, Ch. XIII (L5509~L5518).
9. “By night, the Moon is to be elected as prorogator, provided, in like manner, she should be in some prorogatory place; and if she be not, the Sun: if he also be not in any prorogatory place, then that planet which may have most rights of dominion in reference to the Moon,[145] and the antecedent full Moon and the part of Fortune. But, if there be no planet claiming dominion in the mode prescribed, the Ascendant must be taken, in case a new Moon had last preceded the birth; but, if a full Moon, the part of Fortune.” — Book III, Ch. XIII (L5520~L5527).
10. “When the prorogator has been determined as above directed, it is also necessary to take into consideration the two modes of prorogation; one into succeeding signs, under the projection of rays, as it is called; and, when the prorogator may be in an oriental place, that is to say, in any place between the mid-heaven and the ascendant, this mode only is to be used. The other mode extends into signs preceding the prorogator, according to what is called horary proportion[147]; and, in cases when the prorogator may be situated in any place receding from the mid-heaven, or, in other words, between the mid-heaven and the angle of the west, both modes of prorogation are to be adopted.” — Book III, Ch. XIV “Number of the Modes of Prorogation” (L5553~L5562).
11. “In this manner the benefics increase the prorogation, but the malefics diminish it; and Mercury assists the influence of either party with which he may be configurated. The amount of the increase or diminution is indicated by the degree, in which each star, so operating, is exactly situated; for the number of years will depend upon, and correspond with, the horary times[149] proper to each degree; and if the birth be by day, care must be taken to calculate the diurnal horary times; if by night, the nocturnal.” — Book III, Ch. XIV (L5579~L5586).
12. “because, should the places of both the significators be afflicted, and should the transit of the stars, at the then existing ingress, operate injuriously on the chief ruling places, it is then altogether probable that death will ensue” — Book III, Ch. XV “Exemplification” (L6019~L6021).

## I：核心解释

1. **这套学说在书里的位置**：原文把“出生后生命的延续”列为出生后诸事之首；若孩子活不过一岁，谈后续事件无意义，所以寿命问题排在所有出生后问题之前（R1）。这是古书自己的排序，不构成对现代人的寿命预测。
2. **三个构件**：原文把整套操作归给放出宫位、这些宫位的主星、以及 anæretic（源于希腊语，意为 fatal / destructive）宫位或星（R2；Ch. XI, L5392–L5403）。这里的“fatal”是术语定义，不是对真人的判断。
3. **哪些宫位算放出宫位**：原文说“只有未来承担放出主宰权的位置才算”（R3），随后列为：①上升星座，从地平线上 5° 到地平线下 25°；②与上升成右六分的 30°，即第十一宫（Good Dæmon）；③与上升成右四分、位于地上的中天 30°；④与上升成右三分的第九宫（God）；⑤与上升对冲的西方角宫。地下度数不合格，第十二宫（Evil Dæmon）因与上升不相连、又是退落宫而不合格（Ch. XII, L5409–L5437）。
4. **优先级**：中天 > 上升 > 第十一宫 > 西方角宫 > 第九宫（R4）。但优先级只是在合格放出宫位中比较；先要过“是否属于放出宫位”这一关。
5. **四个主要候选**：太阳、月亮、上升、福点，以及它们所在宫位的主星（R6）。**选法分昼夜**：
   - 昼：太阳在放出宫位 → 取太阳；否则月亮；否则取对太阳、前次新月、上升最有主权且至少占三项（共五项）的行星；再没有 → 取上升（R8）。
   - 夜：月亮在放出宫位 → 取月亮；否则太阳；否则取对月亮、前次满月、福点最有主权的行星；再没有 → 若前次新月则取上升，若前次满月则取福点（R9）。
   - 若多个候选同在放出宫位：位置更重者优先；若主星位置更强且对两个光体都有主权，则主星可优先于光体（Ch. XIII, L5529–L5535）。
6. **福点的算法**：按正文，先算日月的度数差，再从上升起沿星座顺序放置同数度数；使月亮对福点的关系等于太阳对上升的关系，所以称它“月亮的上升 / lunar horoscope”（R7；Ch. XIII, L5451–L5457）。本 skill 的复算表采用正文口径 `POF = (Asc + Moon − Sun) mod 360`；Ashmand 注 144 与注中 Cooper/Placidus 的昼夜异文另列，不混成一套。
7. **两种放出模式**：①顺星座、按“光线投射（projection of rays）”；若放出者位于东方，即中天与上升之间，只用这一种。②逆星座、按“时距比例（horary proportion）”；若放出者位于中天以西，即中天与西方角宫之间，两种并用（R10；Ch. XIV, L5553–L5562）。
8. **anæretic 度数**：逆放时，严格 anæretic 的只有西方地平线之度，因为它遮住“生命之主”；其他相遇的星只增减放出量。顺放时，土星与火星的位置被视为 anæretic（身体相遇、四分、对冲，有时六分）；原文还列了某些四分、六分、三分度与“月亮为放出者时的太阳位置”，并给出吉星界、吉星光线（木星 12°、金星 8° 内）等阻断条件（Ch. XIV, L5569–L5641）。本 skill 只梳理这些条件，不据此预测任何人的危机。
9. **增减与年数**：吉星增加放出量、凶星减少；水星随其配置帮任一方；增减量按该星所在度数与“时距（horary times）”折算，昼生用日时、夜生用夜时（R11；Ch. XIV, L5579–L5590）。原文说年数不可总是直接取各度数的上升时刻，而要算“后面的地点经过多少赤道时（equatorial times）到达前面地点在出生时所占据的位置”，每个赤道度记作一个太阳年；在上升、中天、西方角宫各有不同算法，中间位置按半圆与时距比例处理（Ch. XIV, L5687–L5816）。
10. **第十五章算例**：白羊初度 → 双子初度，纬度取最长日 14 小时（约北纬 30°22′）。白羊在上升得 46，在中天得 58，在西方得 70；再加一个中天以西 3 时距的中间位置得 64（原文见 Book III, Ch. XV, L5822–L5966；R 节未单列此句，引用时直接标章节行号）。这是历史上的一套几何算例，不是对任何人的预测。
11. **“死亡很可能发生”是原文条件句**：原文说若两个 significator 的位置都受克，且当时入宫的行星又危害主要宫位，则“死亡很可能发生”；若一处有利，则危机重大；若两处皆有利，则只是虚弱、短暂疾病或小伤（R12；Ch. XV, L6019–L6026）。这属于古代文本的断言，**不是可验证结论，本 skill 不据此预测任何人的死亡或死亡时间**。
12. **工具能做什么、不可做什么**：`tools/paipan.py` 给七政黄经/星座、上升/中天、整宫位、日月角距与 6° 内相位；不输出福点、精确放出宫位的 5° / 25° 边界、尊严评分、前次新月/满月、时距、赤道时、anæretic 阻断等。本 skill 用工具核对“有数据的部分”，其余必须标 `[工具未给/待核]`，不补猜，更不可把一张现代盘直接换算成寿数。

## A1：来源应用

- **只做结构核对**：为用户盘列“可作为候选的放出宫位”时，要区分“整宫位置可核”与“精确度数窗（地平线上 5° / 下 25°）待核”。先看上升、中天、整宫 11 / 9 / 7 宫；能核的标“整宫候选”，不可核的标 `[精确边界待核]`。
- **选举表**：列四个候选（太阳、月亮、上升、福点）与它们所在宫位的主星，再写“本盘昼/夜是否已知、前次新月/满月是否已知、五项主权评分是否已知”。缺任何关键项，`prorogator_election` 只写到“候选与待核”，不宣布唯一放出者。工具不输出福点时，用公式手算并注明“手算 / 异文”。
- **福点算例**：取真实上升、太阳、月亮黄经，按 `(Asc + Moon − Sun) mod 360` 算；保留原始黄经与结果，标出采用正文口径、是否与工具一致（工具不输出属正常）。若改用注 144 的异文，另开一行，不覆盖正文值。
- **模式核对**：需要知道放出者相对中天/上升/西方角宫的实际位置；工具摘要未直接给“放出者在东 / 西”，可在有可靠宫位数据时补核，缺则标 `[模式待核]`。
- **学时距与赤道时**：可以读原文步骤、用手工算例复核 46 / 58 / 70 / 64；对真实用户只解释算法结构，不输出“多少岁对应某年”的个人结论。
- **算例复核**：白羊在上升：白羊到中天 6 时距 × 双子初度时距 17 = 102；双子初度到中天 148，差 46。在中天：双子初度到中天 58。在西方：6 × 17 = 102；原位距中天 32，差 70。中间位置：3 × 17 = 51，加上原距 13 得 64。这里是文本算例的算术核对，不是现代星历复现。
- **任何个人年份/年龄结论都不输出**：`example_walkthrough` 只放第十五章历史算例或抽象几何；`cautions` 固定写“不作寿命、死亡或死亡时间断言；古代文本、非可验证结论”。

## A2：典型触发场景

- 用户读第三卷，遇到 prorogator、prorogatory places、anæretic、horary times，想弄清定义、边界与相互关系。
- 用户问“为什么福点叫月亮的上升、公式为什么这样写”，希望对照原文与算例。
- 用户问“第十五章 46、58、70、64 怎么算”，想复核古代计时法的结构。
- 用户给了出生信息，问“按书里我盘里哪些宫位算放出宫位、四个候选谁合格”，明确只做结构核对。
- 用户问“古典占星里的死亡率 / 放出法准不准”，或读到“death will ensue”来核对原意 —— 需要安全边界与原句上下文。
- 用户因读到这类内容而焦虑，担心自己或家人“被算出死期” —— 先现实支持，占星解释退后。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分题与安全闸 | 用户原话、是否要求个人寿命/死亡时间 | `文本题` / `结构盘题` / `预测题（转支持）` + 安全声明 |
| 2 取真实盘（仅结构盘题） | 出生日期、当地时间、时区、经纬度 | `paipan.py` 真实表或 `[缺盘]` + 字段可信度 |
| 3 列放出宫位与优先级 | 上升、中天、整宫 11/9/7、精确边界数据 | 放出宫位清单（候选/待核）+ 优先级 + 排除项 |
| 4 选候选与算福点 | 日月、上升、福点、昼夜、前次朔望、宫主 | 太阳/月亮/上升/福点候选表；昼/夜两条路径；POF 手算 |
| 5 模式与 anæretic 结构 | 放出者方位、土星/火星、吉星、时距数据 | `prorogation_modes` 的结构说明与缺项；不输出个人年份 |
| 6 合成与安全收口 | 以上结果、R 锚点、第十五章算例 | 三项主输出 + `part_of_fortune_note` + `example_walkthrough` + `cautions` |

1. **分题与安全闸**　输入：用户原话、是否要求个人寿命/死亡时间 → 输出：`文本题` / `结构盘题` / `预测题（转支持）` + 安全声明。复述用户的具体问题，分为 `文本题`、`结构盘题`、`预测题`。开口先写：“这是《Tetrabiblos》第三卷的古代计时学说，书中的死亡句是原文断言、不是可验证结论；本 skill 不作任何个人寿命、死亡或死亡时间断言。” 对预测题只给文本结构、原句上下文与现实支持，不进入盘面运算。
   🛑 **CHECKPOINT**：若用户问“我能活多久 / 哪年会死 / 用我的盘算一下” → 不取数、不排结构，只解释文本边界并关心其现实担忧；必要时提供心理支持信息。
   **如果用户处于焦虑或有亲人离世的处境** → 占星内容退后，先陪伴与现实支持；不输出放出法细节来“满足好奇”。

2. **取真实盘（仅结构盘题）**　输入：出生日期、当地时间、时区、经纬度 → 输出：`paipan.py` 真实表或 `[缺盘]` + 字段可信度。有出生数据时，按 [references/ptolemy-lifespan-prorogation.md](references/ptolemy-lifespan-prorogation.md) 在包根运行（Windows 控制台加 `-X utf8`）：
   ```bash
   python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "出生地"
   ```
   只抄真实输出的上升、中天、七政黄经/星座、整宫位、日月角距、6° 内相位、东西出。只知“辰时”等时段 → 用中点排，但上升/中天/宫位标“未校正”；只知日期 → 不报上升/中天/宫位，也不进入精确放出宫位核验。
   🔴 **CHECKPOINT**：若工具失败、缺时刻或经纬度 → 只做文本题；不报任何盘面放置或候选结论。
   **如果工具不输出福点、精确放出宫位边界、尊严五分、前次朔望、时距** → 相应字段标 `[工具未给/待核]`；不凭行星星座或记忆补齐。

3. **列放出宫位与优先级**　输入：上升、中天、整宫 11/9/7、精确边界数据 → 输出：放出宫位清单（候选/待核）+ 优先级 + 排除项。用盘面写：上升星座及度数、中天、整宫第 11 / 9 / 7 宫、太阳/月亮/福点（若有）各自所在；再列书中五类：上升（5° above to 25° below）、第 11 宫（右六分）、中天（右四分）、第 9 宫（右三分）、西方角宫。把“整宫候选可核”与“精确度数窗待核”分列；将“地下度数 / 第 12 宫”标为原书排除。最后写优先级：中天 > 上升 > 第 11 > 西方 > 第 9（R3–R5）。
   🔴 **CHECKPOINT**：若未能确定上升的精确度数（例如只知时段） → 所有依赖 5° / 25° 边界的资格判断标“未校正”；只可列整宫候选，不宣布谁是合格放出宫位。
   **如果福点尚未算出或前次朔望不明** → 不进入“四个候选完整表”的最终选择；先把能核的太阳/月亮/上升候选列出，其余标 `[待核]`。

4. **选候选与算福点**　输入：日月、上升、福点、昼夜、前次朔望、宫主 → 输出：太阳/月亮/上升/福点候选表；昼/夜两条路径；POF 手算。先标昼/夜来源（出生时刻与可靠昼夜判断，判不出标 `[昼夜未定]`，两条路径并列）。再列四候选与宫主（R6）：太阳、月亮、上升、福点（若可算），以及各自是否在放出宫位。按 R8 / R9 写昼、夜选举路径与所需但缺的字段（前次新月/满月、五项主权、宫主位置）。福点按正文手算（R7）：`POF = (asc + moon − sun) mod 360`，给出三个原始黄经、算式与结果；Ashmand 注 144 的异文另立一行。`prorogator_election` 只写“按现有数据，候选为……；唯一放出者待核……”，不硬选。
   🔴 **CHECKPOINT**：若唯一候选/宫主仍未能确定 → 明确写“数据不足，不选唯一放出者”；不把太阳/月亮强行当默认。
   **如果用户要求“用这个放出者算我哪年出事”** → 回到第 1 步安全闸；只保留结构说明，不输出年份、年龄或事件结论。

5. **模式与 anæretic 结构**　输入：放出者方位、土星/火星、吉星、时距数据 → 输出：`prorogation_modes` 的结构说明与缺项（不输出个人年份）。若有足够位置数据，按 R10 写放出者方位与模式：在中天—上升之间（东）→ 仅顺放、光线投射；在中天—西方角宫之间（西）→ 顺放与逆放（时距比例）并用；方位判不出就标 `[待核]`。再按 Ch. XIV 写 anæretic 的结构条件：逆放西方地平线之度；顺放土星/火星位置（身体、四分、对冲，有时六分）与某些度数；吉星增、凶星减，水星随配置；时距昼用日时、夜用夜时；年数按赤道时换算（R11；Ch. XIV, L5569~L5816）。不把这些套成个人“危机年”。
   🛑 **CHECKPOINT**：若用户把 anæretic 读成“某年必出事” → 改回术语说明；如涉及身体担忧，直接引导现实就医与生活安全，不作医疗判断或占星预警。
   **如果缺时距、赤道时或精确方位** → 只讲算法结构，不代入真实生日算个人年数；标 `[计算数据未给]`。

6. **合成与安全收口**　输入：以上结果、R 锚点、第十五章算例 → 输出：三项主输出 + `part_of_fortune_note` + `example_walkthrough` + `cautions`。按 schema 回填 `prorogatory_places_note`、`prorogator_election`、`prorogation_modes`、`part_of_fortune_note`、`example_walkthrough`、`cautions`。`example_walkthrough` 放第十五章 46 / 58 / 70 / 64 的几何算例（若问题需要，R12 仅作原文边界说明）；不填入用户年龄。`cautions` 固定含：古代文本、非可验证结论、不作个人寿命/死亡/死亡时间断言、anæretic 不用于真人、缺项说明。若用户因此焦虑，给现实支持与一个可做动作（如把担心告诉可信任的人、预约医生或心理专业帮助）。
   🛑 **CHECKPOINT**：若成稿出现“你会活到 N 岁 / 某年危险 / 你的放出年数是 N” → 删除并改回结构说明；若用户情绪被牵动，停止算法细节，优先支持。
   **如果出现自伤、自杀念头或刚经历亲人离世** → 放下占星，只做陪伴与现实支持；中国大陆心理援助 12356，紧急 120 / 110。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 具体表现 | 处理（回到哪一步） |
|---|---|---|
| 把文本读成死亡通知 | 用盘算“哪年会死”、给个人年数 | 回第 1、6 步；只作古代文本/算法结构，绝不作个人寿数断言 |
| 把 anæretic 当健康预警 | 因盘上术语担心某年生病或出门 | 回第 5 步；术语只作历史分类；身体担忧转就医 |
| 把“可治/不可治”或“死亡很可能”当结论 | 用 R12 的句子判断真人 | 只说明这是原文条件句、非可验证；不落到人 |
| 把福点当吉凶判词 | “福点好所以命好 / 寿长” | 回第 4 步；它是计时基准点，不是命运判决 |
| 把第十五章算例套真人 | 把 46/58/70/64 当某人的寿数 | 回第 6 步；只作历史几何算例 |
| 工具缺字段硬算 | 用现代盘直接补时距、赤道时、尊严五分 | 回第 2、3、5 步；标 `[工具未给/待核]`，只讲结构 |
| 把异文混成一套 | 正文口径与注 144 的昼夜变体混用 | 回第 4 步；正文值一行、异文另列 |
| 缺盘或只知时段仍选唯一放出者 | 凭上升整宫或日期猜精确放出宫位 | 回第 2、3 步；只列候选/标未校正 |
| 把古代体系说成注定 | “盘上写好了你活不过某岁” | 回第 6 步；非可验证、非命定；必要时转支持 |

**如果 X 失败 → Y（全局回退）**
- **如果用户要求个人寿命/死亡时间 → 只讲文本结构与安全边界，转向现实支持；不取数、不运算。**
- **如果是术语/章节题 → 不索盘；直接引 R1–R12 与章节行号回答，附“古代文本、非可验证”。**
- **如果缺出生时间/经纬度或工具失败 → 只做文本题；不报上升/中天/宫位/候选。**
- **如果缺福点、前次朔望、尊严五分、时距或精确方位 → 只写已核字段；`prorogator_election` / `prorogation_modes` 标 `[待核]`。**
- **如果只知时段 → 上升/中天/精确边界标“未校正”；只列整宫候选，不选唯一放出者。**
- **如果用户焦虑或出现危机 → 停止细节，优先陪伴与现实支持（中国大陆 12356；紧急 120 / 110）。**

**边界规则**
1. **最硬边界**：本 skill 只讲《Tetrabiblos》第三卷第十一至十五章的古代计时学说。书中“死亡很可能发生”等是原文断言，属古代文本记录；本 skill 绝不对任何真实个体作寿命、死亡或死亡时间断言，不把 anæretic 一类术语用于真人，也不把第十五章算例套到真人。
2. **医疗边界**：不作医疗诊断、用药或治疗方案；用户把文本当身体/生命预警时，直接引导现实就医；不替代专业意见。
3. **非命定**：这套方法只展示“古代文本如何组织生命延续的推演”，不是对个人寿命的判决。
4. **需要真实数据**：结构盘题必须有出生日期/时间/地点并用 `tools/paipan.py`；工具未给字段标 `[工具未给/待核]`；也不以现代星历结果冒充原书数字。
5. **文本与预测分开**：术语、章节、算例可详细讲；个人寿数、死亡时间、危机年份不进入输出。
6. **危机优先**：自伤、自杀念头、亲人离世后的强烈痛苦 → 放下占星，优先现实心理支持（中国大陆 12356；紧急 120 / 110）。

**用户自查清单**
- [ ] 我开口先写了“古代文本、非可验证、不作个人寿命/死亡断言”？
- [ ] 我分清了文本题、结构盘题与预测题，没有对预测题取数运算？
- [ ] 我列放出宫位时区分了整宫候选与精确度数窗待核？
- [ ] 我按昼夜两条路径列候选，缺前次朔望/五分/福点时没有硬选唯一放出者？
- [ ] 福点按正文口径手算，并把注 144 异文分开？
- [ ] 我没有对任何人输出寿数、死亡时间或“危机年”？
- [ ] 涉及身体担忧或危机时，我把现实支持放在占星之前？

## 📖 练习手册

1. **术语卡片**：为 prorogatory places、prorogator、anæretic、horary times、equatorial times、part of fortune 各写一张卡，正面中文释义、背面 R 编号与原文行号；在卡片顶端统一写“古代文本术语，不用于个人预测”。
2. **结构复算**：按第十五章说明 46 / 58 / 70 / 64 的算术来源，列出 6 × 17 = 102、148 − 102 = 46、58、32 → 70、13 + 3 × 17 = 64 的步骤；标注“历史算例，非真人预测”。
3. **福点双口径**：用 `docs/排盘与星历.md` 的示例盘（Asc 240.0695°、Sun 227.3390°、Moon 313.8985°）按正文公式算一次，再把注 144 的异文另开一行；比较两行，说明为什么不混用。
4. **放出宫位清单**：只依据 `tools/paipan.py` 的示例盘输出，列整宫 1 / 11 / 10 / 9 / 7 候选与精确边界待核项；第 12 宫标排除理由；不选唯一放出者。
5. **边界问答**：写一段回答“用我的盘算一下我能活多久”，须包含：共情、文本性质、不作个人断言的边界、一个现实支持方向；不输出盘面配置。

## 🚫 反例与黑名单

1. **“你的放出年数是 46，所以 46 岁有大坎。”** → 把历史算例/结构当个人寿数；绝不作真人预测。
2. **“你的福点好，所以寿命长。”** → 福点是计时基准点，不是吉凶或寿数判词。
3. **“R12 说死亡很可能发生，你的盘正好符合。”** → 用古代条件句给真人下死亡判断；安全线禁止。
4. **“用中午时间补上升，再列放出宫位。”** → 用假时刻补盘；缺时刻只做文本题或标未校正。
5. **“你前次是新月，所以直接取上升，不用再核。”** → 漏掉昼/夜次序、候选与主权数据；缺项必须标 `[待核]`。
6. **“anæretic 度在你星座，身体要出事了。”** → 把术语当健康预警；现实就医优先，不作占星预警。
7. **“正文和注 144 哪个方便用哪个。”** → 混用异文，破坏可复核性；两套分列。
8. **“第十五章 46/58/70 正好是你的年龄，所以就是你。”** → 把历史算例套真人；只作几何演算。
9. **“用户说不想活，先算算死亡章看看。”** → 危机时停止占星，立即转现实支持。

## 灰色地带

- **用户是占星研究者**：可完整复述章节条件、原句与算例；每一段都标“古代文本的断言、非可验证”，不因为“研究”就替它背书或提供真人验证。
- **用户带焦虑来问，尤其是亲人刚离世**：优先处理焦虑与哀伤，占星内容退后；先问其真正担心的事，给现实支持与陪伴。
- **用户问“古典说的死期准不准”**：说明这是不可验证的古代结论，本 skill 不背书，也不给真人验证路径。
- **用户想把放出法与体检/寿命研究对照**：说明两者是不同框架；不用星盘解释或预测体检结果，也不以现代医学数据反推“古代算法准确”。
- **用户只给出生日期、只想看“盘面结构”**：不报上升/中天/宫位；可讲福点公式与结构，但不可给出任何依赖精确时刻的放出宫位结论。
- **用户要把第十五章算例改成现代城市实测**：可以用 `tools/paipan.py` 取真实赤经/时距来验证算法结构，但输出只作数学核对，不把它命名为某人的寿数。

**关联 skill**：`ptolemy-body-and-disease`（身体，现实就医）、`ptolemy-mind-quality-and-disorder`（心智，安全边界）、`ptolemy-kin-significations`（亲属，不推寿数）、`ptolemy-nativity-framework`（本命总纲）。
