---
name: ptolemy-annual-atmosphere
description: 年、季、月与天象的气候推演。用户问“今年/这季的冷热干湿怎么推”“年新月/新满月怎么排季度盘”“十二星座气候本性”“日月晕、虹、流星等征兆怎么读”时使用。有真实时段与地点时，先用天文年历取准确朔望时刻，再用 tools/paipan.py 按纬度排角，按季度→月→日三层推演；无盘或纯文本问题只读原书方法；只作古代文本的倾向说明，不作具体天气预报。
input_schema:
  required: [year_or_period, season_or_month, location]
  optional: [quarter_anchor, ruling_planets, meteors_observed]
output_schema:
  primary: {period_anchor: string, atmosphere_tendency: string, sign_nature: string}
  secondary: [monthly_procedure, meteor_omen, safety_limit]
requires:
  pip: [pymeeus]
  commands: [python3]
---

# 时令气候推演：从年新月到天象征兆

**来源**：`sources/tetrabiblos-ashmand.txt`《Tetrabiblos》BOOK THE SECOND, CH. XI–XIV（Ashmand 英译）｜证据等级：firsthand｜十二宫气候全表、朔望取时与计算表见 [references/ptolemy-annual-atmosphere.md](references/ptolemy-annual-atmosphere.md)。

**先说明数据边界**：`tools/paipan.py` 只算给定时刻的上升、中天、七政黄经/星座/整宫位/东出西没及行星相位。它不搜索朔望、不给月亮黄纬、不给恒星、不给未来天气。任何盘面数字都必须来自真实排盘；缺的就是缺，不补造。

## 触发条件

**应该触发**：
- 问某年/季/月的冷热干湿、风雨倾向，想按托勒密的年新月、至分点锚月来排。
- 问“季盘用新月还是满月”“季度、月、日三层如何接起来”。
- 问十二星座各自的气候本性、某星座前中后段/南北半的差别。
- 给出实际观测到的日月晕、虹、彗星状光带、流星、卷云等，让按 CH. XIV 读晴雨风倾向。
- 纯文本研究题：只问章节方法或某条征兆的意思。

**不应触发**：
- 日月食、彗星等全体性事件 → `ptolemy-general-event-eclipse`；地区常态性格 → `ptolemy-region-familiarity`；大势与个人何者优先 → `ptolemy-general-particular-scope`；个人本命盘 → 本命主题 skill。
- 要现代气象台式的“下周三几点下雨/降雨量多少/是否台风登陆” → 不作具体预报，指向官方气象。
- 要灾害预言或收成判决 → 只作文本倾向，灾害信息以官方气象、农业部门为准。

**数据前提**：纯文本题不需排盘。要报“这一季/这个月”的盘面配置，必须有年份或时段、地点经纬度与时区，以及可信天文年历给出的朔望时刻；观测题必须有用户实际看到的征兆，不由模型代造。

## R：原文锚点

1. "In every annual revolution made by the Sun, the first new Moon of the year is to be considered as the point of the commencement of his circuit"（BOOK THE SECOND, CHAPTER XI）
2. "the point of the vernal equinox has been consequently designated by them as the beginning of the year"（BOOK THE SECOND, CHAPTER XI）
3. "it yet seems to be more consonant to nature, and more consistent with the facts, that the combined positions of the Sun, and the new, or full, Moon, which happen when the Sun is nearest to the points above mentioned, should mark the four beginnings"（BOOK THE SECOND, CHAPTER XI）
4. "The sign of Aries has a general tendency, arising from the presence of the Equinox, to promote thunder and hail."（BOOK THE SECOND, CHAPTER XII）
5. "Aquarius, in its general character, is cold and watery."（BOOK THE SECOND, CHAPTER XII）
6. "it is necessary, in every quarter, to observe, as above directed, the new or full Moon which may happen before"（BOOK THE SECOND, CHAPTER XIII）
7. "The second part of the consideration relates to each month, and requires a similar observation of the new or full Moon first taking place on the Sun’s progress through each sign"（BOOK THE SECOND, CHAPTER XIII）
8. "if a new Moon should have happened at a period nearest to the Sun’s transit over the past tropical or equinoctial point, the new Moon also in each succeeding sign, until the commencement of the next quarter, are to be observed; but, if a full Moon should have so happened, then similar observation is to be made of each subsequent full Moon."（BOOK THE SECOND, CHAPTER XIII）
9. "there is a certain variation in the constitution of the atmosphere, which usually commences about three days before, and sometimes, also, about three days after the Moon has equated her course to the Sun."（BOOK THE SECOND, CHAPTER XIII）
10. "the more general and first constituted cause takes precedence, and that the particular cause comes subsequently and secondarily"（BOOK THE SECOND, CHAPTER XIII）
11. "for the diurnal state of the atmosphere, the Sun’s rising should be remarked; for the nocturnal state, his setting"（BOOK THE SECOND, CHAPTER XIV）
12. "the Sun, when rising or setting, if he shine clear and open, free from mists, gloom, and clouds, promises serene weather."（BOOK THE SECOND, CHAPTER XIV）

## I：核心解释

1. **年度起点与四季起点**：书里把年之始放在春分，又把春分、夏至、秋分、冬至附近的新月或满月作为四季之始；更合自然的做法是取太阳最接近这四个点的朔望（R1–R3）。因此“年新月”不是机械的农历正月初一；它可能是冬至后、春分前最近的新月。两种表述不一致时，必须写明采用的取法。
2. **季度盘**：取该季前/最近至分点的朔望，按当地纬度起盘；看朔望所在宫、其主星及后随角宫的主星，按主星性质与星座气候本性判整季底色（R6）。译者注说原文“before”宜读作“at/near”，所以“最近”比“严格在前”更合上下文；这是译者读法，不是新条文。
3. **三层递进**：季度层统领一季；月层看太阳进入每宫后的第一个朔望，且**季首锚点是新月就一路跟新月，是满月就一路跟满月**（R7、R8）；日层再看日月准确相位、月亮与行星的三/六分、日月配速前后约三日的窗口（R9）。更普遍的原因优先，特殊原因随后修正（R10）。
4. **十二宫气候本性**：每宫有总体性质，又分前/中/后段与南/北半。总性举例：白羊雷雹、金牛暖而兼湿、双子温和、巨蟹晴暖、狮子闷热、处女湿而多雷、天秤多变、天蝎主雷、射手主风、摩羯主湿、水瓶冷湿、双鱼冷而多风（R4、R5；全表见参考文件）。同一季出现两套冲突性质时，先看季度主性，再用月/日及观测细化。
5. **天象征兆是日层微调**：白天看日出、夜间看日落，持续多久看日月相位；太阳清朗主晴，昏浊带云/晕主风雨；月亮在合、望、日月中间四分前后三日看薄清、薄红、暗厚；月晕、恒星增亮、积云状星团、彗星状光带、流星、卷云、虹各有规则（R11、R12；参考文件列 CH. XIV 其余条）。但工具不产出这些观测，也不预测其出现，只能读用户实际看到的。
6. **不能从 `paipan.py` 得到的字段**：朔望时刻（需天文年历/月相表）、月亮黄纬所指示的风向、恒星/上升同升恒星、未来相位发生时间、天象出现时刻。缺这些字段就标“未算”，不用想象填补。

## A1：来源应用 — 书里的取法

- **取年/季锚**：以太阳最接近春分（或各至分点）的朔望为锚；记录用的是“最近”还是“第一轮之后”的口径（R1–R3）。
- **排季度盘**：在朔望实际时刻、以目标地点纬度排盘；查朔望所在宫及其主星、后续角宫主星，结合星座气候本性定整季底色（R6）。
- **查十二宫本性**：用参考文件的全表（总性 + 前/中/后段 + 南/北半）；不要只凭太阳星座。
- **排月盘**：沿季度锚点的新/满序列，逐宫取太阳入宫后的第一个同类朔望，看角、主星、近相位与月纬（R7、R8）；月纬未算则留空。
- **看日层**：取日月准确相位、月亮与行星相位；在配速前后约三日看变化（R9）。若主因与特殊因冲突，按 R10 先主后次。
- **读征兆**：从 CH. XIV 对照表逐条查观测，不拿征兆代替预报（R11、R12）。

## A2：典型触发场景

1. “按托勒密，今年这一季的冷热干湿大概是什么底色？地点在成都。”
2. “年新月到底是春分后的第一个新月，还是离春分最近的新月？”
3. “我想给某个季度排盘，是跟新月还是满月？后面每个月怎么跟？”
4. “今晚月亮外圈发红、破碎，按书里主什么？”
5. “雨后天晴出现彩虹，书里算转晴还是转雨？”
6. “十二宫各自的气候本性是什么？只要文本解释，不用排盘。”

## E：执行步骤

**输入→输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 分诊与收字段 | 用户原话、年份/时段、地点、是否给观测 | 文本题/盘题；锚点与缺失字段 |
| 2 取朔望时刻 | 年份/季、可信天文年历或用户给的朔望表 | 年/季/月锚点的准确本地时刻与来源 |
| 3 排锚点盘 | 锚点时刻、时区、经纬度 | `paipan.py` 原表：上升/中天/七政/宫位/相位 |
| 4 季度底色 | 朔望星座度数、星座气候表、宫主星 | 季度冷热干湿与主次依据 |
| 5 月/日细化 | 月序列朔望、相位表、三日前后的窗口、实际观测 | 月倾向、日层微调、未算字段 |
| 6 收口与边界 | 以上字段、风险问法 | 带置信限制的倾向答复；不作预报 |

1. **分诊与收字段**　输入：用户原话、年份/时段、地点、是否给观测 → 输出：文本题/盘题；锚点与缺失字段。纯文本题（问章节、宫性、征兆含义）→ 直接读 R/I/[references/ptolemy-annual-atmosphere.md](references/ptolemy-annual-atmosphere.md)，不索地点；盘题 → 收年份/季/月、地点经纬度、时区、已有朔望表或观测。**若地点只有名称没有经纬度 → 请用户补经纬度或明确可用地点；没有坐标就不报当地角与宫位，只可按星座气候总性给无盘文本倾向，并标明“未排当地盘”。若问的是现代天气预报 → 说明只作古代文本倾向，指向官方气象。**
   🔴 **CHECKPOINT**：没有“时段 + 经纬度 + 可信朔望时刻”，不得说“本季盘上新月落某宫”。
2. **取朔望时刻**　输入：年份/季、可信天文年历或用户给的朔望表 → 输出：年/季/月锚点的准确本地时刻与来源。按 R1–R3 用天文年历、可信星历网站/软件或用户提供的月相表，列出目标年/季内春分、夏至、秋分、冬至及最接近的朔望；季度锚取“最近至分点的朔望”，月锚取太阳入每宫后的第一个与季首同类的朔望（R7–R8）。记下来源与时刻精度。**若 `paipan.py` 无朔望搜索 → 不自行推算朔望日期；若朔望表不可得 → 退回文本层，或让用户给锚点时刻。若两个朔望与至分点距离接近 → 把两个候选都记下，优先“最近”，并注明敏感度。**
   🔴 **CHECKPOINT**：季首是新月还是满月必须明确；不确定就不进入月序列。
3. **排锚点盘**　输入：锚点时刻、时区、经纬度 → 输出：`paipan.py` 原表（上升/中天/七政/宫位/相位）。对每个锚点在包根目录运行（示例用占位符，改成真实输入）：
   ```bash
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ --lat LAT --lon LON --place "PLACE"
   ```
   读出上升、中天、七政的星座与黄经、整宫位、东出/西没、主要行星相位。**若 `pymeeus` 缺失 → 按 `docs/排盘与星历.md` 用清华镜像安装；若出现 GBK/Unicode 编码错误 → 加 `-X utf8`；若运行仍失败 → 停止盘面输出，只作文本读法；若生时/时刻只给时段 → 上升与宫位标“未校正”，只用星座级结论。**
   🔴 **CHECKPOINT**：每个盘面数字都要能对应到某次真实运行或用户给的数据；不得手写“上升某度”。
4. **季度底色**　输入：朔望星座度数、星座气候表、宫主星 → 输出：季度冷热干湿与主次依据。按 R4–R6 读锚点朔望的星座与度数，查 [references/ptolemy-annual-atmosphere.md](references/ptolemy-annual-atmosphere.md) 的星座总性 + 该度数所在前/中/后段；再看朔望星座主星和盘上上升/中天主星的属性，把主性写在前、修正写在后。**若星座总性与分段性质相反 → 以总性为底、分段作限定，不悄悄丢掉一头；若主星与星座性质冲突 → 按 R10 把更普遍者置前，保留张力；若涉及固定星、未算的角主 → 明说缺数据，不编。**
   🔴 **CHECKPOINT**：不能用“今年巨蟹所以多雨”一句话代替季度盘与主星判断。
5. **月/日细化**　输入：月序列朔望、相位表、三日前后的窗口、实际观测 → 输出：月倾向、日层微调、未算字段。确认季首锚点的新/满类型，按 R7–R8 同类型列月锚；月层写入“太阳入宫后的首个同类朔望”的星座/主星/相位。日层只用日月准确相位、月与行星的相位，以及用户实际给的晕/虹/流星等观测，按 R11–R12 与参考表读；将 R9“配速前后约三日”当变化窗口。**若朔望序列缺环 → 不补造月锚，只写“缺该月数据”；若用户没有给观测 → 不虚构月晕/虹/流星；若 `paipan.py` 没有月纬或未来相位 → 对应栏写未算，不用“木星主风”之类替代月纬风向。**
   🔴 **CHECKPOINT**：月锚的朔望类型必须与季首一致；发现一处不一致，回到步骤2重排周序列。
6. **收口与边界**　输入：步骤 1–5 字段、风险问法 → 输出：带置信限制的倾向答复（不作预报）。按 schema 填 `period_anchor`（采用哪一轮朔望、成对口径与缺项）、`atmosphere_tendency`（冷热干湿/风雨倾向及证据）、`sign_nature`（星座总性与分段）、`monthly_procedure`（新/满序列与月锚）、`meteor_omen`（有观测才写，否则“未提供”）、`safety_limit`。语气用“偏/倾向/较多”，并写“未校正”与数据缺口。**若用户要“下周三一定下雨/降雨量/大旱绝收” → 不提供确定性结论，改述文本倾向并请查官方气象与农情部门；若出现灾害恐慌 → 只陈述可核的文本，指向官方预警与应急信息。**
   🛑 **CHECKPOINT**：答复最终不得含“必然大旱/必然丰收/某日必雨”式断言。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式（X） | 长什么样 | 退回动作（→ Y） |
|---|---|---|
| 无坐标还报当地盘 | 只给“东北”就报上升/宫位 | → 补经纬度与时区；否则只作文本读法 |
| 把 `paipan.py` 当朔望搜索器 | 让工具直接找年新月，或编新月日期 | → 查可信年历/用户朔望表；工具只排给定时刻 |
| 工具缺库/编码失败 | 缺 `pymeeus` 或 GBK 报错 | → 国内镜像安装；加 `-X utf8` 重跑；仍失败退文本 |
| 新/满序列跟错 | 季首是满月，后面跟新月 | → 回步骤2，按季首类型统一全季 |
| 年首口径混用 | 把春分后的第一个新月与最近春分的新月混在一起 | → 先声明用哪一口径，记录两种结果差异 |
| 星座总性与分段冲突 | 只看“水瓶冷湿”却忽略后段主风 | → 总性为底、分段限定，必要时列两说 |
| 主因/次因倒置 | 用一次月晕推翻整季底色 | → R10：季度主性优先，观测只作日层修正 |
| 缺月纬/恒星却编风向 | 没算月纬就说“东风” | → 写“未算”；不用行星性质冒充月纬风向 |
| 把征兆当具体预报 | “今晚月晕，明天必暴雨” | → 只写倾向；具体天气查官方气象 |
| 灾害恐慌/收成定论 | “今年必然绝收” | → 不预言；给官方农情/气象渠道 |

**如果 X 失败 → Y**：
- **如果缺少经纬度、朔望时刻或 `tools/paipan.py` 运行失败 → 先退到“无盘只读文本”层，按 R1–R12 讲星座总性与方法并列缺项，不虚构盘面或月锚。**
- **如果用户偏题到日月食、地区常态或个人本命盘 → 停止越界展开，路由至 `ptolemy-general-event-eclipse` / `ptolemy-region-familiarity` / `ptolemy-nativity-framework`。**
- **如果月纬、恒星或征兆条文核验未命中 → 以 `sources/tetrabiblos-ashmand.txt` 及 [references/ptolemy-annual-atmosphere.md](references/ptolemy-annual-atmosphere.md) 为准，未算字段标「未算」，不编风向。**
- **如果用户要求现代确定性天气预报、收成定论或产生灾害恐慌 → 停在古代倾向文本，直接指向官方气象、农情与应急预警渠道。**

**边界规则**：
1. 只讲冷热干湿、风雨等大气倾向；不判吉凶、不判个人命运、不判收成盈亏。
2. 没有真实盘面，不给具体盘面配置；没有观测，不造天象征兆。
3. 三层顺序不可跳：季度 → 月 → 日；普遍原因优先于特殊原因。
4. 与相邻主题分工：日月食/彗星 → `ptolemy-general-event-eclipse`；地区常态 → `ptolemy-region-familiarity`；本命 → 本命主题；现代天气 → 官方气象。
5. 安全边界：不作具体天气预报、不作灾害预言、不引起恐慌；台风、暴雨、干旱、农损风险以官方气象与农业部门发布为准。

**用户自查清单**：
- [ ] 我分清了文本题与盘题，盘题是否用了真实经纬度与朔望表？
- [ ] 我说明了年/季锚的取法（最近至分点 vs 其他）与朔望来源？
- [ ] 我按季度→月→日推进，月锚的朔望类型与季首一致？
- [ ] 我把星座总性、分段性质、主星、观测分层写清，没相互冒充？
- [ ] 我用的是“倾向”，没有具体日期预报、灾害预言或收成判决？

## 📖 练习手册

1. **锚点找错练习**：给一份含春分与前后两次朔望的年历表，标出按 R3 应选的季度锚；再写一句若按“春分后第一个新月”会选哪一个，两者差多少。
2. **十二宫气候卡**：用参考文件抄 12 宫总性，每宫补“前/中/后段”各一短语；遮住答案复述。
3. **跟序演练**：假设季首是满月，列出下一季三个月应各看哪个朔望；再假设季首是新月，重列一遍。
4. **征兆核对**：用一条真实观测（如“月晕两环、色暗而厚”）在参考表中查对应倾向，并写出至少一条“不能据此预测哪一天”的理由。

## 🚫 反例黑名单

1. 让 `paipan.py` 去“找年新月”，或编一个朔望时刻排盘。
2. 只看太阳星座或太阳入宫，不给经纬度就报当地上升与季度盘。
3. 季首是满月却一路跟新月，或把季度、月、日三层混成一层。
4. 用一次月晕/彩虹推翻季度主性，或把征兆说成“明天必雨”。
5. 报“某年必然大旱、绝收”之类灾害预言或收成定论。
6. 把恒星、月亮黄纬、未来相位等 `paipan.py` 没算的字段编出来。
7. 把文本读法包装成现代气象台的确定性预报。

## 灰色地带

- **“first new Moon of the year” vs “nearest 春分”**：R1 与 R3 两种说法并存；本 skill 默认用 R3 的“最近至分点朔望”，并写清口径。若用户坚持“春分后第一个新月”，照读但标差异。
- **“before”是“前”还是“近”**：译者注明确认为宜读作“at/near”；本 skill 采用“最近”，并在答复中说明这是译者解释。
- **朔望与至分点的“最近”边界**：两次朔望距离接近时，不硬选一个；列两候选、说明敏感度，或只报共同底色。
- **星座气候 vs 现代气候**：古代宫性是一套象征分类，不是现代气象机制；与实况冲突时以官方气象为准，不拿古法改天气结论。
- **天象观察者误差**：晕的环数、颜色、云的形态带主观性；先记录用户原话与观测条件，再做倾向读法，不补写没看到的细节。
- **年/季的历法边界**：公历年、回归年、春分年不同；输出中写清采用哪种年份边界。
