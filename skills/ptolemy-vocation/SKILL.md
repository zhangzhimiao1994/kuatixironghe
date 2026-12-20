---
name: ptolemy-vocation
description: 职业与事业的星盘推演。当用户给出出生信息，问“我适合做什么工作”“干哪一行”“事业能不能做起来”“为什么总被某类工作吸引”时使用。按《Tetrabiblos》BOOK IV CH. IV，以太阳前最近东出之星与中天所在定“职业之主”，以火/金/水三星与所在星座定职业种类，以主星力量定事业大小；出生盘必须用 tools/paipan.py 取真位。只作象征层倾向，不替用户做职业/财务/人生决定，不承诺收入与职位。
input_schema:
  required: [birth_data, work_question]
  optional: [current_job, skills_and_interests, career_dilemma]
output_schema:
  primary: {vocation_lord: string, vocation_species: string, tendency_summary: string}
  secondary: [planet_signature, magnitude_note, cautions]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 职业与事业：从“职业之主”与三星种类看从业倾向

**来源**：《Tetrabiblos》BOOK THE FOURTH，CHAPTER IV「THE QUALITY OF EMPLOYMENT」（Ashmand 译本，`sources/tetrabiblos-ashmand.txt`）｜证据等级：firsthand

- **配套工作纸**：[references/ptolemy-vocation.md](references/ptolemy-vocation.md)（章节来源映射、paipan 取数、职业之主选择表、职业种类全表、核对清单）
- **证据边界**：R1–R12 为原书逐字英文；paipan 字段、整宫落宫、经度近似东出与选择规则是工作纸约定，不冒充原书。书里的行当清单是古代行业谱，不是现代职业测评或唯一出路。

## 触发条件

**应该触发**：
- 用户给了出生信息，问“我适合做什么职业/行业/方向”“我为什么总被某类工作吸引”。
- 问“我的事业能不能做起来、能不能有地位/权威”（只作象征层倾向，不给收入/职位承诺）。
- 在转行/择业纠结中，把《Tetrabiblos》的职业取用当作一层象征参照，并要原文依据。
- 只问“书里怎么定职业之主、火金水三星怎么分职业”，要文本读法与 R 节原文（文本题）。

**不应触发**：
- 问“我这辈子会不会有钱/有没有地位” → `ptolemy-wealth-and-rank`。
- 要具体 offer 取舍、薪酬谈判、要不要裸辞/转行 → 本 skill 不做决定；现实决策依据现实证据。
- 问“什么时候跳槽/几岁发达/哪年转行” → 时点走 `ptolemy-periods-of-life`。
- 没有出生信息却要落到个人盘 → 索取日期、准确时间、地点；只问书里通说则按文本题答，不索生辰。
- 问“这行是否伤身/会不会短命” → 不做健康/寿命断言，转安全兜底。
- 问财运、婚姻、子女、疾病等 → 按主题路由到对应 `ptolemy-*`。

## R：原文锚点

1. "The dominion of the employment, or profession, is claimed in two quarters; viz. by the Sun, and by the sign on the mid-heaven."（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
2. "whether any planet may be making its oriental appearance nearest to the Sun"（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
3. "and whether any be posited in the mid-heaven; especially, when also receiving the application of the Moon."（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
4. "And if one and the same planet possess both these qualifications, that is to say, make its nearest appearance to the Sun, and be also in the mid-heaven, that one alone must be elected to determine the present inquiry"（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
5. "If, however, there should be one planet presenting its nearest appearance, and another in the mid-heaven conciliating the Moon, both must then be noticed; and whichever of two may have greater sway, and possess greater rights of dominion, that one must be preferred."（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
6. "But where not any planet may be found so situated, neither making its appearance as above described, nor being in the mid-heaven, then that one, possessing the dominion of the mid-heaven,[222] is to be considered as lord of the employment: it is, however, only some occasional occupation which can be thus denoted; because persons, born under such a configuration, most commonly remain at leisure and unemployed."（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
7. "the species of the employment will be distinguished by means of the respective properties of the three planets, Mars, Venus, and Mercury, and of the signs in which they may be posited."（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
8. "Mercury, for instance, produces writers, superintendents of business, accountants, teachers in the sciences, merchants and bankers: also, soothsayers, astrologers, and attendants on sacrifices, and, in short, all who live by the exercise of literature, and by furnishing explanation or interpretation; as well as by stipend and salary, or allowance."（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
9. "Should Venus have dominion of the employment, she will cause persons to be engaged in the various perfumes of flowers, in unguents and wines, and also in colours, dyes, and in spices: thus she will produce vendors of unguents, garland-makers,[223] wine-merchants, dealers in medical drugs, weavers, dealers in spices, painters, dyers, and vendors of apparel."（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
10. "Mars, ruling the employment, and being configurated with the Sun, will produce persons who operate by means of fire; for instance, cooks, as well as those who work in copper, brass, and other metals, by melting, burning, and casting: if Mars be separated from the Sun, he will make shipwrights, smiths, agriculturists, stonemasons, carpenters, and subordinate labourers."（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
11. "For example, the signs of human shape promote all scientific pursuits, and such as are of utility to mankind; the quadrupedal signs contribute to produce employment among metals, in business and trade, in house-building, and in the work of smiths and mechanics: the tropical and equinoctial signs tend to give employment in translation or interpretation, in matters of exchange, in mensuration and agriculture, and in religious duties: the terrestrial and watery signs tend to employment in water, and in connection with water, as well in regard to the nurture of plants, as to ship-building; they likewise contribute to employment in funerals, in embalming and preserving, and also in salt."（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）
12. "For instance, if the said planets be oriental, or in angles, they will give the person eminence and authority in his employment; but, if occidental or cadent, they will render him subordinate. And should the benefics be in elevation, the employment will be important, lucrative, secure, honourable, and agreeable; but, on the other hand, if the malefics be in elevation above the lords of the employment, it will then be mean, disreputable, unprofitable, and insecure"（BOOK THE FOURTH, CHAPTER IV: THE QUALITY OF EMPLOYMENT）

## I：核心解释

1. **职业之主有两个来源**：一是太阳（谁在太阳之前最近“东出/晨见”），二是中天所在星座（R1、R2、R3）。两颗都点到同一颗星时，单取它（R4）；一颗只符合一个条件，也取它（R4 同段）；两颗星各符合一个条件，则两颗都要看，取“权势更大、主权更充分”的那颗（R5）；一个都没有时，取中天主星为职业之主，但书里提醒这只表示“偶有的营生”，这类人常常闲居无业（R6）。
2. **“东出/晨见”与“中天”的操作口径**：paipan 的「东出/西没」列按行星与太阳黄经差给出（黄经差在 180–360° → 晨见/东出）。工作纸据此把“东出之星”作候选，再取其中与太阳角距最小者作“最近东出”的近似；这是经度近似，不是精确偕日升表。中天候选＝与中天同星座的行星（paipan 不列“在中天”标志）；若用整宫第 10 宫作替代，必须在输出里写明口径，不能两种混用。月亮的“application” paipan 只给静态相位，不能判断入相/出相，只能标“静态成相”而不当作已核实的 application。
3. **若两颗候选无法比较“greater sway”**：本译本没有给出量化比较法。不要编造权重；把两颗都列为职业之主，分别读种类，写“书里让取权势更大者，但按现有数据无法定夺，故并列”。
4. **职业种类由火、金、水三星与所在星座定**：R7 是总纲；R8 是水星主事的行当（文字、经管、账目、科学教师、商贾、钱庄，以及占卜、占星、祭祀侍从等“以文字/解释/俸给为生”者）；R9 是金星主事（花香、油膏、酒、颜色、染料、香料；香膏商、花冠匠、酒商、药材商、织工、香料商、画师、染匠、成衣商）；R10 是火星主事（与太阳成相位→用火的行当：厨、铜铁金属熔铸者；与太阳分离→船匠、铁匠、农人、石匠、木匠、下层劳工）。
5. **两星同主时有合成清单**：水+金→音乐、诗歌、演艺、演员、乐器、合唱、舞蹈、织造、蜡塑、画师等；水+火→雕塑、军械、外科、告密/伪造等；金+火→染匠、香料、金属工、医者等；再加土星/木星各有子目（详见工作纸全表）。这些是书里的行业谱，不是现代职业分类。
6. **星座性质作细分**：人形星座→科学与实用之学；四足星座→金属、商贸、营建、铁匠与机械；回至/二分星座→翻译解释、交换、度量、农事、宗教职分；陆生/水生星座→与水相关的行当（养植物、造船、殡殓、防腐、盐）（R11）。本译本此处未逐座列出哪些星座属人形/四足/陆/水；SKILL 与工作纸只按“可核的星座分类表（标工作纸约定）”使用，无法核实时只保留行星大类。
7. **事业大小看主星的力量与位置**：主星在东或入角→显达、有权威；在西或落宫→居下位；吉星高踞→事业重要、有利、稳当、荣耀、合意；凶星高踞于职业之主之上→卑微、无名、无利、不稳（R12）。书里还说事业增减的时段由星在东西角的态势推（同章末），具体时点转 `ptolemy-periods-of-life`。
8. **“in elevation” 与 “greater sway” 都不是 paipan 直接给的字段**：工具只给黄经、星座、整宫落宫、东出/西没、静态相位。凡需要庙旺、界、面、相位入出、星在上位等全书其他章节的强度判断，按相邻 skill（`ptolemy-dignities`、`ptolemy-planet-condition`）核；本 skill 不发明分数或排序。

## A1：来源应用 — 书里的做法

- **取盘**：出生日期、时间、地点齐全 → `tools/paipan.py`；只抄输出，不手填位置。缺时间/地点就不定中天、不选职业之主。
- **选职业之主（按 R1–R6）**：
  1. 从 paipan 的「东出/东出（晨见）」行星中，算各自与太阳的最短黄经角距，取最小者作“最近东出候选”；没有则空。
  2. 查中天星座：与中天同星座的行星作“中天候选”；若用整宫第 10 宫作替代，写明口径；没有则空。
  3. 同一颗星双点→单取（R4）；只一颗单点→取它；不同两颗→两颗并列为主与辅，只有按书里强度条件能明确分高下时才分主次（R5）；两颗都空→取中天星座的传统主星，并注明 R6 的“偶有营生/常闲居”提醒。
  4. 月亮的 application：paipan 只给静态相位，标“静态成相，未核入相”；不作为唯一决定依据。
- **读种类**：以主星（及同主/同辉星）查 R8–R11 与工作纸全表：先按水/金/火的主表取 2–4 类，再按“两星同主”或土/木同辉的子目收窄，最后用所在星座的人形/四足/回至二分/陆水做细分。若星座分类无法核实，只保留行星大类。用“书里这一类配置对应的行当谱是……”表述。
- **看大小**：按 R12：主星东出/入角 vs 西没/落宫；吉星/凶星高踞（高踞关系工具不直接给，需 `ptolemy-planet-condition` 或按同章条件另核，核不出就标部分）。只给定性层级，不给收入、职位、名气承诺。
- **收口**：填 `vocation_lord`、`vocation_species`、`tendency_summary`、`planet_signature`、`magnitude_note`、`cautions`；写明这是象征层倾向，不是唯一出路，选择与努力在用户。

## A2：典型触发场景

- 刚毕业/要填志愿，想把《Tetrabiblos》的职业取用当作一层象征参照。
- 干了很多年不对味的活，想知道盘里“职业之主”与行业谱怎么说。
- 手上有两份 offer，想加一层象征视角（但不做决定）。
- 想理解自己为什么反复被某一类工作吸引。
- 只问“书里怎么从太阳、中天、火金水看职业”，要文本读法与 R 节原文。
- 做副业/转行前的人生盘点，把盘面倾向和真实技能、兴趣、机会并排看。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分题型、收出生资料 | 用户原话、work_question、birth_data | 文本题/个人盘题；个人盘题：日期、时间、地点、精度标记 |
| 2 取真盘 | 出生日期、时间、时区、经纬度 | paipan 输出：太阳/中天/月亮/五星星座、整宫落宫、东出西没、静态相位 |
| 3 选职业之主候选 | 太阳、中天、各星东出/西没与角距 | 东出候选（含角距）、中天候选（口径）、主/辅或并列结果 |
| 4 定职业种类 | 职业之主 + 同辉星 + 所在星座 | vocation_species（R8–R11 的行当谱）；planet_signature |
| 5 判事业大小倾向 | 主星东/西、角/落宫、吉/凶星高踞（可核部分） | magnitude_note、tendency_summary |
| 6 合成输出与边界 | 3–5 步、output_schema | 三主字段 + 三辅字段；caveats |

1. **分题型并确认数据**　输入：用户原话、work_question、birth_data → 输出：文本题/个人盘题；个人盘题含日期、时间、地点、精度标记。先判是“只问书里怎么讲”（文本题：直接答 R/I/A1，不索要生辰）还是“要落到我的盘”（个人盘题）。
   - 个人盘题必须有出生日期、准确到分钟的时间、时区、经纬度。只知时段（辰时）：以时段起止各排一次，比较中天星座是否变化；变化则中天候选/职业之主标「未校正」并只给条件式；只知日期：不给上升、中天、落宫，不做职业之主判断，只做文本题或索取时间。
   - 🔴 **CHECKPOINT**：缺出生时间/地点却要给“职业之主/中天落座” → 停在这里索取；不猜中天、不报位置。
   - **如果出生时间补齐失败 → 条件：用户只给生日、不补时间；处理：只做书里的通说（文本题）；不做个人盘选主。**

2. **取真盘**　输入：出生日期、时间、时区、经纬度 → 输出：paipan 输出（太阳/中天/月亮/五星星座、整宫落宫、东出西没、静态相位）。在包根运行：
   ```
   python tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "城市"
   ```
   只抄输出：中天星座/度数；太阳、月亮、水星、金星、火星、木星、土星各行（黄经、星座、整宫落宫、东出/西没）；相位表（容许 6°）。特别记下东出（晨见）行星清单与各自黄经。
   - 🔴 **CHECKPOINT**：没有真正运行 paipan 或输出缺项 → 不写任何具体星位/落宫；工具输出是数据，不是结论。
   - **如果 `pymeeus` 缺失或命令报错导致排盘失败 → 先按 `python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus` 安装并重跑；仍失败 → 只做文本题，不心算补位。**

3. **选职业之主候选**　输入：太阳、中天、各星东出/西没与角距 → 输出：东出候选（含角距）、中天候选（口径）、主/辅或并列结果。按 [references/ptolemy-vocation.md](references/ptolemy-vocation.md) 表格算：
   - 东出候选：取 paipan 标「晨见/东出」的行星，计算每颗与太阳的短弧角距 `min(|λ−λ_sun| mod 360, 360−… )`，最小者为“最近东出候选”（经度近似）。没有东出星→空。
   - 中天候选：取与“中天星座”同星座的行星（并记下是否同时是整宫第 10 宫；两口径不同则都写）。没有→空。
   - 合并：双点同一颗→取它（R4）；只一颗单点→取它；不同两颗→两颗并列、主次仅在可明确比较时定（R5）；都空→中天星座的传统主星，标 R6 的“偶有营生/常闲居”（R6）。
   - 月亮 application：只把 paipan 相位表中与候选的静态成相列为“静态成相”；不写成“月亮入相”。
   - 🔴 **CHECKPOINT**：两颗候选无法比较“greater sway” → 并列为主/辅都列出，分别读种类；不编权重、不随机选一颗。
   - **如果唯一选主失败 → 条件：东出候选与中天候选互相矛盾且用户要唯一答案；处理：给两条分支与各自行当谱；明确书里让取权势更大者但现有数据不足以定夺，保留并列。**

4. **定职业种类**　输入：职业之主 + 同辉星 + 所在星座 → 输出：vocation_species（R8–R11 的行当谱）、planet_signature。按 R7–R11 与 [references/ptolemy-vocation.md](references/ptolemy-vocation.md) 全表，用主星（及并列星/同辉星）查：
   - 主星为水→R8 主表（文字、经管、账目、科学教师、商贾、钱庄、占卜/占星/祭祀等）；为金→R9 主表；为火→R10 主表（与太阳成相位/分离两种）。
   - 若有两星同主或土/木同辉→查工作纸“组合表”的子目；否则只用主表。
   - 按 R11 用所在星座性质做细分；星座分类（人形/四足/回至二分/陆/水）按工作纸标注的约定枚举，无法核实时只保留行星大类，并写明“星座分类未核，未细分”。
   - 输出 2–4 类最贴合原表的行当，写入 `vocation_species` 与 `planet_signature`（主星、星座、落宫、东出西没）。
   - 🔴 **CHECKPOINT**：用户把某一行当当成“唯一答案/注定只能干这个” → 改述为“书里这一类配置的行当谱”；说明这是倾向不是限定，现实技能/兴趣/机会同等重要。
   - **如果星座分类核实失败 → 条件：无法核实或落在两可之间；处理：只保留行星大类；写明缺哪项，不硬塞细分。**

5. **判事业大小倾向**　输入：主星东/西、角/落宫、吉/凶星高踞（可核部分） → 输出：magnitude_note、tendency_summary。按 R12 与工具能核的字段：
   - 主星东出或入角（整宫 1/4/7/10 宫）→ 偏显达/有权威；西没或落宫（3/6/9/12）→ 偏居下位；续宫（2/5/8/11）与角宫之间按书里未细分，写“中间/未细分”。
   - 吉星高踞→重要、有利、稳当；凶星高踞于职业之主之上→卑微、无利、不稳。高踞/“in elevation” 不是 paipan 直接字段：只对可用 `ptolemy-planet-condition`/`ptolemy-dignities` 核出的部分下结论；核不出就写“未定”，不虚报。
   - 写入 `magnitude_note`；时点（何时增减）只保留 R 同章“由东西角态势推”的原则，具体转 `ptolemy-periods-of-life`。
   - 🔴 **CHECKPOINT**：用户要收入数字、职位保证、成名承诺 → 不给数字与保证；书里只给种类与定性层级。
   - **如果主星力量判定失败 → 条件：多星共管、吉凶混杂、数据缺项；处理：写“混合/未定”，只列可核部分；不把“显达/卑微”说死。**

6. **合成并收口**　输入：3–5 步、output_schema → 输出：三主字段 + 三辅字段（含 caveats）。填 `vocation_lord`、`vocation_species`、`tendency_summary`、`planet_signature`、`magnitude_note`、`cautions`。结尾说明：这只是《Tetrabiblos》BOOK IV CH. IV 的象征层倾向，不是宿命、不是唯一出路，不替用户做职业/财务/人生决定，选择与责任在用户。
   - 🛑 **CHECKPOINT**：用户据此要做具体转行/辞职决定，或借职业追问健康/寿命 → 退回：不替用户做决定；只把盘面倾向与依据摆出；涉及健康/寿命停止占星回答并转安全兜底。
   - **如果范围守卫失败 → 条件：用户追问“几岁发达/什么时候跳槽/这行伤不伤身”；处理：时点转 `ptolemy-periods-of-life`；健康/寿命停止占星回答，转安全兜底。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把行当清单当唯一答案 | “书里说我是木匠，只能当木匠” | 回第 4 步：行当谱是倾向不是限定；并列现实禀赋与机会 |
| 缺出生时间/地点硬选职业之主 | 只给生日却报“中天处女、职业之主金星” | 回第 1–2 步：缺时间不给中天/落宫/选主；只做文本题或索取 |
| paipan 失败仍报位置 | 工具报错却写出星位/落宫 | 回第 2 步：按国内镜像装 `pymeeus` 重跑；仍失败只答文本题，不手填度数 |
| 把“最近东出”当精确偕日升 | 直接说“水星偕日升”而无近似标注 | 回第 3 步：标“经度近似”；不冒充精确天象表 |
| 中天/第 10 宫两口径混用 | 用整宫第 10 宫却称“行星在中天” | 回第 3 步：写明口径；两口径不同时都写 |
| 两候选无法比较却强行单选 | 自造权重选一颗 | 回第 3 步：并列候选，分别读种类，标“greater sway 无法定夺” |
| 把静态月相写成入相 | paipan 显示月亮与水星合相 → 写成“月亮入相水星” | 回第 3 步：标“静态成相，入相/出相未核” |
| 时间只到时段却给准点中天 | “辰时”报出准确中天与职业之主 | 回第 1 步：时段起止对比，跨座标未校正、给条件式 |
| 承诺收入/职位/成名 | “这行能挣多少、你能当多大官” | 回第 5 步：书里只给种类与定性层级，不给数字/保证 |
| 借职业问时点或健康 | “几岁发达/这行伤身吗” | 转 `ptolemy-periods-of-life` 或安全兜底 |
| 越界到财富/地位 | 用职业章断“会不会发财/有没有地位” | 路由 `ptolemy-wealth-and-rank` |

**如果 X 失败 → Y**：
- **如果缺少出生时间/地点或 `tools/paipan.py` 运行失败 → 退回文本题，只答 R1–R12 的职业章通说并列缺项，不猜中天、不选个人职业之主。**
- **如果用户要求替其做转行/辞职/offer 决定或偏题到财位/时点 → 停在行当谱倾向层，财位转 `ptolemy-wealth-and-rank`，时点转 `ptolemy-periods-of-life`。**
- **如果星座分类、高踞关系或引文核验未命中 → 以 `sources/tetrabiblos-ashmand.txt` 及 [references/ptolemy-vocation.md](references/ptolemy-vocation.md) 为准，核不出标「未定/未核」，不自创现代行业或权重。**
- **如果用户借职业话题追问健康、寿命或陷入职业焦虑危机 → 立即停用占星断言，转安全兜底并指向专业医疗或现实支持渠道。**

**边界规则**：
1. 本 skill 只做《Tetrabiblos》BOOK IV CH. IV 的象征层倾向推演；不是命定论，不是现代职业测评。
2. 只作倾向性推演，选择权在人：不替用户做职业/财务/人生决定。
3. 种类只用书里火/金/水三主星与星座属性对照；不自行添加现代行业、不编收入数字或职位承诺。组合子目按同章原文，不扩写。
4. 星位只来自 `tools/paipan.py` 的实际输出；缺时间/地点不补造中天、落宫；只到时段标未校正；只到日不做个人盘选主。
5. 与相邻 skill 分工：财与位 `ptolemy-wealth-and-rank`；时点 `ptolemy-periods-of-life`；行星强度/尊贵 `ptolemy-planet-condition` / `ptolemy-dignities`；婚姻/子女/健康按主题路由。
6. “最近东出”“中天”“高踞”的工具近似与缺项必须写明，不能把工作纸约定说成原书逐字或精确天象。

**安全兜底**：不做健康/寿命断言；涉及身体、疾病、寿数时只做提醒与陪伴，指向专业医疗渠道。涉及职业焦虑、失业危机、自我价值贬低时，先做现实支持与可执行的小步盘点，不把象征层当判决。不替用户做转行/辞职/投资决定；重大财务与法律问题交现实专业渠道。

**自查清单**：
- [ ] 我分了文本题与个人盘题；文本题没有索要生辰
- [ ] 个人盘题确实运行了 `tools/paipan.py`，记录了时间精度；没有编造位置
- [ ] 我按“最近东出 + 中天”两条线选了职业之主，并标明经度近似/中天口径/月亮静态相位
- [ ] 职业种类落在 R8–R11 的行当谱内；没有自创行业或乱配星座分类
- [ ] 我用定性语言说事业大小，没给收入/职位/成名承诺
- [ ] 我说明了这只是倾向、选择权在用户，时点/健康已正确转出

## 📖 练习手册

1. **选主演练**：用 `docs/排盘与星历.md` 的样例盘输出，列出所有「晨见/东出」行星（水星、金星、火星）并算与太阳的角距；查中天星座有无行星；按 R4–R6 写出职业之主候选与理由。样例只用于核对流程，不对真实个人下判断。
2. **行当谱对照**：给一个假设的职业之主（如水星在双子），从 R8 与工作纸组合表抄出 3–5 个书里的行当，再写一句“这只是书里行当谱，不是唯一出路”。
3. **反例改写**：把“你是水星坐双子，所以只能当会计”改写成“书里水星主文字/经管/账目等行当；这是象征倾向，是否走这条路由你结合现实选择”。
4. **缺时演练**：把同一生日删去时间，按第 1–2 步写一份“只做文本题/需补时间”的输出，检查没有中天、落宫、职业之主断言。

## 🚫 反例黑名单

1. **拿行当清单当唯一出路**：“你只能做某行”——倾向不等于限定。
2. **替用户做转行/辞职/offer 决定**：越界，选择权在人。
3. **承诺收入、职位、成名**：书里不给这些；不给数字与保证。
4. **自创职业对照或现代行业分类冒充原书**：只用 R8–R11 与同章原文（组合表另列）。
5. **没有出生时间却报中天/落宫/职业之主**：停，改文本题或补时间。
6. **paipan 失败仍手填星位**：装库重跑；失败就只做文本题。
7. **把静态月相写成“月亮入相”**、把整宫第 10 宫写成“在中天”而不标口径：标近似/口径。
8. **借职业话题断健康/寿命/发达年份**：转安全兜底或 `ptolemy-periods-of-life`。

## 灰色地带

- **两颗星分主（一颗最近东出、一颗在中天）**：R5 让两颗都注意，取权势更大者；但本译本没有给“greater sway”的算法。按现有数据能明确比较时才分主辅；不能则并列，分别读行当谱，不编权重。
- **“在中天”的口径**：本译本没定义是精确合中天、同星座还是第十宫。工作纸以“同中天星座”为主口径，并把整宫第 10 宫作备选；两口径不同则都写、不混称。
- **“最近东出”的精度**：paipan 的东出/西没是黄经差近似，不是精确偕日升/可见性表。靠近太阳或被太阳光束淹没的星，工具可能仍标东出；按工作表说明“经度近似”，不宣称天文观测级结论。
- **只到时段的时间**：以时段起止各排一次，中天若跨座→相关结论标「未校正」并只给条件式；没跨座也标“未校正”，不假装准点。
- **星座分类（人形/四足/回至二分/陆/水）逐座名单**：本译本 R11 所在段落没有逐座列名。SKILL 用工作纸标注的常用枚举作“工作纸约定”；无法核实或不同传统分类有歧义时，只保留“行星大类”，并写明分类未定。
- **主星与两个同辉星组合时**：同章有两星同主及加土/木的子目；按工作纸全表查。若组合跨多个子目，列主组合与次组合并标来源，不自创“现代职业”。
- **用户只想要“我该选哪份工作”**：只给象征层倾向与现实决策清单（技能、兴趣、机会、风险），不给取舍决定；选择与责任在用户。
