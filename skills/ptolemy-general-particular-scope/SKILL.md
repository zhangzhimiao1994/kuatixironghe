---
name: ptolemy-general-particular-scope
description: 通用与特定之分的取舍。当用户问“该先看大势还是先看个人”“国族与时代的大势怎么压过个人”“这层象征分析从哪儿入手”，或想让星盘类象征材料别滑向命定论时使用。先按《Tetrabiblos》第二卷第一章把对象分成通用（国族、地域、城市）与特定（个人）两支，说明通用优先的三条理由，再把通用支落到“地域亲缘”与“日月食、行星过运”两个要点，并把整套推演限定在自然理性之内。
input_schema:
  required: [analysis_question, subject_type]
  optional: [time_hint, region_hint]
output_schema:
  primary: {layer_split: string, priority_note: string, entry_point: string}
  secondary: [two_essentials, safety_limit]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 通用与特定之分：先定层次，再谈个人

**主来源**：《Tetrabiblos》Book II, Ch. I “General Division of the Subject”（Ashmand 英译本，`sources/tetrabiblos-ashmand.txt` L2880–L2944）｜**证据等级**：firsthand（R 节原文逐字回书核）。

**配套速查**：[references/ptolemy-general-particular-scope.md](references/ptolemy-general-particular-scope.md)（来源地图、分层记录表、数据与边界核对单）。

**这套口径只做一件事**：先把“通用 / 特定”分层，定下先看哪一层、从哪两个入口下手。具体地域画像、日月食判读、年季气候与个人本命，分别交给下游 skill；本 skill 不越位给具体事件结论。

## 触发条件

**输入门槛**：框架题只需用户的问题与对象；若要“落盘”到某人的盘，须有出生日期、当地时间、时区、地点（经纬度）。两者分开处理，缺盘面时只做框架分层。

**应该触发**：
- 用户把“今年大环境不好”和“我个人怎么办”揉在一起，问先看哪一层。
- 用户问“一个地方、一个时代的大势，是不是压得过个人”，想理清主次。
- 用户手里有国族、地域、城市或时代材料，问“这层象征分析从哪儿入手”。
- 用户问“general / particular、universal / genethliacal 怎么分”，或要求核对第二卷开篇的原文依据。
- 用户担心占星推演滑向命定论，要求先立“只谈倾向、不作必然”的边界。
- 用户要给一份跨体系材料排“先大势、后个人”的阅读顺序。

**不应触发**：
- 用户要具体地域的性格、体质或风俗画像 → `ptolemy-region-familiarity`。
- 用户给了一个具体日月食，问落区、时间、性质 → `ptolemy-general-event-eclipse`。
- 用户问年、季、月天气、冷热、丰歉 → `ptolemy-annual-atmosphere`。
- 用户只要某个人的本命盘总纲或某主题细节 → `ptolemy-nativity-framework` 或对应主题 skill。
- 用户只要一句“这事会不会发生 / 哪年发生” → 本 skill 只定层次、入口与边界，应转相应专项。
- 用户只问“占星准不准”的泛泛争论，没有材料层级问题 → 普通问答，不启动本 skill。

## R：原文锚点

1. “care shall be taken to confine the whole doctrine within the limits of natural reason.” — Book II, Ch. I “General Division of the Subject” (`sources/tetrabiblos-ashmand.txt` L2891~L2892).
2. “The foreknowledge to be acquired by means of Astrology is to be regarded in two great and principal divisions. The first, which may be properly called General, or Universal, concerns entire nations, countries, or cities; and the second, denominated Particular, or Genethliacal, relates to men individually.” — Book II, Ch. I (L2894~L2898).
3. “In considering these respective divisions, it seems proper to give priority to that which has the more general application and influence” — Book II, Ch. I (L2900~L2902).
4. “general events are produced by causes greater and more compulsatory than the causes of particular events” — Book II, Ch. I (L2902~L2903).
5. “natures of more extended potency must invariably control those which are more limited in action” — Book II, Ch. I (L2904~L2905).
6. “particular events, or individual affections, are comprehended in those of general influence.” — Book II, Ch. I (L2906~L2907).
7. “It is therefore especially necessary, in desiring to investigate particular events, to treat first of those which are general.” — Book II, Ch. I (L2907~L2909).
8. “Again, general events are subdivided according to their operation upon entire countries, and upon certain cities or districts: one sub-division being regarded as affecting entire countries, and the other certain cities or districts only.” — Book II, Ch. I (L2913~L2916).
9. “war, pestilence, famine, earthquakes, inundations, and other similar visitations being dependent on such greater and more important causes, as arise only after considerable periods” — Book II, Ch. I (L2917~L2920).
10. “while slighter causes, arising more frequently, have reference only to the revolution of the seasons; their greater or less variation in cold and heat; the severity or mildness of the weather; the occasional abundance or scarcity of provisions; and other like occurrences.” — Book II, Ch. I (L2920~L2924).
11. “the appropriate familiarity of the zodiacal signs and the fixed stars with the several regions which may be concerned” — Book II, Ch. I (L2931~L2933).
12. “the eclipses of the Sun and Moon, and such transits as may be made by the planets, when matutine, and in their respective stations.” — Book II, Ch. I (L2934~L2936).

## I：核心解释

1. **先认两支**：全书把占星所能获得的“预知”分为两大支：General / Universal 管整片国族、国家、城市；Particular / Genethliacal 管个人。分层的依据是**对象范围**，不是问题听起来“大不大”（R2）。
2. **通用优先的三条理由**：①通用事件的原因更大、更具强制性（more compulsatory）；②作用范围更广的本性会支配作用范围更小者；③个人事件被包含在通用影响里（R4–R6）。因此，想查个人事件，操作上先处理通用事件（R3、R7）。
3. **通用支内部再分两层**：按对象分“整片国土”与“某些城市或地区”；按成因分“战争、瘟疫、饥荒、地震、洪水等大原因、长周期”与“季节寒暑、天气、物产丰歉等较轻原因、较频繁”。范围更大的“整片国土＋大原因”排在前面（R8–R10）。
4. **通用支的两个入口**：①黄道十二宫、恒星与相关地域的“亲缘 / familiarity”；②在该天区出现的征象：日月食，以及行星晨见（matutine）与留驻（stations）时的过运（R11–R12）。这两项分别交给地域、日月食、年季气候三个下游 skill，不在本 skill 内展开具体读法。
5. **自然理性是方法边界**：原文要求把整套学说限定在 natural reason 之内。落到输出，就是只谈条件、层次、倾向与较大可能，不给“必然 / 注定 / 逃不掉”的命定语（R1）。
6. **本 skill 与下游的分工**：本 skill 输出 `layer_split`（两支各是什么）、`priority_note`（为什么通用先）、`entry_point`（下一步进入哪个入口）、`two_essentials`（两项数据是否齐）与 `safety_limit`（边界句）。具体判断在 region / eclipse / atmosphere / nativity 等 skill 中完成。
7. **缺锚点就停**：谈“大势”至少要有**大致时段**与**地点/区域**；个人落盘至少要有出生日期、时间、地点。缺项时停在框架层，标 `[缺时段]`、`[缺地点]`、`[缺出生时刻/经纬度]`，不拿想象补齐。

## A1：来源应用

- **做一张分层卡**：把用户原问题拆成“对象 / 时段 / 地区 / 关键句”。对象若同时含群体与个人，就拆成两条：`General: …`、`Particular: …`。不要用一个“整体来看”把两层糊在一起。
- **写优先理由**：只写书中三条理由（更大且更具强制性的原因；更广作用范围支配更小者；个人包含于通用影响），不要追加“所以个人努力没意义”这类推论。三条理由之外要补充时标“（补充）”。
- **通用支落两小类**：先问对象是“整片国土”还是“某些城市/地区”，再问所谈现象是“长周期大原因”还是“季节、天气、物产等较轻原因”。输出成两行：`对象层级：…`、`成因层级：…`。
- **给下游入口**：①地区与宫位/恒星亲缘 → `ptolemy-region-familiarity`；②日月食 → `ptolemy-general-event-eclipse`；③年季气候、寒暑、丰歉 → `ptolemy-annual-atmosphere`；④个人本命 → `ptolemy-nativity-framework`。入口一次列全，但不替下游抢答。
- **个人落盘前先取真盘**：若问题确实要落到个人盘，先用工具取真实黄经、上升、中天与整宫位置，再交给个人主题 skill。工具输出没有的字段（如福点、恒星、尊贵状态、精确宫位）标 `[工具未给]`，不从记忆补数。
- **用边界句收口**：最终给一句 `safety_limit`，把结论限定在自然理性与倾向层，不把古代分类升级成现实群体断言。

## A2：典型触发场景

- 用户手里同时有“今年大环境”与“我个人该怎么办”的材料，问先看哪一层。
- 用户争论“时代的一粒灰，落到个人头上就是一座山”，想把这种关系按占星文本理清。
- 用户要做一份国家、地区、城市或时代的象征分析，卡在入口：先查地域亲缘，还是先看日月食与行星过运。
- 用户准备分析自己的本命，却同时想确认“是不是该先看时代大势”；需要排先后并说明两层如何衔接。
- 用户要求给一份跨体系分析加“只谈倾向、不作必然”的方法边界。
- 用户的材料只有“看看大势”，没有时间与地点；需要识别前提不足并停在框架层。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 识别问题与分层 | 用户原问题、对象、已给材料 | 事实复述 + `General` / `Particular` / `Mixed` 判定 |
| 2 过数据门槛 | 时段、地区、出生日期/时间/地点（若落个人盘） | 已齐字段与 `[缺…]` 清单 |
| 3 说明通用优先 | 第 1–2 步的分层与事实 | `priority_note`（三条理由，标 R4–R6） |
| 4 把通用支落到两小类与两入口 | 对象范围、成因层级、时段与地点 | 对象/成因层级 + `two_essentials` + 下游路由 |
| 5 个人落盘（仅 Mixed / Particular） | 出生数据、`tools/paipan.py` 的真实输出 | 个人盘数据摘要；缺盘则留白，不报配置 |
| 6 收口与交接 | 以上结果 | `layer_split` / `entry_point` / `safety_limit` + 一个下一步 |

1. **识别问题与分层**　输入：用户原问题、对象、已给材料 → 输出：事实复述 + `General` / `Particular` / `Mixed` 判定。先用一句话复述用户给的具体材料（哪一年、哪地、哪个群体、哪个人），再按 R2 判定 `General`、`Particular` 或 `Mixed`。`Mixed` 必须拆成两条并列问题，不可只说“综合看”。
   🔴 **CHECKPOINT**：若用户没有给出任何具体对象，只说“看看大势” → 停在分层框架，输出“需要具体区域与大致时段”，不展开吉凶。
   **如果对象未能判定为群体还是个人** → 把两种读法并列，标明各自所需材料；不替用户选边。

2. **过数据门槛**　输入：时段、地区、出生日期/时间/地点（若落个人盘） → 输出：已齐字段与 `[缺…]` 清单。通用支至少要有 `[地区]` 与 `[大致时段]`；特定支至少要有出生日期、当地时间、时区与经纬度。逐项对照 [references/ptolemy-general-particular-scope.md](references/ptolemy-general-particular-scope.md) 写“已给 / 待补”。若用户只要框架，不要求补齐；若要结论，缺项就停。
   🔴 **CHECKPOINT**：若既无地点也无时间锚点 → 只输出框架与需要补的数据，不给任何“某地将如何”的倾向。
   **如果用户只给地区、不给时段** → 可以列出地域亲缘入口，但把时段相关内容标 `[未定]`，不推断具体年份或事件。

3. **说明通用优先**　输入：第 1–2 步的分层与事实 → 输出：`priority_note`（三条理由，标 R4–R6）。用原文三条理由写 `priority_note`：更大且更具强制性的原因、更广作用范围支配更小者、个人包含在通用影响中（R4–R6）；再引 R3、R7 说明操作次序是“先通用”。不要把优先说成“个人不重要”或“个人命定”。
   🔴 **CHECKPOINT**：若用户把“通用优先”理解成“个人做什么都没用” → 改写为“先看约束条件，再看个人在约束中的位置”；明确这是阅读次序，不是价值排序。
   **如果用户要用个人盘推翻通用层** → 先保留通用层作为约束，再让个人盘说明其具体处境；两层冲突时并列呈现，不互相消音。

4. **通用支落到两小类与两入口**　输入：对象范围、成因层级、时段与地点 → 输出：对象/成因层级 + `two_essentials` + 下游路由。按 R8–R10 写两行——`对象层级：整片国土 / 某些城市或地区`；`成因层级：长周期大原因 / 季节等较轻原因`。然后列两个要点：①地区与黄道宫、恒星的亲缘（R11）；②该天区的日月食与行星晨见、留驻过运（R12）。给 `entry_point` 和下游 skill；本步不落笔具体国家性格、不作灾害预言。
   🔴 **CHECKPOINT**：若用户直接索要“明年某国会不会战争/饥荒” → 只给层次、入口与所需数据，说明需由专项 skill 核条件；不把古代大原因清单当作现实事件预报。
   **如果既无地区亲缘材料也无天象征象** → `two_essentials` 两项都填 `[缺]`，保留入口，不凭常识补写。

5. **个人落盘（仅 Mixed / Particular，且要具体盘面）**　输入：出生数据、`tools/paipan.py` 的真实输出 → 输出：个人盘数据摘要（缺盘则留白，不报配置）。先确保有出生日期、当地时间、时区、经纬度。在包根运行（Windows 控制台加 `-X utf8`）：
   ```bash
   python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "出生地"
   ```
   只引用工具返回的上升、中天、七政黄经/星座、整宫位、日月角距、6° 内相位；工具不输出福点、恒星、尊贵或精确象限，写 `[工具未给]`。若只知“辰时”等时段，可用时段中点排盘，但把上升/中天标“未校正”；只知日期则不给上升、中天与宫位。
   🔴 **CHECKPOINT**：若缺出生时间、经纬度，或 `paipan.py` 失败 → 不报任何个人盘面配置；只做框架层，并提示装依赖/补数据后重跑。
   **如果工具只返回部分字段** → 用到缺字段的个人判断一律留白；不要把太阳/月亮星座当成上升或宫位。

6. **收口与交接**　输入：步骤 1–5 结果 → 输出：`layer_split` / `entry_point` / `safety_limit` + 一个下一步。按 schema 回填 `layer_split`、`priority_note`、`entry_point`、`two_essentials`、`safety_limit`。写一句“本轮先看哪一层、下一步补什么或进哪个 skill”，再加一条用户可做的核对动作。最后按 R1 把 `safety_limit` 写成自然理性边界：只作条件与倾向阅读，不作必然结论。
   🔴 **CHECKPOINT**：若成稿出现“注定 / 必然 / 逃不掉 / 一定会” → 改回条件句，并检查是否把下游专项结论抢写进本框架。
   **如果用户要求“直接给结论”** → 给可核实的条件清单与最接近的下游 skill；把缺少的输入列出来，不用模糊安慰代替。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 具体表现 | 处理（回到哪一步） |
|---|---|---|
| 把框架当结论 | 只做了分层，就写“某国明年必乱” | 回第 4 步；具体判断交下游专项，并核数据 |
| 通用结论硬套个人 | 用“某地区的人都如何”断言某个具体人 | 回第 1、5 步；通用层只作约束与背景，个人须另看其盘 |
| 缺时空锚点硬推 | 只有“看看大势”就开始断吉凶 | 回第 2 步；只列框架与 `[缺地区]` `[缺时段]` |
| 把优先次序说成命定 | “大势压过一切，个人努力没用” | 回第 3 步；用 R4–R6 说明次序，不作价值判断 |
| 抢答下游专项 | 在本 skill 里写具体地域性格、日月食落区或年景 | 回第 4 步；只给入口与路由 |
| 编造盘面配置 | 无盘却写“你上升在某座、某星在第几宫” | 回第 5 步；跑 `tools/paipan.py` 或留白 |
| 把古代地域描述当现实事实 | 用古书的民族/气候描述评价真实群体 | 回第 4 步；地区画像仅作文本象征，转 region skill 并保留边界 |
| 假造“自然理性”许可 | 用“自然理性”包装灾难预告或必然断语 | 回第 6 步；改成条件、概率与可核数据 |

**如果 X 失败 → Y（全局回退）**
- **如果对象层级未能判定 → 并列 `General` 与 `Particular` 两种读法，标明各缺什么，不选边。**
- **如果时段或地点缺失 → 只给框架，补数据后再进入下游；不用常识补年份或地域。**
- **如果个人盘数据不足或工具失败 → 只给通用层与所需字段；不猜上升、宫位、相位。**
- **如果用户情绪被“大势”压得焦虑 → 先承认压力，再把“大势”拆成可核条件与个人可控行动；不放大宿命感。**
- **如果问题转入医疗、法律、财务或人生重大决定 → 保留框架说明，现实决定交相应专业意见，不以星盘替代。**

**边界规则**
1. 本 skill 只管“分层、优先理由、两入口与边界”，不产出地域、天象、年景或个人的具体判词。
2. 通用优先是**操作次序**（先看约束条件），不是“个人无足轻重”的价值判断。
3. 所有结论只到条件与倾向层；涉及群体灾难、疫情、战争等，只作历史文本的框架说明，不作现实预言或恐慌传播。
4. 数据不足就留白；工具未输出的字段标 `[工具未给]`，不用记忆补齐。
5. 隐私：不把用户的地点、出生信息或健康信息当公开材料转述；输出只写分析必需字段。

**用户自查清单**
- [ ] 我先复述了用户的具体问题，并分清通用 / 特定 / 混合？
- [ ] 我用书里三条理由说明通用优先，没有把它说成命定？
- [ ] 通用支落到了“对象/成因”两小类与“地域亲缘 / 天象”两入口？
- [ ] 时空锚点或出生数据不足时，我停在框架层并标缺项？
- [ ] 我没抢写下地域、日月食、年景或个人的具体结论？
- [ ] 结尾有自然理性与“只谈倾向”的边界句？

## 📖 练习手册

1. **三题分层**：写三个真实问题（例如“今年行业景气如何、我该不该跳槽”“这座城市的性格”“明年某次日食”），逐个标 `General` / `Particular` / `Mixed`，并写出缺哪个锚点。
2. **三条理由改写**：把“通用先看”改写成三句条件句，每句对应 R4、R5、R6；删掉所有“注定、必然、逃不掉”。
3. **入口配对**：给六个问题分别配 `region`、`eclipse`、`atmosphere`、`nativity` 或“暂不进入”的下游，说明为什么。
4. **数据对照**：用 `tools/paipan.py` 跑 `docs/排盘与星历.md` 的示例盘，只抄回工具字段，列出“工具未给但某下游可能需要的三项数据”。

## 🚫 反例与黑名单

1. **“大环境不好，所以你一定找不到工作。”** → 把通用层直接套成个人结论；个人须回到自身条件与盘面，且只谈倾向。
2. **“书里说战争、瘟疫由大原因产生，所以明年必有灾难。”** → 把古代成因分类当现实预报；本 skill 只给入口，不作事件断言。
3. **“没有年份没有地点，先随便说个大势。”** → 缺锚点硬推；回到数据门槛。
4. **“通用优先，所以个人努力没有意义。”** → 把操作次序说成价值判断或命定论。
5. **不跑盘却写“你的上升、宫位、福点如何”。** → 编造配置；要么运行工具并只抄真实字段，要么标缺。
6. **把古书的民族 / 气候描述当对现实群体的鉴定。** → 古代象征文本不是现实人群事实；转 region skill 也须保留此边界。
7. **借“自然理性”之名给灾难预告。** → 边界词不给预测许可；回到条件句与可核数据。

## 灰色地带

- **企业、球队、社团算通用还是特定**：书里只列“国族/地区/城市”与“个人”。可按“它影响的范围更接近整片群体还是单个人”归支，并在输出中标“（补充：对象层级类推）”；不要硬说原书有“公司”一类。
- **一份材料同时含时代大势与个人选择**：先做通用层约束，再做个人层；两层结论并列，遇到方向冲突不强行合成一句。
- **用户只要一句安慰**：可以共情，但仍只给层次、入口与可核条件；具体吉凶不在本 skill 范围。
- **现代“全球化”“行业周期”等概念**：可作为“大原因/较轻原因”的类比，但必须标“（补充）”，不冒充原书术语。
- **地区材料来自现代统计**：统计只作事实背景；与古代地域亲缘并读时，两者分层呈现，不把古书象征当统计结论，也不把统计当占星验证。

**关联下游**：`ptolemy-region-familiarity`（地域亲缘）、`ptolemy-general-event-eclipse`（日月食）、`ptolemy-annual-atmosphere`（年季气候）、`ptolemy-nativity-framework`（个人本命总纲）。
