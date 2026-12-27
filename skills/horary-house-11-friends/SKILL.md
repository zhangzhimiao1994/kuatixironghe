---
name: horary-house-11-friends
description: 当用户显式请求卜卦占星并问及「第十一宫：朋友、希望与议会」时使用；依据《Christian Astrology》中朋友、希望、议会与支持者的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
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

# 第十一宫：朋友、希望与议会

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜**取证范围**：Book I, Chap. VII 的宫义 + Book II, Chap. LXXXVII–LXXXVIII 的问事条文；不取 Book III 的本命断法。｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查与工作纸：[references/horary-house-11-friends.md](references/horary-house-11-friends.md)

## 触发条件

**准入条件（重大抉择/全面分析协同触发）**：用户提出具体事件二选一、成败、关系或职业去留等重大具体抉择、要求「全面分析」、或出现显式/白话问事词「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘、起问事盘、占星问事、看看这件事能不能成」时进入（术语问句算显式）；缺提问时刻与地点时走原书条件读法并明示缺项。：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。

**应该触发**：
- “请用卜卦占星看：我希望这次申请能通过，盘面是……”
- “卜卦占星里第十一宫怎么读？我希望某人支持我，但没有具体说哪件事。”
- “我和一位朋友闹翻了，问能否和好，盘面……”
- “卜卦问两个人是否彼此有情、互相喜欢。”
- “议会/理事会会不会支持我？卜卦盘里看哪一宫？”
- 只问文本：“Lilly 的第十一宫管朋友、希望、议会，原文条件是什么？”

**不应触发**：
- 只报生日、只说“看看我今年人缘/运气”，没有点名卜卦占星 → 不激活。
- 要八字、六壬、奇门、紫微、风水、塔罗、现代表座运势，或本命盘朋友宫 → 不激活。
- 问“具体某职位能否拿到”“某笔钱能否到手”“某场官司能否赢”，并且把具体对象点了名 → 按 R8 先归它自己的宫位，不用本宫代替；本 skill 只保留“希望/贵人是否施力”的切片与跨宫提示。
- 要保证某朋友一定回心转意、给具体和好日期 → 进入本 skill 也只到条件层，不给保证或日期。

**R 节引文说明**：以下引文逐字保留源文件的 OCR 拼写、长 s 作 f、`¬` 断词、页内符号与空格，只把连续空白压成单空格。每条均为 `sources/christian-astrology.txt` 的归一化子串；读义时参照 I 节，不据模糊 OCR 字形反推现代星体。

## R：原文锚点

1. “It doth naturally reprefen t Friends and Fdendfhip, Hope, Trail, Confidence,! he Praife,or Difpraife of any one; the Fi¬ delity or fallen die of Friends”（Book I, Chap. VII）
2. “in a Com¬ mon-wealth governed by a few of the Nobles and Commons, it perfonates their aifiilance in Councell : as in London the tenth Houfe reprefents the Lords Major; the eleventh the Common- Councell; the Afcendant the generality of the Commoners of the laid City.”（Book I, Chap. VII）
3. “It is the Houfe ofFriends> Hope, Substance of Kings.”（Book II, Chap. LXXXVII）
4. “Behold if there be any good afpeft between the Lord of the a (pendant and eleventh, or Reception or tranflation ot light, or that the Lord of the afeendant be in the eleventh, or the Lord of the eleventh in the afeendant: all or any of thefe gives hope of obtaining the fame.”（Book II, Chap. LXXXVII）
5. “If there be none of thefe,behold 2> , and if (he be not qualified with the Lord of the eleventh, afore- faid, judge the contrary.”（Book II, Chap. LXXXVII）
6. “When any one asketh for a thing he hopes to Have of His Prince, Lord, Matter or Noble-man, as fome Dignity, &c. be¬ hold if the Lord of the eleventh houfe doe apply unto the Lord of the afeendant, or. the Lord of the afeendant to the Lord of the eleventh, fay then he (hall have the thing hoped for j and it theafpeft be by A or he (hall obtaine the fame with great eafe and (petd: but if the afpeft be with □ or <p, he (hall get it with much labor and tedioulneflej yea,although there be Re¬ ception ofSignificaters”（Book II, Chap. LXXXVII）
7. “If you find the Receiver of the difpofition of the 2> in a com¬ mon Signejjudge He (hall have but part of the thing hoppdfor s If the fame Receiver be in a.movable Signc,he (hall onely have the name, or a probability of having thereof, or elfe very little of it r but if the fame Receiver be in a fixed Signe, he lhall have the thing whole and compleat”（Book II, Chap. LXXXVII）
8. “But if the querent (hall manifeft the thing and name it, then you muft behold the t dng in its owne proper place pertaining to the fame Houfe, and fo judge of the hopes or noc hopes thereof.”（Book II, Chap. LXXXVII）
9. “IF one aske, If be (hall joyne, awl be at Concord and Unity with his Friend, or net? behold cbeLord of the afcendant and 3, if you find them applying to the Lord of the eleventh houfe, fay they (hall both joyne and agree together ; if the application be by * or A they (hall agree and joyne together with refptft, defire, joy and love: but it the application be by □ or , in their jovning there (hall be brawling and ftfife, and the one (hall be irkfome to the other 5 and note, that the application which is by oP ,is worfe then that which is by □.”（Book II, Chap. LXXXVIII）
10. “If it be asked of the love of two, viz. if the one doe love the other or not ? behold the Lord of the eleventh, feventh and third, and if the Lords of the(e houfes doe behold the Lord of the afcen¬ dant with a ^ or A afpeft they love one another; but if the afpeft be by □ or rf>, they love not, or but teeth outward”（Book II, Chap. LXXXVIII）

## I：核心解释

1. **本宫管什么**：第十一宫是朋友、友谊、希望、信任/信心、称赞或责备、朋友的忠信或虚假；在团体政治语境里，R2 把“贵族与平民共治的议会中的协助”交给本宫，并以伦敦为例说第十一宫代表 Common-Council。R3 的“Substance of Kings”是国王的财库/宫廷资源这一古义，不是普通人问收入时可直接套用的第二宫财帛。
2. **先破一个误用**：R8 明说，如果问者把“所希望之物”明确说出来并点了名，就要看那件事本身所属的宫位，而不是一律留在第十一宫。具体职位→第十宫类问题；钱财→第二宫类；诉讼→第七宫类；健康→第六宫类。第十一宫留给“希望、朋友、贵人是否施力、议会/团体是否支持”等没有被具体事物宫接走的层面。
3. **希望成否的主条文**：R4 列四类迹象——第一宫主与第十一宫主有吉相位；二者有接纳；有光线传递（translation of light）；或第一宫主落第十一宫、第十一宫主落第一宫。只要其中任一类成立，原文说“gives hope of obtaining the fame”。注意 R4 的用词是“gives hope”，不是“保证得到”。
4. **R4 不成立时的回落**：R5 说若上述迹象一个都没有，就看月亮；若月亮未与第十一宫主构成原书要求的“qualified”，判作相反。原句没有在本段展开 “qualified” 的全部操作；缺这层字段时只写“条件未满足/未给”，不自行补造一套月亮规则。
5. **向贵人/上级求取**：R6 是另一条判断：问者向 Prince、Lord、Master、Noble-man 求一件所希望的事（原句举例“as fome Dignity”）时，看第十一宫主与第一宫主是否互相 apply；有 apply 则“shall have the thing hoped for”。若为吉相位，得之易且快（原文此处 OCR 作 `by A or`，缺一个相位符号；按同句吉凶对照只读作“吉相位→ease/speed”，具体是哪一个回清晰底本核对）；若为刑/冲，即便有接纳也要费大 labor。原句保留“even with reception”的让步，不能因有接纳就忽略刑冲的费力。
6. **得到多少**：R7 看“接纳月亮之支配的那颗星”（即月亮的定位星）所在星座的性质：落在 common sign，只得到一部分；落 movable sign，只得到名称、可能性或很少一点；落 fixed sign，才得到完整的东西。这条是“部分/名分/全部”的原文分级，不是现代百分比预测。
7. **朋友和合与否**：R9 只处理“能否与朋友和好、同心”这一支：看上升主与月亮是否 apply 到第十一宫主；有 apply 则双方会结合、和好。相位为六合/三合，和好带尊重、愿望、喜乐与爱；为刑/冲，结合中会有争吵、冲突、彼此厌烦；冲比刑更差。这里看的是 apply（入相），不是已分离的相位。
8. **两人是否有情**：R10 专门处理“两个人是否彼此相爱”的问题，并看第十一宫主、第七宫主、第三宫主；这些宫主若以吉相位照第一宫主，则彼此有情；若为刑/冲，则不爱或只是表面情谊。这条只读“情谊/爱意”的原文条件，不代替婚姻、婚约或第七宫婚姻判断。
9. **议会/团体**：R2 只给第十一宫在团体与议会中的象征位置；实际问题是“某个议会/理事会是否支持我”时，可用第十一宫及其主星，按 R4/R6 的“联系与相位”读希望与支持。原书没有票数、席位、多数派、民调或现代组织程序的条件；这些一律标缺项。
10. **本宫不等于“想要就一定成”**：R1 同时列“fidelity or falseness of Friends”和“Praise or Dispraise”，表示本宫既能示好也能示坏；先查相位性质、接纳、部分/全部与是否被具体事物宫接走，再谈倾向。

## A1：来源应用

| 用户所问 | 先判分支 | 取用的 R | 必须核对的字段 | 读法上限 |
|---|---|---|---|---|
| “我希望某件事能成”（未点名具体事物，问的是希望/贵人是否施力） | 一般希望 | R1、R3、R4、R5、R6、R7 | 上升主、月亮、第十一宫主、彼此吉相位/接纳/光线传递/互落对方宫位、月亮是否“qualified”、月亮定位星所在星座性质 | 得到多少按 R7 分“部分/名分或很少/全部”；不给日期与必然结果 |
| “希望拿到某职位/某笔钱/赢某官司”且已经点名 | 归具体事物本身的宫 | R8 为分宫规则；R2/R3 仅保留“希望/贵人”切面 | 所点事物的宫位与宫主；若仍问贵人是否帮忙，另列第十一宫主与第一宫主关系 | 第十一宫不代替第十宫/第二宫/第七宫；原书 R6 与本条并存的张力要在文中注明 |
| “与朋友闹翻，能否和好/继续合作” | 朋友和合 | R9、R1 | 上升主、月亮、第十一宫主、是否 apply、相位是六合/三合还是刑/冲、冲还是刑 | 只许说和好/争执的条件，不保证对方一定回应 |
| “两个人是否相爱/彼此有情” | 两情 | R10、R1 | 第十一、第七、第三宫主是否照第一宫主、相位吉凶 | 不是婚姻判断，也不是读心术；缺宫主就缺项 |
| “议会/理事会会不会支持我” | 议会/团体 | R2、R4/R6（按问题类型取） | 第十一宫主与上升主联系、相位/接纳；所问团体是否确为第十一宫对象 | 不读票数、席位、选举结果；没有 R 条件就停 |
| 只问“第十一宫管什么/原句何意” | 文本题 | R1、R2、R3；可辅以 R4–R10 作条件例 | 原句、章次、句中条件 | 不索要时间地点、不排盘、不落到个人 |

**引用纪律**：
- 每一条实质判断后标 R 编号；R 里只有 “gives hope” 的，不写成 promise；R7 的“部分/名分/完整”三级不得省略。
- “Substance of Kings”只作古义解释，不把它当个人财富预测；问个人钱财时按第二宫类问题拆出。
- 出现吉相位/凶相位时要把名称写出；OCR 符号不全的句子，回清晰底本核对，不靠缺符号猜成吉相位。

## A2：典型触发场景

1. **一般希望**：“卜卦占星：我希望这次申请能通过，盘里上升主与十一宫主有吉相位，我该怎样按原书读？” → 走 R4、R5、R7，并问清是否点名了具体事物；若点名则按 R8 检查该事物的宫位。
2. **朋友们和好**：“我和朋友闹翻了，问能否和好。” → 走 R9，核上升主/月亮是否 apply 第十一宫主与相位性质。
3. **两人有没有情**：“问两个人是否互相喜欢。” → 走 R10，核第十一/第七/第三宫主与第一宫主。
4. **议会支持**：“地方议会/理事会会不会支持我的提案？” → 走 R2、R4/R6；不碰票数与党派预测。
5. **文本题**：“第十一宫是不是朋友宫？‘Substance of Kings’是什么意思？” → 不索盘；按 R1–R3 解释，并区分 R8 对“点名事物”的分宫规则。
6. **错误触发**：“只报生日看人缘。”没有显式卜卦词 → 不激活。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门并分题 | 用户原话、所问具体内容 | 进入本 skill / 不激活 / 归具体事物宫位 / 文本题 |
| 2 分流并收材料 | 问题、盘或时间地点 | 文本题标记；盘题的时间地点/已有盘/缺项；“是否点名事物”标记 |
| 3 定象征星 | 盘面字段/文本 R | 上升主、月亮、第十一宫主、相关宫主（R9/R10 另加）；缺项 |
| 4 逐条核条件 | 盘面事实与本问分支 | 条件对照表：R 编号、原书条件、盘面事实、满足/不满足/缺资料 |
| 5 查回落与冲突 | 条件表 | R5 反向条件、R6/R9 相位性质、R7 三级、R8 分宫、R6/R8 张力说明 |
| 6 收口 | 条件、缺口、边界 | perspective / insight / action 与 condition_match / missing_info |

1. **过闸门并分题**　输入：用户原话与所问具体内容 → 输出：是否进入本 skill + 分支归类（一般希望/向贵人求取/朋友和合/两情/议会/文本题）+ R8 点名事物分宫标记（对照 [references/horary-house-11-friends.md](references/horary-house-11-friends.md) §B1）。
   - 先确认显式词「卜卦占星／卜卦盘／问事盘／时占盘／卜卦星盘」或同义术语文本问句；没有显式词，整行不显示本 skill。
   - 所问已经点名具体职位/钱财/诉讼/健康等 → 在表中记下“点名事物归其本宫”（R8）；本 skill 只保留“希望/贵人/朋友”这一层。
   - 核心是朋友和合 → R9；两人相爱 → R10；议会/团体 → R2；一般希望 → R4–R7。
   - **如果用户只问“今年人缘/运气”而没有显式卜卦词 → 不激活；如果补了显式词但不给具体所问 → 只做第十一宫文本读法，列缺项。**
   - **🔴 CHECKPOINT**：未过闸门不引 R、不判盘面。
2. **分流并收材料**　输入：问题、盘或时间地点 → 输出：文本题标记，或盘题的时间地点、已有盘面与 `missing_info`。
   - 文本题只读 R 句义与条件，不索要时间地点；盘题要收：①所问之事及是否点名具体事物；②提问的当地日期、时刻与时区（夏令时是否校正）；③地点经纬度；④已有盘面（上升、宫位、行星、相位）。
   - 包内有 `tools/horary.py` 时，按问时排盘（整宫制，只列盘面）：
     `python tools/horary.py --question "能否与朋友和好" --date 2026-12-20 --time 14:30 --tz 8 --lat 31.23 --lon 121.47 --place 上海 --json`
     读取 `result.asc`、`result.houses`、`result.planets`、`result.aspects`；时区与夏令时由输入者确认。
   - **如果排盘命令失败 → 只用用户已有盘面；两者都无 → 不报上升/宫位，转文本读法并列出缺项。**
   - **🔴 CHECKPOINT**：缺提问时刻或地点时不给上升/宫位；问“具体职位/钱财”却未指出对象时，不替他决定宫位。
3. **定象征星**　输入：盘面字段或文本 R → 输出：上升主、月亮、第十一宫主及相关宫主（R9/R10 另加）清单 + `missing_info`（对照 [references/horary-house-11-friends.md](references/horary-house-11-friends.md) §C1）。
   - 逐项写：上升星座及上升主、月亮落宫/落座/相位、第十一宫头与第十一宫主、二者与上升主/月亮的相位和接纳、是否 apply、月亮定位星及所在星座（R7 用）。问朋友和合用 R9，再加上升主与月亮；问两人相爱用 R10，再加第七、第三宫主；问议会用 R2 的第十一宫主；问贵人就按 R6 的双方。
   - **如果上升主、月亮、第十一宫主三者中任一项缺失 → 缺关键象征链，不给“成/不成”结论。**
   - **🔴 CHECKPOINT**：不补未给的行星、宫主、接纳或“apply”状态。
4. **逐条核条件**　输入：盘面事实与本问分支 → 输出：条件对照表（`R 编号｜原书条件｜盘面事实｜满足/不满足/缺资料`）。
   - 一般希望：先核 R4 的任一类迹象（吉相位/接纳/光线传递/落对方宫位）；若全无，按 R5 查月亮是否与第十一宫主 qualified，否则记相反；R7 只在要看“得到多少”时用，并写清 common/movable/fixed 三种结果。
   - 向贵人/上级求取：核 R6 的 apply 方向与相位性质；刑/冲即便有接纳也写“费力”。
   - 朋友和合：只核 R9 的 apply 与六合/三合/刑/冲；R9 没有 apply 或条件不成立时，不借 R4 的“hope”来补。
   - 两人相爱：只核 R10 的第十一/第七/第三宫主与第一宫主相位；缺哪一宫主就列哪一宫缺。
   - 议会/团体：核第十一宫主与上升主的联系和相位；票数、席位、程序结果无 R 依据，列缺项。
   - 点名事物：先用 R8 把事物归入本宫；若仍保留 R6 的“求贵人”问法，两者并列标出，不合并成单一句。
   - **如果所需宫主/相位/星座性质未给 → 该条只能记“缺资料”，不能记“满足”。**
   - **🔴 CHECKPOINT**：R4 的 “gives hope” 不得写成保证；R7 的“部分/名分/完整”必须同时带出，不得只写“能成”。
5. **查回落与冲突**　输入：第 4 步条件对照表 → 输出：R5 反向条件、R6/R9 相位性质、R7 三级与 R6/R8 张力说明。
   - 必须检查三类反证：①R5 的“没有 R4 迹象且月亮未 qualified → 判相反”；②R6/R9 的刑冲比吉相位差，R6 明说刑冲即使有接纳也 labor；③R8 的分宫可能把整题从第十一宫接走。
   - 如果 R6 与 R8 同时看似可用（R6 例里含 “some Dignity”，R8 又要求点名事物归本宫） → 两条都写出，标明各自的章句与适用问法，不擅自调停成“既看十一宫又看十宫”的新规则。
   - 如果只满足 R7 的 movable sign（只得到名字/可能性/很少） → 写成部分/名分结果，不写成“全得”。
   - 如果用户要求朋友“一定回心转意” → 只回 R9 的 apply 与相位条件，不给动机保证或应期。
6. **收口**　输入：条件表、缺口与边界 → 输出：`perspective`/`insight`/`action` + `condition_match` + `missing_info`。
   - `perspective`：题型（一般希望/朋友/两情/议会/文本或点名事物边界）+ 按哪些 R + 倾向层级 + 缺项。
   - `insight`：逐条写盘面事实 + R 编号 + 条件成立情况；带相位名称与 R7 三级结果。
   - `action`：只写现实可核对动作，如“确认你点名的究竟是职位还是贵人施力，两者分表核算”“给对方一次明确沟通，不把盘面当对方意愿的替代证据”。不写保证复合或改运。
   - `condition_match`、`missing_info`：按 schema 填。
   - **如果用户要求保证、具体月份或“对方一定爱我” → 停在条件层，写明本 R 节无应期与读心条文，给缺项与可核对步骤。**
   - **如果用户要求排“票数/民调/议会多数” → 标“本 R 节无对应条文”，只保留第十一宫与上升主联系的条件读法。**

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设盘面，仅示范；非真实天象）**：
> 问：卜卦占星，我和一位朋友闹翻了，能否和好？假设盘面：上升天秤，上升主金星落第十一宫狮子并 apply 三合第十一宫主太阳（太阳落第三宫射手）；月亮也在第十一宫狮子，apply 三合太阳；未见金星/月亮与太阳成刑冲；太阳为第十一宫主。

- **perspective**：这是第十一宫“朋友和合”盘题。按 R9，上升主与月亮都入相第十一宫主，且为三合，原书条件支持“可和好、带尊重与善意”的读法；这是一条征象，不是对方必然回应的保证。
- **insight**：上升主=金星，月亮=第十一宫内另一征象星，第十一宫主=太阳。R9 要求“Lord of the ascendant and Moon applying to Lord of the eleventh”：金星与月亮均 apply 三合太阳，满足；相位为三合而非刑/冲，故按 R9 读作“agree and joyne together with respect, desire, joy and love”。R1/R3 仅定宫义；R4/R5 不拿来替 R9 判和好；R10 不适用。
- **action**：主动发一次明确、低压力的沟通，确认对方是否愿意谈；把对方的实际回应当证据，不把盘面当对方意愿。若涉及现实冲突升级，使用现实支持渠道。
- **condition_match**：R1/R3 宫义成立；R9 的 apply 与吉相位条件成立；R4/R5/R6/R7/R8/R10 不适用于本和合分支（R8 只用于说明没有点名其他事物）。
- **missing_info**：假设盘未给金星、月亮、太阳的精确容许度与是否已在出相后；若容许度未给，只写“假设入相三合”，不换成实际断语；未问其他具体事物。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 未过闸门却激活 | 只说“看看人缘/今年运气”，就开始读第十一宫 | 查显式卜卦词；没有就整行不显示 |
| 把点名事物硬留十一宫 | 问“能否拿到某具体职位”，只读第十一宫主 | 按 R8 归其本宫（职位→第十宫类）；第十一宫只保留“希望/贵人”切面 |
| 把 “gives hope” 写成保证 | 见吉相位就说“一定得到/一定和好” | 改回 R4 的“hope”与 R9 的“agree”原文力度，列缺项 |
| 忽略相位性质 | 见 apply 就写好，不管六合/三合/刑/冲 | 按 R6/R9 分出 ease 与 labor/争吵；冲比刑更差照原文保留 |
| 忽略 R7 三级 | 见一个希望条文就写“全部实现” | 按月亮定位星所在 common/movable/fixed 写“部分/名分或很少/完整” |
| 把朋友、两情、婚姻混成一题 | 用 R10 直接断“会结婚”，或把 R9 当爱情保证 | 朋友用 R9、两情用 R10；婚姻与婚约另归第七宫类问题 |
| 把 “Substance of Kings” 当个人财帛 | 问个人收入却按第十一宫断 | 只作古义解释；个人财帛用第二宫类问题 |
| 拿议会象征断票数 | 说“十一宫有吉星，所以会赢多数席位” | 明说 R2 只给议会象征，无票数/席位条文；只读支持联系的条件 |
| 缺盘或错盘硬判 | 缺时间地点仍给上升；或把提问者上升直接当第三人的 | 只做文本读法；第三人问题缺明确盘面依据就停 |
| 编造章句/日期 | 说“原书三周内必有回音”或补出现代民调规则 | 回 R 节；没有就写缺依据 |

**如果 X 失败 → Y**：
- 如果过闸门失败（无显式卜卦词） → 整行不显示，不用“人缘/希望”泛词硬触发。
- 如果分宫失败（所问对象已被点名却留在第十一宫） → 先按 R8 归入其本宫；本 skill 只保留希望/贵人/朋友切片，并写清分宫。
- 如果收齐象征星失败（缺上升主、月亮或第十一宫主任一关键项） → 不判“成/不成”；写缺项，能读的只限文本条件。
- 如果回落核对失败（R4 全无且月亮资格未给） → 按 R5 只写“条件未满足/缺资料”，不补造月亮规则。
- 如果份量核对失败（只取到 R7 的 movable sign） → 明说“只名字/可能性/很少”，不改写成全部。
- 如果边界收口失败（用户要求保证、具体日期、对方一定爱你） → 停在条件层，给 R9/R10 的条件与缺项，不写承诺。

**边界规则**：
1. 只给原书条件与条件级倾向；不写“一定/必然/注定”，不给具体应期、终身断语或复合保证。
2. 不替用户做关系、法律、财务决定；不写改运、和合术、请托鬼神类效果。
3. 缺字段照实列缺；“gives hope”“part”“name”等原文力度词不放大。

**自查清单**：
- [ ] 是否显式点名卜卦占星？是否先按 R8 检查了有没有点名具体事物？
- [ ] 是否分清一般希望（R4/R5/R7）、向贵人求取（R6）、朋友和合（R9）、两情（R10）、议会（R2）？
- [ ] 相位是否写出六合/三合/刑/冲？R7 是否写了三级结果？
- [ ] 是否检查了 R5 的相反条件和 R6 的“刑冲即使有接纳也 labor”？
- [ ] 是否把“Substance of Kings”与现代个人财帛分开？是否没有用第十一宫断票数？
- [ ] 是否没有给具体应期、关系保证或读心式断言？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **分宫**：给以下五句各选宫位或分支：①“希望朋友帮我介绍机会，没点名具体职位”；②“能不能拿到某公司主管职位”；③“和朋友能否和好”；④“两人是否彼此有情”；⑤“地方议会有多少人支持我”。参考答案要点：①一般希望，R4/R5/R7 与 R6（若问贵人施力）；②点名事物，按 R8 归第十宫类；③R9；④R10；⑤R2 只给议会象征，票数无条文。
2. **读 apply 与相位**：假设上升主金星和月亮都 apply 到第十一宫主，相位一为三合、一为刑；按 R9 分别写结论，并指出哪一句不能写成“必和好”。参考答案要点：三合→尊重、愿望、喜乐与爱；刑→结合中争吵、冲突、彼此厌烦；两者并列而不合成“半好半坏”分数；均不是保证。
3. **抓原文张力**：R6 举例 “as fome Dignity”，R8 说点名事物归其本宫。用 3–4 句写出你会怎样向用户呈现这两条而不擅自调停。参考答案要点：并列两条、各标章次、说明各自问法；指出 R6 保留的是“希望/向贵人求取”的读法，R8 要求点名事物归本宫；不造“既看十一又看十”的新规则。
4. **改错**：把“十一宫主旺，所以三周内朋友一定主动道歉”改成合规输出。参考答案要点：单一征象；未核 R9 的 apply 与相位；无三周应期；应改为条件表 + 缺项 + 行动 + 不保证对方主动。

## 🚫 反例黑名单（不要做的事）

1. 不要因为第十一宫叫“希望宫”，就把所有愿望、所有具体目标都塞给第十一宫；R8 点名事物要归本宫。
2. 不要把 R4 的 “gives hope” 写成“必得”，也不要把 R9 的 apply 吉相位写成“对方一定回心转意”。
3. 不要忽略 R7 的 common/movable/fixed 三级，把“只得到名字/可能性/很少”写成“全部实现”。
4. 不要把刑/冲与六合/三合成同一档；R6 明说刑冲即使有接纳也 labor，R9 明说刑冲会争吵，冲比刑更差。
5. 不要把“Substance of Kings”当个人财富；不要把“Common-Councell”扩写成现代票数、席位、民调预测。
6. 不要把朋友和合（R9）、两情（R10）、婚姻（第七宫类）混成一个保证；不要替用户读心。
7. 不要编造应期、现代组织规则、原文没有的宫位规则或章句。
8. 不要在缺提问时间/地点时给上升与宫位，也不要把提问者上升硬套给第三人。

## 灰色地带

- **R6 与 R8 的张力**：R6 把“向贵人求取，原句举例 as fome Dignity”放在第十一宫章内；R8 又说点名事物归本宫。两条并列，不合成一条新规则；回答中写明走哪条分支、另一条为什么保留或不适用。
- **“Substance of Kings”**：古义为国王的财库/资源；现代问个人薪水或现金流时，不用本宫硬套；只解释古义并转第二宫类问题。
- **“朋友”与“爱人”**：R1 与 R9 说朋友/和好；R10 把第七、第三宫主一并用于“爱 of two”。两者范围不同，问婚姻或婚约时另读第七宫类问题，不能由 R10 直接下婚姻结论。
- **“qualified”未展开**：R5 的“if she be not qualified with the Lord of the eleventh”未在本段给完整定义；缺这条规则的操作细则就写缺依据/缺资料，不补造月亮条件。
- **部分兑现**：R7 的 common/movable/fixed 是三级，不是现代百分比；“只得到名字或概率”也要如实写出，不能为了好听改成“可成”。
- **R6 的 OCR 相位符号**：原文相位的吉星符号有缺字（`by A or`）；按同句“吉相位 ease/speed、□/opposition labor”的对照读，具体符号回清晰底本核对，不把缺字补成自己想要的相位。
- **第三人/团体问题**：问“我的朋友会不会和我和好”仍属 R9；问“第三人的恋爱关系”缺明确问者/对象宫位，且 R10 的适用对象有限，须列缺项，不硬套提问者上升。
- **议会与选举**：R2 只提供团体/议会的象征；没有票数、多数、党派、选举日的条文，涉及这些一律标缺项。
