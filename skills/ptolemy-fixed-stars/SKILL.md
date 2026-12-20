---
name: ptolemy-fixed-stars
description: 恒星（黄道内外）的性质取用。当用户给了出生信息或盘面落点，问某颗恒星/星团（如角宿一、心宿二、毕宿五、轩辕十四、昴星团、大角星）对某主题的作用，或想按《四书》给恒星"像哪颗行星"的脾性时使用；也回答纯文本的恒星/星座部位性质问题（不需排盘）。要报"落在盘中哪一处、与哪颗行星同度"时，必须先用 tools/paipan.py 排盘并另有恒星黄经来源；没有数据不编位置。
input_schema:
  required: [birth_info, fixed_star_or_constellation, topic]
  optional: [zodiac_sign, aspect_to_planet, chart_context]
output_schema:
  primary: {star_nature: string, planetary_analogue: string, topic_read: string}
  secondary: [constellation_position, intensity_note, caveats]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 恒星的性质：像哪颗行星，管哪个部位

**来源**：`sources/tetrabiblos-ashmand.txt`（Ptolemy, *Tetrabiblos*, trans. J. M. Ashmand）BOOK THE FIRST，Ch. IX–XI｜证据等级：firsthand（R1–R10 为正文直引）；R11–R12 为 Ashmand 版脚注中引 Whalley 的编辑注（非托勒密正文，单独标注）｜配套查表与计算单：[references/ptolemy-fixed-stars.md](references/ptolemy-fixed-stars.md)

## 回答契约

1. **先分题型**：① 性质/术语题（"轩辕十四像哪颗行星""天蝎之身是什么性质"）——不需要出生信息，直接按书表回答；② 盘面题（"我盘里心宿二与金星合相意味着什么"）——需要实际盘面数据（行星黄经来自 paipan，恒星黄经来自用户星历/星表）。
2. **查不到就說查不到**：书表没有的星/部位，不编"像木星"之类的类比；说明无出处。
3. **恒星位置不当默认值**：`tools/paipan.py` 只算七政与上升/中天，**不算恒星黄经**；恒星黄经必须另有来源（用户盘、星历），并注明历元。
4. **只说倾向**：恒星是"加一层色彩/见证"，不把恒星读成健康诊断、寿数或必然命运。

## 触发条件

**应该触发**：
- 给了出生信息或盘面落点，问"我盘里那颗恒星（心宿二 / 轩辕十四 / 角宿一 / 毕宿五 / 大角星…）意味着什么"
- 问某颗恒星 / 星团 / 星座部位"像哪颗（哪几颗）行星、带什么脾性"
- 问"狮子座的心和脖子部位性质一样吗""天蝎之身是什么"
- 问黄道以北/以南星座的具体亮星或原书所列部位（如天鹰、大犬之口、猎户肩部、南鱼之口）在书里像什么
- 要把恒星的性质并进它对某主题（性格、事业倾向等）的读法
- 纯文本问某颗亮星的古今星名对应（如 Facula → 毕宿五、Regulus → 轩辕十四）

**不应触发**：
- 用户要的是行星本身的性质 → `ptolemy-planet-natures`
- 用户要的是黄道十二宫（整宫）的性质 → `ptolemy-sign-natures`
- 用户要的是行星之间、星座之间的相位 → `ptolemy-aspects`
- 用户问"是不是命中注定 / 命好不好" → `ptolemy-prescience-frame`
- 用户只问"我是什么星座"或星座运势，不涉及任何恒星/部位 → 不激活
- 只给一个现代星座名问"整个星座是什么"、不指任何亮星或原书部位（如"猎户座整个是什么"）→ 不直接激活；先请其指明具体恒星/部位（原书按部位/亮星分组，不给整个星座的性格画像）
- 用户要的是恒星在天球上的现代天文坐标（赤经赤纬、自行）→ 天文数据查询，不用本 skill 的占星表硬答

## R：原文锚点

以下 12 条均摘自 `sources/tetrabiblos-ashmand.txt`，已按"去标点、只留拉丁字母数字、转小写"归一化后逐字回检。R1–R6 出自 Ch. IX；R7–R8 出自 Ch. X；R9–R10 出自 Ch. XI；**R11–R12 是 Ch. XI 之后所附的编辑注（Whalley），不是托勒密正文**。

1. "Next in succession, it is necessary to detail the natures and properties of the fixed stars; all of which have their respective influences, analogous to the influences of the planets"（Book I, Ch. IX, THE INFLUENCE OF THE FIXED STARS）
2. "The stars in the head of Aries possess an influence similar in its effects to that of Mars and Saturn"（Book I, Ch. IX, THE INFLUENCE OF THE FIXED STARS）
3. "Of the stars in the head, that one of the Hyades which is bright and ruddy, and called Facula"（Book I, Ch. IX, THE INFLUENCE OF THE FIXED STARS）
4. "The three in the neck are like Saturn, and in some degree like Mercury."（Book I, Ch. IX, THE INFLUENCE OF THE FIXED STARS）
5. "is ruddy and more luminous, are similar to Mars and moderately to Jupiter"（Book I, Ch. IX, THE INFLUENCE OF THE FIXED STARS）
6. "that called Spica Virginis is like Venus and partly Mars"（Book I, Ch. IX, THE INFLUENCE OF THE FIXED STARS）
7. "The constellations north of the zodiac have their respective influences, analogous to those of the planets"（Book I, Ch. X, CONSTELLATIONS NORTH OF THE ZODIAC）
8. "the bright and ruddy star, called Arcturus, is like Mars and Jupiter."（Book I, Ch. X, CONSTELLATIONS NORTH OF THE ZODIAC）
9. "The influences of the constellations south of the zodiac, existing in a similar mode, are as follows"（Book I, Ch. XI, CONSTELLATIONS SOUTH OF THE ZODIAC）
10. "The bright star in the mouth is like Jupiter, and partly like Mars"（Book I, Ch. XI, CONSTELLATIONS SOUTH OF THE ZODIAC）
11. "Those of the greatest magnitude are the most efficacious; and those in, or near, the ecliptic, more powerful than those more remote from it."（Book I, Ch. XI, Ashmand’s editorial note quoting Whalley）
12. "Likewise such as are in partial conjunction with, or in the antiscions of any planets, or which rise and set, or culminate with any planet, or are beheld by any planet, have an increase of power: but of themselves the fixed stars emit no rays."（Book I, Ch. XI, Ashmand’s editorial note quoting Whalley）

## I：核心解释

1. **总法：恒星"像哪颗行星"，就借那颗行星的脾性**。原文说所有恒星各有其影响，这些影响与行星的影响相类比（R1）；所以读一颗恒星，先查它在书表里"像 A（并略像 B）"，再把 A/B 的热冷湿干与吉凶性质叠上来（行星性质走 `ptolemy-planet-natures`）。
2. **黄道十二宫要读到"部位"**。同一星座不同部位可以像不同的行星：如白羊头部像火星与土星（R2）；金牛头部毕宿五（Facula，亮而红）像火星，其余像土星并略似水星；狮子颈部三颗像土星并略似水星（R4）；狮子之心（轩辕十四）像火星与木星；天蝎之身中央的心宿二（红而更亮）像火星并略像木星（R5）；室女之翼的角宿一（Spica Virginis）像金星并略像火星（R6）。
3. **黄道以外的星座同样各有其像**：北方星座如大角星（Arcturus）像火星与木星（R8）、天鹰像火星与木星、天龙像土星与火星；南方星座如大犬之口亮星像木星并略像火星（R10）、鲸鱼像土星、南鱼之口像金星与水星。（R7–R10，完整表见 references）
4. **强度修饰（编辑注，非正文）**：星等越大越有力；越近黄道越有力；与行星"部分合相、反照（antiscion）、同升同落同上中天、被行星注视"者增力；但恒星本身不发光（R11–R12）。这层要标"Ashmand 版注引 Whalley"，不冒充托勒密原话。
5. **星名对应以原书脚注为据**：Facula = 毕宿五（Aldebaran）、Apollo = Castor、Hercules = Pollux、Regulus = Cor Leonis（轩辕十四）、Procyon = Canis Minor、Antares = Kalb al Akrab / 天蝎之心（古注）等；古今星名不一致时先对齐再查表。
6. **数据边界**：paipan 只给七政黄经、上升/中天、相位；恒星黄经必须来自用户的星盘/星历，且要注明历元与黄道（回归/恒星）。原书的表是古代恒星位置；把现代星历的恒星黄经当成原书时代的位置，会错判落座。
7. **读法层级**：恒星只作"附加见证/色彩"；先看行星本身的状态与主题主星，再谈恒星是否同度/成相；不反客为主。
8. **不越界**：书表里的星座部位"像某星"只是性质类比，不等于"该部位会生病"；不把恒星读成病症、寿数、灾祸的定论。

## A1：来源应用

### 快速查表（摘录；完整表见 references）

| 星座 / 部位 | 像哪些行星 | 依据 |
|---|---|---|
| 白羊 头部 | 火星、土星 | R2 |
| 金牛 头部毕宿五（Facula） | 火星 | R3 + 同章 |
| 金牛 昴星团（Pleiades） | 月亮、火星 | Ch. IX |
| 巨蟹 胸中星团（Præsepe） | 火星、月亮 | Ch. IX |
| 狮子 之心（Regulus） | 火星、木星 | Ch. IX |
| 狮子 颈部三颗 | 土星、略似水星 | R4 |
| 天蝎 之身中央（Antares） | 火星、略似木星 | R5 |
| 室女 角宿一（Spica Virginis） | 金星、略似火星 | R6 |
| 天秤 天蝎之爪尖 | 木星、水星 | Ch. IX |
| 人马 手中箭尖 | 火星、月亮 | Ch. IX |
| 摩羯 双角 | 金星、略似火星 | Ch. IX |
| 双鱼 北鱼之结的亮星 | 火星、略似水星 | Ch. IX |
| 牧夫 大角星（Arcturus） | 火星、木星 | R8 |
| 天鹰（Aquila） | 火星、木星 | Ch. X |
| 天龙（Draco） | 土星、火星 | Ch. X |
| 大犬之口亮星（Canis） | 木星、略似火星 | R10 |
| 南鱼之口（Piscis Australis） | 金星、水星 | Ch. XI |
| 鲸鱼（Cetus） | 土星 | Ch. XI |

### 书里的具体做法

- **定位**：先确定用户说的是哪颗星 / 哪个星座的哪个部位；同一星座不同部位可比性不同，不能拿整宫一个类比套全部。（R2、R4、R5）
- **查类比**：黄道内查 Ch. IX（按星座与部位），黄道以北查 Ch. X，以南查 Ch. XI；找不到就如实说书表未列。（R7–R10）
- **叠脾性**：把类比行星的性质叠加（如"火星 + 土星"＝干热与干冷并见）；具体性质表走 `ptolemy-planet-natures`，不在本 skill 里自造。
- **估强度**：按编辑注（R11–R12）看星等、离黄道远近、与行星的合相/反照/同升落/同上中天/被注视；标注这层是 Whalley 注。还可按"是双星类比还是单星、是否被明确为亮星"调整权重。
- **盘面接触（有数据才做）**：
  - 行星黄经、上升/中天来自 `tools/paipan.py` 的实际回显；
  - 恒星黄经来自用户星历/星盘（写明历元）；本工作区无恒星历表，不代为生成；
  - 距离：`d = abs((λ_star − λ_planet + 180) % 360 − 180)`，对四舍五入后的度数同样计算并保留到分；
  - 接触分层（工作区约定，非原书规定）：`< 1°` 视为同度（partile）见证最强；`1°–6°` 只作辅助见证并注明所用容许度；`> 6°` 不给接触判断。原书没有给出行星–恒星容许度，必须在输出里标"容许度为本工作区约定"。
- **并入主题**：先给恒星的类比性质与强度，再给"对某主题可能添哪一层色彩"的倾向句，不写成必然。

### 数据取得（实际命令）

```bash
python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ \
  --lat LAT --lon LON --place "CITY"
```

- 在仓库根目录运行；Windows 必须带 `-X utf8`，否则 GBK 控制台会在"月 − 日"一行报 `UnicodeEncodeError`。
- 缺 `pymeeus` 时：`python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus`。
- 输出字段：上升/中天、七政黄经（4 位小数）、星座度数、元素、整宫位、东出/西没、6° 容许度相位。**没有恒星黄经**；不能由 paipan 直接推出"某恒星与某行星同度"。
- 只有日期 → 行星只到星座级，上升/宫位不给；只有两小时时段 → 行星落座通常可用（临界的月亮除外），上升/宫位标未校正。

**算例（真实排盘 + 公式演示）**：`--date 1994-11-10 --time 07:30 --tz 8 --lat 28.4546 --lon 117.9686 --place 江西上饶` 回显：太阳 227.3390°（天蝎 17°20′）、金星 212.6298°（天蝎 02°38′）、木星 231.3217°（天蝎 21°19′）、水星 207.9962°（天秤 28°00′）、上升 240.0695°（射手 00°04′）等。若用户星历给出某颗恒星的黄经 λ*（**假设示例值**：λ* = 220.0000°，仅演示算术，不对应任何真实恒星位置），则它与金星的角距 `|220.0000 − 212.6298| = 7.3702°`，与木星角距 `|220.0000 − 231.3217| = 11.3217°`，按上面的约定都超过 6°，不作接触见证；只有用户给出真实星位后再判断。**不把示例值当作真实星位复述。**

## A2：典型触发场景

1. "我 1992 年 6 月出生，盘里那颗心宿二（天蝎之身）代表什么？"
2. "狮子座的心和脖子性质一样吗？轩辕十四算哪颗行星？"
3. "角宿一 / 毕宿五 / 大角星在书里像哪颗行星？"
4. "天鹰座、猎户座的肩部、大犬之口那颗亮星在书里是什么性质？"
5. "我的星盘显示轩辕十四在狮子 0°，它和我白羊 2° 的火星算同度吗？"（需要星历数据）
6. "帮我编一下仙女座旁边那颗小星像哪颗行星吧。"（书表未列 → 不编）

## E：执行步骤

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分题型与定位 | 用户原话；恒星/星团/星座部位名；是否要盘面 | 纯性质题或盘面题；书表里的具体条目 |
| 2 取行星数据 | 出生日期/时刻/时区/经纬度（盘面题） | paipan 实际回显的行星黄经、上升/中天、相位 |
| 3 查类比 | 恒星/部位 | "像哪颗（哪几颗）行星" + R 依据；未列则说明 |
| 4 取星位、判接触 | 用户星历给出的恒星黄经（含历元）+ 行星黄经 | 距离、是否作见证、所用容许度（工作区约定） |
| 5 叠脾性与强度 | 类比行星、星等/位置信息 | 性质合成 + 强度说明（编辑注标注） |
| 6 主题读法与收口 | 主题 + 以上结果 | 倾向句 + schema 字段 + 数据来源/缺口 |

1. **分题型与定位**
   - 输入：用户原话、恒星/星团/星座+部位；是否要落到盘面。
   - 输出：纯性质题（不需出生信息）或盘面题；对应的书表条目。
   - 🔴 **CHECKPOINT**：用户只给星座名（"我白羊座"）而不指星/部位 → 先问是哪个部位或哪颗星；不同部位类比不同（R2、R4、R5）。
   - **如果问的是"我盘里的恒星"但没有出生信息/落点** → 只回答该恒星的普遍类比性质，并说明"要谈你盘里的作用需盘面数据 + 恒星黄经"。
   - **如果问的是天文坐标/观测数据（赤经赤纬、自行）** → 说明本 skill 只做原书性质表，不代查现代天文数据。

2. **取行星数据（盘面题才做）**
   - 输入：出生日期、时刻、时区、经纬度。
   - 输出：paipan 回显的行星黄经/星座度数、上升/中天、相位表。
   - 命令见 A1；在仓库根目录运行，Windows 带 `-X utf8`。
   - 🔴 **CHECKPOINT**：只引回显数字；paipan 没有恒星黄经，不能从中编出"恒星在某座某度"。
   - **如果 paipan 失败 / 缺 pymeeus / 用户只有出生日期没有时刻** → 降级：用用户自己星盘里的行星与度数为准并注明；没有盘面数字就只做纯性质回答，不判接触。
   - **如果用户给出的是 "1992 年 6 月" 这种只到月的出生信息** → 不能排盘；只答恒星普遍性质，或请用户提供日期、时刻、地点（或已有盘面数字）。

3. **查类比**
   - 输入：恒星名 / 星座+部位。
   - 输出：一句"像 A（并略像 B）"，带 R 编号；以及该条目在书表里的位置。
   - 照 R2–R10 与 [references/ptolemy-fixed-stars.md](references/ptolemy-fixed-stars.md) 的完整表；黄道内查 Ch. IX，北天查 Ch. X，南天查 Ch. XI。
   - 🔴 **CHECKPOINT**：书表未列（如"仙女座旁边那颗小星"）→ 明确说"书表未列，无出处"，不杜撰类比。
   - **如果古今星名拿不准对应**（如"心宿二 / 大火"或某个现代星座别名）→ 先对齐原书部位（天蝎之身中央、红而更亮 = Antares）；对不上就说明对应存疑，不硬查。

4. **取星位、判接触（有数据才做）**
   - 输入：用户星历给出的恒星黄经（注明历元与黄道类型）、行星黄经/上升/中天。
   - 输出：与各行星（及上升/中天）的角距；是否作见证；所用容许度声明。
   - 公式：`d = abs((λ_star − λ_target + 180) % 360 − 180)`；分层见 A1（`<1°` 同度；`1–6°` 辅助并注明约定；`>6°` 不作见证）。
   - 🔴 **CHECKPOINT**：没有恒星黄经 → 明说"未判接触"；不得用"大概在天蝎"代替数字；不得把假设示例值当真实星位。
   - **如果用户星位与现代星历/原书年代冲突** → 以用户给出的历元为准并注明；提醒原书表是古代位置，别混用；无法确认历元就标注不确定。
   - **如果距离在 6° 附近或 1° 附近** → 写出原始黄经与算出的度数，让人可复核。

5. **叠脾性与强度**
   - 输入：类比行星（A/B）、星等/位置/与行星关系等可用信息。
   - 输出：合成性质（来自 `ptolemy-planet-natures` 的性质表，不在此自造）+ 强度说明。
   - 强度规则照 R11–R12（编辑注）：星等、近黄道、与行星合相/反照/同升落/同上中天/被注视会增力；恒星本身不发光；**标注这是 Whalley 注**。
   - 🔴 **CHECKPOINT**：涉及身体部位/疾病 → 只谈性质倾向，不作健康判断、不替代就医（急救 120、心理援助 12356）。
   - **如果涉及"像火星+土星"这种叠加** → 先写两者的冷热湿干，再说"合起来偏……"，不要直接跳到"灾祸/疾病"。

6. **主题读法与收口**
   - 输入：主题（性格/事业/关系等）+ 前五步结果。
   - 输出：`star_nature`（性质合成）、`planetary_analogue`（类比行星）、`topic_read`（倾向句）；`constellation_position`、`intensity_note`、`caveats`（数据缺口、容许度声明、编辑注标注）。
   - 写法：先性质 → 再强度 → 再对主题的倾向；结尾列数据来源（paipan 输出 / 用户星历 / 用户给的盘面）。
   - 🔴 **CHECKPOINT**：用户把恒星读成命运/灾祸/诊断 → 改成"倾向/添一层色彩"，转 `ptolemy-prescience-frame` 校命运语气；健康话题守 🏥。
   - **如果数据不全（无星位/无时刻/无主题）** → 只输出能确定的部分，其余标 `[待确认]`，不补齐编造。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 典型表现 | 退回动作 |
|---|---|---|
| 杜撰类比 | 书表没有的星也给出"像木星" | 回到步骤 3 的 CHECKPOINT：书表未列就说未列。 |
| 只报星座名就下整体类比 | 拿"白羊"一个类比套整个星座 | 回到步骤 1：精确到部位或具体恒星（R2）。 |
| 把假设星位当真 | 把示例"天蝎 10°"当成心宿二实际位置 | 回到步骤 4：星位只取用户星历并注明历元；示例明确标"仅演示算术"。 |
| 用 paipan 编恒星位置 | 说"paipan 算出轩辕十四在狮子 0°" | paipan 不算恒星；退回纯性质回答或向用户要星位。 |
| 忽略强度/编辑注 | 把暗星与一等亮星等同，或把 Whalley 注当托勒密原话 | 回到步骤 5：强度按 R11–R12 并标"编辑注"。 |
| 把恒星当发光体 | "它发出某种射线" | 引 R12：恒星本身不发光，作用来自位置与同度等关系。 |
| 拿恒星下健康断语 | "这颗星在你某宫，你会得某病" | 守 🏥：只谈性质倾向，不作医疗判断。 |
| 写成命定论 | "命中带这颗星，所以必然……" | 转 `ptolemy-prescience-frame` 改写成倾向 + 条件。 |
| 把现代星座整体性格当原书 | 用现代星座性格解释猎户座 | 回书表：只给原书对星座/亮星的类比，不掺现代占星。 |

**如果 X 失败 → Y**：
- **如果用户只给"某年某月"的出生信息 → 不排盘，只答恒星普遍性质，或请其补全日期/时刻/地点或已有盘面。**
- **如果 paipan 跑不起来 → 用用户已有盘面数字；没有就只做性质/方法回答，不判接触。**
- **如果用户给不出恒星黄经 → 明说"未判接触"，不编造；只作类比性质与主题倾向。**
- **如果恒星不在书表内 → 说"书里未列"，可解释相邻条目，但不硬套类比。**
- **如果用户问"是不是要生病/出事" → 守 🏥 与命运边界，改为性质倾向并转对应边界 skill。**

**边界规则**：
1. 本 skill 只处理恒星/星座部位的"类比行星性质"；行星性质、星座性质、相位、盘中处境分别走各自 skill。
2. 书表之外的星不硬套类比；不把示例值、记忆值当真实星位。
3. 盘面题没有真实数据（行星黄经 + 恒星黄经）就只做纯性质回答；paipan 不算恒星。
4. 涉及身体部位时只谈性质倾向，不作诊断、不做寿命断言、不替代就医（急救 120、心理援助 12356）。
5. 结论写"倾向/添一层色彩"，不写"必然/注定"；R11–R12 必须标为编辑注。

**自查清单**：
- [ ] 分清了纯性质题与盘面题；纯性质题没有硬要生日
- [ ] 目标已精确到恒星或星座的具体部位
- [ ] 类比能在 R 节或 references 的全表里找到出处；未列已明说
- [ ] 行星位置来自 paipan 回显或用户盘面；恒星黄经另有来源并注明历元
- [ ] 接触判断展示了距离与容许度声明，没有把示例值当真实星位
- [ ] 强度说明标了"编辑注（Whalley）"
- [ ] 结论是倾向，不作医疗/寿命/命运断言

## 📖 练习手册

1. **部位对照**：任选一个星座（如狮子或天蝎），把书里各部位的类比抄成小表，标出哪些是"像 A 且略像 B"。
2. **两星叠加**：从 R 节或全表挑一条"像 A + B"的条目，写出两颗行星各自的冷热湿干，再写合成后的倾向；不直接跳到吉凶。
3. **距离计算**：给定行星黄经 212.6298° 与假设恒星黄经 220.0000°，算角距并判断落在哪一档（答案：7.3702°，超过 6°，不作见证）；再换一个 214.0° 重算，写出所用容许度声明。
4. **数据缺口清单**：对"我盘里心宿二与金星合相"列出你需要哪些数据、每个数据从哪来；哪些是 paipan 给不了的。
5. **星名对齐**：把 Facula、Regulus、Spica Virginis、Arcturus 与原书脚注/部位对上，写出对应关系。

## 🚫 反例黑名单（不要做的事）

1. "书里没有仙女座旁边那颗小星？那我按木星给你算。" → 书表未列就不编。
2. "你白羊座，所以头部的性质就是你的全部。" → 不同部位类比不同，要精确到部位/恒星。
3. "paipan 排出心宿二在天蝎 10°。" → paipan 不算恒星；示例值也不能当真。
4. "恒星自己会发光，所以比行星更有力。" → 编辑注明确"恒星本身不发光"（R12）。
5. "这颗恒星在你第六宫，所以你会得某病。" → 不作健康判断/诊断。
6. "命中带角宿一，必然富贵/必然灾祸。" → 只作倾向与"添一层色彩"，转 prescience-frame。
7. "Whalley 的强度规则就是托勒密原话。" → 必须标"编辑注"，不冒充正文。
8. "恒星在狮子 0°、火星在白羊 2°，差 2° 所以同度。" → 先看黄经与公式；跨星座要按实际黄经算，不能凭"同度"字样猜。

## 灰色地带

- **古今星位与岁差**：原书的恒星表是古代位置；现代星历给出的是当回归黄道/恒星黄道位置。用户拿现代星位查原书"某星在某星座某部位"时，性质类比照书表，落座与同度按用户历元单独算，不把两者混为一谈。
- **星名对应**：原书用古希腊/拉丁描述与少数别名（Facula、Vindemiator、Spica Virginis…），与今天国际星名并非一一显然；拿不准对应时说明存疑，只对能确认的条目下性质判断。
- **容许度无原书依据**：Tetrabiblos 没有给行星–恒星的具体容许度；本 skill 用 `<1° / 1–6° / >6°` 只是工作区约定，输出中必须声明，用户可自行指定其他容差并重算。
- **编辑注与正文**：R11–R12 来自 Ashmand 脚注中引 Whalley；这层强度规则有用，但证据等级是编辑注（可靠二手），不是托勒密正文。
- **"像 A 且略像 B"的权重**：原文只说类似/部分类似，没有给配比；写"主调偏 A、带 B 的色彩"即可，不量化成 70%/30%。
- **黄道外的星座与"图形象征"**：原文把黄道外星座整组类比（如 Orion 肩部/其他亮星），不是每颗星逐个列名；用户问具体暗星时只能说明原书粒度不到。
