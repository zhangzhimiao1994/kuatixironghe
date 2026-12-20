---
name: ptolemy-region-familiarity
description: 地域与民族的星象亲缘。当用户问“这个地方的人什么气质”“某个国家或民族的文化性格”“按气候带和星座给一个地区定调”时使用。用气候平行圈（南／北／温带）、东西轴、四组三方星座与四大象限、行星与恒星亲缘、建城盘或当政者天顶，给一个地区做倾向性画像；城市级落点须先用 tools/paipan.py 取真位。这是《Tetrabiblos》象征层的古代地区描述，不是对真实人群或民族的事实断言。
input_schema:
  required: [region_name, climate_band]
  optional: [quadrant, founding_date, ruler_birth]
output_schema:
  primary: {climate_temperament: string, triplicity_reading: string, region_character: string}
  secondary: [fixed_star_link, metropolis_link, caveat]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 地域亲缘：给一个地区做倾向性画像

**来源**：《Tetrabiblos》BOOK THE SECOND，CH. II「PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE」、CH. III「THE FAMILIARITY OF THE REGIONS OF THE EARTH WITH THE TRIPLICITIES AND THE PLANETS」、CH. IV「THE FAMILIARITY OF THE REGIONS OF THE EARTH WITH THE FIXED STARS」（Ashmand 译本，`sources/tetrabiblos-ashmand.txt`）｜证据等级：firsthand

- **配套工作纸**：[references/ptolemy-region-familiarity.md](references/ptolemy-region-familiarity.md)（气候带/三方星座/象限映射表、建城盘取数表、核对清单）
- **证据边界**：R1–R12 是原书逐字英文；古代地名与现代国界的对应、气候纬度换算等标为「工作纸约定」。书里 CH. II–III 的族群描写是公元二世纪的民族志与地志成见，只能作象征素材，不得当作真实人群的事实，更不得用来贬低任何民族或地区。

## 触发条件

**应该触发**：
- 问某地区/国家/民族“大体是什么气质、文化性格”，并要按《Tetrabiblos》的气候带、三方星座、象限来读。
- 问“南方/北方/温带的人书里怎么分”“东方人为什么说勇敢、西方人为什么说内敛”。
- 要把某片古代国土对应到四组三方星座之一、并解释主星与同掌星。
- 有建城日期或当政者出生信息，问某城市“与黄道哪一处相应”。
- 问“这个民族是不是天生如何”，想把书里的说法与 R8 的限界对齐。

**不应触发**：
- 问某个具体人的性格、命盘 → 走个人命盘类 skill（`ptolemy-nativity-framework` 等），不是地区画像。
- 问日月食、彗星落在一片区域意味着什么 → `ptolemy-general-event-eclipse`。
- 问某地区年/季天气、收成 → `ptolemy-annual-atmosphere`。
- 问“先看大势还是先看个人”的层次问题 → `ptolemy-general-particular-scope`。
- 要真实的人口学、民族学、遗传学结论 → 本 skill 只给象征层读法，真实研究走事实资料与专业方法。
- 要地图边界/现代国家归属的精确考证 → 本 skill 只按原书古代区域框架做落位，历史地理考证另查专业资料。

## R：原文锚点

1. "The peculiarities of all nations are distinguished according to entire parallels and entire angles, and by their situation with regard to the Sun and the Ecliptic."（BOOK THE SECOND, CHAPTER II: PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE）
2. "The climate which we inhabit is situated in one of the Northern Quadrants: but other nations, which lie under more southern parallels, that is to say, in the space between the equinoctial line and the summer tropic, have the Sun in their zenith, and are continually scorched by it."（BOOK THE SECOND, CHAPTER II: PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE）
3. "Their constitutions, therefore, abound in cold, and are also highly imbued with moisture, which is in itself a most nutritive quality, and, in these latitudes, is not exhausted by heat: hence they are fair in complexion, with straight hair, of large bodies and full stature."（BOOK THE SECOND, CHAPTER II: PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE）
4. "The nations situated between the summer tropic and the Arctic circle, having the meridian Sun neither in their zenith nor yet far remote from it, enjoy a well-temperated atmosphere."（BOOK THE SECOND, CHAPTER II: PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE）
5. "the natives of those countries which lie towards the east excel in courage, acting boldly and openly under all circumstances"（BOOK THE SECOND, CHAPTER II: PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE）
6. "whence it follows that the inhabitants of the west are milder, more effeminate and reserved."（BOOK THE SECOND, CHAPTER II: PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE）
7. "And thus, in each particular climate, certain peculiar qualities are to be found, arising from the natural familiarity which it holds with the stars and the twelve signs."（BOOK THE SECOND, CHAPTER II: PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE）
8. "And although these qualities do not pervade it, in such a manner as to be necessarily exhibited by every individual native, yet they are so far generally distributed as to be of much utility in investigating particular events"（BOOK THE SECOND, CHAPTER II: PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE）
9. "It has been already stated that there are four triplicities distinguishable in the zodiac. The first, composed of Aries, Leo, and Sagittarius, is the north-west triplicity; and Jupiter has chief dominion over it on behalf of its northern proportion; but Mars also rules with him in reference to the west. The second, consisting of Taurus, Virgo, and Capricorn, is the south-east; and in this triplicity Venus bears chief rule, in consequence of the southern proportion; but Saturn also governs with her in consideration of the east. The third, composed of Gemini, Libra, and Aquarius, is north-east; and Saturn is here the principal lord, in consequence of the eastern proportion; Jupiter, however, governs with him in reference to the north. The fourth triplicity is constituted of Cancer, Scorpio, and Pisces, and is south-west; it owns Mars as its principal ruler, in consideration of its western proportion; and, on behalf of the south, it is also governed by Venus."（BOOK THE SECOND, CHAPTER III: THE FAMILIARITY OF THE REGIONS OF THE EARTH WITH THE TRIPLICITIES AND THE PLANETS）
10. "And hence it is evident that each quadrant is in familiarity with two oppositely-placed triplicities, its whole extent being adapted to the one triplicity which governs it as an entire quadrant; but its particular parts, situated about the middle of the earth, and lying, as regards the rest of the quadrant, in a direction contrary to that assigned to the whole quadrant altogether, being adapted to the other triplicity which rules the particular quadrant lying opposite to it. The planets exercising dominion in both these triplicities also hold familiarity with these particular parts; but, with the other more remote parts of any quadrant, only those planets hold familiarity which rule in the single triplicity to which the whole quadrant is allotted. With the said particular parts about the middle of the earth, Mercury also, as well as the other planets in dominion, bears familiarity, in consideration of his meditative condition and common nature."（BOOK THE SECOND, CHAPTER III: THE FAMILIARITY OF THE REGIONS OF THE EARTH WITH THE TRIPLICITIES AND THE PLANETS）
11. "In addition to the rules which have been already given, respecting the familiarity of the regions of the earth with the signs and planets, it must be observed, that all fixed stars which may be posited on any line, drawn from one zodiacal pole to the other, through such parts of the zodiac as may be connected with any particular country, are also in familiarity with that particular country."（BOOK THE SECOND, CHAPTER IV: THE FAMILIARITY OF THE REGIONS OF THE EARTH WITH THE FIXED STARS）
12. "And, with regard to metropolitan cities, it is necessary to state, that those points or degrees of the zodiac, over which the Sun and Moon were in transit, at the time when the construction of any such city was first undertaken and commenced, are to be considered as sympathizing with that city in an especial manner; and that, among the angles, the ascendant is principally in accordance with it."（BOOK THE SECOND, CHAPTER IV: THE FAMILIARITY OF THE REGIONS OF THE EARTH WITH THE FIXED STARS）

## I：核心解释

1. **先看气候位置，不先看血统**：全民族特性按“整个平行圈与整个角”，以及相对太阳与黄道的位置来分（R1）。书里的框架是三条带：赤道到夏至线之间（太阳过顶、酷热）、北极圈及以北（太阳热力远）、两者之间的温带（寒暑有变但不烈）（R2–R4）。这是古人以纬度与日照做的自然解释，不是基因或血统论。
2. **气候带→一般气质（书里的倾向词）**：南方带被描述为热而黑肤卷发、身材矮小、性情热而性急；北方带寒湿、肤白直发、身材高大、性情冷而野；温带体态匀称、性情良好、聚居成社会、有文明习惯；温带中“更靠南者更勤勉灵巧、更适合学问”（R2–R4 及 CH. II 同章）。这些是**书里的分类词**，不是对今天任何地方居民的事实判断。
3. **东西轴**：东方属太阳（阳、昼、右），因此书里说东方人勇敢、行事公开；月亮合朔后总在西方出现，西方属月亮（阴、左），因此说西方人更温和、阴柔、内敛（R5、R6 及同章）。这是象征分类，不是价值排序。
4. **每个气候又与星座/行星亲缘**：各地有其与某些星座、行星的自然亲缘，因而有某些特质（R7）；但原文明说这些特质**不必然**在每一个当地人身上出现，只是大体分布，用来辅助研究具体事件（R8）。这是本 skill 的限界句，任何地区画像都必须并读。
5. **四组三方星座**：西北＝白羊·狮子·射手，木星为主、火星同掌（西）；东南＝金牛·处女·摩羯，金星为主、土星同掌（东）；东北＝双子·天秤·水瓶，土星为主、木星同掌（北）；西南＝巨蟹·天蝎·双鱼，火星为主、金星同掌（南）（R9）。
6. **四大象限与“近中央”叠加**：整个陆地按地中海—阿拉伯湾等古地理线分成四象限：西北（欧洲/凯尔特—加拉太）、东南（大亚细亚南部）、东北（斯基泰一带）、西南（利比亚/西埃塞俄比亚一带）；整个象限对应一组三方星座，靠近“地的中央”的部分方向相反，叠加对面那一组三方星座，并且水星也因“思虑的、共通的本性”加入亲缘（R10 及 CH. III 同章）。
7. **恒星亲缘**：凡与某国相关的黄道部位，沿从黄道一极到另一极的同一线排布的恒星，也与该地亲缘（R11）。原书 CH. IV 没有给出现代星表；没有恒星坐标/黄经数据时只能作原则说明，不编具体恒星落点。
8. **城市级锚点**：都会城市与建城时日月经过的黄道度数“特别同情”，四轴中以上升点最相应；若建城日期查不到，则以当政君主或实际长官命盘的天顶替代（R12 及 CH. IV 紧接句）。这条是**城市级**，不能拿来给现代国家或整个民族定命。
9. **CH. III 的整张表是原书的古代地理—族群对应**：书里给每个星座列出“远离地中部的国家”和“近地中部的国家”，并给各地区直接的性格断语（例如西北象限“不耐拘束、爱自由、好战、勤勉、高傲”等）。这些断语是公元二世纪的材料，只能作为象征层素材；本 skill 不把它们升级为现代族群结论。

## A1：来源应用 — 书里的做法

- **定气候带**：有纬度或明确气候带就按 R2–R4 分南方带/北方带/温带；温带内可再分“偏南（更勤勉、更适合学问）/偏北”。没有地区或纬度时，先补 `region_name` 与 `climate_band`，不硬定。
- **过东西轴**：按 R5、R6 写东方（太阳性：勇敢、公开）或西方（月亮性：温和、内敛）一层的象征倾向；这是书里的方位分类，不是对本地区居民的实测评价。
- **套三方星座与象限**：按 R9 找象限对应的一组三方星座、主星、同掌星；若该地区靠近“地的中央”，按 R10 叠加对面一组 + 水星。象限边界含糊时写两套并标主从（工作纸约定）。
- **查恒星（有数据才做）**：按 R11 说明“沿黄道极线同线的恒星与地区亲缘”；没有可靠星表/黄经数据时，只写原则，不编星名与度数。
- **查城市锚点（有数据才做）**：有建城日期/时间/地点 → 用 `tools/paipan.py` 取建城盘的太阳、月亮度数（有准点再取上升）；无建城资料但有当政者出生信息 → 取当政者命盘的天顶（MC）；两者都无 → 明说“无城市级锚点”，不补造。
- **照表读断语**：CH. III 以“星座—国家—性格词”的表读；读时始终带上 R8 的“不必然在每个个体身上出现”。
- **反歧视硬线**：书里对各族群的肤色、习俗、宗教等描写是古代民族志与成见（部分带明显贬义），引用时必须标“公元二世纪原书说法/历史材料”，不得用于现实贬低、歧视或刻板印象。

## A2：典型触发场景

- “我想按《四书》看看某个地中海沿岸地区大体是什么气质与文化性格，你怎么按书里读？”
- “书里为什么说东方人勇敢、西方人内敛？这是什么机制？”
- “我有座古城的建城日期（或当政者生日），能按 CH. IV 找它对应的黄道度数吗？”
- “某地跨在温带和热带交界，书上到底归哪一组三方星座？”
- “这个民族是不是天生就那样？书里自己怎么说？”
- “我在做跨体系文化分析，需要给一个地区补一笔象征层画像，但不想把古代偏见当事实。”

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分题型、过适用闸门 | 用户原话、region_name、是否问具体个人/天象 | 地区画像题/城市锚点题/不适用路由 |
| 2 气候带与东西轴 | 地区名、纬度或气候带、相对方位 | climate_temperament（南北带+东西轴，带 R8 限定） |
| 3 象限与三方星座 | 地区所属古地理象限、是否近中央 | triplicity_reading（三方星座、主星、同掌星、主从） |
| 4 取真位（仅城市/当政者锚点题） | founding_date 或 ruler_birth + 时区/经纬度 | paipan 输出：建城盘日月/上升或当政者天顶；否则无锚点 |
| 5 恒星与城市锚点收束 | 步骤4 结果、可选恒星资料 | fixed_star_link / metropolis_link（无数据则明标无） |
| 6 合成画像并加边界 | 2–5 步、output_schema | climate_temperament / triplicity_reading / region_character / caveat |

1. **分题型并过适用闸门**　输入：用户原话、region_name、是否问具体个人/天象 → 输出：地区画像题/城市锚点题/不适用路由。判断是要给**地区/城市**做象征画像，还是问具体人、日月食、年景？具体人 → 个人命盘类；日月食 → `ptolemy-general-event-eclipse`；年景 → `ptolemy-annual-atmosphere`；层次 → `ptolemy-general-particular-scope`。
   - 🔴 **CHECKPOINT**：用户要的是真实人口学/民族学结论或要贬低某群体 → 不进入“事实断言”模式；只说明本 skill 的象征层材料，并引 R8。
   - **如果补齐地区名与气候带失败 → 条件：用户只给一句“看看这个地方”；处理：先问清地区名与大致纬度/气候带（`region_name`、`climate_band` 是必填），给不出就只做“宽泛气候带”的假设式说明，并标前提不足，不虚构当地画像。**

2. **定气候带与东西轴**　输入：地区名、纬度或气候带、相对方位 → 输出：climate_temperament（南北带+东西轴，带 R8 限定）。按纬度/气候带对照 [references/ptolemy-region-familiarity.md](references/ptolemy-region-familiarity.md) 写南方带、北方带或温带（R2–R4），再按相对方位写东方/西方（R5、R6）。气候带边界（夏至线/北极圈）用现代近似纬度时标明“工作纸换算”；不把书里的古代族名直接贴到现代国家。
   - 🔴 **CHECKPOINT**：出现“某地人天生如何”“低等/野蛮”等事实或贬低表述 → 立即改为“书里这一类说法”，并加 R8“不必然在每个个体”的限定；反歧视硬线生效。
   - **如果唯一归类失败 → 条件：该地跨气候带；处理：写两带的并置（如温带偏南/北方带边缘），标明主次依据；不硬选一个、不把两带特征叠成确定性断言。**

3. **定象限与三方星座**　输入：地区所属古地理象限、是否近中央 → 输出：triplicity_reading（三方星座、主星、同掌星、主从）。按 R9 把地区落到四组之一，写主星/同掌星；若该地按 CH. III 属“近地的中央”部分，按 R10 加对面一组与水星，并说明这是叠加而非替代。现代国界与古代地名的对应不确定时，只做“大致方位/气候带”的落位，列出可能的对应并标不确定。
   - 🔴 **CHECKPOINT**：地区落在象限边界或两套说法都说得通 → 写两套、标主从（近中央者以对面三方星座为叠加；远离中央者以本象限为主），不混成一句。
   - **如果唯一定位失败 → 条件：用户逼问“到底归哪一组”；处理：书里给的是古代地理框架，现代边界对应本身不确定；给出主读与备选读，并注明需要历史地理资料才能定，不伪造确定归属。**

4. **取真位（只对城市锚点/当政者锚点题执行）**　输入：founding_date 或 ruler_birth + 时区/经纬度 → 输出：paipan 输出（建城盘日月/上升或当政者天顶；否则无锚点）。按 `docs/排盘与星历.md`，在包根运行：
   ```
   python tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "城市"
   ```
   - 建城盘：读太阳、月亮黄经度数；时间准到分钟才读上升；只到日则只取日月星座级，不给上升。
   - 当政者命盘：读中天（MC）星座/度数；只知日期不给 MC。
   - 古代日期必须先确认历法换算（儒略历/公历等）；换算不确定时不排盘、不报锚点。
   - 🔴 **CHECKPOINT**：没有建城日期/时间或当政者出生信息，或无法确认古代历法 → 输出“无城市级锚点”，不补造上升/天顶。
   - **如果 paipan 运行失败 → 先按 `python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus` 安装并重跑（报错/缺 `pymeeus` 时）；仍失败则城市锚点留空，只做气候与三方星座读法，不虚构度数。**

5. **补恒星与城市锚点**　输入：步骤 4 结果、可选恒星资料 → 输出：fixed_star_link / metropolis_link（无数据则明标无）。有可靠黄经/恒星资料才按 R11 谈恒星亲缘；没有就写“缺恒星数据，仅保留原书原则”。把第 4 步的日月度数（或 MC）写成 `metropolis_link`，并标清“建城盘/当政者天顶”的来源与精度（R12）。
   - 🔴 **CHECKPOINT**：不能用“现代某星在某座”去冒充原书 CH. IV 的恒星亲缘；缺数据就标缺。
   - **如果城市锚点计算失败 → 条件：只有城市名和现代坐标、没有建城资料；处理：只能做气候带/大致方位画像；不编建城盘。**

6. **合成倾向画像并收口**　输入：2–5 步、output_schema → 输出：climate_temperament / triplicity_reading / region_character / caveat。按 output_schema 填 `climate_temperament`（气候带+东西轴）、`triplicity_reading`（三方星座/主星/同掌/叠加）、`region_character`（书里 CH. III 的倾向词，带 R8 限定）、`fixed_star_link`、`metropolis_link`、`caveat`。用“书里把这一类地区描述为……/象征层倾向”，不用“某地人就是……”。
   - 🛑 **CHECKPOINT**：最终文本出现对真实群体的贬低、歧视或“天生”断言 → 删改并引 R8；必要时停止画像、只做文本说明。
   - **如果反歧视边界守卫失败 → 条件：用户把画像拿去给具体个人贴标签；处理：拒绝把群体倾向落到个人：说明 R8 的“不必然在每个个体”；个人问题转个人命盘 skill 或停止。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把象征画像当事实 | “某地人天生就如何” | 回 R8 与第 2/6 步：只作象征倾向，不必然在个体出现；不是人口学结论 |
| 用古代成见贬低族群 | 复述“吃人/无神/野蛮”等当现实评价 | 标“公元二世纪原书说法”；停止歧视性使用，改述为历史材料 |
| 缺地区/气候带硬推 | 只有“看看这个地方”就下结论 | 回第 1 步：补 `region_name`、`climate_band`；给不出则只作假设式宽泛说明并标前提不足 |
| 象限边界/跨界含糊 | 两套说法混着给、无主从 | 回第 3 步：按 R10 近中央叠加对面三方星座，写两套并标主从 |
| 现代国界硬套古地名 | 把古代“利比亚/斯基泰”直接等同现代国家 | 只做大致方位/气候带落位；对应不确定时列可能项并标不确定 |
| 虚构城市锚点 | 无建城信息却给上升/天顶度数 | 回第 4 步：无资料就写“无城市级锚点”；不补造 |
| 恒星数据虚构 | 无星表却报具体恒星与黄道度数 | 回第 5 步：只保留 R11 原则说明，标“缺恒星数据” |
| 工具/历法问题 | 古代日期未换算或 paipan 报错仍报度数 | 回第 4 步：先确认历法与安装 pymeeus；仍失败则不做锚点 |
| 越界到天象/个人 | 用本 skill 判日月食吉凶或个人命运 | 按触发条件路由；本 skill 只做地区象征画像 |
| 用古代评价词给现代群体排序 | “文明/野蛮”“优等/劣等” | 更正为历史文本描述，不做价值排序，不制造对立 |

**如果 X 失败 → Y**：
- **如果缺少地区名、纬度或建城/当政者资料 → 只按宽泛气候带做假设式说明或标「无城市级锚点」，列缺项，不虚构盘位与对应。**
- **如果用户要求真实人口学/民族学结论或偏题到个人命盘/日月食/年景 → 停在象征层文本读法，并按主题路由至对应 `ptolemy-*` 或事实资料渠道。**
- **如果引文或古代地名对应回查未命中 → 以 `sources/tetrabiblos-ashmand.txt` 及 [references/ptolemy-region-familiarity.md](references/ptolemy-region-familiarity.md) 为准，核不出则标「不确定/未列」，不补造。**
- **如果出现族群贬低、歧视或给真实个体贴标签 → 立即触发反歧视硬线，并读 R8 停止群体定性，仅保留历史文本说明。**

**边界规则**：
1. 本 skill 只做《Tetrabiblos》Book II CH. II–IV 的地区/城市象征读法；不判具体个人、不判天象事件、不判年景。
2. 必须并读 R8：这些性质“不必然在每个个体身上出现”，只是大体分布。书里的族群断语是公元二世纪的材料，不得当作对真实人群的事实断言，更不得用于歧视、贬低、煽动对立。
3. 城市级判断必须有建城资料（日期；准确时间才有上升）或当政者出生信息；没有就明说无锚点，不虚构。
4. 星体/黄道位置只来自 `tools/paipan.py` 的实际输出；出生/建城时间精度按 `docs/排盘与星历.md` 标注；古代日期历法不确定时不排盘。
5. 与相邻 skill 分工：天象事件 `ptolemy-general-event-eclipse`；时令气候 `ptolemy-annual-atmosphere`；层次取舍 `ptolemy-general-particular-scope`；个人命盘 `ptolemy-nativity-framework`。
6. 一切结论用倾向语言（“书里描述为/象征层偏向”），不用“必然/注定/天生就是”。

**安全兜底**：涉及民族、地域、宗教、肤色时反歧视硬线优先；不生产刻板印象或群体对立内容。涉及就医、心理危机、法律等现实问题时，只做提醒与陪伴，指向专业渠道，不做诊断或替代专业意见。

**自查清单**：
- [ ] 我确认了地区名与气候带；没有把现代国界硬套古代地名
- [ ] 我过东西轴时说明这是象征分类，不是价值排序
- [ ] 我把地区落到三方星座/象限，并在近中央时标出叠加与主从
- [ ] 我始终并读 R8：“不必然在每个个体身上出现”
- [ ] 城市锚点题真的运行了 `tools/paipan.py`（或明确说明为何不能）；没有虚构度数
- [ ] 我没有复述古代贬义断语当作现实事实，也没有对真实族群贴标签

## 📖 练习手册

1. **气候带归类**：在地图上挑三个纬度不同的地区，各写“偏南/偏北/温带”一句书里的倾向词，并标出这是古代分类而非现代事实。
2. **三方星座表**：默写四组三方星座、象限、主星与同掌星（R9）；再挑一个国家按 CH. III 的表说明它属“远离中央”还是“近中央”，近中央者补上叠加组与水星。
3. **边界重写**：从 CH. III 挑一句最刺眼的古代族群断语，改写成“原书在某章把这一类地区描述为……；这是公元二世纪材料，不必然在每个个体出现”，并删去任何现实贬义。
4. **取数核对**：拿一个**假设**建城日期/时间/经纬度，运行 `tools/paipan.py`，把太阳、月亮黄经、上升（若时间准到分钟）填入工作纸；再用只到日期的版本说明哪些字段必须留空。

## 🚫 反例黑名单

1. **把象征画像当事实说出**：“某地人天生就是这样”——违背 R8；改为书里的倾向描述并加限定。
2. **拿古代民族志断语贬低真实族群**：把肤色、习俗、宗教描写当现实评价——反歧视硬线，停止。
3. **无地区/纬度也给结论**：只有一句“看看这个地方”——补 `region_name`、`climate_band`，否则只作假设式宽泛说明。
4. **用本 skill 判日月食/年景/个人命运**——按触发条件路由到对应 skill。
5. **把地区画像直接安到某个具体人头上**——群体倾向不等于个人；回 R8，转个人命盘或停止。
6. **无建城资料却报上升/天顶度数**；**无星表却报恒星亲缘度数**——不补造，标缺数据。
7. **把“近中央叠加”写成“替代”**：丢掉本象限只讲对面三方星座——回 R10，主次分明。

## 灰色地带

- **跨气候带/跨象限**：书里承认同一气候内还有局部差异（临海成航海者、平原成骑手、土壤肥沃则定居，CH. II）。跨界时写两套并标主从，不硬选一边；局部差异只作补充，不盖过气候/象限主读。
- **现代国家与古代地名的对应**：书里的地名多已消失或改名，现代国界与古代地理框架并不一一对应。只做“大致方位/气候带”落位，列可能对应并标不确定；不硬套、不伪造精确归属。
- **恒星亲缘缺数据**：R11 只给“沿黄道极线同线”的原则，CH. IV 没有现代星表。没有可靠黄经/恒星资料时保留原则说明，不补星名度数。
- **用户执着于“我们这个地方的人到底怎么样”**：把话题从“事实断定”转到“书里的象征素材怎么看”，并始终带上 R8；若转向贬低或歧视，停止该方向并只做文本说明。
- **建城日期是古代历法**：儒略历/公历换算不确定时，宁可只做气候与三方星座读法，也不排一个不确定的盘。
