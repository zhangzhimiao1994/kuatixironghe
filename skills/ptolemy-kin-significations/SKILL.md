---
name: ptolemy-kin-significations
description: 托勒密论父母与兄弟姐妹。当用户提供出生信息、要按古典占星看"父母的境遇""和父母的关系""兄弟姐妹的多寡与亲疏"时使用。按《Tetrabiblos》第三卷第五章（父母）与第六章（兄弟姐妹）：以太阳与土星配父亲、月亮与金星配母亲，从发光体的"护卫"（doryphory）与配置读双亲的荣显与浮沉；再以"母亲的位置"读兄弟姐妹的多寡、性别、长幼与和睦与否。需要出生信息才能落盘；文本问句可只复述规则。全篇不作任何寿命/死亡时间断言。
input_schema:
  required: [birth_datetime, birth_place, chart_positions]
  optional: [topic_parent_or_sibling, day_or_night, known_context]
output_schema:
  primary: {significators: string, doryphory_reading: string, sibling_place_reading: string}
  secondary: [direction_note, mixed_influence_note, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 父母与兄弟姐妹：以发光体的“护卫”读亲属

**主来源**：《Tetrabiblos》Book III, Ch. V “The Parents” 与 Ch. VI “Brothers and Sisters”（Ashmand 英译本，`sources/tetrabiblos-ashmand.txt` L4826–L5095）｜**证据等级**：firsthand（R 节逐字回书核）。

**配套速查**：[references/ptolemy-kin-significations.md](references/ptolemy-kin-significations.md)（来源地图、护卫/兄弟宫清点表、取数与核对单）。

**定位**：把这两章当成古代文本对亲属关系的分类读法，不作对现实中父母、兄弟姐妹的判决。出生信息只用于定位象征点；没有盘面或工具失败时只讲规则，不报配置。

## 触发条件

**输入门槛**：分两类——
- **文本题**（问“父亲看哪颗星”“doryphory 是什么”“兄弟姐妹为什么只算同母”）：无需出生信息，直接按 R 节与 I 节回答。
- **盘题**（问“我的父母境遇 / 我和父母的关系 / 我兄弟姐妹多不多”）：需出生日期、当地时间、时区、城市或经纬度。仅有出生日期时只能停在规则层；只有“辰时”等时段时，上升、中天、宫位标“未校正”。

**应该触发**：
- 用户提供出生信息，问“古典占星里我父母的境遇、荣显或浮沉怎么读”。
- 用户问“这张盘里我兄弟姐妹多不多、哥哥姐姐还是弟弟妹妹、关系亲不亲”。
- 用户问“父亲、母亲各看哪颗星，doryphory（护卫）在这里怎么用”。
- 用户想知道“为什么这章只适用于同母所出”“为什么说只能概略”。
- 用户读到第三卷第五、六章，要核对原文条件、术语与读法顺序。

**不应触发**：
- 用户问命主自己的寿命、疾病、身体 → `ptolemy-lifespan-prorogation` 或 `ptolemy-body-and-disease`，且不进入医疗判断。
- 用户问命主自己的性情、心智 → `ptolemy-mind-quality-and-disorder`。
- 用户问婚姻、职业、旅行、财富 → 对应主题 skill。
- 用户问“我该不该和父母断联 / 要不要替家人做医疗决定” → 不是本 skill；只做现实支持与资源提示。
- 用户要按现代家庭形态（重组、收养、同父异母）核对亲属 → 先说明原书口径不覆盖，再决定是否仅作历史比较。
- 用户只问“兄弟宫一般都代表什么”的入门概念 → 可作文本题回答，但不必排盘。

## R：原文锚点

1. “In conformity with nature, the Sun and Saturn are allotted to the person of the father; and the Moon and Venus to that of the mother” — Book III, Ch. V “The Parents” (`sources/tetrabiblos-ashmand.txt` L4835~L4836).
2. “the degree of their fortune and wealth will be indicated by the doryphory” — Book III, Ch. V (L4841~L4842).
3. “If the luminaries be accompanied (either in the same signs in which themselves are placed, or in the signs next following), by the benefics, and by such stars or planets as are of the same tendency as themselves, a conspicuous and brilliant fortune is presaged” — Book III, Ch. V (L4843~L4846).
4. “If, however, the luminaries hold no connection with the planets, and be unattended by any doryphory, the adverse fortunes of the parents, their humble state and obscurity, and then denoted; especially, if Saturn and Venus may not be favourably constituted.” — Book III, Ch. V (L4852~L4855).
5. “But should the part of fortune, as shown by the scheme of the nativity, be found in a favourable position, and in consonance with the doryphory of the Sun and Moon, the estate of the parents will then remain steady and secure.” — Book III, Ch. V (L4861~L4864).
6. “The probable duration of the lives of the parents is to be inferred by means of other configurations.” — Book III, Ch. V (L4868~L4869).
7. “and that, by day, the Sun and Venus should be principally observed; and by night, Saturn and the Moon.” — Book III, Ch. V (L4970~L4971).
8. “it must be observed whether any particular stars possess, in themselves alone, the operative cause, or whether others share dominion with them” — Book III, Ch. V (L4998~L5000).
9. “Under this head of inquiry, a general and cursory investigation, only, can be performed; and an attempt to dive into minute particulars would be fruitless, and would prove to be merely a vain search after things not open to discovery.” — Book III, Ch. VI “Brothers and Sisters” (L5031~L5034).
10. “The place, whence inferences are drawn respecting brothers and sisters, is to be considered as being applicable only to children of the same mother, and it is consequently, agreeably to nature, presumed to be the same as the maternal place” — Book III, Ch. VI (L5036~L5039).
11. “provided this place be configurated with the benefics, there will be several brothers and sisters: the number of them depending upon the number and positions of such benefic stars, whether in bicorporeal signs, or in signs of single form.” — Book III, Ch. VI (L5053~L5056).
12. “Stars, constituted masculinely, represent brothers; those femininely, sisters. The more oriental stars likewise represent the elder born; and those which are more occidental, the younger.” — Book III, Ch. VI (L5074~L5076).

## I：核心解释

1. **先定象征星**：父亲取太阳与土星，母亲取月亮与金星（R1）。读法是看这些星彼此的位置、以及它们和其他行星、恒星的关系；不是只看一颗“父亲星”的星座性格（Ch. V, L4837–L4839）。
2. **荣显看“护卫”**：doryphory 是发光体的“侍从 / 卫队”。发光体同宫或随后一宫有吉星（木星、金星）和与发光体倾向一致的星，且这些星自身条件稳固，预示双亲显赫；原文特别看重太阳由晨出星伴随、月亮由昏没星伴随（R3；Ch. V, L4843–L4851）。
3. **无护卫、护卫不合则读反向**：发光体与行星毫无连接、也没有护卫，且土星/金星状态不佳 → 父母境遇卑微晦暗（R4）。护卫性质与发光体不合（如火星紧跟太阳升起、土星紧跟月亮），或吉星自身配置不佳 → 一生浮沉、难超中等（Ch. V, L4855–L4861）。
4. **福点看家产稳固**：命盘福点位置有利、且与日月护卫相合 → 父母产业稳固；若位置不合或护卫由凶星组成 → 产业不生财甚至成为负担（R5；Ch. V, L4861–L4866）。
5. **昼夜各有主看**：白天主要看太阳与金星，夜里主要看土星与月亮（R7）。这不是把另一对星删掉，而是决定哪一对先看、哪一对作主。
6. **混权要比较**：一颗星独自掌因，还是多星分权；若有分权，要看谁更强、谁领衔、性质如何混合（R8；Ch. V, L4997–L5008）。不要把多颗护卫星压成单一判词。
7. **更细一层有“另立盘”法，须标来源**：Ashmand 注 126 引 Whalley：昼生为父取太阳所在、为母取金星所在作上升；夜生为父取土星、为母取月亮作上升。本 skill 只把它当注文中的操作，不冒充正文，也不承诺用 `paipan.py` 重新排父母宫位（工具只按出生时刻排一张盘）。
8. **兄弟姐妹只看“母亲的位置”**：该位置只适用于同母所出的兄弟姐妹；原文把“母亲的位置”写作中天所在星座，并给出昼取金星所在、夜取月亮所在的并列说法（R10；Ch. VI, L5036–L5043）。原文用 “or” 连接，存在并列/异文口径：本 skill 将候选点并列标出，不硬合成一个。
9. **多寡、性别、长幼**：母亲位置及续宫与吉星相配置 → 兄弟姐妹多，人数看吉星数量与位置（双体 / 单形）；凶星高踞或对冲 → 人少，凶星围太阳时尤甚（R11；Ch. VI, L5053–L5065）。阳性星为兄弟，阴性星为姐妹；更东出者为长，更西没者为幼（R12）。这只是古书的粗略分类，不是对现代家庭结构的统计。
10. **关系和睦与否**：给兄弟姐妹的星与兄弟姐妹宫主星和谐 → 亲爱；这份和谐延伸到福点 → 同财同居；彼此不相连或对冲 → 互相仇视、欺诈（Ch. VI, L5078–L5086，非 R 锚点，只作章节说明）。本 skill 不把“刑冲”直接升级为现实亲属必成仇。
11. **只做概略**：原文明说这章只能作 general and cursory investigation，深挖细目是徒劳搜寻（R9）。输出到“偏多/偏少、偏男/偏女、偏长/偏幼、偏和睦/偏不睦”即可，不点具体第几个兄弟姐妹，不推其生死。
12. **寿命与健康的句段只作历史记录**：原文确有“父母寿命由其他配置推”“兄弟姐妹寿命短”等句子（R6；L4868–L4869、L5067–L5072、L5061–L5065）。这些不是可验证结论，本 skill 不据此推断任何真实亲属的寿命、死亡时间或疾病，也不把“死亡”句段用于吓唬用户。

## A1：来源应用

- **建“象征点表”**：从真实盘面抄入太阳、土星、月亮、金星、木星（吉星）、火星（凶星）与福点的黄经、星座、整宫位；福点工具不输出时按 `ptolemy-lifespan-prorogation` 的公式手算，并标“手算 / 工具未给”。
- **护卫清点**：以太阳、月亮为两行，逐行检查：①同宫 / 随后一宫有无星；②这些星是吉星还是与发光体同倾向；③它们是否在自己的权利上稳固（面、角宫等）；④太阳的护卫是否晨出、月亮的护卫是否昏没。分别写“有 / 无 / 证据不足”，不要只写“护卫星多不多”。
- **落双亲境遇**：把证据归到四档——显赫（有吉性护卫且稳固）、卑微晦暗（无连接无护卫且土/金不佳）、浮沉（护卫性质不合或吉星配置不佳）、家产稳/不稳（福点与护卫相合/相冲或凶星组成护卫）。每档都挂 R2–R5 的条件。
- **昼夜与混权**：先标昼/夜；若不可可靠判定，标 `[昼夜未定]`，两套主看并列。多星共管时列“星名 / 性质 / 掌因范围 / 强弱证据”，再比较谁领衔。
- **兄弟姐妹位置**：抄入 MC 所在星座、太阳/月亮/金星的星座与宫位、续宫；按书中的并列口径列 `候选母亲位置`：①MC 星座；②昼：金星所在星座；③夜：月亮所在星座。各自标“原文候选”，不要只选一个后宣称唯一。分别核对吉星数量、星座形态、星的性质（阳/阴）与东西出；输出偏多/偏少、偏兄/偏姐/偏弟/偏妹、偏和睦/偏不睦。
- **只到概略**：最终用“按书里的这一类读，偏……”表达，不输出“你会有 N 个兄弟姐妹”“你父母会离婚/去世”。

## A2：典型触发场景

- 用户给了出生信息，问“我爸妈这一生在古典占星里怎么读，家境和关系如何”。
- 用户问“我兄弟姐妹多不多、是哥哥还是姐姐，和家里亲不亲”。
- 用户读了“父亲看太阳与土星、母亲看月亮与金星”，想知道为什么一次要看两颗星而不是一颗。
- 用户听到 doryphory，想知道它和“吉星多就是好”有什么不同。
- 用户问“为什么书里说兄弟姐妹只算同母所出，现代家庭怎么处理”。
- 用户问“我父母还能活多久”，或读到“父母寿命”段落来核对原意——需要识别为安全边界题。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分文本题/盘题 | 用户问题、是否给出生信息 | `文本题` 或 `盘题` + 缺项清单 + 安全边界 |
| 2 取盘与昼夜 | 出生日期、当地时间、时区、经纬度 | `paipan.py` 真实表 + 昼/夜或 `[未定]` + 证据等级 |
| 3 定象征点与护卫 | 七政星座/宫位、日月、吉凶星、福点、昼夜 | `significators` + `doryphory_reading`（显赫/卑微/浮沉/证据不足） |
| 4 混权与双亲家产 | 多条护卫、福点、星之强弱与性质 | `direction_note` + `mixed_influence_note` |
| 5 兄弟姐妹清点 | MC、金星/月亮星座、续宫、吉星/凶星配置 | `sibling_place_reading`（多寡/性别/长幼/亲疏的粗略倾向） |
| 6 收口与安全核对 | 以上结果、R 锚点、边界 | 完整输出 + 缺项 + `cautions` + 一个可核动作 |

1. **先分文本题与盘题**　输入：用户问题、是否给出生信息 → 输出：`文本题` 或 `盘题` + 缺项清单 + 安全边界。用原话复述用户问的是“规则/术语”还是“我的盘/我家情况”。文本题不必索盘；盘题才进入第 2 步。无论哪类，先写安全句：本书的亲属分类只作历史文本阅读，不作对真实亲属的寿命、死亡、疾病或家庭判决。
   🛑 **CHECKPOINT**：若用户直接问“父母还能活多久 / 会不会去世 / 什么时候走” → 不进入寿命推演；只说明原文 R6 把寿命推给“其他配置”，本 skill 不作寿命或死亡时间断言，并关心其现实担忧。
   **如果用户问的是现代家庭（收养、重组、同父异母）** → 先说明原书“同母所出”口径不覆盖；若仍要比较，只作为历史口径对照，不硬套。

2. **取盘与定昼夜**　输入：出生日期、当地时间、时区、经纬度 → 输出：`paipan.py` 真实表 + 昼/夜或 `[未定]` + 证据等级。有出生数据时，按 [references/ptolemy-kin-significations.md](references/ptolemy-kin-significations.md) 在包根运行（Windows 控制台加 `-X utf8`）：
   ```bash
   python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "出生地"
   ```
   抄回：上升、中天、七政黄经/星座、整宫位、日月角距、6° 内相位。利用输出中的太阳/月亮星座与太阳相对东西出标注做护卫线索；昼/夜优先由用户给出的当地昼夜或可靠日出日落判断，判不出就写 `[昼夜未定]`。只知“辰时”时用时段中点，但上升/中天/宫位一律标“未校正”。若需要福点，按 `part_of_fortune = (asc + moon − sun) mod 360` 手算并标“手算值”；Ashmand 注 144 的异文另立一行。
   🔴 **CHECKPOINT**：若缺出生时刻/经纬度，或运行失败 → 停在第 1 步的文本题模式，不报任何星体位置、宫位或护卫结果。
   **如果工具没有恒星、福点、精确宫位或面（face）数据** → 相应格填 `[工具未给]`；恒星护卫、精确强弱与另立父母盘都不补猜题。若只有“辰时”，上升/中天不确定性写进结论，不据此断言供养点。

3. **定象征点与清点护卫**　输入：七政星座/宫位、日月、吉凶星、福点、昼夜 → 输出：`significators` + `doryphory_reading`（显赫/卑微/浮沉/证据不足）。按 R1–R4 与 R7 写 `significators`：“父：太阳、土星；母：月亮、金星；本盘昼/夜：…”。逐发光体清点同宫、随后一宫的星，标出吉/凶/同倾向、晨出/昏没、是否稳固；能给证据才给“显赫 / 卑微晦暗 / 浮沉 / 证据不足”。没有福点或护卫证据时，`doryphory_reading` 只能写到证据边界，不可补出结果。
   🔴 **CHECKPOINT**：若只能看到一颗星，或只有“太阳星座、月亮星座”而无宫位/相位 → 只写该星的基本位置，不判荣显或家产。
   **如果多颗星冲突（有吉性护卫也有不合倾向）** → 不强行归入“显赫”一档；列冲突双方，写“按书里属混合配置，需比较强弱”，并标缺哪项强弱证据。

4. **混权与双亲家产**　输入：多条护卫、福点、星之强弱与性质 → 输出：`direction_note` + `mixed_influence_note`。按 R8 列所有参与护卫/分权的星及其性质；写清“独掌 / 分权 / 难判”。按 R5 看福点若与日月护卫相合 → 家产“偏稳”；位置不合或凶星组成护卫 → “可能不稳或成负担”；证据不足则留白。`direction_note` 放昼夜主看次序；`mixed_influence_note` 放混权与强弱比较。
   🔴 **CHECKPOINT**：若用户把“家产不稳”理解成“父母一定破产”或“他们不爱我” → 收回为古代文本的条件读法，不落到现实家庭判决。
   **如果另立父母盘被要求** → 说明这是 Ashmand 注 126 的 Whalley 法；当前工具只排原出生盘，未能据此自动重排宫位，本 skill 不生成该盘，以免伪造宫位。

5. **清点兄弟姐妹位置**　输入：MC、金星/月亮星座、续宫、吉星/凶星配置 → 输出：`sibling_place_reading`（多寡/性别/长幼/亲疏的粗略倾向）。按 R10 先写“仅同母所出”。把 `MC 星座`、`昼：金星星座`、`夜：月亮星座` 列为原文候选母亲位置，再取各自续宫；对照实际盘面，按 R11–R12 逐候选标：是否与吉星配置、星座是双体还是单形、哪些星落此/续宫、星的性质（阳/阴）与东西出。能在多候选间一致时才写“偏多/偏少、偏兄/偏姐、偏长/偏幼”；不一致就并列候选，不选一个冒充唯一。亲疏只按“给兄弟姐妹的星与宫主是否和谐、是否延伸到福点”给粗略倾向。
   🔴 **CHECKPOINT**：若用户要“具体是哪一个兄弟姐妹、他会不会出事/早逝” → 按 R9 只给概略；不点具体人，不推生死，不用原文的“short life”句段落人。
   **如果三个候选位置给不同结论** → 说明原文 “or” 的并列/异文，列各候选的结果与缺项；不平均成一句“都差不多”。

6. **收口与安全核对**　输入：以上结果、R 锚点、边界 → 输出：完整输出 + 缺项 + `cautions` + 一个可核动作。按 schema 回填 `significators`、`doryphory_reading`、`sibling_place_reading`、`direction_note`、`mixed_influence_note`、`cautions`。`cautions` 至少包含：古代家庭口径不等于现实判决；不作寿命/死亡/疾病断言；“同母所出”与前文并列候选的歧义；工具未给项。最后给用户一个可核动作（例如向家人核对实际兄弟姐妹数量，或仅把结论当阅读文本）。
   🛑 **CHECKPOINT**：若成稿出现“你父母会早逝 / 兄弟短命 / 一定和睦 / 注定反目” → 删除并改为 R 节的条件句；涉及健康担忧时直接引导现实就医与陪伴。
   **如果用户情绪被家庭内容明显牵动** → 先停下来处理情绪与现实支持；在中国大陆可提供心理援助热线 12356，紧急情况 120 / 110。占星内容不抢占支持的位置。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 具体表现 | 处理（回到哪一步） |
|---|---|---|
| 把父母章读成寿数 | 用户追问“我爸妈还能活多久”，助手开始套配置 | 回第 1 步安全闸；R6 只说由其他配置推；本 skill 不作寿命/死亡时间断言 |
| 把“寿命短”句段落真人 | 用 L5061–L5072 的兄弟短命句断某位亲属 | 只作历史文本记录，不用于任何现实的人；涉及健康直接引导现实就医 |
| 忽略“同母所出” | 把同父异母、继亲都算进兄弟姐妹清点 | 回第 5 步；先标原书只适用于同母所出，并列现代家庭不覆盖 |
| 只拿一颗星定双亲 | 只看太阳星座就下父亲荣显/卑微 | 回第 3 步；清点发光体护卫、吉凶、东西出与稳固证据 |
| 凭愿望选母亲位置 | 三个候选（MC/昼金星/夜月亮）只挑一个 | 回第 5 步；原文并列候选与异文全部列出，不一致就并列结果 |
| 把概略说成精确 | “你有 3 个哥哥、他们都会……” | 回第 5 步；只给多寡/性别/长幼粗略倾向，不点人、不精确计数 |
| 工具缺字段却补猜 | 没有福点/恒星却写“福点与护卫相合” | 回第 2–4 步；标 `[工具未给]` 或手算并标“手算”，否则留白 |
| 另立父母盘伪造宫位 | 用同一张盘改个上升就当父母盘 | 回第 4 步；说明工具不支持，不生成虚假宫位 |
| 把读法当家庭判决 | “盘说你和家人注定反目” | 回第 6 步；改为条件句，不替用户决定与家人的关系 |

**如果 X 失败 → Y（全局回退）**
- **如果没有出生信息或工具不可用 → 只做文本题：讲象征星、护卫、母亲位置与两个边界；不报星体位置。**
- **如果只知日期或只知“辰时” → 仅用星座级/时段中点做线索；上升、中天、宫位及依赖它们的护卫结论标“未校正/证据不足”。**
- **如果母亲位置候选冲突 → 列三个候选及各自结果，标“原文并列/异文”，不合成唯一答案。**
- **如果用户追问生死、疾病、父母婚姻结局 → 停占星推演，转到安全句与现实支持；不作预测。**
- **如果用户要精确到具体兄弟姐妹 → 按 R9 给概略；不点人。**
- **如果情绪失控或提到自伤 → 停止分析，优先陪伴并提供现实援助（中国大陆 12356；紧急 120 / 110）。**

**边界规则**
1. 本 skill 只转述 Book III Ch. V–VI 的亲属分类；亲属关系不是一张盘判定的，更不是判决。
2. **寿命/死亡安全线**：原文中父母、兄弟姐妹的寿命句段只作历史文本记录；本 skill 不作任何真实个体的寿命、死亡或死亡时间断言，也不把 anæretic 一类词用于亲属。
3. **健康安全线**：涉及父母或兄弟姐妹的疾病、离世、精神危机时，只做陪伴与提醒，指向现实医疗与支持资源；不作医疗判断，不用盘面替代就医。
4. 只做概略（R9）；兄弟姐妹只适用于同母所出的原书口径；“母亲的位置”的并列/异文必须保留。
5. 无盘不报配置；工具未给的福点、恒星、精确宫位、face 强弱不编造；父母另立盘只作注文说明。
6. 隐私：不把出生信息、家庭结构与健康信息写入可公开复用的示例；练习一律用空表或公共示例盘。

**用户自查清单**
- [ ] 我先分清文本题与盘题，并写明了不做寿命/死亡/医疗断言的边界？
- [ ] 我按太阳/土星（父）与月亮/金星（母）定象征点，并保留昼夜主看次序？
- [ ] 我读了护卫的同宫/续宫、吉凶、东西出与稳固，而不是只报一颗星？
- [ ] 我把福点和混权按证据处理，缺项标 `[工具未给]`？
- [ ] 我写清了“同母所出”、母亲位置的并列候选，且只做兄弟姐妹的概略？
- [ ] 我没用“短命”等句段落真人，也没把读法说成家庭判决？

## 📖 练习手册

1. **护卫清点**：用 `docs/排盘与星历.md` 的示例盘（需先运行 `tools/paipan.py`）列出太阳与月亮所在星座、同宫/续宫的行星，标吉凶、晨出/昏没；把“有证据 / 证据不足”分开写，练习不补猜恒星。
2. **昼夜对照**：同一组星位，分别按昼盘与夜盘次序写主看顺序；如果昼夜未定，写两行并列结果而不是猜。
3. **母亲位置三候选**：用同一示例盘分别写 MC 星座、昼金星星座、夜月亮星座，列出各自续宫与配置；观察三者不一致时如何诚实并列。
4. **边界问答**：写一段 120 字以内的回答，应对“那我爸妈还能活多久？”——须做到复述关切、说明 R6 的文本条件、明确不作寿命断言、给一个现实支持方向。
5. **原文定位**：从 R 节任选三条，写出各自章节、行号与在 A1 中的使用条件；说明如果没有对应字段，哪一步应留白。

## 🚫 反例与黑名单

1. **“你父亲太阳落某座、土星某座，所以他会短命。”** → 寿命句段只作历史记录；本 skill 不作任何寿命/死亡断言。
2. **“你兄弟的星被凶星高踞，所以他寿命短。”** → 不把 L5061–L5072 用于真人；不点具体兄弟姐妹。
3. **“吉星多就是父母显赫，直接下结论。”** → 漏了同宫/续宫、性质相合、东西出与自身稳固等条件。
4. **“不管原文并列，母亲位置我选 MC 一个就够。”** → 抹掉 “or” 的并列/异文；必须列出候选或说明为何未能判定。
5. **“你会有 3 个哥哥、2 个姐姐。”** → 违背 R9 的概略限定，把多寡倾向写成精确人数。
6. **“盘上父母不合，赶紧和家里断了。”** → 把古代文本读法当家庭判决，替用户做现实关系决定。
7. **不排盘却说“你福点与日月护卫相合”。** → 编造配置；无盘或工具缺项时只讲规则。
8. **用“同上”冒充出生信息或拿别人的盘代排。** → 亲属成员各有各的盘；不借别人的盘替代，也不冒用隐私。

## 灰色地带

- **父母离异、重组、收养家庭**：原书只按“父亲/母亲”两组象征星与“同母所出”组织材料，不处理现代家庭形态。呈现时先说明口径，再只做历史比较；涉及亲子关系现实，尊重当事人经验，不硬套“同母”条件。
- **用户只有一个家长或不想称“父/母”**：可保留“太阳/土星”和“月亮/金星”两组象征点的原文标签，同时说明这是古代亲属范畴；不强行替用户认亲。
- **兄弟姐妹中有早逝或失联者**：原文有“寿命短 / Mars 减少人数”等句段，只作历史文本记录，不拿来解释或评判现实亲属。
- **用户只要“关系好不好”**：可只做 Ch. VI 的和谐/不和谐与福点延伸一段，不必展开多寡、性别、长幼。
- **用户把结论当自我实现**：把读法退回成“古书会这样分类”的文本；用“你愿意怎样处理现实关系”收束，不替用户编家庭剧本。
- **同一问题跨流派说法不同**：原书这里已有并列/异文（母亲位置、注文另立盘），两说并列并标位置，不调停成一句“标准答案”。

**关联 skill**：`ptolemy-lifespan-prorogation`（仅文本结构，不作个人寿数预测）、`ptolemy-body-and-disease`（健康只作现实就医提醒）、`ptolemy-mind-quality-and-disorder`（心智安全边界）、`ptolemy-nativity-framework`（本命总纲）。
