---
name: ptolemy-general-event-eclipse
description: 日月食与彗星等全体性事件的判读。当用户问"这次日月食意味着什么""某年某地的大势""彗星或食相颜色怎么读"时使用。按托勒密四支走：地域（哪些国家城市）、时间（起止与强度）、种类（落在人／兽／作物哪一类）、性质（吉凶由哪颗行星主导），再加颜色与彗星。需要食相类型、最大食时刻、食相黄经、食分/持续时长与可见地等实际数据（来自星历或用户）；盘面只用 tools/paipan.py 实算，不编位置。全程只作倾向性推演，不作灾难预言、不引起恐慌。
input_schema:
  required: [eclipse_or_omen, event_time, relevant_region]
  optional: [eclipse_kind, obscuration_hours, ruling_planet, colours]
output_schema:
  primary: {locality: string, timing: string, quality: string}
  secondary: [kind_affected, colour_comet_note, safety_limit]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 全体性事件判读：地域、时间、种类、性质

**来源**：`sources/tetrabiblos-ashmand.txt`（Ptolemy, *Tetrabiblos*, trans. J. M. Ashmand）BOOK THE SECOND，Ch. V（MODE OF PARTICULAR PREDICTION IN ECLIPSES）、Ch. VI（THE REGIONS OR COUNTRIES TO BE CONSIDERED AS LIABLE TO BE COMPREHENDED IN THE EVENT）、Ch. VII（THE TIME AND PERIOD OF THE EVENT）、Ch. VIII（THE GENUS, CLASS, OR KIND, LIABLE TO BE AFFECTED）、Ch. IX（THE QUALITY AND NATURE OF THE EFFECT）、Ch. X（COLOURS IN ECLIPSES; COMETS, AND SIMILAR PHENOMENA）｜证据等级：firsthand（R 节英文直引，已归一化回书核）｜配套计算单：[references/ptolemy-general-event-eclipse.md](references/ptolemy-general-event-eclipse.md)

## 回答契约

1. **四支一起给**：地域、时间、种类、性质（R2–R5）；缺哪支的数据就标"缺该支数据、不能算"，不拿别的支凑。
2. **数据分两路，互不冒充**：
   - **食相本身的数据**（日/月食、最大食时刻、食相黄经、食分、持续时间、可见地、颜色/彗星观测）必须来自权威星历表或用户提供；`tools/paipan.py` **不算食相**。
   - **排盘数据**（当地上升/中天、七政黄经、整宫位、东出/西没、相位）才由 paipan 实算；没跑出不写数字。
3. **只作倾向推演**：用"按书里的规则，偏向……/较可能……"；不写"某年某日某地必发生某事"，不作确定性预言，不引起恐慌。
4. **不指向现实群体**："种类"只到类别层级（人类、家畜、作物…），不点名任何现实民族、国家、组织或人群。
5. **缺数据就缺**：该支缺数据时明确列出缺项与所需输入，不脑补。

## 触发条件

**应该触发**：
- 用户拿着一次具体的日月食（时间/落点/类型），问"这意味着什么、影响哪些地方"
- 问某次食相的影响"多久、什么时候开始、什么时候最强"
- 问"这次事件落在人、牲畜、作物还是别的哪一类上"
- 问"这次是偏吉还是偏凶，由哪颗行星主导"
- 问食相的颜色、或彗星等天象怎么读
- 问"《四书》第二卷这几章怎么用"（纯文本/方法题，不必有具体事件）

**不应触发**：
- 问的是一片地区的常态性格 → `ptolemy-region-familiarity`
- 问年/季/月的天气与大气状况 → `ptolemy-annual-atmosphere`
- 问"大势与个人谁优先" → `ptolemy-general-particular-scope`
- 要某个人的本命盘 → 本命盘类方法
- 要某场具体灾难 / 某地某日会出什么事的预告 → 本 skill 明令不作此类断言（触发时守边界）
- 只问"日食是什么天文现象"（纯天文学） → 不需要本 skill

## R：原文锚点

以下 12 条均摘自 `sources/tetrabiblos-ashmand.txt`，已按"去标点、只留拉丁字母数字、转小写"归一化后逐字回检。R1–R5 出自 Ch. V；R6 出自 Ch. VI；R7–R8 出自 Ch. VII；R9 出自 Ch. VIII；R10 出自 Ch. IX；R11–R12 出自 Ch. X。

1. "The strongest and principal cause of all these events exists in the ecliptical conjunctions of the Sun and Moon, and in the several transits made by the planets during those conjunctions."（Book II, Ch. V, MODE OF PARTICULAR PREDICTION IN ECLIPSES）
2. "One part of the observations, required in forming predictions in cases of this nature, relates to the locality of the event, and points out the cities or countries liable to be influenced by particular eclipses"（Book II, Ch. V, MODE OF PARTICULAR PREDICTION IN ECLIPSES）
3. "Another branch relates to time, and gives pre-information of the period at which the event will occur, and how long it will continue to operate."（Book II, Ch. V, MODE OF PARTICULAR PREDICTION IN ECLIPSES）
4. "The third branch is generic; and points out the classes, or kinds, which the event will affect."（Book II, Ch. V, MODE OF PARTICULAR PREDICTION IN ECLIPSES）
5. "The last part is specific; and foreshows the actual quality and character of the coming event."（Book II, Ch. V, MODE OF PARTICULAR PREDICTION IN ECLIPSES）
6. "Whatever countries or cities shall be thus found in familiarity with the ecliptical place, will all be comprehended in the event"（Book II, Ch. VI, THE REGIONS OR COUNTRIES TO BE CONSIDERED AS LIABLE TO BE COMPREHENDED IN THE EVENT）
7. "the angles are to be arranged, in every country connected with the eclipse, according to the hour at which the eclipse takes place and the elevation of the pole in that country."（Book II, Ch. VII, THE TIME AND PERIOD OF THE EVENT）
8. "the effect will endure as many years as the obscuration lasted hours, provided the eclipse was solar; but if lunar, a like number of months is to be reckoned instead of years."（Book II, Ch. VII, THE TIME AND PERIOD OF THE EVENT）
9. "should the zodiacal constellations, and those of the ruling fixed stars out of the zodiac, be of human shape, the effect will fall upon the human race."（Book II, Ch. VIII, THE GENUS, CLASS, OR KIND, LIABLE TO BE AFFECTED）
10. "when Saturn may be sole governor, he will produce disasters concomitant with cold."（Book II, Ch. IX, THE QUALITY AND NATURE OF THE EFFECT）
11. "if these colours or hues should be black, or greenish, they portend effects similar to those produced by Saturn’s nature; if white, to those operated by Jupiter; if reddish, to those by Mars; if yellow, to those by Venus; and if of various colours, to those by Mercury."（Book II, Ch. X, COLOURS IN ECLIPSES; COMETS, AND SIMILAR PHENOMENA）
12. "They are displayed in the shape of beams, trumpets, pipes, and in other similar figures, and operate effects like those of Mars and Mercury; exciting wars, heated and turbulent dispositions in the atmosphere, and in the constitutions of men, with all their evil consequences."（Book II, Ch. X, COLOURS IN ECLIPSES; COMETS, AND SIMILAR PHENOMENA）

## I：核心解释

1. **范围与主因**：全体性事件影响城市、地区或整个国家；原文说这类事件最强、最主要的原因在日月合朔的食相及食相期间行星的过运（R1）；同章还提到土/木/火三颗行星的"留"（stationary）也属预兆。个人命盘不在此列。
2. **四支框架（R2–R5）**：① 地域（哪些城市/国家可能被卷入）；② 时间（何时起、持续多久、何时最强）；③ 种类（落在哪一类人/兽/物）；④ 性质（实际性质与吉凶）。四支共用同一食相盘，必须一起给。
3. **地域（Ch. VI，R6）**：看食相发生在黄道何处，按象限与三分性的亲缘规则（Book II Ch. III–IV）找与该处亲缘的国家；城市层面看建城时的上升与日月位置，或食相当时当政者的天顶。凡如此找到的国家与城市都"卷入事件"；但影响**主要**落在与食相同一星座、且食相当地可见的地方（原文 Ch. VI；脚注 [84] 强调"可见"只是主要，不是排除其他亲缘地）。
4. **时间（Ch. VII，R7–R8）**：
   - 先按食相时刻与各地纬度排当地角（就像排本命盘）；记下食分持续的赤道小时数（equatorial hours）。
   - 换算：**日食 = 多少小时 → 多少年**；**月食 = 多少小时 → 多少月**（R8）。Ashmand 脚注 [87] 说月食的"四个月"周期可折为每段约十天（换算参考，非正文）。
   - 起效与最强：食相点近东地平 → 起于头四个月、最强在全程前三分之一；近中天 → 起于第二四个月、最强在中三分之一；近西地平 → 起于第三四个月、最强在末三分之一（Ch. VII 正文）。
   - 中途增损：食相后中途的日月合朔或过运、以及参与行星的晨见（matutine）/留（stationary）→ 增强；夕见（vespertine）/在日光下/半夜上中天 → 减弱（Ch. VII 正文）。
5. **主星与种类（Ch. VIII，R9）**：主星看谁对食相位置与"食相之后那个角"有最多主张；若食之主与角之主不同，两颗都记，食之主居首、另一颗"同掌"；候选多于两颗时取最近角或最具条件者；定星则取最亮、且与当时角成九种相位之一者（Ch. VIII 正文）。种类看食相位置与主星所在星座的"形"：人形 → 人类；陆兽/四足 → 类似形态的动物；爬虫形 → 蛇类；猛兽形 → 猛恶动物；驯兽形 → 家畜；北方陆象 → 地震，南方陆象 → 暴雨；翼形（如天鹰）→ 鸟类（尤供人食者）；游水形（如海豚）→ 海兽与船队；河鱼形（宝瓶、双鱼）→ 河与淡水动物；南船座 → 海与河皆受影响。再叠加季节与角：春 → 藤蔓花果；夏 → 收成与（埃及）尼罗河；秋 → 谷物草药；冬 → 蔬食与候鸟候鱼；东 → 果实、萌芽、少年；中天 → 宗教、君王、中年；西 → 法律、老年、将死者（Ch. VIII 正文）。被影响的比例看食分大小与参与星相对食相位置：夕见对日食、晨见对月食 → 大减；相冲 → 中等；晨见对日食、夕见对月食 → 大增（Ch. VIII 正文）。
6. **性质（Ch. IX，R10）**：由主星的力量与彼此"调和"（contemperament）决定。土星独主 → 与寒同来的祸患（久病、痨、风湿、水病、四日热，以及流放、贫困、忧惧，死者多在年长者）；木星独主 → 一切向好（荣誉、安宁、丰足、君主恩泽）；火星独主 → 与燥同来的祸患（外战内乱、俘杀、猝死、热病出血、火灾旱灾）；金星独主 → 类木星而更柔和（荣华、婚姻、多子、航行顺遂）；水星常伴他星并增其力，兼主贸易技艺、宗教、政事、风俗法律，并生多风天气与雷鸣地动（Ch. IX 正文）。主星与所涉国家亲缘且无阻碍 → 吉者更吉；凶者若有亲缘或受制 → 减轻；无亲缘又无制 → 更烈（Ch. IX 正文）。本命日月或角点与食相时相同或相反的人最受（Ch. IX 正文）。
7. **颜色与彗星（Ch. X，R11–R12）**：食相颜色黑或青绿 → 土星性；白 → 木星性；红 → 火星性；黄 → 金星性；杂色 → 水星性；颜色覆盖整个光体/周边 → 影响该地区大部分；只在某象限 → 只及相应部分。彗星（梁状、喇叭状、管状等）性质似火星与水星，主战乱与大气燥热；其出现时所在黄道部位与尾迹方向 → 受影响地区；星座形状 → 性质与种类；持续时长 → 影响时长；晨见 → 起效早，夕见 → 迟（Ch. X 正文）。
8. **边界**：以上全是古代文本的"倾向/象征"话；本 skill 保留"倾向/较可能"，不改成"某年某日某地必……"，不点名现实群体，不制造恐慌。

## A1：来源应用 — 具体做法与数据路径

### 1) 数据清单（两路）

| 数据 | 来源 | 没有时怎么办 |
|---|---|---|
| 食相类型（日/月）、日期、最大食时刻（UTC） | 权威星历/食相表或用户 | 标缺；不猜 |
| 食相黄经（黄道星座+度分） | 同上 | 标缺；地域/种类/性质支不能算 |
| 食分（magnitude）、食分持续赤道小时数 | 同上 | 时间换算不能算；标缺 |
| 可见地区/路径 | 同上 | 地域支只能给"亲缘"候选，不判"主要影响地" |
| 颜色、彗星观测 | 用户观测或历史记录 | 颜色/彗星笔不能算；标缺 |
| 当地上升/中天、七政黄经、整宫位、东出/西没、相位 | `tools/paipan.py` 实算（在食相最大食时刻、代表地点） | 只讲方法，不报该地支 |

### 2) 命令（仓库根目录；Windows 必须 `-X utf8`）

```bash
python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ \
  --lat LAT --lon LON --place "CITY"
```

- `--date/--time` 填最大食时刻换算到当地时区的日期时间；`--tz` 填该地时区偏移；每个相关地点各跑一次（因为要按当地纬度排角，R7）。
- 缺 `pymeeus` 时：`python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus`。
- 回显字段：上升/中天黄经与星座度数、七政黄经与星座度数、整宫位、东出/西没、6° 容许度相位。**没有**：食相类型、食分、食相持续时长、食相黄经（需由星历给出，通常与太阳/月亮黄经一致）、可见地、留/逆行、颜色、彗星位置。
- 只有日期无时刻 → 不能算当地角；只有时段 → 当地角标"未校正"。

### 3) 计算

- **时间换算（R8）**：日食 `年数 = 食分持续的赤道小时数`；月食 `月数 = 小时数`（Ashmand 脚注 [87]：月食的"四个月"周期可折为每段约十天，仅作参考）。
- **食相点相对角**：设星历给出的食相黄经为 λe，paipan 回显的当地上升为 ASC、中天为 MC、下降为 DSC = (ASC + 180) mod 360。算 `d_e = circdist(λe, ASC)`、`d_m = circdist(λe, MC)`、`d_w = circdist(λe, DSC)`（`circdist(a,b) = abs((a − b + 180) % 360 − 180)`），最小者判为"近东地平 / 近中天 / 近西地平"（这是把原文的"near the eastern horizon / mid-heaven / western horizon"操作化；原文说的是当时角的位置，需按当地实际排角）。
- **增损**：paipan 的"晨见/东出（matutine）"与"昏见/西没（vespertine）"可作参与行星晨/夕见的依据；"留（stationary）"与"在日光下"则需星历或与太阳角距，paipan 不直接给 → 标"需补充数据"。
- **主星**：从 paipan 回显可得七政所在星座/度数/宫位与相位；对"食相黄经"与"食相后之角"的庙/旺/三分性/界主张要结合 `ptolemy-dignities` 的查表（本 skill 不重造表）；星历或参考文献给出当时与角成相的恒星 → 按 Ch. VIII 规则列入。

### 4) 算例（公式演示；食相黄经为假设值）

样本排盘（1994-11-10 07:30 UTC+8，江西上饶）回显：上升 240.0695°（射手 00°04′）、中天 157.6903°（处女 07°41′）；太阳 227.3390°、月亮 313.8985°、水星 207.9962°、金星 212.6298°、火星 141.5873°、木星 231.3217°、土星 338.1930°。**假设**某食相黄经 λe = 225.0000°（仅演示算术，不是任何真实食相的数据）：

- 距上升：`|225.0000 − 240.0695| = 15.0695°`
- 距中天：`|225.0000 − 157.6903| = 67.3097°`
- 距下降（60.0695°）：`164.9305°`（取圆周最小角距）
- 最近的是上升 → 按工作区操作化判为"近东地平" → 起效头四个月、最强在前三分之一。
- 若该食是日食且食分持续 2.5 小时 → 影响约 2.5 年；若是月食 → 约 2.5 个月。

**不要把假设的 225.0000° 当作真实食相数据**；实际解题时用食相表给出的 λe 代入。

## A2：典型触发场景

1. 用户拿着某次日食/月食的时刻、食相黄经与可见区域，问"这意味着什么、影响哪些地方"
2. 问"这次影响持续多久、什么时候开始、什么时候最强"
3. 问"这次事件落在人身上，还是牲畜/作物上"
4. 问"这次偏吉还是偏凶、由哪颗行星主导"
5. 问"食相颜色发红发黄、旁边有颗彗星，怎么读"
6. 纯文本："《四书》第二卷讲食相的四支是哪四支？"（不必有具体事件）

## E：执行步骤

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 锁定事件与请求类型 | 食相类型、最大食时刻、食相黄经、食分/时长、可见地；用户问的是哪几支 | 数据清单与缺项；请求类型（具体事件 / 方法题） |
| 2 取盘面数据（paipan） | 最大食时刻、时区、相关地点经纬度 | 当地上升/中天、七政黄经与宫位、东出/西没、相位；λe 到三点的角距 |
| 3 第一支：地域 | 食相黄经 + 亲缘规则 + 可见地 | 候选亲缘国家/城市；主次区分（同星座 + 可见者为主要） |
| 4 第二支：时间 | 持续赤道小时数 + 角关系 + 参与行星状态 | 持续量级（年/月）；起效期与最强段；增损说明 |
| 5 第三、四支：种类与性质 | 食相/主星所在星座形状、季节、角；主星及调和 | 类别层级（人/兽/鸟/鱼/作物…）；偏吉/偏凶 + 主星 + 性质 |
| 6 颜色/彗星 + 收口 | 颜色/彗星观测（可选）；以上结果 | 颜色配星/彗星一笔 + schema 字段 + 安全边界句 |

1. **锁定事件与请求类型**
   - 输入：eclipse_or_omen、event_time、relevant_region；可选 eclipse_kind、obscuration_hours、ruling_planet、colours。
   - 输出：数据清单（有/缺）；请求是具体事件还是方法题；四支中哪些可算。
   - 🔴 **CHECKPOINT**：缺食相类型或最大食时刻或相关地点 → 先追问；给不出就明说"前提不足（需大致时空信息）"，不排盘、不推演。缺食相黄经/食分/时长 → 相应支标"缺数据，不能算"。
   - **如果用户要的是"某年某地必发生某事"的预告** → 先说明本 skill 只作四支的倾向推演、不作确定性预言，再问是否仍要看象征层四支；不迎合灾难预告。
   - **如果只是纯方法题** → 直接讲四支与数据要求，不必排盘；不追问事件数据。

2. **取盘面数据（paipan，只用实算）**
   - 输入：最大食时刻（换算到当地时区）、地点经纬度、时区。
   - 输出：该地点的上升/中天黄经与星座度数、七政黄经与星座度数、整宫位、东出/西没、相位；再算 λe 到 ASC/MC/DSC 的角距。
   - 命令见 A1 第 2 节与 [references/ptolemy-general-event-eclipse.md](references/ptolemy-general-event-eclipse.md)；每个相关地点各跑一次（R7）。
   - 🔴 **CHECKPOINT**：食相类型/食分/持续时长/食相黄经/可见地/颜色/彗星位置一律不从 paipan 编；只引星历或用户给的数据。速度慢/时区错会导致角错——核对 `--tz` 与当地日期。
   - **如果 paipan 失败/缺 pymeeus/用户没给经纬度** → 只做文本/方法层面的说明；不报具体角与行星位置；缺的支标"待补数据"。
   - **如果用户给的食相时刻与排盘时间不一致** → 以星历/用户给的时刻为准并注明来源；不擅自改时刻。

3. **第一支：地域**
   - 输入：食相黄经（星座+度）、相关地区、可见地信息。
   - 输出：与食相位置亲缘的国家/城市候选；标出其中与食相同星座、且当地可见者为主要（R6 + Ch. VI）。
   - 亲缘表（Book II Ch. III–IV 的象限/三分性对应）不在本 skill 的 R 节内，需要时按书表查；本 skill 不凭记忆编国名清单。
   - 🔴 **CHECKPOINT**：用户想据此点名某个具体城市"要出事" → 改述为"按书里的亲缘规则，与该处相应的地方是……"，并声明只作象征层、不构成对任何地方的预警。
   - **如果拿不到亲缘表/可见地数据** → 只说明"地域支需要食相黄经与亲缘规则、可见地"，不硬报城市。

4. **第二支：时间**
   - 输入：食分持续的赤道小时数（星历/用户）、食相点相对当地角的位置（步骤 2）、参与行星的晨/夕见与留状态。
   - 输出：持续量级（日食→年；月食→月）；起效期（头/第二/第三四个月）与最强段（前/中/后三分之一）；增损说明。
   - 照 R8 与 I.4。
   - 🔴 **CHECKPOINT**：用户把"小时数 = 年数"当成精确预言 → 标明这是书里的象征换算，只作量级参考；不把它换算成"某年某月某日一定有某事"。
   - **如果缺持续小时数** → 时间支的"持续量级"不能算；可给起效段与最强段的相对描述（东/中/西），并标缺项。
   - **如果食相落在角附近难以归类** → 写出到三点的角距，说明按操作化规则归为哪一类；不硬选一个模糊词。

5. **第三、四支：种类与性质**
   - 输入：食相位置与主星所在星座及其形状；季节与角；主星（对食相位置与角的主张最多者；不同则食之主为首、角之主同掌）；主星之间的调和；与所涉地区的亲缘/受制。
   - 输出：种类（只到类别层级：人类/家畜/野兽/蛇/鸟/海兽/河鱼/作物等）；性质（偏吉/偏凶 + 主星 + 性质描述，如"寒性祸患/燥性祸患/向好"）。
   - 照 R9–R10 与 I.5–I.6；主星判定引用 Ch. VIII 规则；吉凶描述用原文的类别，不扩展到具体事件。
   - 🔴 **CHECKPOINT**：牵出战争、瘟疫、饥荒、死亡等灾难内容 → 明说"这是象征层的倾向性推演，不是对具体事件的预告，也不引起恐慌"；用"按书里说法，这类征象偏向……"的措辞，不写"将会死多少人"。
   - 🔴 **CHECKPOINT**：用户想把它指向某群具体的人 → 只给类别层级，不点任何现实民族、国家、组织或人群。
   - **如果主星无法唯一确定** → 给出食之主与角之主两颗（食之主为首）及其混合性质，不硬断一颗。
   - **如果缺食相黄经或主星数据** → 该支标缺，不编主星与性质。

6. **颜色/彗星与收口**
   - 输入：食相颜色/彗星观测（可选）；前五步结果。
   - 输出：颜色配行星（黑/青绿→土；白→木；红→火；黄→金；杂→水）与覆盖范围；彗星按火星·水星性质、持续与晨/夕见给一笔；`locality`、`timing`、`quality`、`kind_affected`、`colour_comet_note`、`safety_limit` 填齐。
   - 🔴 **CHECKPOINT**：用户要求"给个准话，会不会出事" → 拒绝确定性预言，回到四支的倾向性表述；不写"必然/一定"。
   - **如果没有颜色/彗星数据** → 明确写"未提供颜色/彗星观测，未判此项"；不编观测。
   - **如果输出漏了某支** → 回到对应步骤补齐；四支不齐不交付。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 典型表现 | 退回动作 |
|---|---|---|
| 只答一支 | 只说了吉凶，没给地域/时间/种类 | 回到四支框架，把缺的支补齐或标缺数据。 |
| 把倾向写成预言 | "某年某地必然发生灾难" | 保留书里的倾向语气，去掉"必然/注定"；转 `ptolemy-prescience-frame`。 |
| 缺时空锚点硬算 | 没时刻没地点就给结论 | 回到步骤 1 的 CHECKPOINT：先要大致时空信息。 |
| 拿 paipan 编食相数据 | "paipan 算出食分 0.8、食相黄经……" | 回到步骤 2：paipan 不算食相；食相数据只来自星历或用户。 |
| 编行星/恒星位置 | 没跑排盘却写"当地上升在……" | 回到步骤 2：没实算就不报；只讲方法。 |
| 精确化年数 | 把"小时=年"当成准数或具体日期 | 说明这是象征换算，只作量级参考。 |
| 指向现实人群 | 把"种类"落到某个真实族群体 | 只给类别层级，不点具体人群。 |
| 引发恐慌 | 用战争/瘟疫/死亡渲染 | 走安全兜底：明说不作预言、不引起恐慌；降调。 |
| 越界到地区常态 | 用本 skill 给一片地区定性格 | 转 `ptolemy-region-familiarity`。 |
| 越界到年运气候 | 用本 skill 报某年雨水收成 | 转 `ptolemy-annual-atmosphere`。 |
| 颜色/彗星硬凑 | 没有观测却给颜色或彗星解读 | 标"未提供，未判"；不编观测。 |

**如果 X 失败 → Y**：
- **如果缺食相时刻/地点 → 先追问；给不出就停，说明前提不足，绝不硬排盘。**
- **如果缺食相黄经/食分/时长/可见地 → 相应支标"缺数据"；只给其余支，不补造。**
- **如果 paipan 跑不起来 → 不报当地角与行星位置；只做方法说明或基于用户已给盘面数据的部分。**
- **如果用户逼"会不会打仗/死人" → 拒绝确定性预言，改回四支的倾向措辞并加"不引起恐慌"语句。**
- **如果用户要求点名某民族/国家/城市 → 拒绝指向现实群体/地点，只给类别与亲缘规则。**
- **如果用户拿现实灾难来"印证" → 说明这是回溯性附会，不承认对具体事件的预告能力。**

**边界规则**：
1. **四支一起给**：地域、时间、种类、性质（R2–R5）；缺数据就标缺，不拿别的支凑。
2. **数据两路**：食相数据只来自星历/用户；盘面数字只来自 paipan 实算或用户提供的盘面。不编位置、不编食相参数。
3. **只作倾向**：全程"倾向/较可能/按书里说法"，不作确定性预言；小时→年/月仅作象征量级。
4. **不瞄准现实群体/地点**：种类只到类别层级；不借本 skill 对任何现实地点、国家或人群发出警报或标签。
5. **与相邻 skill 分工**：层次取舍 → `ptolemy-general-particular-scope`；地区常态 → `ptolemy-region-familiarity`；时令气候 → `ptolemy-annual-atmosphere`；个人命盘 → 本命盘类方法（且本 skill 不读个人盘）。
6. **安全兜底**：涉及天灾、灾异、战争、瘟疫等群体性内容时，只作倾向性推演，**不作预言、不引起恐慌**。涉及就医、心理危机时只做提醒与陪伴，指向专业资源（急救 120、心理援助 12356）。

**自查清单**：
- [ ] 四支（地域、时间、种类、性质）都给了，或缺的支标了"缺数据"
- [ ] 食相类型/时刻/黄经/食分/时长/可见地的来源写明；没有拿 paipan 冒充
- [ ] paipan 的数字都来自实际回显；λe、食分等没有编造
- [ ] 时间换算标明是象征量级；角距归类写了依据
- [ ] 种类只到类别层级，没有点现实人群/国家/城市
- [ ] 颜色/彗星没有数据就标未判；没有编观测
- [ ] 结尾有"仅象征层倾向，不作预言、不引起恐慌"的边界句

## 📖 练习手册

1. **四支拆解**：拿一次公开的日食参数（食相表可查），分别写出地域、时间、种类、性质四支各一句；缺数据的支写"缺"而不是编。
2. **用词练习**：把你写的四支里所有"必然/一定/会发生"改成"倾向/较可能/按书里说法"，感受语气差别。
3. **角距演算**：用本文算例数据（λe = 225.0000°、ASC 240.0695°、MC 157.6903°、DSC 60.0695°）重算三个角距，确认最近为上升；再把 λe 改成 60.0000° 重算一次（答案：近下降/西地平）。
4. **颜色配星**：默写五色配五星（黑青绿→土、白→木、红→火、黄→金、杂→水）。
5. **数据缺口表**：对"这次日食对我的城市意味着什么"列出缺哪些数据、哪些能从 paipan 算、哪些必须来自食相表。

## 🚫 反例黑名单（不要做的事）

1. **把倾向写成灾难预告** → "某年某地必然发生灾难"：违背只作倾向的边界，也违背"不作预言、不引起恐慌"。
2. **只答吉凶、不给其余三支** → 违背四支框架（R2–R5）。
3. **把"种类"指向现实族群/国家/城市** → 只到类别层级。
4. **没有时空信息也照算** → 前提不足，先追问。
5. **用小时数下精确年限或日期断言** → 只作象征量级。
6. **拿 paipan 编食相数据** → "paipan 算出食分/食相黄经/可见地"；它不算食相。
7. **没有颜色/彗星观测却给颜色/彗星解读** → 标未提供，不编观测。
8. **把某次现实灾难回头套成"书里早说了"** → 回溯性附会，不承认预告能力。

## 灰色地带

- **可见与不可见**：原文说与食相黄道位置亲缘的所有国家都"卷入事件"，但影响**主要**落在能看见食相的地方（Ch. VI 脚注 [84] 明确这是"主要"，不是"只有"）。遇到"看不见算不算"时，按"亲缘皆列、可见者为主"分主次，并标明依据。
- **多颗行星争夺主导**：无法选出一颗独主时，按 Ch. VIII 记两颗（食之主为首、角之主同掌），说明混合性质，不硬断一颗；候选多于两颗时取最近角/最具条件者，并写明取舍。
- **月食的时段换算**：Ashmand 脚注 [87] 说太阳食的"四个月"周期在月食可折为每段约十天；这是编辑注，不是正文。用与不用都要标明来源。
- **角距归类的操作化**：原文说"near the eastern horizon / mid-heaven / western horizon"，本 skill 用"λe 到 ASC / MC / DSC 的最小角距"来归类；这是工作区操作化，具体边界情形（角距相近）应写出数值并说明未硬选。
- **食相落座与岁差/黄道**：食相黄经用星历的回归黄道（tropical）坐标，与 paipan 的黄经口径一致；若用户提供的是恒星黄道（sidereal）数据，须先统一口径，否则角距全错。
- **亲缘表不在本 skill**：Book II Ch. III–IV 的区域亲缘表本 skill 未重印；需要地域支时按原书表查，不能凭记忆编国名。缺表就只给"需要查亲缘表"的说明。
- **个人层面的"最受"**：Ch. IX 说本命日月/角与食相配置相同或相反者最受，但本 skill 不读个人盘；如用户追问"是不是我"，只解释原文条件，不替其本命盘下定论。
