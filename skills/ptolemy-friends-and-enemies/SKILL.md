---
name: ptolemy-friends-and-enemies
description: 朋友与敌人的星盘推演。当用户给出出生信息、问"我和某人合不合""为什么总跟某个人合不来""谁会是我的贵人 / 小人"时使用。合看双方盘里的日、月、上升、福点四处，判长久的朋友或敌人，并看哪些星造就哪一种交情；纯文本问这一章怎么判时也回答（不必排盘）。只在象征层做倾向性推演，不替用户给真实的人贴标签、不替用户做断交 / 交友的决定。
input_schema:
  required: [birth_data, relationship_question]
  optional: [other_birth_data, relationship_context, time_of_contact]
output_schema:
  primary: {sympathy_or_enmity: string, friendship_kind: string, tendency_summary: string}
  secondary: [four_places_note, causal_planet, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 朋友与敌人：从双方盘的"四处"看合得来或合不来

**来源**：`sources/tetrabiblos-ashmand.txt`（Ptolemy, *Tetrabiblos*, trans. J. M. Ashmand）BOOK THE FOURTH, Ch. VII（FRIENDS AND ENEMIES）；福点算法引自 BOOK THE THIRD, Ch. XIII｜证据等级：firsthand（R 节英文直引，已归一化回书核；R12 出自第三卷福点公式）｜配套计算单：[references/ptolemy-friends-and-enemies.md](references/ptolemy-friends-and-enemies.md)

## 回答契约

1. **先问清要判哪一层**：纯文本/方法题（不问个人）→ 直接按 R 与表回答，不必排盘；单人盘 → 只做单人倾向（自身盘里的关系模式），**不做"两人合不合"的结论**；双人盘 → 走四场合看。
2. **只作象征层倾向**：用"从这张盘看更像……（倾向）"的措辞，不对任何真实的人下"他就是你的敌人/小人"的鉴定。
3. **不替用户做关系决定**：不断交、不交友、不合不合作，选择权在人；只给盘面倾向与可核对的依据。
4. **每个判读可复核**：写清用了哪两盘的日/月/上升/福点、各是什么星座度数、用的是哪条规则（R 编号）。
5. **数据不编**：两盘数字来自 `tools/paipan.py` 的实际回显（福点按 R12 公式由回显数字计算）；没有数据就只讲方法。

## 触发条件

**应该触发**：
- 给了（双方）出生信息，问"我和他合不合""能不能长久""这段交情是什么性质"
- 问"为什么我总跟某一类人处不来"（单人盘的关系模式）
- 问"谁是我的贵人 / 谁会拖我后腿"（作象征层参照）
- 在梳理某段关系反复起落的模式，想用书里的四处/过运规则看
- 纯文本问"《四书》第四卷朋友与敌人这一章怎么判"

**不应触发**：
- 用户要一个"该不该跟他断交 / 该不该交这个朋友 / 该不该合作"的决定 → 只推倾向，不替用户做决定（触发后也守这条边界）
- 问的是**恋人 / 婚姻**盘 → `ptolemy-marriage`
- 问的是**同事 / 下属 / 仆人**这层 → 本 skill 只按 Ch. VII 末尾的"servants"段作象征层参照，不把它当人事评估
- 没有出生信息也没有任何盘面数据的纯个人问题（"他是不是坏人"）→ 不激活
- 问健康 / 寿命 / 法律 / 财务安排 → 对应边界与专业渠道

## R：原文锚点

以下 12 条均摘自 `sources/tetrabiblos-ashmand.txt`，已按"去标点、只留拉丁字母数字、转小写"归一化后逐字回检。R1–R11 出自 Book IV, Ch. VII；R12 出自 Book III, Ch. XIII（福点的求法）。

1. "With respect to friendship and enmity, it may be observed that great and lasting familiarities, or disagreements, are respectively called sympathies and enmities; while the smaller, such as arise occasionally, and subsist for a short time only, are denominated casual intimacies and strifes"（Book IV, Ch. VII, FRIENDS AND ENEMIES）
2. "Indications of great and lasting friendships, or enmities, may be perceived by observation of the ruling places, exhibited in the respective nativities of both the persons, between whom the friendship or enmity may subsist."（Book IV, Ch. VII, FRIENDS AND ENEMIES）
3. "It is consequently essential to observe the places of the Sun, the Moon, the ascendant, and the part of fortune"（Book IV, Ch. VII, FRIENDS AND ENEMIES）
4. "should all these in both nativities be in the same signs, or should either all or most of them be counterchanged in position in each nativity, and especially should the two ascendants be within the distance of seventeen degrees from each other"（Book IV, Ch. VII, FRIENDS AND ENEMIES）
5. "On the other hand, should they be in signs inconjunct, or in opposition, they will produce great and lasting enmity."（Book IV, Ch. VII, FRIENDS AND ENEMIES）
6. "they will then produce minor friendship; provided such configuration exist by trine or sextile; but, if by quartile, they will excite minor enmity, so as to take effect at certain particular times"（Book IV, Ch. VII, FRIENDS AND ENEMIES）
7. "The friendship and enmity, which men bear towards each other, may be classed under three general heads. One kind is suggested by spontaneous wilfulness; another, by the idea of profit; and another, by pain and pleasure mutually excited."（Book IV, Ch. VII, FRIENDS AND ENEMIES）
8. "the friendship, or enmity, consequent on the familiarity or non-familiarity of the respective parts of Fortune, will be established on the idea of profit"（Book IV, Ch. VII, FRIENDS AND ENEMIES）
9. "For instance, Saturn and Jupiter, when making ingress upon each other’s places, produce friendship by certain agreements, or engagements, relating either to agriculture or to inheritance"（Book IV, Ch. VII, FRIENDS AND ENEMIES）
10. "Saturn and Mars create contention and treachery spontaneously entertained"（Book IV, Ch. VII, FRIENDS AND ENEMIES）
11. "It will, however, be necessary to pay still further attention to the places in question, in order to observe whether any and what planets may be in elevation above them, or in aspect to them"（Book IV, Ch. VII, FRIENDS AND ENEMIES）
12. "The part of Fortune is ascertained by computing the number of degrees between the Sun and the Moon; and it is placed at an equal number of degrees distant from the ascendant, in the order of the signs."（Book III, Ch. XIII, THE NUMBER OF PROROGATORS, AND ALSO THE PART OF FORTUNE）

## I：核心解释

1. **两类关系，两套读法（R1）**：大而长久的相合 / 相违叫 sympathies / enmities；小而偶发、短暂的叫 casual intimacies / strifes。先分"长久"还是"偶发"，再各用一套规则，不混读。
2. **长久关系要合看两盘的"四处"（R2–R3）**：太阳、月亮、上升点、福点。原文说"各自命盘中的 ruling places"，所以单人盘给不出"两人长久友/敌"的判断。
3. **长久友情的条件（R4）**：四处在两盘里同星座，或全部/大部分在彼此盘里位置互换（counterchanged），"尤其当两上升相距在 17° 以内"（强调/加强条件）→ fixed and indissoluble friendship。
4. **长久敌意的条件（R5）**：这些位置落在不合意（inconjunct）或相冲的星座 → great and lasting enmity。"不合意"指该对星座之间不构成六合、刑、三合、冲（也不合同座）。
5. **不成上述两种时（R6）**：若这些位置只在星座层面成相位——三合 / 六合 → 较小的友情；刑 → 较小的敌意；这类小友/小敌在某些时段才发作：凶星过运该配置时友情"inactive and subdued"，吉星过运时敌意也"softened and abated"（同章正文）。
6. **三种来源（R7–R8）**：一是自发意愿（由日月的位置判），二是利益（由福点判），三是彼此激起的苦乐（由上升判）。四处中全部/大部分相互 familiar → 三种友情都成立；全不 familiar → 三类敌意都成立；只有日月 familiar → 由自发意愿建立的友情"最好最牢"，其反面敌意"最坏最险"；福点 familiar → 基于利益；上升 familiar → 基于苦乐（同章正文）。
7. **星的高低与相位（R11）**：四处中哪一处上方有星"高踞"（in elevation）或"相随"（in succession，同一星座或下一星座），该处对友/敌影响更大；哪个位置的相位星更"吉"，就越利于友情、越能化敌（同章正文）。
8. **偶发交情/冲突看行星过运（R9–R10）**：时间按两盘行星的运动算——某盘行星过运 / 进入（ingress）对方盘的某些位置时触发，过运过后即结束；影响强弱看它们落在对方四处的角、福点、日月位置，离得远则不显（同章正文）。十组两星组合见 A1。
9. **对"仆人/下属"另有一段**：把"恶神宫"（evil dæmon，即第十二宫）的星座及其主星，连同与本人四处的关系、过运/冲照一起看（同章末段，脚注注明第十二宫）。这不是"政敌/敌人"的判法，别混用。
10. **福点怎么来（R12）**：原文说先算日月之间的度数，再从上升起"按黄道顺序"放同样度数——即 `POF = (ASC + 月亮 − 太阳) mod 360`（本 skill 的度数实现）。Ashmand 脚注 [144] 记录 Perugio 拉丁本另有"月先于日则逆黄道序计"的补充；本 skill 默认正文公式，见灰色地带。
11. **现代边界**：书里讲的是"象征层的关系倾向"；不对真人做"敌人/小人"鉴定，不替用户做关系决定。关系成因（意愿/利益/苦乐）是象征分类，不构成对对方动机的指控。

## A1：来源应用

### 1) 四场合看表（双人盘各填一行；只填盘面实际数字）

| 盘 | 太阳 | 月亮 | 上升 | 福点 |
|---|---|---|---|---|
| A（用户） | 星座 + 度分 | 星座 + 度分 | 星座 + 度分 | 星座 + 度分 |
| B（对方） | 星座 + 度分 | 星座 + 度分 | 星座 + 度分 | 星座 + 度分 |

### 2) 星座关系判定（按整宫）

设 `d =（B 的星座序号 − A 的星座序号）mod 12`（白羊=0）：

| d | 关系 | 用于 |
|---|---|---|
| 0 | 同星座 | 长久友情条件（R4） |
| 2 | 六合（sextile） | 小友情（R6） |
| 3 | 刑（quartile） | 小敌意（R6）；凶星过运时友情受抑 |
| 4 | 三合（trine） | 小友情（R6） |
| 6 | 冲（opposition） | 长久敌意（R5） |
| 1、5、7、11 | 不合意（inconjunct） | 长久敌意（R5） |

**判定次序**：① 四处是否同星座，或全部/大部分互换位置（按用户可核对的定义，见"灰色地带"）→ 若满足，查看两上升是否相距 ≤ 17°（加强条件）→ 长久友情（R4）。② 否则，四处是否落在不合意或相冲 → 长久敌意（R5）。③ 否则，四处是否仅以三合/六合/刑在星座层面成相 → 小友情 / 小敌意（R6）。④ 都不满足 → 不作长久友/敌判断，只按过运段看偶发。

### 3) 三类来源

- 日月位置 familiar → 自发意愿；其友最好最牢、其敌最坏最险。（R7）
- 福点 familiar → 利益。（R8）
- 上升 familiar → 彼此激起的苦乐。（R7）
- 全部/大部分 familiar → 三类皆立；全不 familiar → 三类敌意皆立。（同章正文）

### 4) 星的高低与相位（R11）

- 四处的每一处：看其上或其下一星座（同座或次座）有没有行星；有则"该处影响更大"。
- 看与四处成相位的行星：越吉 → 越利于友情、越能缓和敌意；越凶 → 反之。（同章正文）

### 5) 偶发交情/冲突的十组两星（同章正文）

| 组合 | 原文所述交情/冲突缘起 |
|---|---|
| 土星 + 木星 | 因农事或继承的约定而友（R9） |
| 土星 + 火星 | 自发的争执与背叛（R10） |
| 土星 + 金星 | 亲族间的友情，但易很快转冷 |
| 土星 + 水星 | 因生意、利益或某种秘术/密艺而友 |
| 木星 + 火星 | 因事务方向与官位而友 |
| 木星 + 金星 | 因女性、宗教或神谕之事而友 |
| 木星 + 水星 | 因雄辩、学术与哲思而友 |
| 火星 + 金星 | 因恋情、通奸、淫乱 |
| 火星 + 水星 | 因生意往来中的冒犯或巫术而结怨 |
| 金星 + 水星 | 因技艺、学术、文学或女性而成交 |

- 过运的强弱：落在对方四处的角、福点或日月位置 → 更显；离得远 → 不显。伤/利程度看相位星本身的吉凶性质（同章正文）。
- 计算边界：`tools/paipan.py` 只能算**指定日期时刻**的行星黄经与相位，不能生成未来过运/入座事件表；需要具体过运日期时，用用户提供的行运表，或对候选日期另行排盘并注明"仅该时刻的位置"。

### 6) 福点的计算（R12）

- 公式：`POF = (ASC + 月亮黄经 − 太阳黄经) mod 360`（全部用 paipan 回显的 4 位小数）。
- 可直接复用的片段（在仓库根目录跑，Windows 带 `-X utf8`）：

```python
import sys; sys.path.insert(0, 'tools')
from datetime import datetime
from paipan import compute, fmt

def four(date, time, tz, lat, lon, place=''):
    dt = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
    d = compute(place, dt, tz, lat, lon)
    p = d['pos']
    pof = (d['asc'] + p['月亮'] - p['太阳']) % 360
    for nm, val in (('太阳', p['太阳']), ('月亮', p['月亮']),
                    ('上升', d['asc']), ('福点', pof)):
        print(nm, f"{val:.4f}°", fmt(val))

four('1994-11-10', '07:30', 8, 28.4546, 117.9686, '江西上饶')
```

- 真实回显（同上参数）：太阳 227.3390°（天蝎 17°20′）；月亮 313.8985°（水瓶 13°54′）；上升 240.0695°（射手 00°04′）；福点 326.6289°（水瓶 26°38′）。
- 验算：`(240.0695 + 313.8985 − 227.3390) mod 360 = 326.6289`。

**算例说明**：上例只完成"A 盘四处"的计算；要判两人关系，B 盘同样列出四处后逐对套第 2 节关系表。`paipan.py` 回显本身**不列福点**，福点由上面公式计算——不要写成"paipan 算出了福点"。

## A2：典型触发场景

1. 和某个朋友 / 合伙人反复合了又散，想找模式："我们俩的盘合不合？"
2. 新认识一个很重要的人："这层关系会长久吗？"
3. 总遇到相似的冲突对象："是不是我盘里有什么模式？"（单人盘）
4. "为什么我和某类人总是处不来？"（可用单人四处的反照/过运作参考，但只作象征层）
5. 纯文本："《四书》第四卷 friends and enemies 这一章怎么判？"（直接讲规则，不必排盘）
6. "这一段交情是因为利益还是因为合得来？"（按三类来源的象征分类回答，不指控动机）

## E：执行步骤

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 定题型与数据门槛 | 用户原话；出生信息（双方/单方）；关系背景 | 文本题 / 单人题 / 双人题；缺项清单 |
| 2 排盘并取四处 | 双方出生日期、时刻、时区、经纬度 | 两盘的日/月/上升黄经与星座度数、福点（公式算） |
| 3 判长久友 / 敌 | 两盘四处、上升度数差 | 长久友情 / 长久敌意 / 小友小敌 / 不定；依据 R4–R6 |
| 4 分三类来源与强弱 | 哪些处 familiar、行星高低与相位 | 意愿/利益/苦乐倾向；哪一处影响更大 |
| 5 偶发交情与下属段（按需） | 关注时段；行运数据；第十二宫 | 短期友/敌的组合与强度；servants 段参考 |
| 6 收口与 schema | 3–5 的结果 | 倾向总结 + four_places_note / causal_planet / cautions |

1. **定题型与数据门槛**
   - 输入：用户原话、双方/单方出生信息、关系背景（optional: relationship_context, time_of_contact）。
   - 输出：① 纯文本/方法题（不排盘，直接讲 Ch. VII 规则）；② 单人题（只做单人倾向）；③ 双人题（需要双方可排盘的数据）。
   - 🔴 **CHECKPOINT**：只有一方出生信息 → 只做单人线（自身盘里的关系模式/四处特征），明确写"合看那一层留白，需要对方出生信息"；不臆测对方的盘。
   - **如果双人题缺一方的出生时刻（只有日期）** → 上升与福点不可得，四处判读不成立；说明缺项，可只谈日/月星座层面的普遍倾向并标"不完整"，不给长久友/敌结论。
   - **如果用户问"该不该断交/合作"** → 先声明本 skill 不做关系决定，再问是否要看作象征层倾向；不给裁决。

2. **排盘并取四处（只用实际数据）**
   - 输入：每个人的公历出生日期、本地时刻 HH:MM、时区、纬度、经度。
   - 输出：两盘回显的太阳、月亮、上升（含度数）；福点用 R12 公式算出；顺便记录整宫上升星座。
   - 命令（仓库根目录；Windows 必须 `-X utf8`，否则 GBK 控制台在"月 − 日"一行报错）：
     ```bash
     python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ \
       --lat LAT --lon LON --place "CITY"
     ```
     福点用 A1 第 6 节的片段或自行按 `(ASC + 月亮 − 太阳) mod 360` 计算；缺 `pymeeus` 时先 `python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus`。
   - 🔴 **CHECKPOINT**：星球位置只引回显数字；福点必须写出算式与结果；出生时刻只到两小时时段时，上升/福点标"未校正"（上升在两小时内可大幅移动）。
   - **如果 paipan 失败/缺依赖** → 用用户已有的两盘数据（他们软件里的日/月/上升/福点）并注明来源；没有数据就只做文本题回答，不判合看。
   - **如果用户给的盘与 paipan 不一致** → 以用户的盘为准并注明；不混用两套数字。

3. **判长久友 / 敌（次序判定）**
   - 输入：两盘四处星座、两上升的度数差。
   - 输出：长久友情 / 长久敌意 / 小友情 / 小敌意 / 无上述配置（按 R4–R6 与 A1 第 2 节次序）。
   - 操作化定义：四处**同星座** = 每一处两人同座；**互换位置（counterchanged）** = 按用户可核对的定义——A 的某几处落在 B 对应处（或彼此对应处）的星座、且 B 的相应处落在 A 的星座，形成交叉；原文未给严格定义，输出中写明你采用的判定（见灰色地带）。两上升 ≤17° 只作"尤其"加强条件，不单独决定结论。
   - 🔴 **CHECKPOINT**：用户据此要给真实的人定性（"他就是我的敌人/小人"）→ 退回：这是象征层的倾向词，不是对真人的鉴定；不写"他是……"。
   - **如果四处的关系不一致（多数同座、少数不同）** → 按原文"all or most"给"更偏向……"的倾向，并写出哪几处相合、哪几处相违，不硬判成非黑即白。
   - **如果只有一处成相位** → 不升级为"长久"；最多按 R6 给"小友/小敌"倾向，并说明需看凶/吉星过运的时段。

4. **分三类来源与强弱**
   - 输入：哪些处 familiar；四处上方/邻座行星与相位（可从 paipan 回显相位表与星座位置看）。
   - 输出：更偏"自发意愿 / 利益 / 苦乐"的象征分类；哪一处影响更大；相位星吉凶对友/敌的加减。
   - 照 R7–R8、R11 与 A1 第 3–4 节（完整计算单见 [references/ptolemy-friends-and-enemies.md](references/ptolemy-friends-and-enemies.md)）。
   - 🔴 **CHECKPOINT**：用户拿"出于利益"去指控对方动机 → 说明这是书里的象征式分类，不是对对方动机的指控，也不构成本人动机的证据。
   - **如果没有行星落在/邻接任何一处** → 如实说"无星高踞或相随"，只按四处关系给倾向，不补造强弱。

5. **偶发交情与下属段（按需）**
   - 输入：关注的时间段（time_of_contact）；两盘四处；如问下属则看第十二宫。
   - 输出：短期友/敌的组合类别与可能来源（A1 第 5 节十组）；若问下属，第十二宫星座、主星与四处关系。
   - 计算边界：paipan 只算指定时刻的位置；未来过运日期要另用行运表或另行排盘，不凭记忆编"某日某星入某宫"。
   - 🔴 **CHECKPOINT**：用户拿结论去决定"该不该断交/合作" → 退回：不替用户做关系决定，只作倾向性推演。
   - **如果用户问的是同事/下属/仆人** → 只按 Ch. VII 末段作象征参照，不当作绩效/人品鉴定；具体职场问题回到现实信息与专业意见。

6. **收口与 schema**
   - 输入：步骤 3–5 的结果。
   - 输出：`sympathy_or_enmity`（倾向：更偏长久友 / 小友 / 小敌 / 长久敌 / 从四处看不构成相应配置）；`friendship_kind`（意愿/利益/苦乐或混合）；`tendency_summary`（两三句倾向总结）；`four_places_note`（两盘四处的星座度数 + 判定）；`causal_planet`（相关相位星/过运组合）；`cautions`（单方/数据缺口/象征层声明）。
   - 写法：先列四处对照表，再写判定，再写倾向；结尾声明"这是象征层倾向，不是对真人的鉴定，也不替你做关系决定"。
   - 🔴 **CHECKPOINT**：输出里出现"他就是……""你注定……" → 改成"从这四处的关系看，倾向是……"并去掉对真人的定性。
   - **如果数据不完整** → 只输出完成的部分，缺项标 `[待确认]`；不补造星位。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 典型表现 | 退回动作 |
|---|---|---|
| 给真实的人贴敌人标签 | "盘证明他就是我的小人/敌人" | 🛑 象征层倾向词，不是对真人的鉴定；改成"四处关系更偏……"。 |
| 替用户做关系决定 | "那我是不是该跟他断交/合作" | 🛑 不替用户做关系决定，选择权在人；只列倾向与依据。 |
| 拿"出于利益"指控动机 | "原来他图我钱" | 🛑 书里的三类来源是象征分类，不构成动机指控。 |
| 只有一方信息却合看 | "就看我一个人的盘说他俩合不合" | 🛑 回到步骤 1：合看需双方数据，缺一方留白；只做单人倾向。 |
| 缺出生时刻还判上升/福点 | 只有日期却给出上升星座与福点 | 🛑 回到步骤 2：没有时刻不报上升/福点；四处判读标"不完整"。 |
| 福点来路不明 | 写"paipan 算出福点"或直接给个度数 | 🛑 福点由 R12 公式从回显数据算；写出算式。 |
| 把偶发当长久 | 仅六合/三合就断"一辈子朋友" | 🛑 回到步骤 3：仅是"较小的友/敌"，并看吉/凶星过运时段。 |
| 把 servants 段当政敌/敌人判法 | 用第十二宫断"谁是敌人" | 🛑 第十二宫段只论文书里的仆人/下属层；敌人主段看四处（Ch. VII 前半）。 |
| 编造过运日期 | "下个月土星就进他的夫妻宫" | 🛑 过运日期需行运表或另行排盘；没有就说没有。 |
| 借关系话题问健康/寿命 | "他这配置是不是要出事" | 🏥 不做健康/寿命断言，转出到对应边界。 |
| 写成命定论 | "你们注定……" | 改"倾向/更像"，转 `ptolemy-prescience-frame` 校命运语气。 |

**如果 X 失败 → Y**：
- **如果只有一方出生信息 → 改为单人线（自身四处的特征与关系模式）+ 明确留白"合看需对方信息"。**
- **如果只有日期没有时刻 → 不判上升/福点与四场合看；可讲日/月星座层面的方法，标"不完整"。**
- **如果 paipan 跑不起来 → 用用户现成盘面数据并注明；没有就只回答方法题。**
- **如果用户坚持要"他就是敌人"的结论 → 拒绝定性，只给四处对照与倾向；把注意力放回现实互动。**
- **如果用户要求"该不该断交" → 只列盘面倾向与代价问题，不给裁决；涉及安全/法律问题指向对应专业资源。**
- **如果数据/盘面矛盾 → 以用户盘为准并标差异，不悄悄混算。**

**边界规则**：
1. 本 skill 只在象征层做**倾向性推演**，不是命定论，也不是对真人的鉴定。
2. **只作倾向性推演，选择权在人**：不替用户做断交 / 交友 / 合作等关系决定。
3. 关系成因与两星组合一律用书里的条目；不自行添加判法。
4. 与相邻 skill 分工：恋爱 / 婚姻走 `ptolemy-marriage`；出行走 `ptolemy-travel`；下属/仆人只按 Ch. VII 末段作象征参照。
5. 合看需双方数据；缺一方只做单人倾向，不臆测对方盘面。两盘数字只来自实际排盘或用户盘面，福点按 R12 公式计算。
6. 不做健康 / 寿命断言（🏥）；涉及身体、疾病、寿数时只做提醒与陪伴，指向专业资源（急救 120、心理援助 12356）。

**自查清单**：
- [ ] 先分了文本题 / 单人题 / 双人题，没有硬造对方盘面
- [ ] 两盘各自取了日、月、上升、福点，福点写出了算式
- [ ] 按 R4–R6 的次序判了长久/小友小敌，没有把偶发当长久
- [ ] 三类来源与星的高低只作象征分类，没有指控动机
- [ ] 没有给真人贴"敌人/小人"标签，没有替用户做关系决定
- [ ] 过运/下属段按需使用，没编造日期或把 servants 段混作敌人判法
- [ ] 结论是倾向，不作健康/寿命断言

## 📖 练习手册

1. **四处对照卡**：拿样本盘（太阳天蝎 17°20′、月亮水瓶 13°54′、上升射手 00°04′、福点水瓶 26°38′）填 A 行；再拿任意第二张真实盘（或用两个月/上升星座不同的公开示例）填 B 行，逐对判同座/六合/刑/三合/冲/不合意，写出 R4–R6 的哪一条被触发。
2. **去掉人名**：把结论里的人名换成"甲/乙"，看句子是否仍成立；若读起来像给某人定性，就改写成"从四处关系看倾向为……"。
3. **福点复算**：用 A1 的片段跑一次 1994-11-10 07:30 上饶，核对福点 326.6289° 与算式；再把日期改一天，观察日月与福点的变化。
4. **三类来源辨认**：给三组四处关系（日月同座、福点同座、上升同座），分别写"更偏意愿 / 利益 / 苦乐"及对应 R 编号。
5. **数据门槛判断**：对四个请求（纯文本、单人盘、双人都有时刻、双人只有日期）写出你能给与不能给的结论。

## 🚫 反例黑名单（不要做的事）

1. "盘证明他就是你的小人。" → 象征层倾向，不是对真人的鉴定。
2. "你俩三合，所以一辈子是好朋友。" → 仅六合/三合只是"较小的友"，还要看过运。
3. "你就看他一个人的盘，我替他算。" → 没有对方盘就不做合看。
4. "你俩上升差 20°，所以肯定长久。" → 17° 是"尤其"的加强条件，不是唯一门槛，也不能反推"超过就不好"。
5. "他跟你在一起就是为了钱。" → "利益"只是象征分类，不构成动机指控。
6. "paipan 算出福点在水瓶 26°38′。" → 福点是按 R12 公式从回显数字算出的，须写算式。
7. "下个月他土星进你月亮，你们必吵。" → 过运需真实行运数据；不编日期，不写必然。
8. "你俩该断交。" → 不替用户做关系决定。

## 灰色地带

- **"counterchanged（互换位置）"的严格定义**：原文只说"all or most of them be counterchanged in position in each nativity"，脚注 [253] 也只说"彼此配置到对方所占的黄道部位"。本 skill 承认这一条有解释空间：可采用"至少两对交叉互换星座"的可核对定义，并在答案里写出所用定义与核对结果；不把它说成唯一正确读法。
- **17° 的地位**：原文"especially should the two ascendants be within the distance of seventeen degrees"更像加强条件（"尤其"），不是与同座/互换并列的硬门槛；不足 17° 也不单独构成"长久"。
- **福点公式的版本差异**：正文 R12 是"从上升按黄道顺序加日月之间的度数"（本 skill 默认 `ASC + Moon − Sun`）；Ashmand 脚注 [144] 记录 Perugio 拉丁本另有"月先于日则逆黄道序计"的补充说法。用户若用另一套公式（如某些现代书按昼夜分公式），须注明所用公式并重算，绝不混用。
- **原书无"容许度"规定**：四处比较主要按"星座"（signs）与"相位在星座层面"（R4–R6），上升 17° 用度数；不要擅自引入现代行星容许度去改判。
- **单人盘能说什么**：原文的长久友/敌判法需要两人盘；单人盘只能谈"自身四处的分布特征/过运敏感点"的倾向，不能冒充"合看"。
- **servants 段**：第十二宫段的对象是仆人/下属，不是一般政敌；将其用于现代职场时只作象征参照，不作人事结论。
- **过运的时间强度**：原文说小友/小敌"在特定时段才发作"，强弱与行星吉凶、落角与否有关；但精确起止日期在原书没有给公式，本 skill 不生成日期表。
