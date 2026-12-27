---
name: occult-picatrix-prayers
description: 当用户显式点名「Picatrix／占星魔法／行星护符／西方秘学」并问及「Picatrix·祈祷、熏香与灵名」时使用；依据 sources/picatrix.txt 的 Book I 第5章、Book III 第6章及行星呼请段、Book IV 第2章核对祷词/咒语、祈请姿态、灵名与熏香条件的原书读法、缺项与版本边界，不承诺祈愿结果、不替用户做决定。泛泛的祈祷、许愿、熏香、星座问题与未点名西方秘学的请求不触发。
input_schema:
  required: [user_message]
  optional: [question, time_and_place, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Picatrix·祈祷、熏香与灵名

**来源**：`sources/picatrix.txt`（《Picatrix》/ Ghāyat al-Ḥakīm，Source Library AI 英译 v1.0.0，未经人工审校）｜证据等级：firsthand（R 节原书原话）/ inference（本 skill 的推断，正文标明）｜全表速查与工作纸：[references/occult-picatrix-prayers.md](references/occult-picatrix-prayers.md)

**本册范围**：Book I, ch. 5（造像时的 spoken word 与 intention）；Book III, ch. 6（Perfect Nature / 灵名）；Book III 的行星 invocations 与 incense 段落（源文本这两段未显示章标题，引用只标 Book III）；Book IV, ch. 2（向 Moon 的祷词样例）。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」之一时进入；术语问句算显式。若只说「西方秘学」但同时点名本 skill 的主题或卷章，可进入。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 用户直接问《Picatrix》里造像/呼请时的祈祷、念诵、spoken word、intention、祷词结构。
- 用户问 Perfect Nature 的灵名、Divine Names、行星的多语言名号、向行星呼请时的称呼与警告。
- 用户问祈祷时配什么熏香、香炉怎样摆、姿态/衣着/时辰在原书里怎样规定。
- 用户引用本册某段祷词（如 R12）要求逐句解释；或问祈祷/熏香/灵名三者在原书中是不是同一套。
- 用户要求区分 Picatrix 与阿格里帕对 divine names/祈祷的处理。

**不应触发**：
- 只说「帮我许愿/祈祷面试顺利/点个香净化」，没有点名 Picatrix 或本主题 → 不进入。
- 只问某行星的石头、植物、护符总览、月亮宿 → 走 `occult-picatrix-planetary-stones`、`occult-picatrix-substances`、`occult-picatrix-talismans`、`occult-picatrix-spirits-moon`。
- 只问阿格里帕的 divine names、宗教/仪式理论 → 走 `occult-agrippa-divine-names`、`occult-agrippa-religion`、`occult-agrippa-rites`。
- 把熏香当现代香薰、香水、芳香疗法或呼吸道问题的咨询 → 不属于本册文本解释。

**边界判定**：如果用户要「替我写一段有效祷词/教我现在念/保证招来某灵」，先停在文本层说明 Book I–IV 的相关段落；不把祷词表演成现实灵验配方。混问其他体系时，本册只答 Picatrix 的祈祷/熏香/灵名段。

## R：原文锚点

> 版本说明：以下只录 `sources/picatrix.txt` 可逐字回查的英文原句。Book I, ch. 5、Book III, ch. 6、Book IV, ch. 2 章号据源文本标题；Book III 两段呼请/熏香文字在源文本中未显示章标题，只标 Book III，不补造 ch. 5/7/9。

1. “All the masters of this craft have reached a consensus that the spoken word used in the construction of talismans for a specific purpose—accompanied by a plea for the effect to be accepted—is essential.”（《Picatrix》·Book I, ch. 5）
2. “The speech used over talismans holds the same place as the soul does for the body; it is the mover of the spiritual powers.”（《Picatrix》·Book I, ch. 5）
3. “This is especially true if the speaker is focused and speaks with a sincere intention.”（《Picatrix》·Book I, ch. 5）
4. “That intention is the “noble element” through which all talismans are completed.”（《Picatrix》·Book I, ch. 5）
5. “There may be certain Divine Names which, if used to summon the spiritualities, cause them to descend and fall low.”（《Picatrix》·Book I, ch. 5）
6. “These names might even kill the one who summons them if he is not knowledgeable in the nature of the planetary spirituality being brought down.”（《Picatrix》·Book I, ch. 5）
7. “The sages used to call this spirituality Tamāghīs Baghdīswād and Ghadās Nūfānāghādīs.”（《Picatrix》·Book III, ch. 6）
8. “These four words are the names of this spirituality which they would invoke when in need of it, and they refer to the Perfect Nature.”（《Picatrix》·Book III, ch. 6）
9. “Approach the place where you wish to invoke him with submissiveness and humility, appearing as one who is aggrieved and sorrowful, with your head bowed, walking slowly with gentleness and stillness.”（《Picatrix》·Book III；该段无章标题）
10. “Then, burn incense whose nature matches that of the planet, placing it in that censer with the cross at the top of the dome, aligning its hole with the censer’s hole, so the incense smoke enters through the lower hole and exits through the upper hole.”（《Picatrix》·Book III；该段无章标题）
11. “As for his second prayer and his second incense: take costus, germander, frankincense, and Roman spikenard—three and a half parts of each—nine parts of myrrh, and two parts of raisins with the seeds removed.”（《Picatrix》·Book III；该段无章标题）
12. “O shining Moon, the joyful and majestic, who split the darkness with his light, whose nobility is exalted, and the light of whose beauty encompasses the horizons! I have come to you in humility, desiring such-and-such a matter.”（《Picatrix》·Book IV, ch. 2）

## I：核心解释

1. **四段材料各有语境**：Book I, ch. 5 谈的是造像术中 spoken word 与 intention 的地位；Book III, ch. 6 谈 Perfect Nature 的灵名与呼请；Book III 的行星呼请段把时辰、姿态、服饰、熏香、祷词、跪拜组合成一套套 planetary invocations；Book IV, ch. 2 是 Moon 在黄道十二宫不同位置时的祷词与仪式。它们不是同一段祷词的四个版本，回答前先定段落。
2. **「祈祷」在书里不等于现代许愿**：Book III–IV 的祷词多为「称呼＋颂扬属性＋请求/命令＋跪拜/重复」；Book I, ch. 5 则把 spoken word 与「请求效果被接受」连在一起，并用 「speech : soul :: body」的类比说明其地位（R1–R2）。因此，问「念诵是否必需」指的是造像语境，不能直接推广为一切祈祷场景。
3. **意图与专注是文本明写的条件**（R3–R4）：说话者要 focused、sincere，intention 被称为完成 talismans 的 noble element。原文没有给「音量、语速、次数」的统一标准；次数/跪拜次数只在具体段落出现，不能跨段套用。
4. **灵名有三个层面**：① Divine Names（R5–R6，被用於 summon spiritualities，并附「 summoner 若无知可能受害」的警告）；② Perfect Nature 的灵名 Tamāghīs Baghdīswād and Ghadās Nūfānāghādīs（R7–R8，书里说四词是这灵性的名字，需要时呼请）；③ 行星的多语言名号与具体祷词（如 Book IV, ch. 2 的 Moon 祷词 R12）。三者不可混成一个「万能真名」。
5. **熏香有位置，但不是每段都必备**：R10 要求香的 nature 与行星相配，并描述带孔香炉/盖顶十字使烟从下孔入、上孔出；R11 给出某行星「second prayer and second incense」的具体材料与配比，说明同一行星可有多套祷词/香方。Book III 另明说有一段 Jupiter communion 不需要 incense；「祈祷一定烧香」是错误概括。
6. **姿态与材料是具体段落的规则**：R9 的低头、慢行、谦卑忧愁是 Saturn 呼请段的姿态，不是所有行星通用；R11 的 costus、germander、frankincense、Roman spikenard、myrrh、raisins 是该段香方。回答时把「哪一段」与「哪颗行星」一起写出，避免把 Saturn 的姿态安到 Venus 或 Moon。
7. **祷词是书内文本，不是效果保证**：R12 展示 Moon 祷词的结构（颂扬＋谦卑＋陈述所求），但原文把它系于特定月相/黄道位置与整段仪式；不能截一句当「许愿必成」模板。源文多处说「若这样做，你的请求会实现」，本 skill 一律标为「书内声称」，不作现实保证。
8. **转写与版本边界**：本文件是 Source Library AI 英译 v1.0.0（未经人工审校）；R7 的 Tamāghīs Baghdīswād / Ghadās Nūfānāghādīs 等转写在不同手稿/校注中有异文。引用按源文原样，不编造「正确发音」，不把异文合并成一个新名；Book III 两段在源文本中缺章标题，只标 Book III，不补 ch. 5/7/9。

## A1：来源应用

| 用户问题落点 | 取用 R | 必答内容 | 不许推出 |
|---|---|---|---|
| 念诵/祷词是不是必需 | R1–R4 | 限定在 talisman construction；speech=soul 类比；专注/真诚/意图 | 所有祈祷都必成、统一念诵次数 |
| Perfect Nature / 灵名 | R5–R8 | 灵名原拼写＋「需要时呼请」＋Divine Names 警告 | 「真名」保证、正确发音/招灵步骤 |
| 姿态/熏香/香方 | R9–R11 | 段落所属行星＋原文要素＋「并非每段都需香」 | 现代香薰安全用法、统一香方 |
| 祷词样例与结构 | R12（需结构时结合 R1–R4） | 颂扬＋谦卑＋请求；系于 Moon 与黄道位置的语境 | 万能许愿模板、效果承诺 |
| 「帮我祈祷/施术/保证灵验」 | 只作边界与相关 R 说明 | 文本层复述＋不改写成现实操作 | 现实仪式步骤、灵验承诺 |

应用规则：
- 每个要素后标 `（R#，Book/ch. 或 Book III 未标章）`；原文引句与解释分开写。
- 书内声称（如「请求会实现」）写成「源文声称/书里如此说」，不写成事实或承诺。

## A2：典型触发场景

1. **地位问题**：「《Picatrix》里念诵在造护符时只是装饰，还是必需？」→ 用 R1–R4 回答：Book I, ch. 5 说 masters 共识认为 spoken word「is essential」；R2 给 speech 与 soul 的类比；R3–R4 补专注与 intention；限制造像语境，不保证现实结果。
2. **灵名问题**：「Tamāghīs Baghdīswād and Ghadās Nūfānāghādīs 是什么？是神名吗？」→ 用 R7–R8：书里称其为 Perfect Nature 的 spirituality 之名，四词是 names，需要时呼请；补 R5–R6 的 Divine Names 警告；说明转写异文，不编发音、不教招灵。
3. **熏香问题**：「向行星祈祷要烧什么香？怎么摆香炉？」→ 用 R10–R11：香性须匹配行星；描述带孔香炉结构；举 R11 某段「second incense」配方；补「Book III 有些 communion 不用香」；只作历史文本说明。
4. **祷词解释**：「Book IV 这段向月亮的祷词为什么先赞颂再提请求？」→ 用 R12：指出颂扬属性→谦卑态度→陈述所求的结构，并标 Book IV, ch. 2 与 Moon 仪式语境。
5. **跨书/跨册**：「阿格里帕的 divine names 和 Picatrix 的灵名是一回事吗？」→ 本册只列 Picatrix 的 R5–R8；阿格里帕部分转 `occult-agrippa-divine-names`，不混成同一套。
6. **现实请求**：「帮我写一段招 Perfect Nature 的祷词，今晚就念」→ 停在文本层，说明源文只有 R7–R9 的段落描述；不提供新祷词或现实操作承诺。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 进入/不进入；触发词与主问题 |
| 2 定位段落与取 R | 问题、已有引文/卷章 | 问题类型＋段落（Book/ch. 或 Book III）＋R 编号＋所需字段 |
| 3 核引文与转写 | 候选 R 句、灵名/香方 | 逐字引文＋原拼写＋版本/章标题说明 |
| 4 建要素表并分界 | 已核 R 句＋用户情境 | 要素表（speech/intention/name/posture/incense/timing）＋缺项＋边界 |
| 5 生成输出 | 前四步产物 | perspective / insight / action / condition_match / missing_info |

1. **过闸门（输入：用户原话 → 输出：进入/不进入）**：确认用户显式点名 Picatrix/占星魔法/行星护符/魔法方阵/阿格里帕/Agrippa/Three Books of Occult Philosophy（或点名西方秘学且明确本主题），且主问题落在祈祷、熏香、灵名或呼请。
   🔴 **CHECKPOINT·闸门**：仅有「祈祷、许愿、点香、净化、神秘学」等泛词 → 不进入，整行不显示；若用户没点名 Picatrix 却问「阿格里帕 divine names」→ 归阿格里帕册，不占本册。
   如果闸门未过 → 不输出本 skill 分析，按用户实际点名体系转交。

2. **定位段落并取 R（输入：问题＋材料 → 输出：段落＋R 组＋缺项）**：把问题归入：① 念诵/意图地位（R1–R4）；② 灵名/Perfect Nature/Divine Names（R5–R8）；③ 姿态与熏香（R9–R11）；④ 祷词样例与结构（R12）；⑤ 混合/边界（转册），详见 [references/occult-picatrix-prayers.md](references/occult-picatrix-prayers.md) §A–§B。先写清段落与行星：如 R9–R11 属 Book III 的行星呼请/熏香段，R12 属 Book IV, ch. 2 的 Moon 段。
   🔴 **CHECKPOINT·取句**：所问要点在对应 R 组没有原句时，回 `sources/picatrix.txt` 查 `prayer`、`incense`、`spiritualit`、`Perfect Nature`、`invoke`；仍无 → 写「所问段落无对应原句」，不拿邻段祷词替代。
   如果问题实际是行星护符总览/行星石头/月亮宿 → 转对应 `occult-picatrix-*` 册。

3. **核引文与转写（输入：候选 R 句、灵名/香方 → 输出：可回查引文＋原拼写）**：逐字校对英文与特殊字符；R7 的 Tamāghīs Baghdīswād and Ghadās Nūfānāghādīs 与 R11 的罗马拼音香名按源文照录；在引文后标 `Book I, ch. 5` / `Book III, ch. 6` / `Book III（该段无章标题）` / `Book IV, ch. 2`。
   🔴 **CHECKPOINT·原文**：引文与源文不一致、脚注数字混入、或把解释塞进引号 → 缩到可核子串或删条；灵名/香名有异文 → 写「源文拼写如此；校注/他本有异文」，不改成「标准拼写」，不编读音。
   如果核对后无可核原句（例如用户给定的祷词不见于源文）→ 明说「此句不在本文件」，只分析用户所问概念，不认证为原书句子。

4. **建要素表并做分界（输入：已核 R 句＋用户情境 → 输出：要素表＋边界）**：固定列 `要素 | 原句(R#) | 原文怎么说 | 所属段落/行星 | 用户材料/缺项`；要素覆盖 spoken word、intention、名称、姿态、熏香、时机。再查是否从文本滑向现实仪式或许愿。
   🔴 **CHECKPOINT·现实操作**：用户要求「教我今晚念/替我祈愿/保证招来某灵/给正确发音」→ 停住并向用户确认只保留历史文本解读；未确认时只输出文本解读与边界，不生成新祷词、咒语、招灵步骤或效果承诺。
   如果用户给了具体时间地点并要核对应时条件 → 只按相关 R 列「文本条件」，缺项写缺，不代替现实择时。

5. **生成结构化输出（输入：前四步 → 输出：output_schema 五项）**：`perspective` 写段落/问题类型；`insight` 用 R 引文＋解释（区分书内声称与事实）；`action` 给 2–3 个文本核对动作；`condition_match` 写哪条 R 支持哪点；`missing_info` 写无章标题、异文、缺段落、现实效果不保证。
   🛑 **CHECKPOINT·交付**：自检：① 明确是 Book I/III/IV 哪段，是否误把一段规则套到所有行星；② 灵名/香方是否按源文拼写；③ 是否把书内「会实现」写成现实承诺；④ 是否编造章号/祷词/发音；⑤ 是否把其他体系混入。任一项失败 → 回对应步骤修正后再输出。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设问题：《Picatrix》里念诵在造护符时到底是不是必需？）**：
- perspective：这是 Book I, ch. 5 的「spoken word 在造像术中的地位」问题，不是泛问所有祈祷是否灵验。
- insight：R1 记载 masters 的共识：用于特定目的的 spoken word「is essential」，并伴随「plea for the effect to be accepted」；R2 用 speech 之于 talisman 如同 soul 之于 body 作类比，称其为 spiritual powers 的 mover；R3–R4 又说专注、sincere intention 与作为 noble element 的 intention 是条件。因此在本段里，念诵不是装饰，而是书内造像程序的构成条件。
- action：① 回查 R1–R4 的 Book I, ch. 5；② 若继续问「要烧什么香」，另取 Book III 的 R10–R11，不把 Book I 的 spoken word 规则直接套到所有香方；③ 若问「一定会灵吗」，只说明源文的书内声称，不作现实保证。
- condition_match：R1–R4 匹配「念诵/意图地位」；R10–R11 只匹配「熏香」问题，且需注明其中一段无章标题。
- missing_info：源文本此段没有给统一念诵次数/音量；若问具体仪式步骤或现实效果，本册不提供、也不保证。
- （边界：只解释 Picatrix 文本；不把祷词当许愿工具，不编造祷词、发音或招灵步骤。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把祈祷当现代许愿/心灵鸡汤 | 「念了就会实现」「宇宙会回应你」 | 改回 R1–R4 的造像语境；把实现类句子标为「书内声称」 |
| 给用户写新祷词或现实施术步骤 | 直接发一段「招 Perfect Nature 祷词」并教今晚念 | 停在文本层；只引 R7–R9 或 R12 的原文并解释，不生成新仪式 |
| 编造灵名/读音/词源 | 把 Tamāghīs…改写成「标准拼法」或给「正确发音」 | 按源文拼写照录；注明校注有异文；不编读音与词源 |
| 把熏香香方当现代香薰/医疗指导 | 推荐按 R11 配香、点香治失眠/净化空气 | 只做历史文本说明；不提供现代配香、吸入或健康指导 |
| 把 Saturn 段姿态套到所有行星 | 说向任何行星祈祷都要黑衣、低头慢行 | 标段落与行星：R9 是 Saturn 段；其他行星各有段落，不混用 |
| 把「祈祷必配香」绝对化 | 说没有香就不可能成功 | 引 R10–R11 的香条件，同时注明 Book III 另有不需 incense 的 Jupiter communion |
| 章标题缺失却编章号 | 给 Book III 编出 ch. 5/7/9 或把 R9–R11 标错章 | 只标 Book III +「该段无章标题」；不补造 |
| 把书内「请求会实现」当现实承诺 | 在结论里写「按此做，你的请求就会实现」 | 改成「源文如此声称」；补现实效果不可核的边界 |
| 把不同行星的祷词/香方合并 | 把 Saturn 香方、Jupiter 祷词、Moon 名号混成一个万能仪式 | 按段落/行星逐条拆开，各标 R 号与来源；不合并 |

**如果 X 失败 → Y**：
- 如果闸门未过（只有祈祷/许愿/熏香等泛化词）→ 不进入、整行不显示本 skill，按用户实际点名体系答复。
- 如果对应段落找不到 R 原句或引文/灵名转写与源文不一致 → 回 `sources/picatrix.txt` 检索并照录原拼写，不编「正确拼写/发音」，仍无则写「所问段落无对应原句」。
- 如果 Book III 章标题在源文中缺失 → 只标 `Book III` 并注「该段无章标题」，不补造 ch. 5/7/9。
- 如果用户要求写有效祷词、现实施术、配香疗愈或祈愿保证 → 停在文本层，不生成新仪式文本或用法用量，涉医疗转专业渠道。
- 如果问题落到阿格里帕或其他体系 → 明确转交对应 `occult-agrippa-*` 或别体系，不把不同行星或两书混成一套。

**边界规则**：
1. 只给原书条件与文本解释，不写「一定/必然/有效/灵验」，不承诺现实结果。
2. 不替用户做医疗、法律、投资、职业或婚恋决定；不把香方/香炉描述改写成现代使用说明。
3. 灵名、香名、祷词按源文照录；异文与缺章明说，不补造。

**自查清单**：
- [ ] 是否显式触发，且问题落在 Picatrix 的祈祷/熏香/灵名？
- [ ] 是否标明具体段落（Book/ch. 或 Book III 无章说明）与所属行星？
- [ ] 是否把原句、书内声称、现代解释和缺项分开？
- [ ] 灵名/香方是否逐字按源文、没有编造读音或拼写？
- [ ] 是否停在文本层，没有现实仪式步骤或效果承诺？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做历史文本解释与边界说明，不做诊断或替代专业意见。

## 📖 练习手册

1. 用 R1–R4 回答「念诵是不是造像必需」，要求分别写出「书内共识」「speech/soul 类比」「专注与意图」三层，并标注限定在 Book I, ch. 5。
2. 列出 R7–R8 的灵名原文，说明它指 Perfect Nature 的什么；再写一句「为什么不能把它叫作万能真名」，必须引用 R5 或 R6。
3. 根据 R10–R11 做一张要素表（行星匹配、香炉结构、某段香方材料、出处），并补一项原文未说的内容（如现代用量换算/安全注意）标为【缺项】。
4. 检查假引文：`“Incense alone completes every prayer.”（Book III, ch. 7）`——指出它在源文中无据，并改为可核的 R10 原句；说明为何不标 ch. 7。
5. 用户说「今晚帮我招 Perfect Nature，念哪句最灵？」写 3 句回复：只引 R7–R9 的文本证据、说明不提供现实操作、指出缺项（章标题/发音/效果）。

## 🚫 反例黑名单（不要做的事）

1. 把祷词改写成许愿话术，或承诺「念了就灵/一定招来」。
2. 给用户编造新祷词、招灵步骤、正确发音或「真名」词源。
3. 把 Book III 无章标题的段落编成 ch. 5/7/9，或把 R12 的 Moon 语境删掉只剩万能许愿句。
4. 把香方当现代香薰/芳疗/医疗指导，或推荐吸入、点燃、食用。
5. 把 Saturn 的姿态、Jupiter 的香方、Moon 的祷词拼成一套「通用仪式」。
6. 将阿格里帕的 divine names / 仪式理论混进 Picatrix 的灵名解释。
7. 只有「祈祷/熏香/许愿」泛词就激活，或把其他体系的问题硬转成 Picatrix。

## 灰色地带

- **灵名转写与异文**：R7 的 Tamāghīs Baghdīswād and Ghadās Nūfānāghādīs 在不同手稿/校注中拼写有差异；按 `sources/picatrix.txt` 原样引用并说明「异文存在，不统一改写」，不编读音。
- **「这些四词」与转写词数**：R8 原文说「These four words」，而 R7 的转写看起来不止四个拉丁词；这是源文本的表述/转写现象。处理规则：如实照录并以 R8 的「four words」指其文本说法，不擅自拆词或纠正原文。
- **一段还是多段**：Book III 同一行星常有「second prayer and second incense」等多套；Book IV 的 Moon 仪式按黄道十二宫变化。处理规则：按段落/行星/相位分开，不把一套当唯一规范。
- **是否必配熏香**：R10–R11 支持「某些行星呼请配香」；Book III 另说某段 Jupiter communion 不需要 incense。处理规则：两者并陈，不下「全部必配/全部不必」的绝对结论。
- **缺章标题**：Book III 的呼请与熏香两段在源文本中无章标题；只标 Book III，并说明「章号未显示」，不补造。
- **AI 英译与阿拉伯原文**：此文件是未审校的 AI 英译；祷词/香名的原语言与仪式细节需回阿拉伯/拉丁本核。处理规则：核心结论只用可核英文短句，遇歧义标「此英译如此」并停。
- **现实效果**：源文写「your request will be fulfilled」；这是文本内部声称，不是可核事实。处理规则：引用时加「书内声称」，不给现实保证。
