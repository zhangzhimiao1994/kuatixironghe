---
name: deepwork-quality-leisure
description: 用有质量的休闲替代下班和周末的被动娱乐（短视频、资讯流、无限下滑站点）。当用户说“一有空就刷短视频”“删了 App 又换网站刷”“晚上周末一刷就没了”“等电梯排队手就摸手机”“想让休息时间过得有点质量”时使用：先找“娱乐真空”时间窗，提前为每个窗安排具体活动（结构化爱好、固定阅读、运动、见真人），并用碎片空档的默认动作填空。它不是戒网，不做道德评判，也不给通用时长上限；判断某个社交/工作工具该不该留走 deepwork-craftsman-tools，给浅层工作封顶或定固定下班点走 deepwork-shallow-shutdown，练专注或忍无聊走 deepwork-embrace-boredom，下班后脑子关不掉走 deepwork-shutdown-ritual。
input_schema:
  required: [leisure_windows, current_default, preferred_activities]
  optional: [tempting_sites, energy_level, in_person_available]
output_schema:
  primary: {vacuum_windows, preplanned_leisure_plan, quality_alternatives}
  secondary: [reading_program, vacuum_fill_defaults, review_point]
---

# 有质量的休闲：把“一天中的一天”先安排好，让娱乐站点失去抓力

**来源**：《Deep Work》Rule #3: Quit Social Media，子策略 *Don’t Use the Internet to Entertain Yourself*（并引 Arnold Bennett《How to Live on 24 Hours a Day》） ｜ **配套**：[来源地图与工作纸](references/deepwork-quality-leisure.md)

R 节 10 条为英文原文直引，逐条按归一化规则回核 `sources/deep-work.txt`。

## 触发条件

**应该触发**：
- “我一有空就刷短视频，晚上和周末一刷就没了，怎么让休息时间有点质量？”
- “我已经删了那个 App，现在换个资讯网站继续刷。”
- “晚上九点下班回家只想瘫着刷，一刷到一点，第二天又后悔。”
- “等电梯、排队、吃饭，手就不自觉去摸手机。”
- “我想把休息时间过好一点，但又不想把自己逼成戒网。”

**不应触发 / 路由**：
- 纠结某个社交或工作工具该不该留、要不要卸载 → `deepwork-craftsman-tools`（逐工具算账）。
- 要给浅层工作封顶、给工作定固定下班点 → `deepwork-shallow-shutdown`。
- 要练“能专注多久”、训练忍受无聊 → `deepwork-embrace-boredom`。
- 要选深度工作的排程方式 → `deepwork-depth-philosophy`。
- 下班后人想关脑子、反刍、内疚、做梦排任务 → `deepwork-shutdown-ritual`。
- 刷到严重损害睡眠、情绪，或出现自伤念头 → 走 B 节 🛑 STOP，不做休闲安排。

## R：原文锚点

1. "These sites are especially harmful after the workday is over, where the freedom in your schedule enables them to become central to your leisure time."（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*）
2. "In other words, this strategy suggests that when it comes to your relaxation, don’t default to whatever catches your attention at the moment, but instead dedicate some advance thinking to the question of how you want to spend your “day within a day.”"（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*）
3. "Put more thought into your leisure time."（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*）
4. "Addictive websites of the type mentioned previously thrive in a vacuum: If you haven’t given yourself something to do in a given moment, they’ll always beckon as an appealing option. If you instead fill this free time with something of more quality, their grip on your attention will loosen."（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*）
5. "It’s crucial, therefore, that you figure out in advance what you’re going to do with your evenings and weekends before they begin."（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*）
6. "Structured hobbies provide good fodder for these hours, as they generate specific actions with specific goals to fill your time."（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*）
7. "To make matters worse, these network tools are not something you join and therefore they’re not something you can remove from your life by quitting (rendering the previous two strategies irrelevant)."（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*）
8. "As I argued in Rule #2, however, such behavior is dangerous, as it weakens your mind’s general ability to resist distraction, making deep work difficult later when you really want to concentrate."（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*）
9. "the mental faculties are capable of a continuous hard activity; they do not tire like an arm or a leg. All they want is change—not rest, except in sleep."（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*，引 Bennett）
10. "To summarize, if you want to eliminate the addictive pull of entertainment sites on your time and attention, give your brain a quality alternative."（Part 2, Rule #3, *Don’t Use the Internet to Entertain Yourself*）

## I：核心解释

1. **对象是退不掉的娱乐型站点**（R1、R7）。书里的“社交媒体退出策略”不适用于它们：资讯流、短视频、无限下滑站点不需要“加入”，也没有账号可注销，永远一次点击之遥。最危险的是下班后和周末——日程一自由，它们就成了休闲时间的中心。
2. **解法是提前占住真空，不是硬删**（R3、R4、R5）。这些站点在“当下没有别的事可做”时最猖狂。你提前决定晚上和周末做什么，给当下一个更有质量的选项，它们的抓力才会松。
3. **“有质量”的硬标准**（R6、R9、R10）：能说出**具体动作 + 具体目标**的结构化活动，或固定阅读计划、运动、见真人。Bennett 认为心智要的是 change 而非 rest；有结构的休闲可以让人第二天更松弛，前提是活动由你自己选、不是苦役。作者明说 Bennett 的读诗读名著口味“antiquated and classist”，只保留“刻意使用工作外时间”的逻辑内核。
4. **两个边界**（R8 与作者立场）：把每个空档都塞满信息流会削弱抗分心能力；但本 skill 的目标不是消灭无聊或禁止娱乐，而是别让“随手刷”当默认。更不是戒网、道德审判或效率 KPI。

## A1：来源应用 — 书里的“一天中的一天”

- **Bennett 的切入点**：上班族把 10:00–18:00 当成“一整天”，把前后自由时间当作序章和尾声。Bennett 提议把工作外的十六小时看成“day within a day”：这段时间你不是领工资的人，可以刻意安排。书里不采纳他的道德化读经方案，只采纳“你应当也能够刻意使用工作外时间”这一逻辑。
- **书里的替代清单**：预先想好晚上和周末做什么；结构化爱好（产生 specific actions with specific goals）；固定的阅读计划（每晚固定时间推进一组刻意选定的书）；运动；与真人相处。
- **作者自己的例子**：孩子睡后，他预先安排的休闲是读一本有趣的书；结果手机和电脑从下班到第二天早上大多被冷落。
- **机制判断**：娱乐站点在真空里繁盛；它们退不掉，所以用“质量替代”而不是“删除”来松开抓力。
- **（补充）操作化**：把上述内容排成“标时间窗 → 预排主活动 + 备选 → 格式化为结构化活动 → 设碎片默认 → 回应休息疑虑并定复查 → 一周回看”六步，是本 skill 的执行顺序，不是书里的原文结构。

## A2：典型触发场景

| 用户具体场景 | 先看什么 | 容易走偏 |
|---|---|---|
| 晚上九点下班，瘫着刷到一点，第二天后悔 | 21:00–01:00 是“娱乐真空”高发窗；先为这个窗预排一件低门槛活动 | 直接建议装计时器、删 App 或“早点睡” |
| 删了短视频 App，改成刷资讯网页 | 站点退不掉；需要给触发时刻一个具体替代 | 继续卸载、换 App、断网 |
| 想把每晚排满、把名著都读完 | 排成 KPI 的风险；先保留一项真想做且做得到的活动 | 把 quality leisure 变成苦役 |
| 等电梯、排队、吃饭手就摸手机 | 碎片空档的默认动作；只设 1–2 个高发空档 | 把每一分钟都排满 |
| “我刷这些能放松，没觉得有代价” | 没有明显代价时不硬干预；看睡眠、情绪、第二天专注是否受损 | 把娱乐道德化、劝人戒网 |

## E：执行步骤

**首轮先复述再动手**：用用户的话点出具体时间窗、当前默认动作和代价；不要先讲 Bennett 或大道理。一次最多问一个会影响方案的问题；其余用最保守假设标出来。

| 步 | 输入 | 动作 | 输出（模板 / 合格线） | if X 失败 → Y |
|---|---|---|---|---|
| 1. 标出“娱乐真空” | 用户作息、自由时段、最近三天实际刷的时间 | 用一句话复述处境；选 2–3 个最容易滑进去的时间窗，记下触发点与当前默认 | `vacuum_windows`：每行“星期/时段 + 触发（地点/情绪/前一动作）+ 当前默认”；写到具体起止，如“工作日 21:30–23:30，躺床上” | 用户说不清时段 → 让 TA 回想最近 3 天“哪两晚刷得最多、从几点到几点”；仍模糊 → 先只取 1 个最确定的窗，边记 3 天边补 |
| 2. 预排主活动 + 备选 | 步骤 1 的时间窗 + 用户已有兴趣、体力、可用的人/场地 | 每个窗配 1 个主活动 + 1 个更低门槛的备选；写出具体动作、具体目标、地点和手机放哪 | `preplanned_leisure_plan`：如“周二 21:30–22:10｜读《X》第 3 章｜圈出 2 句并写 1 句感想｜书桌，手机放玄关充电｜备选：10 分钟拉伸” | 用户说“没兴趣、不知道做什么” → 从过去半年曾享受或想试的 3 件事里挑 1 件，先做 15 分钟试玩；仍选不出 → 只保留“出门走 10 分钟”这类最低门槛备选，待一周后再选 |
| 3. 把替代写成“结构化活动” | 步骤 2 的候选活动 | 检查是否具备“具体动作 + 具体目标”；阅读类写成 `reading_program`（固定时段、哪本书、每次几页/几节） | `quality_alternatives`：每项一句“活动 + 动作 + 目标”；`reading_program`：时间、书名、页数/章节、复盘方式 | 候选是“换平台看视频/刷资讯/听无限流播客” → 判为被动娱乐换皮，退回步骤 2；候选是“读完所有名著” → 缩成 1 本书、每次 10–20 页、固定 20–30 分钟 |
| 4. 设碎片空档默认动作 | 步骤 1 标出的高发碎片空档（最多 2 个） | 给每个空档设一个 30 秒–5 分钟能启动的默认动作；写清手机放哪、手边有什么 | `vacuum_fill_defaults`：如“等电梯：手机留口袋，做 3 次慢呼吸/看窗外 30 秒”；“午饭后：倒水后走 5 分钟再回座” | 用户要把每个空档都排满 → 只排 1–2 个高发点，保留至少 1 个无结构空档；用户其实想练专注/忍无聊 → 转 `deepwork-embrace-boredom` |
| 5. 回应“休息变任务”并定复查 | 步骤 2–4 的方案 + 用户对“结构化会不会更累”的疑虑 | 用一句人话说明“心智要的是 change，不是躺平刷到麻木”；把活动缩到不讨厌的强度；定 7 天后的复查问题 | 一句解释 + `review_point`：日期；“哪几个窗按预排做了？做完是更满足还是更累？哪个窗滑回去了？” | 用户怕变成 KPI → 只保留 1 个主活动、去掉打分/打卡；用户要“每天最多刷多少分钟”的通用上限 → 说明本 skill 不给通用上限，改看睡眠/情绪/次日专注；出现临床信号 → 🛑 STOP |
| 6. 一周回看，只调一个变量 | 步骤 5 的 7 天记录 | 逐个窗看“做到/滑回 × 当时能量 × 地点/手机位置”；只改最卡的一项（活动太重、没预排、地点不对、手机在手边） | 一行动作：保留/缩小/替换哪一个活动；更新后的 `preplanned_leisure_plan` 与下一个 `review_point` | 滑回 → 不归罪自律、不删 App；先查是否缺预排或活动门槛太高；若睡眠/情绪明显受损 → 🛑 STOP，转专业支持 |

**可直接照填的预排模板**：

```text
[星期] [开始–结束]｜主活动：[活动名]｜具体动作：[做什么]｜具体目标：[做到什么算完成]
地点：[在哪做]｜手机位置：[放哪]｜低门槛备选：[更累时做什么]｜结果：[做到/没做到 + 感受]
```

**CHECKPOINT 与 STOP**：

- 🔴 **CHECKPOINT 1（步骤 1）**：时间窗写到具体时段和触发点才往下走。停留在“晚上”或“有空时”，先退回补观察，不猜方案。
- 🔴 **CHECKPOINT 2（步骤 3）**：候选替代只要本质是“换个平台继续被动刷”，或排成“填满每一分钟”的 KPI，就停止定稿，按步骤 2–4 重写。
- 🔴 **CHECKPOINT 3（步骤 5）**：用户要的是“戒网/断网”或“通用每日分钟上限”时，不套本 skill 的方案；先澄清是否只是工具取舍（转 `deepwork-craftsman-tools`）或工作浅层封顶（转 `deepwork-shallow-shutdown`）。
- 🛑 **STOP（任一时刻）**：刷到严重挤占睡眠、情绪持续恶化，或出现自伤念头 → 停止休闲安排，先陪伴并指向专业资源（心理援助热线 12356；紧急情况拨 120/110），不做诊断。

## B：边界与失败模式

| if 失败模式 | 识别信号 | then 一线修复 | 仍失败 → Y |
|---|---|---|---|
| 想靠删除/断网解决 | “我卸载了，但换网站继续刷” | 说明这类站点退不掉（R7）；把力气放在给高发时间窗填空 | 若已到控制不住、影响睡眠与基本生活 → 🛑 STOP，转专业支持 |
| 用被动娱乐换皮 | “我把短视频换成刷资讯/看解说/听无限流” | 用“具体动作 + 具体目标”检验；退回步骤 2 换活动 | 仍找不到活动 → 先做 15 分钟线下试玩（散步、拉伸、整理一角）；一周后再选 |
| 把休闲排成 KPI | “每晚必须读完一章名著，排满一周两天就崩” | 减到 1 个真想做的主活动，20–30 分钟；去掉打卡与自责 | 仍一想到就抗拒 → 停掉这项，换一个无“应该”色彩的活动 |
| 把每个空档都填满 | 连等电梯、上厕所都要安排“有意义的事” | 只保留 1–2 个高发空档默认动作，其余留白 | 用户真实目标是“训练忍无聊/专注肌肉” → 转 `deepwork-embrace-boredom` |
| 要通用时长上限 | “就告诉我每天最多刷几分钟” | 说明书里不给通用上限；用 7 天实验看代价与可控性 | 实际是工作浅层失控 → 转 `deepwork-shallow-shutdown`；成瘾困扰 → 转专业支持 |
| 活动门槛太高 | 计划总做不到，尤其下班累的时候 | 把活动改小：10 分钟、不出门、材料提前放好、备选更轻 | 连续一周仍做不到 → 换活动类型，不把失败归因于自律 |
| 拿本 skill 管别人 | “怎么让家人/室友别刷手机” | 只用于自己的时间安排；不评价他人 | 冲突升级 → 停止给方案，只处理用户自己的边界 |
| 成瘾/自伤关联 | 严重失眠、情绪崩溃、自伤念头 | 🛑 停止安排休闲，先确认安全 | 紧急风险 → 120/110；持续困扰 → 专业资源 12356，不做诊断 |

**边界规则**：

1. 不做道德评判：这是注意力的安排，不是悔过；不说“戒网光荣/刷手机堕落”。
2. 活动由用户选：Bennett 的读诗与名著是他的口味，作者自己都存疑；本 skill 只提供“预排 + 具体动作 + 具体目标”的结构。
3. 不做戒断治疗：若核心已是成瘾或严重睡眠/情绪问题，时间管理方案让位于专业支持。
4. 不把工具取舍混进来：某工具在工作/社交中是否值得留，走 `deepwork-craftsman-tools`。

## 练习手册

1. **3 天观察，先不调整习惯（每晚 5 分钟）**：只记“娱乐真空”时间窗：日期、起止、当时在做什么、刷完 0–10 分感受。第 3 天选出最危险的 2 个窗，不评判自己。
2. **今晚预排一个窗（10 分钟）**：晚饭前用模板写清“星期/时段、主活动、具体动作、具体目标、地点、手机位置、备选”。当晚只做这一个窗；睡前写 1 句：做到了吗？结束感受比刷手机好还是差？
3. **7 天单窗替换**：同一时间窗、同一活动，连续 7 天；每天只打两个勾——“做了吗”“做完是更满足还是更累”。第 7 天按步骤 6 只调一个变量，不新增第二项。
4. **15 分钟“真空练习”**：每天一次，把手机放到另一个房间 15 分钟，手边只放一件低门槛替代（一杯茶、一本书、散步）。记录“想拿手机的冲动 0–10”。若你的目标是练专注力本身，转 `deepwork-embrace-boredom`。

## 反例与黑名单

| # | 反模式 | 为什么错 | 替代做法 |
|---|---|---|---|
| 1 | “删掉所有娱乐 App、彻底断网” | 娱乐型站点退不掉，删了还会从网页回来（R7） | 保留“填空”动作：为高发时间窗预排活动 |
| 2 | “今晚必须读完这一章，读完打勾” | 把 quality alternative 变成苦役，制造新的压力 | 选真想做的一项，20–30 分钟；去掉打卡 |
| 3 | 把“刷另一个平台的视频/资讯”算作替代 | 仍是算法喂养的被动消费，只是换皮 | 用“具体动作 + 具体目标”检验，例如“读 10 页并写一句” |
| 4 | “给我一个每天刷不超过 X 分钟的通用上限” | 书里给的是休闲安排机制，不是全网时长处方 | 用 7 天实验看睡眠/情绪/次日专注的实际代价；浅层工作封顶走 `deepwork-shallow-shutdown` |
| 5 | “你就是不自律，必须戒网” | 把注意力安排变成品格审判，也不符合书中中性框架 | 只谈时段、触发与替代；不贴标签 |
| 6 | 把下班后的每个空档都排满“有意义的事” | 会变成新的注意力负担，也抹掉无聊的价值 | 只排 1–2 个高发空档，其余留白 |
| 7 | 用本 skill 逼家人朋友少刷手机 | 这是在管别人的注意力，越出用途 | 只改自己的时间窗与默认动作 |
| 8 | 忽视“今天累到只想躺着” | 活动与能量不匹配，计划必然落空 | 给每个窗配更低门槛的备选；先恢复，再谈质量 |

## 灰色地带

- **“我刷这些就是放松，真没觉得有代价”**：不硬套。只问三个信号：睡眠是否被挤占、刷完是否更空、第二天能否进入需要专注的事。没有明显代价就尊重现状，不制造焦虑。
- **“我的工作/副业就靠这个平台”**：把工作用途（发布、获客、回消息）与下班后的被动消费分开。工作工具该不该留走 `deepwork-craftsman-tools`；休闲窗仍按本 skill 预排，不用“工作需要”给无限刷兜底。
- **“我只想彻底断网/戒掉，谁也别拦我”**：不附和“硬断”。说明这类站点的可及性与复发风险；若用户已控制不住、影响基本生活，转专业支持；若只是想要清净，可做短时“无屏时段”，但仍要给时间窗准备替代。
- **“排满一周，两天就崩了”**：这更像强度与能量错配，不是品格失败。把活动减到一项、20–30 分钟，先把“预排—做到”跑通，再考虑加项。
- **“我上夜班/带娃/自由职业，没有固定晚上”**：不按钟点硬套。用“转换点”锚定（下班到家后、孩子睡后、交稿后）标出 1–2 个高发窗，同样提前定主活动与备选。
- **Bennett 的“一天中的一天”要不要照搬**：可用来纠正“上班 8 小时才叫一天”的心态，但十六小时、读诗读名著都是他的历史语境。落到用户身上只需回答：这段自由时间你想怎么用，具体第一步是什么？
