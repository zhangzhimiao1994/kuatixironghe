---
name: jung-mandala-center
description: 荣格曼陀罗「造一个中心」自稳法。当用户说「整个人散了、心里乱成一团」「晚上脑子转个不停定不下来」「荣格让人画曼陀罗到底在干嘛、随便涂个圈算吗」「不想分析太多只想动手安定自己」时使用；先照用户原话给一句可驳回读解，再亲手画圆、定中心、标四方、绕圈回看，靠动手活动本身产生自调效应。不评画技美丑、不看图算命判吉凶、不替代严重失眠或抑郁就医。
input_schema:
  required: [current_state, willingness_to_draw]
  optional: [paper_tools, time_available, sleep_impact, recurring_intensity]
output_schema:
  primary:
    candidate_reading: string
    center_symbol: string
    one_action_today: string
    check_in: string
  secondary: [materials, rotation_plan, safety_notes]
---

# 曼陀罗：造一个中心（散乱到定不下来时，用画圆把自己收回来）

**来源**：`sources/jung-collected-works.txt`（荣格全集 CW 9.1, 12, 13）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜**配套参考**：[references/jung-mandala-center.md](references/jung-mandala-center.md)（R 引文源图、画圆自稳四要素速查与当日完成回看工作纸）

## 触发条件

**应该触发**：
- 「最近整个人散了，晚上脑子转个不停，想找个能让心定下来的动手做法。」
- 「听说荣格让人画曼陀罗，到底在干嘛？随便手画个圈算吗？」
- 「试过静坐冥想坐不住，不想再分析大道理，想手上有点事把自己收回来。」

**不应触发**：
- 想从画出的图形看命运、性格或吉凶预兆。
- 纠结画得像不像传统宗教曼陀罗或想学绘画技法。
- 急性心理危机、自伤/他伤念头 → 立即走安全热线与医疗转介。
- 严重失眠或持续低落已导致无法正常工作生活 → 优先精神科/心理科就诊，不以画画替代医疗。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/jung-collected-works.txt`（荣格全集 CW 9.1, 12, 13）；出处标明卷号、段落号与源书页码；中文为工作译文。

1. "The term 'mandala' was chosen because this word denotes the ritual or magic circle used in Lamaism and also in Tantric yoga as a yantra or aid to contemplation" — CW 12, ¶122（p8395）
   中译：选用「曼陀罗」一词，因其指代用于辅助凝神的仪式圆或魔圈。
2. "The true mandala is always an inner image, which is gradually built up through (active) imagination, at such times when psychic equilibrium is disturbed or when a thought cannot be found and must be sought for" — CW 12, ¶123（p8396）
   中译：真正的曼陀罗是内在图像，常在心理平衡被打乱、或某个念头一时找不到而必须寻找时逐渐成形。
3. "Unless everything deceives us, they signify nothing less than a psychic centre of the personality not to be identified with the ego." — CW 12, ¶126（p8398）
   中译：它们指向人格中一个不与意识自我等同的心理中心。
4. "Obviously the task set here is to find the centre, the right spot, and this is the centre of a circle." — CW 12, ¶133（p8404）
   中译：这里的任务显然是找到中心、找到恰当的位置，即圆的中心。
5. "The self is by definition the centre and the circumference of the conscious and unconscious systems." — CW 12, ¶310（p8508）
   中译：自性按定义既是意识与无意识系统的中心，也是其圆周。
6. "My patients can say very little about the meaning of the symbols but are fascinated by them and find that they somehow express and have an effect on their subjective psychic state." — CW 13, ¶32（p9138）
   中译：病人对这些符号的含义往往说不出多少，却感到它们表达并影响了自身的主观心理状态。
7. "For in complete agreement with the Eastern view, the mandala is not only a means of expression but also produces an effect. It reacts upon its maker." — CW 13, ¶36（p9140）
   中译：曼陀罗不仅是表达方式，而且会产生实效——它会反作用于绘制它的人。
8. "It has the obvious purpose of drawing a sulcus primigenius, a magical furrow around the centre, the temple or temenos (sacred precinct), of the innermost personality, in order to prevent an 'outflowing' or to guard by apotropaic means against distracting influences from outside." — CW 13, ¶36（p9140）
   中译：其明显目的是绕着中心划出一道界沟（神圣围场），以防内在能量外泄，并抵御外界纷扰。
9. "Through the ritual action, attention and interest are led back to the inner, sacred precinct, which is the source and goal of the psyche … The unity once possessed has been lost, and must now be found again." — CW 13, ¶37（p9140）
   中译：借由这一仪式性动作，注意力与兴趣被带回内在围场；曾失去的统一感须被一再找回。
10. "It is meant to aid concentration by narrowing down the psychic field of vision and restricting it to the centre." — CW 9.1, ¶630（p5615）
    中译：它通过收窄心理视野并将其聚拢到中心来帮助凝神。
11. "They are meant to shut out the outside and hold the inside together." — CW 9.1, ¶630（p5615）
    中译：其作用是隔开外界干扰、把内在聚拢在一起。

## I：核心解释

1. **在心理平衡被打乱时出场（R2, R4）**：散乱、脑子停不下来、念头找不到落脚点，恰恰是画圆「把外面的噪音关在圈外、把内在聚回中间」的适用场景（R8, R10–R11）。
2. **动手本身就在反作用于人，不靠事后解图（R6–R7）**：荣格观察到病人即使说不出图形的象征含义，绘制动作依然能直接安定心境（R6）；曼陀罗的价值在「画与绕圈的过程」，不在事后套符号表。
3. **不评美丑、没有标准样式（R1, R3, R5）**：不需要圆规，也不必模仿东方宗教画的对称工整，手画一个闭口圆、标出圆心与四方即可。
4. **先给一句可驳回的读解，再交付当日有产出的动作**：不能一上来像说明书一样只念画画步骤；先照用户描述「散/乱」的原话给一句针对他本人的可驳回读解，再落到今天画出一张图与明确的完成回看点。

## A1：来源应用 — 从「划界围场」到五分钟纸笔落地

荣格在 CW 13（R7–R9）中将画圆比作给内在划出一道「防外泄、挡纷扰」的边界，有时病人甚至用行走或舞蹈完成这一循环。落到现代日常，一张普通纸与一支笔就够：定一个要护住的词 → 手画闭口圆 → 圆心写词、上下左右四方位各放一物 → 笔尖顺圆慢绕一圈 → 回看身体稳了一丝没有。

## A2：典型触发场景

1. **晚上脑子转个不停、白天被扯成碎块** → 先给可驳回读解（「像白天没有一件事被收尾，晚上才补着转，贴不贴？」），再走画圆+中心+四方当日产出（R2, R11）。
2. **纠结「手残画不圆、不像正统曼陀罗」** → 明确不看美丑、可用瓶盖或画方框替代，焦点在收拢注意力（R10）。
3. **画完追问「这图形预示什么运势」** → 立刻拉回活动本身（R6–R7），不解图、不算命。
4. **彻夜失眠已无法正常上班** → 🛑 优先精神科/心理科医疗评估，不拿画画拖延就医。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 医疗危机筛查与可驳回读解 | `current_state`（用户原话）+ `sleep_impact` | 安全放行判定 + `candidate_reading`（带「不贴就作废」，R2） |
| 2 定下「圆里要护住什么」 | 用户当下最乱的那一处 | `center_symbol`（1 句或 1 个词，R3–R4） |
| 3 动手画圆、写中心与标四方 | 纸笔（可用杯底/方框） | `one_action_today`（当日产出：闭口圆+圆心词+四方位，R8, R11） |
| 4 笔尖绕圈与身体留意 | 第 3 步画出的图 | 顺圆慢绕 1–2 圈，经过四方停顿（R9–R10） |
| 5 只回看体感、拒绝解图 | 过程与画完后的身体变化 | `check_in`（画前最乱处 / 身体松紧 / 稳了一丝否，R6–R7） |
| 6 约定明日再收一次 | 本次体感 + 明日固定时段 | `rotation_plan`（明天同一时间再画 1 张，R9） |

1. **医疗危机筛查与可驳回读解**　输入：`current_state`、`sleep_impact`、`recurring_intensity` → 输出：安全结论 + 1 句针对用户原话的 `candidate_reading`（对照 [references/jung-mandala-center.md](references/jung-mandala-center.md) §B，依据 R2）。
   - 🛑 **STOP**：如提及自伤/他伤念头、急性失控，或严重失眠/持续低落已导致无法正常工作生活 → **停下象征活动**，明确转精神科/心理科就诊，危机拨 **12356 / 010-82951332**、紧急 **110 / 120**。
   - 确认安全后，先照用户自己的字眼给 1 句可驳回读解（如「你说的散，更像白天被外事拉着跑、没有一处是你说了算的中心，你看贴不贴，不贴就作废」），绝不直接念通用说明书。
2. **定下「圆里要护住什么」**　输入：用户当下最耗神的处境 → 输出：`center_symbol`（1 个词或 1 句话，如「稳一点」「今晚不内耗」，依据 R3–R4）。
   - 🔴 **CHECKPOINT**：若用户要求「画完你帮我从图里看性格/吉凶」→ 明确拒接看命解图，说明这只用来把心收回来，问清是否愿意只动手画。
3. **动手画圆、写圆心与标四方（当日产出）**　输入：任意纸笔 → 输出：今天画完的一张图——①圆闭口；②圆心点一点或写下那个词；③上下左右四个方位各放一样东西（词/颜色/简单形状均可，依据 R8, R11）。
   - 🔴 **CHECKPOINT**：若用户卡在「手残画不圆、太丑」→ 立刻松绑：不评美丑，直接拿杯盖描圆或画方框都算；完成标准只有一条——**闭口圆 + 圆心词 + 四方位三样齐备**。
4. **笔尖绕圈（让秩序发生）**　输入：第 3 步的图 → 输出：笔尖沿圆周慢慢绕 1–2 圈，经过四个方位时停一拍，把漏掉的角落随手补一笔（依据 R9–R10）。
   - 🔴 **CHECKPOINT**：若用户越画越紧、反复擦改返工停不下来 → 立即停笔，起身喝口水，只做「不擦不改、顺圆慢绕一圈」最简版；仍高度焦虑则暂停活动。
5. **只回看体感、拒绝解图**　输入：画前与画完那一刻的状态 → 输出：`check_in` 三句客观记录（画前哪最乱 / 绕圈时肩胸呼吸哪一处松了点 / 画完比画前稳了一丝还是没变，依据 R6–R7）。
   - 若用户追问「我画的三角形/线条代表什么含义」→ 依据 R6–R7 温和拉回：含义先放一边，今天只核验动手后身体有没有松一点。
6. **约定明日再收一次**　输入：本次体感与明日空档 → 输出：`rotation_plan`（定下明天同一时间花 5 分钟再画一张，对照 [references/jung-mandala-center.md](references/jung-mandala-center.md) §C–§E，依据 R9）。

> **输出纪律**：先给 2–3 句结论速览（照用户原话给出 1 句可驳回读解 + 明确动手收拢的方向），再给「依据/条件对照（安全与完成三要素，面向用户零术语、不评美丑）→ 原书依据（R 编号）→ 边界（不看图算命、严重失眠先就医）→ 可打勾行动（今天画出一张闭口圆+圆心词+四方图并回看体感）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 拿图算命、判吉凶或替做决定 | 追问「这图是不是预示要转运/该辞职」 | 🛑 明确拒接：曼陀罗不预报吉凶也不替人拍板（R6–R7），只用于当下收心 |
| 纠结美丑或模仿宗教标准 | 抱怨「画太丑、不对称、不像唐卡」而不肯落笔 | 松绑标准：无评分、不需对称，杯盖描圆或画方框皆可，三要素齐即完成 |
| 只想听解图、不肯动手画 | 说「别让我画，直接告诉我圆代表什么」 | 按 R6–R7 说明自调效应来自绘制过程本身，拉回 3 分钟极简画圆 |
| 越画越焦虑或反复强迫返工 | 涂改半小时停不下来、越来越烦躁 | 🛑 立即停笔起身喝水，退回不擦改的 1 圈慢绕；若成强迫倾向转专业评估 |
| 用画画拖延严重失眠或抑郁就医 | 彻夜失眠、白天崩溃却只靠画圈硬扛 | 🛑 停止象征活动，明确转精神科/心理科就诊并给 **12356 / 010-82951332 / 110 / 120** |
| 回答像通用说明书、没读用户 | 直接甩五步画画教程，没有针对用户原话的读解 | 退回第 1 步，照用户原话补 1 句可驳回读解再交付今日动作 |

**如果 X 失败 → Y**：
- 如果 **手头没有纸笔或不便画画** → 改用手机备忘录涂鸦，或按 CW 13 替代形态用「安静慢走绕一圈」收拢注意力。
- 如果 **越界请求**（看图算命、性格鉴定、替代重度失眠/抑郁医疗）→ 明确不做占卜与诊断，严重失眠/抑郁交精神科/心理科。
- 如果 **偏题**（想学正规绘画构图或宗教艺术临摹）→ 不走自稳框架，转向绘画学习资源。
- 如果 **引文未命中** → 仅引本篇 R1–R11 及 [references/jung-mandala-center.md](references/jung-mandala-center.md) 已核原句，不编造曼陀罗玄学口诀。
- 如果 **触发安全红线**（自伤/他伤念头、急性失控、创伤画面闪回）→ 🛑 STOP，停止画图，先做接地并提供 **12356 / 010-82951332 / 110 / 120**。

**边界规则**：
1. 不判吉凶、不解图算命、不评判画技美丑，也不替用户做现实重大决定。
2. 严重失眠、持续抑郁或急性危机优先就医与危机热线，不以画图替代治疗。
3. 面向日常用户全程大白话，不堆砌「自性/神圣围场/temenos」等术语。

**用户自查清单**：
- [ ] 我已确认当前不是需要立即就医的严重失眠或急性危机
- [ ] 我今天亲手完成了一张图（闭口圆 + 圆心词 + 上下左右四方位三样齐备）
- [ ] 我用笔尖顺圆慢绕了一圈，没有因为画得不好看而反复擦改
- [ ] 我只记录了「画前画后身体有没有稳了一丝」，没有沉迷解图算命
- [ ] 我定下了明天同一时间再画 5 分钟的小约定

## 📖 练习手册

配套 7 天实操（每天 5 分钟，越画越紧立即停笔）：
1. **Day 1 定中心**：写下今天想在圆里护住的一句话或一个词。
2. **Day 2 手画第一圆**：手画闭口圆 + 写圆心词，不擦不改。
3. **Day 3 标四方**：在上下左右各放一个词、颜色或符号。
4. **Day 4 顺圆慢绕**：笔尖沿圆慢绕两圈，经过四方停顿一呼一吸。
5. **Day 5 体感记录**：写 3 句画前画后的肩胸呼吸变化，不解释图形含义。
6. **Day 6 极简复刻**：挑脑子最乱的 5 分钟快速再画一张。
7. **Day 7 周末回看**：把 7 张纸排开看一眼，只问「本周哪天最稳」，不打分。

## 🚫 反例黑名单（不要做的事）

1. **拿曼陀罗图形看吉凶、算命运或做性格鉴定** → 🛑 禁止，违背 R6–R7。
2. **评判画得丑、不对称或硬套传统宗教曼陀罗规范** → 🛑 禁止，无美丑与教规标准。
3. **沉迷分析图形含义却跳过动手画圆** → 效用来自绘制动作本身，不解图。
4. **用画出的图形替用户做离婚、辞职等重大决定** → 🛑 图形不替人拍板。
5. **把严重失眠、重度抑郁当普通心乱只让画圈** → 🛑 必须优先就医评估。
6. **只甩通用画画教程却不先给针对本人的可驳回读解** → 退回第 1 步补足读解与当日产出标准。

## 灰色地带

- **正在接受心理治疗**：画圆仅作日常自稳辅助，如咨询师已有既定安排，以治疗师方向为准。
- **用户带有强烈宗教文化习惯（把画圆当供奉/法事）**：尊重其信仰习惯，但守住「不作吉凶预言、不替代医疗」底线。
- **画着画着浮现出创伤性画面**：不追问细节也不深挖象征，立刻合纸接地、喝水，必要时转专业支持。
- **对画圆产生强迫依赖（不画就极度恐慌）**：温和提示这只是众多自稳工具之一，如已演化成强迫仪式则转专业评估。
