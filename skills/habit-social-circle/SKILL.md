---
name: habit-social-circle
description: 圈子与社会规范塑造习惯。当用户觉得「一个人坚持太难、身边人都在做坏习惯就我想改、想找一群有共同习惯的搭子或社群、达成目标后怕松懈」时使用；基于《Atomic Habits》第9章（第二定律：make it attractive），盘点近亲、多数、权威三类模仿对象，帮用户加入「好习惯是常态且与自己有共同点」的群体，把个人目标升级为集体身份并规划达标后留群。不适用于被群体霸凌、控制或裹挟涉险的情形。
input_schema:
  required: [target_habit, current_social_context, imitation_targets]
  optional: [group_options, status_motivation, isolation_feeling]
output_schema:
  primary:
    three_circle_map: string
    culture_to_join: string
    collective_identity: string
  secondary: [status_lever, stay_after_goal_plan, cautions]
---

# 圈子塑造习惯：让「我们这群人」替你拉一把

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第9章 The Role of Family and Friends in Shaping Your Habits）｜证据等级：firsthand｜速查与工作纸：[references/habit-social-circle.md](references/habit-social-circle.md)

## 触发条件

**应该触发**：
- 用户说「我一个人坚持太难了，需要有人一起」
- 用户问「怎么找到一群也有这个习惯的人」
- 用户说「我戒不掉，因为身边朋友聚会都在做这件事」
- 用户发现「一群人互相带着，反而坚持下来了」
- 用户想找圈子、社群或搭子帮自己把某个习惯稳下来

**不应触发**：
- 用户要改的是物理环境的提示摆放 → `habit-environment-design`
- 用户要的是把想做的和该做的绑成一条链 → `habit-temptation-bundling`
- 用户要处理的是坏习惯的深层渴望与预测 → `habit-bad-habit-reframe`
- 用户只是想知道怎么合群、并不真想改某个行为 → 转 B 节灰色地带
- 用户被群体裹挟去做伤害自己或他人的事 → 优先安全，走 B 节安全出口

## R：原文锚点

1. "Humans are herd animals. We want to fit in, to bond with others, and to earn the respect and approval of our peers."（《Atomic Habits》· 第9章 · THE SEDUCTIVE PULL OF SOCIAL NORMS，第 197 行）
2. "We don't choose our earliest habits, we imitate them."（《Atomic Habits》· 第9章 · THE SEDUCTIVE PULL OF SOCIAL NORMS，第 199 行）
3. "We tend to imitate the habits of three social groups: the close (family and friends), the many (the tribe), and the powerful (those with status and prestige)."（《Atomic Habits》· 第9章 · Chapter Summary，第 211 行）
4. "One of the most effective things you can do to build better habits is to join a culture where your desired behavior is the normal behavior."（《Atomic Habits》· 第9章 · 1. Imitating the Close，第 201 行）
5. "Join a culture where (1) your desired behavior is the normal behavior and (2) you already have something in common with the group."（《Atomic Habits》· 第9章 · 1. Imitating the Close，第 203 行）
6. "Nothing sustains motivation better than belonging to the tribe."（《Atomic Habits》· 第9章 · 1. Imitating the Close，第 203 行）
7. "The shared identity begins to reinforce your personal identity."（《Atomic Habits》· 第9章 · 1. Imitating the Close，第 203 行）
8. "This is why remaining part of a group after achieving a goal is crucial to maintaining your habits."（《Atomic Habits》· 第9章 · 1. Imitating the Close，第 203 行）
9. "The normal behavior of the tribe often overpowers the desired behavior of the individual."（《Atomic Habits》· 第9章 · 2. Imitating the Many，第 207 行）
10. "Most days, we'd rather be wrong with the crowd than be right by ourselves."（《Atomic Habits》· 第9章 · 2. Imitating the Many，第 209 行）
11. "When changing your habits means challenging the tribe, change is unattractive. When changing your habits means fitting in with the tribe, change is very attractive."（《Atomic Habits》· 第9章 · 2. Imitating the Many，第 209 行）
12. "If a behavior can get us approval, respect, and praise, we find it attractive."（《Atomic Habits》· 第9章 · 3. Imitating the Powerful，第 211 行）

## I：核心解释

1. **归属本能与模仿起点**：人是群体动物，渴望融入与被同伴尊重；最早的习惯不是选的，而是模仿身边社会规范而来（R1、R2）。
2. **三类模仿对象**：亲近的人（家人朋友）、多数人（所属部落/圈子）、有地位和声望的人；三者共同决定哪些行为在我们眼里有吸引力（R3、R12）。
3. **群体常态常压倒个人意愿**：人宁愿和大家一起错也不愿独自正确；逆着圈子改习惯极其消耗，顺着圈子改习惯则极具吸引力（R9、R10、R11）。
4. **选群双条件缺一不可**：要加入一个「(1) 目标行为是常态」且「(2) 你与这群人已有共同点」的文化，否则极易格格不入（R4、R5）。
5. **集体身份加固个人身份，达标后必须留群**：从「我是跑者」变成「我们是跑者」会持续反哺个人身份；达标后立刻离群正是习惯崩塌的高发点（R6、R7、R8）。

## A1：来源应用

- **Polgar 家庭与 MIT 十人机器人课**（第9章）：把国际象棋变成家庭常态，让练习不再是苦修；MIT 一门十人小课走出四位宇航员，说明选对房间就是选对文化。
- **亲友连带效应与 Nerd Fitness**（第9章）：朋友变胖使你变胖概率升 57%，一方减重另一方瘦下来的概率约三分之一；Steve Kamb 的 Nerd Fitness 先用星战/游戏共同爱好聚拢人，再一起健身（R5）；完整案例与选群表见 [references/habit-social-circle.md](references/habit-social-circle.md)。
- **书友会 / 跑团 / 骑行群与达标留群**（第9章）：友谊与社群把新身份嵌进日常，目标达成后继续留在群里才能长期稳住习惯（R7、R8）。

## A2：典型触发场景

- 想戒烟或戒酒，但每次聚会身边人全在抽烟喝酒
- 想规律跑步或健身，可身边没一个运动的人，跑起来像异类
- 想学一门语言或技能，独自练总撑不过三天
- 刚到新城市或新公司，想借新社交圈把好习惯挂起来
- 跑完半马或减重达标后，不知怎么防止立刻松懈回弹

## E：执行步骤

1. **绘制「我在模仿谁」三类对象图**　输入：目标习惯（`target_habit`）、当前社交环境（`current_social_context`）与模仿对象（`imitation_targets`）→ 输出：`three_circle_map`（亲近的人 / 多数人 / 仰望的权威三栏名单，参照 [references/habit-social-circle.md](references/habit-social-circle.md)，R2、R3）。
   - 🔴 **CHECKPOINT**：若用户只填了遥远的名人网红、说不出身边真实群体 → 追问「最近一周和谁待得最久」「哪个群里的声音你最在意」，必须填入真实高频接触对象。
2. **判断目标习惯在现有圈子里是「常态」还是「异类」**　输入：步骤 1 的三栏名单 + 目标习惯 → 输出：圈子阻力诊断（哪一圈在助推，哪一圈在反向拉扯，R9、R10、R11）。
   - 若目标习惯在核心圈里是异类甚至遭嘲笑，绝不劝用户靠硬刚挑战整个圈子（R11），直接进入步骤 3 找新常态圈。
3. **筛选满足「双条件」的新文化或降级搭子**　输入：步骤 2 诊断 + 可选群体（`group_options`）→ 输出：`culture_to_join`（1–2 个具体可加入的群体，并逐一验证：目标行为是否常态 + 与用户有何共同点，R4、R5）+ `status_lever`（R12）。
   - 🔴 **CHECKPOINT**：若本地无现成群体或用户社恐难进大群 → 立即降级为「1 位同类搭子 / 小型线上兴趣小组 / 共同爱好课程」，禁止因为找不到完美大社群而停步。
4. **将个人目标升级为集体身份并防考核化**　输入：步骤 3 选定群体 → 输出：`collective_identity`（从「我」升级为「我们」的身份句，R6、R7）。
   - 🛑 **CHECKPOINT（压力与安全闸）**：① 若群体沦为攀比、考核或羞辱场 → 立即退回个人身份与 1 对 1 搭子（转 `habit-identity-votes`）；② 若群体存在霸凌、控制、诱导危险行为或成瘾 → 立即走 B 节安全出口，优先保障个人安全。
5. **规划达标后的「留群机制」**　输入：用户阶段目标与群体角色 → 输出：`stay_after_goal_plan`（达标后继续留群的具体理由与小角色，如固定参与、带新人）+ `cautions`（R8）。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 一个人硬刚整个朋友圈 | 身边全在熬夜喝酒，指望靠意志力独自坚持 | 🛑 引 R9、R11：群体常态常压倒个人，不要硬挑战旧圈，去加/建新常态圈 |
| 硬挤无共同点的精英群 | 群里人人自律，但彼此毫无共同话题，浑身别扭 | 🛑 回到 R5 双条件：先找有共同兴趣/处境的群，再谈习惯 |
| 把社群变成考核与攀比场 | 进群后满心焦虑、怕落后被嘲笑 | 🛑 群体是支持不是考核；退回轻量搭子或转 `habit-identity-votes` 稳住个人身份 |
| 坏习惯圈子持续反扑 | 每次聚会都被拉回旧行为 | 🛑 减少暴露频次，并协同 `habit-environment-design` 与 `habit-bad-habit-reframe` |
| 只学权威的排场不学日常 | 模仿网红装备和人设，不练支撑结果的每日动作 | 🛑 回到 R12：挑能落到日常小动作的可复制示范 |
| 达标当天立刻退群 | 跑完比赛或考完试就退群，两周后彻底停练 | 🛑 回到 R8：提前设定达标后的留群小角色，防松懈协同 `habit-streak-plateau` |
| 被控制型团体或霸凌裹挟 | 群体要求做伤己伤人、涉成瘾或服从控制的事 | 🛑 **安全出口**：立即脱离并优先保障人身与心理安全，指向专业求助资源 |

**如果 X 失败 → Y**：
- 如果用户只说「身边没同类」而未调研任何线上/线下渠道 → 列出 2 个用户已有共同爱好的圈子（兴趣课、行业群、同城小组），从中筛 1 个试水（R5）。
- 如果用户只是渴望归属感、并不真想改变某个行为 → 区分「合群」与「建习惯」，转个人身份或人际沟通支持，不硬套习惯群。
- 如果用户无法退出原生家庭或职场中的坏习惯圈 → 改用时段隔离、空间边界与外部补圈（在工作/家庭外另建 1 个正向小圈），接受渐进改变。
- 如果出现群体霸凌、精神控制、成瘾裹挟或自伤风险 → 立即终止习惯社群流程，转安全出口并指向专业帮助（中国大陆 12356；紧急 120 / 110）。
- 如果引用的原书条目在 R1–R12 中未命中 → 回查 `sources/atomic-habits.txt` 第 9 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **双条件选群**：目标行为是常态 + 与自己已有共同点，缺一不可（R5）。
2. **顺势不硬刚**：不要求用户单枪匹马对抗整个原生圈子（R11）。
3. **支持而非考核**：群体一旦变成羞辱或内耗源，立即撤出降级。
4. **达标必留群**：把留群安排写入收尾步骤（R8）。
5. **安全兜底**：涉霸凌、控制型团体、成瘾、自伤或人身危险时，优先保障安全，只做提醒与陪伴，不做诊断，指向专业人员与当地援助资源（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 我已如实列出近亲、多数、权威三类里我实际在模仿的对象（R3）
- [ ] 我已判清目标习惯在现有圈子里是常态还是异类（R9、R11）
- [ ] 我选定的新群体同时满足「行为是常态」与「有共同点」（R5）
- [ ] 我已写出从「我」升级到「我们」的集体身份句（R7）
- [ ] 我已规划好达标后继续留在群里的小角色或理由（R8）

## 📖 练习手册

1. **10 分钟三圈盘点**：用 [references/habit-social-circle.md](references/habit-social-circle.md) 写下你日常高频模仿的近亲、多数与权威各 2–3 个，标出谁在拉你向前、谁在往回拽。
2. **一次「常态探测」**：本周去 1 个候选社群或线下小组旁听/参与一次，只观察一件事：在这里做你的目标习惯，大家觉得稀松平常吗（R4）？
3. **写下「我们」身份句与留群角色**：把「我是＿＿＿」改写成「我们是＿＿＿」，并提前写好达成阶段目标后你愿意在群里承担的一件小事（R7、R8）。

## 🚫 反例黑名单（不要做的事）

1. **逼自己单打独斗对抗整个朋友圈的默认习惯** —— 违背 R9、R11，徒耗意志力。
2. **只看「好习惯是常态」却忽略共同点** —— 格格不入很快就会退出（R5）。
3. **把习惯社群做成互相攀比、羞辱落后者的考核场** —— 摧毁归属感与内在动力。
4. **拿「身边人都这样」为坏习惯开脱** —— 识别从众拉力是为了换圈或设边界，不是躺平。
5. **只模仿高地位者的外在装备与排场** —— 学的是可复制的日常习惯而非表演。
6. **达成阶段目标当天就退群失联** —— 直接切断维持长期习惯的集体身份支撑（R8）。

## 灰色地带

- **用户只想要归属感，并不真想改具体行为**：先厘清「你是想融入这群人，还是想练成这件事」，避免借习惯之名强行合群。
- **原生家庭或长期亲密关系传递坏习惯**：此类关系无法简单「退群」，通过调整相处时段、物理边界与在关系外另建支持小圈来平衡，并接纳改变节奏更慢。
- **纯打卡型线上匿名群 vs 有真实联结的群体**：若线上群只剩冷冰冰的机器人打卡和刷屏排名，归属感极弱；优先选择有真实交流的小群或 1 对 1 搭子（R6）。
- **群体本身健康但用户感到被排斥**：这属于人际融入与心理安全议题而非习惯设计问题，先照顾情绪与安全感，不强迫硬融。
