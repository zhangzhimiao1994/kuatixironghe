---
name: habit-bad-habit-reframe
description: 坏习惯根因拆解与认知重构。当用户出现「知道不好却觉得它有用、戒不掉因为只有它能放松或社交、越焦虑越想抽烟刷手机吃甜食、觉得做该做的事是在牺牲」时使用；基于《Atomic Habits》第10章（第二定律反演：make it unattractive），把表层渴望拆到深层动机，将「缓解」重写为「真实代价」，配合同动机替代解、「get to」换框与动机仪式。不替代物质成瘾的生理戒断医疗。
input_schema:
  required: [bad_habit, perceived_benefit, underlying_pain]
  optional: [failed_quits, associated_cues, substitute_options]
output_schema:
  primary:
    surface_vs_deep_motive: string
    reframe_statement: string
    substitute_solution: string
  secondary: [get_to_reframe, motivation_ritual, cautions]
---

# 坏习惯重构：把「它其实在帮我」改写成「它其实在收我费」

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第10章 How to Find and Fix the Causes of Your Bad Habits）｜证据等级：firsthand｜速查与工作纸：[references/habit-bad-habit-reframe.md](references/habit-bad-habit-reframe.md)

## 触发条件

**应该触发**：
- 用户说「我知道这习惯不好，但就是觉得它能帮我放松 / 解压 / 社交」
- 用户说「戒不掉，因为戒了就没法跟人处 / 没乐子 / 撑不住」
- 用户问「为什么我越焦虑越想抽烟 / 越想吃甜食 / 越想刷手机」
- 用户想重新看待一个坏习惯，而不是只靠硬忍
- 用户觉得做该做的事（运动、存钱、早睡）「是在牺牲」，想换个看法

**不应触发**：
- 用户要的是「把坏习惯的提示挪走 / 变隐形」 → `habit-environment-design`（第一定律反演）
- 用户连一个明确的目标行为都还没有 → 先走 `habit-starter-design`
- 用户要的是「加入一群同样在做的人」 → `habit-social-circle`
- 用户要的是把想做的和该做的绑成一条链 → `habit-temptation-bundling`
- 用户处在物质成瘾的**生理戒断**期（酒精、阿片、镇静剂等） → 必须先就医，本 skill 只作心理层补充

## R：原文锚点

1. "He systematically reframes each cue associated with smoking and gives it a new meaning."（《Atomic Habits》· 第10章，第 217 行）
2. "You think smoking is about relieving stress, but it's not. Smoking does not relieve your nerves, it destroys them."（《Atomic Habits》· 第10章，第 217 行）
3. "The key to finding and fixing the causes of your bad habits is to reframe the associations you have about them."（《Atomic Habits》· 第10章，第 217 行）
4. "It is an inversion of the 2nd Law of Behavior Change: make it unattractive."（《Atomic Habits》· 第10章，第 217 行）
5. "A craving is just a specific manifestation of a deeper underlying motive."（《Atomic Habits》· 第10章 · WHERE CRAVINGS COME FROM，第 219 行）
6. "Your habits are modern-day solutions to ancient desires."（《Atomic Habits》· 第10章 · WHERE CRAVINGS COME FROM，第 219 行）
7. "there are many different ways to address the same underlying motive."（《Atomic Habits》· 第10章 · WHERE CRAVINGS COME FROM，第 219 行）
8. "The cause of your habits is actually the prediction that precedes them."（《Atomic Habits》· 第10章 · WHERE CRAVINGS COME FROM，第 221 行）
9. "When you binge-eat or light up or browse social media, what you really want is not a potato chip or a cigarette or a bunch of likes. What you really want is to feel different."（《Atomic Habits》· 第10章 · WHERE CRAVINGS COME FROM，第 223 行）
10. "Desire is the difference between where you are now and where you want to be in the future."（《Atomic Habits》· 第10章 · WHERE CRAVINGS COME FROM，第 223 行）
11. "You don't \"have\" to. You \"get\" to."（《Atomic Habits》· 第10章 · HOW TO REPROGRAM YOUR BRAIN TO ENJOY HARD HABITS，第 225 行）
12. "Reframing your habits to highlight their benefits rather than their drawbacks is a fast and lightweight way to reprogram your mind and make a habit seem more attractive."（《Atomic Habits》· 第10章 · HOW TO REPROGRAM YOUR BRAIN TO ENJOY HARD HABITS，第 227 行）

## I：核心解释

1. **每个行为都有表层渴望与深层动机**：想抽烟、刷社媒、打游戏的表层渴望背后，挂着的是缓解焦虑、降低不确定、获得联结或赢得地位等古老动机（R5、R6）。
2. **同一深层动机有多种解法**：当前坏习惯不是唯一解、更不是最优解，只是你最早学会并反复绑定的那一种（R7）。
3. **你真正要的是「感觉不一样」**：暴食、点烟、刷屏时，你要的不是薯片、香烟或点赞，而是从当下状态切换到理想状态；渴望就是现状与期待之间的落差（R9、R10）。
4. **习惯的直接原因是「预测」**：同一提示引发不同行为，取决于你对它的预测解读（R8）。
5. **重构的核心是重写关联（第二定律反演）**：像 Allen Carr 那样系统重写每个提示的含义，把「缓解」改写成真实「代价」，让大脑不再期待它带来好处，实现 make it unattractive（R1、R2、R3、R4）。
6. **对难习惯用「get to」换框与动机仪式**：把「我得（have to）」换成「我能（get to）」，突出收益而非牺牲，并在难习惯前固定一个小享受动作作为启动仪式（R11、R12）。

## A1：来源应用

- **Allen Carr 逐条重写句式**（第10章）：把「戒烟是在牺牲」「吸烟帮助社交」「吸烟缓解压力」逐条重写为「你没有放弃任何东西」「不抽烟照样社交」「吸烟不舒缓神经，而是摧毁神经」（R1、R2）。
- **四组「have to → get to」重写**（第10章）：运动（建立耐力而非苦差）、理财（量入为出换取未来自由）、冥想（走神是练习拉回注意力的机会）、上场紧张（肾上腺素帮助专注）；完整对照表见 [references/habit-bad-habit-reframe.md](references/habit-bad-habit-reframe.md)。
- **轮椅视角**（第10章）："I'm not confined to my wheelchair—I am liberated by it."——换框改变每天的体验。
- **动机仪式**（第10章，第 229 行）：在难习惯前绑定固定小享受（如作者赛前十分钟拉伸投球、Ed Latimore 写作前戴耳机、三深呼吸+微笑+撸狗），让小享受自动触发进入状态。

## A2：典型触发场景

- 想戒烟、戒酒、戒游戏，但心里认定「没有它我就没法放松」
- 一焦虑或无聊就刷手机、吃甜食、喝咖啡来顶住当下情绪
- 明知熬夜伤身，却觉得「只有深夜这段时间才属于自己」
- 觉得运动、存钱、早睡都是「牺牲」，一想到就抗拒
- 反复戒断又复发，每次都在压力大时回到旧解

## E：执行步骤

1. **拆出表层渴望与深层动机**　输入：坏习惯（`bad_habit`）、自认的好处（`perceived_benefit`）与触发痛点（`underlying_pain`）→ 输出：`surface_vs_deep_motive`（表层渴望 → 深层动机对照，R5、R6、R9）。
   - 连续追问「做它之前那一刻，我想让自己的感觉发生什么变化」（R9、R10），把具体动作追溯到减压、联结、确定感、掌控感等深层动机，对照 [references/habit-bad-habit-reframe.md](references/habit-bad-habit-reframe.md) 动机映射表。
   - 🛑 **CHECKPOINT（医疗安全闸）**：若用户描述的是酒精、阿片、安眠药或重度尼古丁的**生理戒断症状**（手抖、幻觉、剧烈心悸、戒断痉挛等）→ 立即停在心理重构之外，先要求规范就医与医疗戒断，本 skill 仅作后续辅助。
2. **写出触发前的预测链条**　输入：步骤 1 的深层动机 + 常见提示（`associated_cues`）→ 输出：「提示 → 我的预测 → 坏习惯」链条（R8）。
   - 把隐含预测说出口（例如「一觉得工作失控，我就预测刷 20 分钟短视频能让我松口气」）。
   - 🔴 **CHECKPOINT**：若用户对「它其实没用」产生强烈抵触 → 停止辩论与说教，改为让用户如实回忆「做完后 10 分钟与次日清晨真实发生了什么」，把判断权交还本人。
3. **把「缓解」诚实改写为「代价」**　输入：步骤 2 的预测链条 → 输出：`reframe_statement`（一句「你以为它帮你___，其实它___」的重写句，R1、R2、R3、R4）。
   - 参照 Allen Carr 句式写清机制与真实代价；必须经得起事实检验，不夸大其词。
   - 🔴 **CHECKPOINT**：若重写滑向自我羞辱（「我真恶心」「我就是个废物」）→ 立即叫停并重写，只描述行为机制与后果，禁止人格审判。
4. **为同一深层动机匹配可行替代解**　输入：步骤 1 的深层动机 + 备选方案（`substitute_options`）→ 输出：`substitute_solution`（能满足同一动机的 2 分钟低门槛替代动作，R7）。
   - 按 R7 原则换解（减压换散步/呼吸、联结换发一条语音给朋友、降不确定换写 3 行清单）；若替代解过于理想化，缩至 2 分钟版本（细化转 `habit-starter-design`），并说明须与移除旧提示（`habit-environment-design`）协同。
5. **用「get to」与动机仪式重构难习惯**　输入：用户觉得在「牺牲」的正向习惯 → 输出：`get_to_reframe`（换词句）与 `motivation_ritual`（前置小享受仪式）+ `cautions`（R11、R12）。
   - 把「我得」改写为「我能」（R11），突出收益（R12），并配一个 30 秒内可完成的前置小仪式；若用户觉得像强行正能量，明确承认困难真实存在，仅作可选工具先试用一次。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 用重构替代生理戒断医疗 | 认为重度酒精/药物依赖「想通了就能硬戒」 | 🛑 立即止步：生理戒断有医学风险，必须先就医，本 skill 仅作心理层补充 |
| 把降吸引力做成自我羞辱 | 满篇「我真没用」「我太恶心了」 | 🛑 立即删改：重构只针对行为关联与代价（R3），绝不审判人格 |
| 只改观念不动环境与替代解 | 道理全懂，但旧提示照在、替代动作缺失 | 🛑 必须协同 `habit-environment-design` 移除旧提示，并落实步骤 4 的 2 分钟替代解 |
| 重构被反向用作合理化 | 「我压力太大所以必须抽这根」 | 🛑 这是把预测当真理（R8），退回「做完后真实发生了什么」的事实对照 |
| 「get to」变成否认真实痛苦 | 强迫自己一直积极、压抑委屈与疲惫 | 🛑 承认两种说法都真，把 R11 当作可选换框工具而非强制心态 |
| 伴随严重抑郁或自伤念头 | 出现绝望、不想活或自伤表述 | 🛑 **安全出口**：停止习惯技术流程，做温和陪伴并指向专业心理援助资源 |

**如果 X 失败 → Y**：
- 如果用户只说「就是忍不住」而说不清背后痛点 → 追问最近一次发作前 5 分钟的感受（焦虑、无聊、孤单还是疲惫），定位「想感觉不一样」的具体落差（R9、R10）。
- 如果用户处于物质成瘾生理戒断期或出现自伤/危机念头 → 立即终止习惯重构，优先转向专业医疗与心理援助（中国大陆 12356；紧急 120 / 110）。
- 如果重构后用户在旧情境里依然秒破功 → 说明提示层未切断，转 `habit-environment-design` 把旧提示变隐形，或转 `habit-commitment-device` 加物理锁死。
- 如果坏习惯与身份认同深绑（「我就是靠烟酒社交的人」）→ 转 `habit-identity-votes` 同步处理身份层投票。
- 如果引用的原书说法在 R1–R12 中未命中 → 回查 `sources/atomic-habits.txt` 第 10 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **心理工具不替代医疗**：物质成瘾戒断必须遵循医生方案，本 skill 仅作心理层补充。
2. **对事不对人**：重构只拆解预测与代价（R3、R8），禁止任何自我羞辱或替他人定罪。
3. **诚实优先**：承认坏习惯的短暂即时效果，把焦点放在可验证的真实代价上，不搞虚假洗脑。
4. **知行协同**：第二定律反演必须配合替代动作（R7）与环境去提示（`habit-environment-design`）。
5. **安全兜底**：涉就医、用药、戒断、心理危机或自伤时，只做提醒与陪伴，不做诊断，指向专业医疗与当地援助资源（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 我已拆出坏习惯的表层渴望与背后深层动机（R5、R6）
- [ ] 我写清了触发前的隐含预测，并核对了做完后的真实结果（R8）
- [ ] 我写出了一句诚实、不羞辱自己的「你以为它帮你___，其实它___」重写句（R2、R3）
- [ ] 我为同一深层动机配了至少一个 2 分钟内能做的替代解（R7）
- [ ] 我为一件难习惯写出了「get to」版本，并配了一个前置小仪式（R11、R12）

## 📖 练习手册

1. **三天「缓解 vs 代价」记录**：用 [references/habit-bad-habit-reframe.md](references/habit-bad-habit-reframe.md) 的两栏对照表，连续 3 天记下「做前我预测它给我什么」与「做完 10 分钟后真实发生了什么」。
2. **借口逐条重写**：挑出你为该习惯最常说的 3 个借口，按 Allen Carr 句式逐条改写为诚实的代价陈述，连读 3 天。
3. **「get to」换词 + 动机仪式**：选 1 件每天觉得在「牺牲」的正向习惯，改写为「我能……」版本，并在开始前固定做 1 个 30 秒小享受动作，连续测试 7 天。

## 🚫 反例黑名单（不要做的事）

1. **拿「想通了就能戒」硬扛物质成瘾生理戒断** —— 存在医疗风险，必须先就医。
2. **用羞辱性语言骂自己来制造厌恶** —— 攻击人格只会制造新压力，反而把人推回旧坏习惯。
3. **只写观念重构句，却留着满屋旧提示且不备替代解** —— 回到旧场景立刻复燃。
4. **把「它完全没用」当口号自我催眠** —— 否认短暂即时缓解会导致内心抗拒，重写必须诚实。
5. **用「get to」强行否定真实的疲惫与困难** —— 沦为有毒正能量，反而加剧逆反。
6. **把替代解设计得门槛过高**（如用跑 5 公里替代抽 1 根烟） —— 当下做不到就等于没有替代解。
7. **拿这套话术去居高临下地宣判伴侣或家人「你在伤害自己」** —— 本 skill 仅用于使用者自我重构。

## 灰色地带

- **坏习惯确实有短暂的即时安抚效果**：如抽烟瞬间松口气、刷屏短暂逃离焦虑；直接承认这 3 分钟的即时缓解，把对比拉到 30 分钟后与长期代价，避免不诚实说教。
- **用户正处在高压、丧亲或急性低谷期**：此时强推戒除与换框容易雪上加霜；优先做情绪承接与状态稳定，待处境缓和后再做重构。
- **替代解与身体条件或生活作息冲突**：如用跑步减压却膝盖有伤，立刻更换为无冲突、可长期维持的低门槛动作（散步、伸展、呼吸）。
- **坏习惯深绑身份或社交圈**：单靠认知重写难以对抗群体默认行为，协同 `habit-identity-votes` 与 `habit-social-circle` 同步调整。
- **用户正在接受专业心理治疗或药物治疗**：严格以主治医生与治疗师方案为准，本 skill 仅作日常理解补充。
