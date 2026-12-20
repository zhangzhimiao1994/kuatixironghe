---
name: habit-four-laws-audit
description: 四定律诊断。当用户有一个「做不到的好习惯」或「戒不掉的坏习惯」——如「我坚持不了早起」「就是戒不掉刷手机」「明知道该做却做不动」「试过靠意志力但总失败」——时使用；基于《Atomic Habits》第3、4、7、15章，先做无评判觉察，再把行为拆成提示-渴望-反应-奖励四环，精准定位断裂环与失守定律，给出本周唯一最先改的替换动作。不替代临床抑郁、自伤或物质成瘾急性戒断的专业医疗。
input_schema:
  required: [target_behavior, direction, failure_description]
  optional: [attempts_tried, environment_context, emotional_intensity]
output_schema:
  primary:
    stuck_ring: string
    failed_law: string
    first_replacement_action: string
  secondary: [awareness_note, cautions, follow_up_prompts]
---

# 四定律诊断：把「做不到」拆成提示-渴望-反应-奖励

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第3、4、7、15章）｜证据等级：firsthand｜速查与工作纸：[references/habit-four-laws-audit.md](references/habit-four-laws-audit.md)

## 触发条件

**应该触发**：
- 用户说「我知道该做，但就是做不动 / 开始不了」（好习惯建不起来）
- 用户说「我戒了好多次，就是戒不掉」（坏习惯停不下来）
- 用户给出具体行为（早起、健身、刷短视频、吃夜宵）但说不清卡在哪一环
- 用户试过靠打鸡血或意志力失败，想搞清背后的行为机制
- 用户问「为什么别人做得到我做不到」

**不应触发**：
- 用户只是想把模糊愿望变成一个带提示的启动句 → `habit-starter-design`
- 用户想从「我要某个结果」改写成「我想成为哪种人」 → `habit-identity-votes`
- 用户已经维持了一阵，现在卡在中断、看不到效果或平台期 → `habit-streak-plateau`
- 用户处在抑郁、自伤或成瘾急性期（酒精/药物戒断） → 先转专业资源，不做四定律拆解

## R：原文锚点

1. "Any habit can be broken down into a feedback loop that involves four steps: cue, craving, response, and reward."（《Atomic Habits》· 第3章 · Chapter Summary，第 103 行）
2. "If a behavior is insufficient in any of the four stages, it will not become a habit. Eliminate the cue and your habit will never start. Reduce the craving and you won't experience enough motivation to act. Make the behavior difficult and you won't be able to do it. And if the reward fails to satisfy your desire, then you'll have no reason to do it again in the future. Without the first three steps, a behavior will not occur. Without all four, a behavior will not be repeated."（《Atomic Habits》· 第3章 · The Science of How Habits Work，第 91 行）
3. "You do not crave smoking a cigarette, you crave the feeling of relief it provides."（《Atomic Habits》· 第3章，第 89 行）
4. "The Four Laws of Behavior Change are a simple set of rules we can use to build better habits. They are (1) make it obvious, (2) make it attractive, (3) make it easy, and (4) make it satisfying."（《Atomic Habits》· 第3章 · Chapter Summary，第 103 行）
5. "All habits serve you in some way —even the bad ones—which is why you repeat them."（《Atomic Habits》· 第4章，第 117 行）
6. "The process of behavior change always starts with awareness. You need to be aware of your habits before you can change them."（《Atomic Habits》· 第4章 · Chapter Summary，第 121 行）
7. "Remove a single cue and the entire habit often fades away."（《Atomic Habits》· 第7章，第 167 行）
8. "Self-control is a short-term strategy, not a long-term one. You may be able to resist temptation once or twice, but it's unlikely you can muster the willpower to override your desires every time."（《Atomic Habits》· 第7章 · Chapter Summary，第 167 行）
9. "Make the cues of your good habits obvious and the cues of your bad habits invisible."（《Atomic Habits》· 第7章，第 167 行）
10. "The Cardinal Rule of Behavior Change: What is immediately rewarded is repeated. What is immediately punished is avoided."（《Atomic Habits》· 第15章 · Chapter Summary，第 309 行）

## I：核心解释

1. **四环反馈链**：任何习惯都由「提示（cue）→ 渴望（craving）→ 反应（response）→ 奖励（reward）」串成闭环；缺前三环行为不发生，缺全部四环行为不重复（R1、R2）。
2. **渴望指向状态变化而非物品本身**：人渴望的不是香烟本身，而是它带来的缓解感；即使是坏习惯，当下也在以某种方式替你解决问题（R3、R5）。
3. **四定律与反演共用一套扳手**：建好习惯用显而易见、有吸引力、简便易行、令人愉悦；戒坏习惯则逐条反演为隐而不见、毫无吸引力、难以执行、令人不满（R4、R9）。
4. **行为改变必始于无评判觉察**：未看见触发链就急着改方案通常会落空（R6）。
5. **自制力是短期策略，即时回报决定重复**：长期靠的不是每次硬扛诱惑，而是拿掉坏提示（R7、R8），并解决好习惯回报延迟、坏习惯回报即时的不对称（R10）。

## A1：来源应用

- **Habits Scorecard（习惯记分卡）**（第4章）：列出一天日常行为并标 `+`（好）/ `–`（坏）/ `=`（中性），只观察、不评判、先不改；完整模板与四定律全菜单见 [references/habit-four-laws-audit.md](references/habit-four-laws-audit.md)。
- **Pointing-and-Calling（指差确认）**（第4章）：像东京地铁司机那样把即将做的动作与后果说出声（"I'm about to eat this cookie, but I don't need it..."），打断无意识滑行。
- **四定律正反扳手路由**：第1环（`habit-starter-design` / `habit-environment-design`）、第2环（`habit-temptation-bundling` / `habit-social-circle` / `habit-bad-habit-reframe`）、第3环（`habit-least-effort` / `habit-commitment-device`）、第4环（`habit-streak-plateau` / `habit-accountability-contract`）。

## A2：典型触发场景

- 说了半年要健身，每次下班回家就瘫着不动
- 每晚睡前刷手机两小时，删了 App 又装回来
- 买了一堆书想每天读，却从未翻开过
- 戒夜宵或戒烟撑两天就复发，不知问题卡在哪
- 明知该早睡，躺下后依然继续刷屏

## E：执行步骤

1. **锁定唯一具体行为与方向**　输入：用户原话（`target_behavior`、`direction`、`failure_description`）→ 输出：可命名的单一具体行为 + 方向判定（建 build / 戒 break）（R1）。
   - 把笼统愿望压成具体行为（如把「我想健康」改成「每天晚上 11 点刷短视频」或「工作日下班后运动」）。
   - 🔴 **CHECKPOINT**：若用户给的是一团泛化情绪（「我很丧、什么都坚持不了」）而拿不出具体行为 → 不硬套四环，先追问「最近一次具体是哪件事、哪个时刻」；若仍无法落地或伴随绝望/自伤念头，转 B 节安全分支。
2. **先做无评判觉察（记分卡 + 指差确认）**　输入：步骤 1 的具体行为 + 环境信息（`environment_context`）→ 输出：`awareness_note`（相关日常片段 `+ / – / =` 标注 + 一句出声指差复述，R5、R6）。
   - 严禁跳过此步直接给建议；承认坏习惯当下也在替用户缓解某种问题（R5），消除羞耻感。
3. **逐环拆解四要素**　输入：步骤 2 的觉察片段 → 输出：提示 / 渴望 / 反应 / 奖励四环现状表（R1、R2、R3）。
   - 依次核问：① 提示：什么时间、地点、情绪或前序动作触发它？② 渴望：想换到什么状态（R3）？③ 反应：动作有几步、多费劲？④ 奖励：做完立刻得到什么（R10）？
   - 🔴 **CHECKPOINT**：若用户对某一环完全说不上来 → 绝不替其编造；说明「看不见该环本身就是线索」（提示常在无意识中触发），留一个观察任务让其记录一天后再补。
4. **定位断裂环与失守定律**　输入：步骤 3 的四环现状表 → 输出：`stuck_ring` + `failed_law`（对照 [references/habit-four-laws-audit.md](references/habit-four-laws-audit.md) 四环断点速查表，R2、R4、R9）。
   - 若多环同时薄弱，只选**最先松动、撬动成本最低**的一环作为本轮主断点，其余留待下一轮。
5. **输出本周唯一最先改的替换动作并定向路由**　输入：步骤 4 的主断点 → 输出：`first_replacement_action`（限 1 个本周可落地的动作）+ `cautions` + 下一步专精 skill 路由（R7、R8、R10）。
   - 🛑 **CHECKPOINT（归因与安全闸）**：若用户得出「我就是懒 / 没毅力」的人格结论 → 立刻用 R8 纠偏：自制力只是短期策略，卡住的是结构断点而非人格缺陷；若伴随临床抑郁、自伤或物质戒断急性期，立即终止框架工作并转 B 节安全出口。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 情绪泛化不落地 | 「我什么都坚持不了、整个人很废」 | 🛑 不硬套四环；追问最近一次具体时刻与动作，持续泛化则评估情绪/抑郁议题 |
| 把诊断读成人格判决 | 「所以我就是天生没毅力」 | 🛑 用 R8 纠偏：卡住的是提示/摩擦/回报结构，不是人格缺陷 |
| 一次要求改完四环 | 要求同时改时间、找社群、加惩罚、换环境 | 🛑 拒绝过载：四定律是菜单不是必做清单，本轮只改 1 环 1 动作 |
| 跳过觉察直接开药方 | 未搞清触发前发生了什么就硬推打卡 | 🛑 回到 R6：先完成 Habits Scorecard 与触发链观察再改动 |
| 用坏习惯机制羞辱自己 | 「我渴望逃避，我真没用」 | 🛑 引 R5 正常化：每个习惯都在当下解决某个问题，看清它服务什么才能换解 |
| 成瘾急性期或抑郁自伤 | 酒精/药物戒断反应，或出现「活着没意义」 | 🛑 **安全出口**：停止习惯拆解，温和陪伴并指向专业医疗与心理援助资源 |

**如果 X 失败 → Y**：
- 如果用户给不出具体行为只剩笼统情绪 → 先收束为「昨天晚上哪 10 分钟最让你懊恼」，拿到具体动作再入四环；拿不出则不强行诊断。
- 如果用户同时卡在两个以上环节 → 只锁定最先启动的一环（通常是提示或反应摩擦），明确告知其余环节下一轮再处理。
- 如果诊断出主断点后需要深度落地 → 按环分流：提示环去 `habit-starter-design` / `habit-environment-design`，渴望环去 `habit-temptation-bundling` / `habit-social-circle` / `habit-bad-habit-reframe`，反应环去 `habit-least-effort` / `habit-commitment-device`，奖励环去 `habit-streak-plateau` / `habit-accountability-contract`。
- 如果出现临床抑郁、自伤意念或物质成瘾急性戒断 → 立即中止诊断，指向专业医疗与心理援助（中国大陆 12356；紧急 120 / 110）。
- 如果引用的原书条目在 R1–R10 中未命中 → 回查 `sources/atomic-habits.txt` 对应章节核验；未载明则明说，不编造出处。

**边界规则**：
1. **只拆行为机制，不做医疗/心理诊断**：不替用户下人格结论或临床判断。
2. **先觉察、后改动**：跳过无评判观察（R6）的方案不予放行。
3. **一次只动一环**：单轮最多输出 1 个本周可执行的替换动作。
4. **安全兜底**：出现临床抑郁、自伤、自杀意念或物质依赖急性戒断时，立即停止框架工作，只做陪伴与提醒并指向专业资源（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 我已把困扰锁定为一个具体行为与明确方向（建 / 戒）
- [ ] 我已做过一次只观察、不评判的觉察（R6）
- [ ] 我能逐环填出提示 / 渴望 / 反应 / 奖励的当前内容（R1）
- [ ] 我已定位唯一主断点与对应失守定律（R2、R4）
- [ ] 我只选了 1 个本周就能落地的替换动作，没有贪多

## 📖 练习手册

1. **四环拆解卡**：用 [references/habit-four-laws-audit.md](references/habit-four-laws-audit.md) 工作纸画出提示-渴望-反应-奖励四格，填入你的目标行为，圈出唯一主断点。
2. **一日习惯记分卡**：挑一天把从起床到入睡的日常动作列出来，逐条标 `+ / – / =`，当天不作任何改动，只练看见（R6）。
3. **坏习惯反演练习**：选 1 个想戒的坏习惯，把最明显的提示或最顺手的摩擦点反写 1 条，本周只执行这一条（R7、R9）。

## 🚫 反例黑名单（不要做的事）

1. **在重度抑郁、自伤或物质依赖急性戒断期硬做四定律拆解** —— 必须先走专业医疗与安全干预。
2. **把失业、照护过载等纯外部现实困境硬归因成习惯系统问题** —— 先承认现实约束与资源缺口。
3. **拿「多巴胺」「没自制力」给人格定罪** —— 框架只修行为结构，不做道德审判（R8）。
4. **把坏习惯骂成纯粹愚蠢** —— 违背 R5，看不清坏习惯当下在服务什么就找不到替代解。
5. **一次开出覆盖四定律的十条改造清单** —— 过载必然导致全面弃用，一次只动一环。

## 灰色地带

- **用户只给了一个模糊愿望（「我想活得更有秩序」）**：停在步骤 1，先协助具象成一个具体时段的行为，再进入四环拆解。
- **断点同时横跨提示与奖励两环**：优先动启动成本最低的提示环（R7、R9），让行为先跑起来，下一轮再补即时奖励（R10）。
- **用户正在接受心理治疗或成瘾康复**：严格遵循医生与治疗师方案，本四定律拆解仅作日常自我观察的辅助视角。
- **坏习惯偶发而非稳定高频**：先核实触发频率与情境，低频偶发事件不必大动干戈建复杂系统，直接用 `habit-commitment-device` 或单次避开即可。
