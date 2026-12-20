---
name: habit-least-effort
description: 最省力法则与摩擦设计。当用户出现「好习惯太难开始、路径上障碍太多（器材远/要绕路/准备久）、坏习惯伸手就能做（手机/零食/电视）、家里太乱静不下心」时使用；基于《Atomic Habits》第12章（第三定律：make it easy），通过摩擦审计、addition by subtraction 逐点减步骤、预备环境（resetting the room）与坏习惯逐级加摩擦梯子，把对的事变成阻力最小的路。不替代真成瘾治疗，不做道德评判。
input_schema:
  required: [target_good_habit, friction_points, current_environment]
  optional: [bad_habit_to_block, daily_route, past_failures]
output_schema:
  primary:
    friction_audit: string
    reduce_steps_plan: string
    prime_environment_plan: string
  secondary: [bad_habit_friction_plan, environment_reset_ritual, cautions]
---

# 最省力法则：把对的事变成阻力最小的那条路

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第12章 The Law of Least Effort）｜证据等级：firsthand｜速查与工作纸：[references/habit-least-effort.md](references/habit-least-effort.md)

## 触发条件

**应该触发**：
- 用户说「我知道该做，但每次要开始都太麻烦、太费劲了」
- 好习惯路径障碍多：器材不在手边、要专门绕路、准备工作太久
- 用户说「我想戒的坏习惯，手一伸就能做」（刷手机、零食、电视）
- 用户抱怨环境太乱、静不下心、坐下来就烦
- 用户问「怎么让好习惯毫不费力地发生、怎么让坏习惯变麻烦」

**不应触发**：
- 用户连带提示的启动句都还没有，要的是「何时何地开始」 → `habit-starter-design`
- 用户要的是「哪一环断了」的机制诊断 → `habit-four-laws-audit`
- 用户想一次性锁死未来行为、用技术自动化 → `habit-commitment-device`
- 用户要的是公开代价、找人监督、签习惯契约 → `habit-accountability-contract`
- 用户在纠结「该选哪个习惯、哪个赛道」 → `habit-talent-fit`
- 用户处在成瘾急性期或抑郁，只想靠藏东西硬扛 → 先转 B 节安全分支

## R：原文锚点

1. "Energy is precious, and the brain is wired to conserve it whenever possible. It is human nature to follow the Law of Least Effort, which states that when deciding between two similar options, people will naturally gravitate toward the option that requires the least amount of work."（《Atomic Habits》· 第12章，第 251 行）
2. "Out of all the possible actions we could take, the one that is realized is the one that delivers the most value for the least effort. We are motivated to do what is easy."（《Atomic Habits》· 第12章，第 251 行）
3. "Trying to pump up your motivation to stick with a hard habit is like trying to force water through a bent hose. You can do it, but it requires a lot of effort and increases the tension in your life. Meanwhile, making your habits simple and easy is like removing the bend in the hose. Rather than trying to overcome the friction in your life, you reduce it."（《Atomic Habits》· 第12章 · HOW TO ACHIEVE MORE WITH LESS EFFORT，第 253 行）
4. "I like to refer to this strategy as addition by subtraction."（《Atomic Habits》· 第12章 · HOW TO ACHIEVE MORE WITH LESS EFFORT，第 255 行）
5. "The central idea is to create an environment where doing the right thing is as easy as possible. Much of the battle of building better habits comes down to finding ways to reduce the friction associated with our good habits and increase the friction associated with our bad ones."（《Atomic Habits》· 第12章，第 257 行）
6. "There are many ways to prime your environment so it’s ready for immediate use."（《Atomic Habits》· 第12章 · PRIME THE ENVIRONMENT FOR FUTURE USE，第 259 行）
7. "It is remarkable how little friction is required to prevent unwanted behavior."（《Atomic Habits》· 第12章 · PRIME THE ENVIRONMENT FOR FUTURE USE，第 261 行）
8. "The greater the friction, the less likely the habit."（《Atomic Habits》· 第12章 · PRIME THE ENVIRONMENT FOR FUTURE USE，第 261 行）
9. "These tricks are unlikely to curb a true addiction, but for many of us, a little bit of friction can be the difference between sticking with a good habit or sliding into a bad one."（《Atomic Habits》· 第12章 · PRIME THE ENVIRONMENT FOR FUTURE USE，第 261 行）
10. "Redesign your life so the actions that matter most are also the actions that are easiest to do."（《Atomic Habits》· 第12章，第 263 行）

## I：核心解释

1. **省力是大脑的聪明策略，不是懒**：能量宝贵，人在相近选项间天然走向最省力的那一个；越省力、回报越高的动作越容易真正发生（R1、R2）。
2. **解开水管的弯折，而非硬拧大阀门**：靠意志力硬顶摩擦只会放大生活紧绷感；真正高明的是用「减法做加法（addition by subtraction）」逐点消掉路径上的阻力（R3、R4）。
3. **两头都要动**：习惯之战的核心是同时降低好习惯摩擦、提高坏习惯摩擦，把最重要的事变成最顺手的事（R5、R10）。
4. **预备环境（resetting the room）**：每次收尾不只是收拾，而是为下一次正确动作提前摆好台，让下一次启动零阻碍（R6）。
5. **微小摩擦即可挡住顺手坏习惯，但不治真成瘾**：多十秒麻烦就能拦住大量无意识坏习惯，但原书明确指出这些小招对真正的临床成瘾无效（R7、R8、R9）。

## A1：来源应用

- **日常动线减摩擦**（第12章）：把健身房选在上下班顺路沿线而非绕道街区；英国政府把报税网页从「先打开页面再下载表格」改成直链表格，回复率从 19.2% 升至 23.4%。
- **预备环境（resetting the room）**（第12章）：Oswald Nuckols 看完电视立刻归位遥控器与靠垫；前一晚把锅具餐具摆上灶台、运动服与跑鞋放门口、周末切好果蔬装盒；完整减/加摩擦速查表见 [references/habit-least-effort.md](references/habit-least-effort.md)。
- **坏习惯逐级加摩擦梯子**（第12章）：电视先拔插头 → 再取遥控器电池 → 再搬进壁橱；作者上午把手机留在另一个房间直到午餐；把啤酒藏冰箱最深处；删除手机社交 App。

## A2：典型触发场景

- 想晨跑，但跑鞋埋在柜底、换装备要花十分钟
- 想自己做饭，但冰箱全是未处理食材，顺手点了外卖
- 想睡前读书，但书在客厅、手机就在枕边
- 想少刷短视频，但每次解锁拇指自动点开 App
- 书桌堆满杂物，坐下就心烦，根本进不了状态

## E：执行步骤

1. **做路径摩擦审计（数步骤）**　输入：目标好习惯（`target_good_habit`）、现有障碍（`friction_points`）与当前环境（`current_environment`）→ 输出：`friction_audit`（从起念 → 找物 → 准备 → 开始 → 完成的逐步骤摩擦表，R1、R2）。
   - 🔴 **CHECKPOINT**：若路径超过 4 步、或根本找不到清晰起点动作 → 说明习惯粒度过大，先缩成最小入口动作或转 `habit-starter-design` 定带提示启动句，再回来减摩擦。
2. **执行 addition by subtraction 删减步骤**　输入：步骤 1 的摩擦清单 + 日常动线（`daily_route`）→ 输出：`reduce_steps_plan`（砍掉或合并哪 1–2 步、挪到哪条必经动线上，R3、R4）。
   - 一次只求减掉 1–2 步，不搞全屋大翻新；若用户还想「逼自己靠毅力顶过去」，用 R3 水管比喻拉回设计层。
3. **设计「为下一次摆台」的预备动作**　输入：`reduce_steps_plan` → 输出：`prime_environment_plan` 与 `environment_reset_ritual`（前一晚或前一动作结束时顺手做的 1 步预备，参照 [references/habit-least-effort.md](references/habit-least-effort.md)，R6）。
   - 把预备动作挂到已稳固的既有动作后（如洗完澡顺手把明天运动服摆门口），缩到 1 分钟内完成。
4. **给要戒的坏习惯搭逐级加摩擦梯子**　输入：待拦截坏习惯（`bad_habit_to_block`）→ 输出：`bad_habit_friction_plan`（从第 1 档拔插头/挪远/退登，到第 2 档藏起/删 App 的具体加码方案，R5、R7、R8）。
   - 🛑 **CHECKPOINT（成瘾安全闸）**：若用户要戒的是酒精、赌博或强效药物成瘾，或存在戒断风险 → 立即停用摩擦小招，引用 R9 明说环境摩擦不能治真成瘾，转 B 节安全分支并指向专业医疗与心理援助；若需要非成瘾场景的彻底结构锁死，转 `habit-commitment-device`。
5. **低能量路径验收并防「减摩擦变降目标」**　输入：步骤 2–4 合并方案 → 输出：过审方案与 `cautions`（R3、R10）。
   - 🔴 **CHECKPOINT**：用两问核验——① 假设此刻极累、毫无动力，这条路径还能走通吗？② 有没有把「减入口摩擦」滑成「取消实质动作」（如每天跑 1 公里缩成只看一眼跑鞋）？减摩擦只轻入口、不砍实质；若需缩目标，转 `habit-starter-design`。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 只减好习惯、放任坏习惯 | 运动服摆好了，手机和零食照样伸手就拿 | 🛑 回到 R5：两头都要动，补齐步骤 4 的坏习惯加摩擦梯子 |
| 把「减摩擦」滑成「降目标」 | 把「每天写 200 字」缩成「打开文档看一眼」 | 🛑 区分入口摩擦与实质行动：入口减到零阻力，实质动作保留；要缩目标转 `habit-starter-design` |
| 一次重排全屋全流程 | 雄心勃勃大整理两天累垮，全部放弃 | 🛑 回到 R4（addition by subtraction）：一次只砍 1–2 个最大摩擦点 |
| 拿藏东西硬扛真成瘾 | 靠藏酒、删软件戒除重度酒精/药物/赌博成瘾 | 🛑 **安全出口**：引 R9 明说小招不治真成瘾，转专业医疗与心理服务 |
| 把省力当道德缺陷自责 | 「连拿双鞋都嫌麻烦，我真懒」 | 🛑 回到 R1：省力是大脑默认聪明策略，去掉道德评判，专注改结构 |
| 沉迷「布置环境」却不开工 | 折腾三天工具和桌面，实质行为零次 | 🛑 警惕 motion vs. action 陷阱：今天必须用新路径实跑 1 次 |
| 摩擦降完仍想不起来做 | 东西全在手边，但一天结束才想起来 | 🛑 卡点在提示环而非摩擦环，转 `habit-starter-design` 或 `habit-environment-design` |

**如果 X 失败 → Y**：
- 如果用户说不出具体摩擦在哪 → 让用户按慢动作复述「从动念到开始之间，手脚要走哪几步、跨哪几道门槛」，立刻显出最大弯折点（R3）。
- 如果摩擦来自照护、夜班、通勤等现实结构压力而非个人环境 → 先承认外部约束，只在可控缝隙里减 1 步摩擦，绝不归咎用户不努力。
- 如果坏习惯加了普通摩擦依然秒破功 → 区分「顺手」与「真成瘾」：前者升级到 `habit-commitment-device` 或 `habit-accountability-contract`；后者走专业成瘾评估。
- 如果出现成瘾戒断风险、严重抑郁或自伤念头 → 立即停止摩擦设计，转专业医疗与心理援助（中国大陆 12356；紧急 120 / 110）。
- 如果引用的原书条目在 R1–R10 中未命中 → 回查 `sources/atomic-habits.txt` 第 12 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **双端协同**：减好习惯摩擦与加坏习惯摩擦同步落地（R5）。
2. **逐点减法**：每次只改 1–2 处关键阻力，不搞全盘推翻（R4）。
3. **减摩擦 ≠ 砍目标**：只消入口障碍，不偷换实质行为。
4. **摩擦只治顺手，不治成瘾**：真成瘾与戒断风险交由专业医疗资源（R9）。
5. **安全兜底**：涉就医、用药、成瘾戒断或心理危机时只做提醒与陪伴，不做诊断，指向专业医疗与心理援助（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 我已列出好习惯路径上 ≤4 步的具体摩擦点（R2）
- [ ] 我已砍掉其中 1–2 步，或把习惯挪到了日常顺路动线上（R4）
- [ ] 我已定好 1 个前一晚或前一动作顺手完成的预备动作（R6）
- [ ] 我已给坏习惯加上至少 1 档实操摩擦（拔插头/挪远/退登）（R7、R8）
- [ ] 我已验证：哪怕今天最累，这条好习惯路径也能走通（R3）
- [ ] 我没有把「减摩擦」用成「取消实质行动」，也没有用它硬扛真成瘾（R9）

## 📖 练习手册

1. **数步骤打分**：用 [references/habit-least-effort.md](references/habit-least-effort.md) 把目标习惯从起念到完成拆步，每步标 `+`（添堵）或 `−`（顺手），本周消掉 2 个 `+`。
2. **7 天 resetting the room**：选 1 个高频房间或桌面，每次用完顺手为下一次好习惯摆好台（R6），连续 7 天记录启动耗时变化。
3. **搭三级加摩擦梯子**：为 1 个顺手坏习惯写出 3 档逐级加码的麻烦（拔/挪 → 藏/退登 → 隔离），本周先启用第 1 档（R8）。

## 🚫 反例黑名单（不要做的事）

1. **只给好习惯减摩擦，却让手机零食继续伸手可及** —— 违背 R5 双端原则。
2. **借「减摩擦」把实质动作缩没** —— 入口变轻但核心动作必须保留。
3. **拿藏酒、删 App 硬扛临床酒精/药物/赌博成瘾** —— 原书 R9 明确无效，须走专业治疗。
4. **把大脑趋向省力骂成「懒惰、没出息」** —— 违背 R1，羞耻只会增加阻力。
5. **一直优化桌面与工具却一次都不开工** —— 陷入用准备代替行动的陷阱。
6. **一次重排全屋与所有流程** —— 负担过重必然反噬，一次只减 1–2 步。

## 灰色地带

- **摩擦来自现实生活重压（照护、夜班、长通勤）**：先承认现实约束，不在可控范围外画大饼，只挑 1 个不增加生活负担的顺手预备动作。
- **「顺手多做了」与「疑似临床成瘾」交界**：若加了两档摩擦后仍出现强烈戒断焦虑、失控或损害社会功能，停止自助摩擦实验，转专业医学评估（R9）。
- **入口动作与实质工作高度重叠**：如写作的「打开空白文档」紧邻「写正文」，减摩擦只做「提前建好模板、把光标停在正文区」，不把写作本身削掉。
- **与家人共用物品导致无法藏匿坏习惯源**：把加摩擦限定在个人设备与个人抽屉（退登账号、放进带锁或高处个人盒），不强行收走家人日用品。
