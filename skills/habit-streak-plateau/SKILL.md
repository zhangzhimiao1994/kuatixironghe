---
name: habit-streak-plateau
description: 习惯维持、中断恢复与平台期突破。当用户已经开始做却走不下去——如「打卡断了几天感觉前功尽弃」「坚持几个月一点效果都看不到」「做着做着腻了想换方法」「为了打卡数字开始糊弄」——时使用；基于《Atomic Habits》第1、16、19、20章，区分中断（绝不连续错过两次）、潜能潜伏平台期（延迟回报与滞后指标核对）、无聊平台期（金发姑娘法则微调难度 + 周期复盘）三类掉队，各给专属维持方案。不适用于抑郁、倦怠急性期或进食障碍。
input_schema:
  required: [dropout_type, habit_duration, current_state]
  optional: [tracking_method, motivation_level, past_recovery_attempts]
output_schema:
  primary:
    failure_diagnosis: string
    recovery_action: string
    maintenance_adjustment: string
  secondary: [review_ritual, measurement_audit, cautions]
---

# 维持与平台期：中断了、没效果、还是腻了？

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第1、16、19、20章）｜证据等级：firsthand｜速查与工作纸：[references/habit-streak-plateau.md](references/habit-streak-plateau.md)

## 触发条件

**应该触发**：
- 用户说「我断了几天 / 几周，感觉前功尽弃了」
- 用户说「我坚持几个月了，一点效果都看不到」
- 用户说「我做着做着就没意思了、腻了、想换方法」
- 用户在用打卡追踪，关心「链子断了怎么办」或「感觉在为数字糊弄」
- 用户问「是不是该换个计划」

**不应触发**：
- 用户还没真正开始（没有带提示的启动句） → `habit-starter-design`
- 用户要的是「哪一环断了」的机制诊断 → `habit-four-laws-audit`
- 用户要的是「我想成为哪种人」的身份改写 → `habit-identity-votes`
- 用户处在抑郁或急性倦怠期，连维持都谈不上 → 先转 B 节安全分支

## R：原文锚点

1. "In the early and middle stages of any quest, there is often a Valley of Disappointment. You expect to make progress in a linear fashion and it's frustrating how ineffective changes can seem during the first days, weeks, and even months."（《Atomic Habits》· 第1章，第 41 行）
2. "If you find yourself struggling to build a good habit or break a bad one, it is not because you have lost your ability to improve. It is often because you have not yet crossed the Plateau of Latent Potential."（《Atomic Habits》· 第1章 · What Progress Is Really Like，第 43 行）
3. "Your work was not wasted; it is just being stored. All the action happens at thirty-two degrees."（《Atomic Habits》· 第1章，第 43 行）
4. "Never miss twice. If I miss one day, I try to get back into it as quickly as possible."（《Atomic Habits》· 第16章 · How to Recover Quickly When Your Habits Break Down，第 329 行）
5. "The first mistake is never the one that ruins you. It is the spiral of repeated mistakes that follows."（《Atomic Habits》· 第16章，第 329 行）
6. "When a measure becomes a target, it ceases to be a good measure."（《Atomic Habits》· 第16章 · Knowing When (and When Not) to Track a Habit，第 333 行）
7. "The Goldilocks Rule states that humans experience peak motivation when working on tasks that are right on the edge of their current abilities. Not too hard. Not too easy. Just right."（《Atomic Habits》· 第19章，第 377 行）
8. "The greatest threat to success is not failure but boredom."（《Atomic Habits》· 第19章，第 381 行）
9. "Professionals stick to the schedule; amateurs let life get in the way."（《Atomic Habits》· 第19章，第 385 行）

## I：核心解释

1. **三类掉队必须先分诊**：① 中断（漏了一天或几天）；② 看不到效果（潜能潜伏平台期 / 失望之谷）；③ 做稳了却无聊（平台期厌倦）。三者处方完全不同，混在一起只会越修越乱。
2. **中断处方：绝不连续错过两次**：毁掉习惯的从来不是第一次失误，而是紧随其后的连续放弃螺旋；尽早用最小版本接回链子（R4、R5）。
3. **无效果处方：跨过潜能潜伏平台期**：复利过程的回报天然延迟，就像冰块从 25 度加热到 31 度仍未融化，功劳不是白费而是在被储存，32 度才会显形（R1、R2、R3）。
4. **无聊处方：金发姑娘法则 + 专业者心态**：成功的头号敌人不是失败而是无聊（R8）；把任务微调到略高于当前能力边缘（约 +4%）保持新鲜感，同时像专业人士一样按日程照做（R7、R9）。
5. **防指标反噬（Goodhart's Law）**：当打卡数字本身变成唯一目的，人就会为了刷数字而糊弄实质，须配合周期复盘校准（R6）。

## A1：来源应用

- **绝不连续错过两次 & 别留零分**（第16章）：状态差的日子哪怕只做 5 分钟也胜过记零分；记录紧跟行为之后（`在[当前习惯]之后，我将记录打卡`）。
- **冰块与石匠比喻**（第1章）：前一百锤看似毫无裂痕，第一百零一锤裂开靠的是前面所有积累（R3）。
- **Steve Martin 的渐进微调与周期复盘**（第19、20章）：喜剧大师每年只把演出延长 1–2 分钟并保留经典笑点，不推倒重来；作者每年做 Annual Review（今年什么顺利 / 什么不顺 / 学到什么）与年中 Integrity Report；完整三类分诊与复盘工作纸见 [references/habit-streak-plateau.md](references/habit-streak-plateau.md)。

## A2：典型触发场景

- 出差、生病或加班导致打卡中断，一断就索性彻底停摆
- 健身或学习坚持两三个月，镜子、体重或分数没变化，想放弃
- 写作或练琴进入重复麻木期，提不起劲，总想换套新方法
- 打卡变成「为了划勾而敷衍」，失去原本意义
- 达成初步成绩后自动滑行、悄悄退步

## E：执行步骤

1. **三类掉队分诊（一次只治一种）**　输入：掉队类型（`dropout_type`）、已坚持时长（`habit_duration`）与当前状态（`current_state`）→ 输出：`failure_diagnosis`（明确归类为：中断 / 看不到效果 / 平台期无聊，对照 [references/habit-streak-plateau.md](references/habit-streak-plateau.md) 分诊表）。
   - 🔴 **CHECKPOINT**：若三种症状混在一起（「我又断了、做了也没用、还觉得很烦」）→ 不一起处理，先锁定**最近发生的那一个**（通常是中断）稳住，其余留待下一轮。
2. **按分诊结果执行专属处方**　输入：步骤 1 诊断结果 → 输出：`recovery_action` 或 `maintenance_adjustment`。
   - **分支 A（中断）**：引 R4、R5 打破「前功尽弃」错觉，给 1 个**今天就能做的两分钟保底版**立刻接回链子；严禁补课式加倍惩罚。
   - **分支 B（看不到效果）**：引 R1、R2、R3 解释回报延迟，并核对衡量指标——是否只盯单一滞后结果（如体重），漏看了睡眠、精力、耐力等非体重指标（nonscale victory）。
   - **分支 C（平台期无聊）**：引 R7、R8、R9，在保留原有核心习惯的前提下，只加 1 点「刚好难一点（约 +4%）」的新变化，绝不把有效系统整套推翻。
   - 🛑 **CHECKPOINT（破坏性指标与安全闸）**：若用户正在坚持破坏性行为（极端节食、带伤硬扛、熬夜透支）或出现抑郁、倦怠急性期、进食障碍、自伤信号 → 立即停止一切维持与「别断链」话术，引 R6 核对指标伤害并转 B 节安全出口。
3. **审计追踪方式防指标反噬**　输入：当前追踪方式（`tracking_method`）→ 输出：`measurement_audit`（判断是否滑入「为数字糊弄」，R6）。
   - 🔴 **CHECKPOINT**：若用户坦言「我现在就是为了打卡数字才敷衍做一下」→ 触发 R6（Goodhart's Law），立刻把每日死磕数字改为「每周/每月检视一次 + 更换更贴合实质目的的指标」。
4. **配置周期复盘与长期维持组合**　输入：步骤 2–3 的调整方案 → 输出：`review_ritual`（月度/季度三问复盘安排）与 `cautions`（R4、R9）。
   - 确立三件套分工：平时用轻量追踪稳现身，断链用 R4 当天重启，周期用三问复盘防自动滑行退化。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 一次失误读成全盘皆输 | 「断了三天，前面白练了，算了」 | 🛑 引 R4、R5：一次是意外，今天就用两分钟版接回，严禁补课加倍 |
| 拿「绝不中断」带病带伤硬扛 | 发烧、拉伤仍强迫自己跑完 5 公里 | 🛑 健康绝对优先于链子：立即休息，康复后按步骤 2A 重启 |
| 追单一指标追到伤自己 | 极端节食只盯体重、为打卡数量牺牲质量 | 🛑 引 R6 停用该指标，换回贴合实质目的的衡量；涉进食障碍转专业资源 |
| 平台期一腻就推倒重来 | 每两周换一套健身/学习法，永远从头再来 | 🛑 引 R7、R8：旧方法没坏只是腻了，只加 4% 难度或微变化，不推翻系统 |
| 拿「潜能潜伏」掩盖实质敷衍 | 根本没怎么练却安慰自己「还没到 32 度」 | 🛑 回看行为证据与复盘记录：R3 只适用于持续真投入后的延迟回报 |
| 抑郁、急性倦怠或自伤信号 | 「做什么都没劲、活着没意思」 | 🛑 **安全出口**：停止维持话术，温和陪伴并指向专业医疗与心理援助 |

**如果 X 失败 → Y**：
- 如果用户根本还没跑稳过两周就频繁中断 → 说明不是维持问题而是启动门槛过高，转 `habit-starter-design` 重新缩回两分钟版。
- 如果用户长期没效果且复盘发现方法本身和性格/强项严重错配 → 转 `habit-talent-fit` 检查是否选错了赛场或习惯版本。
- 如果用户想放弃的是本来就该停止的过时或有害习惯 → 先区分「该坚持的」与「该主动停掉的」，不盲目劝坚持。
- 如果出现临床抑郁、急性倦怠、进食障碍或自伤念头 → 立即停止维持话术，指向专业医疗与心理援助（中国大陆 12356；紧急 120 / 110）。
- 如果引用的原书条目在 R1–R9 中未命中 → 回查 `sources/atomic-habits.txt` 第 1、16、19、20 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **三类掉队严格分诊**：单轮只治最紧迫的一种，不混药方。
2. **健康高于连续纪录**：生病、受伤或高强度照护期主动断链，绝不带伤硬撑。
3. **追踪是镜子不是枷锁**：一旦出现为数字糊弄立即按 R6 调指标。
4. **安全兜底**：出现临床抑郁、急性倦怠、进食障碍、自伤或自杀意念时立即停止维持话术，只做提醒与陪伴并指向专业资源（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 我已分清本次掉队属于「中断 / 看不到效果 / 平台期无聊」中的哪一种
- [ ] 我明白第一次失误不是终点，今天就能用两分钟保底版接回（R4、R5）
- [ ] 若看不到效果，我已核对滞后指标与非体重/非单一数字的变化（R2、R3）
- [ ] 若感到无聊，我设计的是「+4% 微调」而非推倒重来（R7、R8）
- [ ] 我已核对追踪数字没有反噬实质目的，并定好了周期复盘日（R6）

## 📖 练习手册

1. **断链重启卡**：用 [references/habit-streak-plateau.md](references/habit-streak-plateau.md) 写下上次断链的触发原因，并把「今天的两分钟重启版」挂到今天的一个固定动作后（R4）。
2. **月末复盘三问**：每月底花 10 分钟写下：① 本月什么进展顺利？② 什么不顺利？③ 我学到了什么？连续 3 个月回看轨迹。
3. **换法前先过「无聊体检」**：下次想换新计划前，先写下「旧方法真的失效了吗，还是我只是腻了？」，答完再决定（R8）。

## 🚫 反例黑名单（不要做的事）

1. **在急性抑郁、重度倦怠、进食障碍或自伤期继续灌输「别断链」** —— 必须先转专业评估与安全陪伴。
2. **为了守住连续打卡纪录带病、带伤或熬夜硬扛** —— 健康永远优先于链子。
3. **断链一次后强行「第二天加倍补课」** —— 惩罚式补课只会迅速浇灭重启意愿（R4）。
4. **把断链当人格污点自我羞辱** —— 一次失误是意外而非道德失败（R5）。
5. **把打卡数字当唯一真理，为凑数字糊弄实质动作** —— 典型 Goodhart's Law 反噬（R6）。
6. **一进平台期觉得无聊就彻底推翻原本有效的方法** —— 违背 R7、R8，应微调难度而非重来。

## 灰色地带

- **原计划强度本身严重不合理（如零基础每天练两小时）**：看似平台期实为设计过载，转 `habit-starter-design` 降回可长期维持的门槛。
- **用户想停掉的是「本来就该放弃的习惯」**：并非所有中断都要挽救；先核对这个习惯是否仍服务于当前生活目标与价值。
- **连续数月真投入却仍零进展**：在排除延迟回报（R2）与指标盲区后，若确系方向或版本不适配，转 `habit-talent-fit` 评估调整。
- **用户正在接受专业心理或康复治疗**：严格遵循医生与治疗师节奏，本 skill 仅作日常复盘补充。
