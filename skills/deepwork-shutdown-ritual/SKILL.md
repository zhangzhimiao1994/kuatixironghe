---
name: deepwork-shutdown-ritual
description: 收工后真正关掉工作思绪。当用户说“下班了脑子还在转”“关不掉”“一停工就内疚”“晚上老惦记没回邮件”“周末看一眼工作群心态就毁了”，或“白天被会议消息切碎、只能熬夜补”时使用。先复述用户的具体处境，再分辨“停不下来”和“没整块时间”：前者走书里的五步收工仪式（看邮箱→转清单→扫清单和日历→排明日粗计划→说固定完成语）并守住收工后零工作消息；后者抢回写明起止时段、关掉入口、只放一件任务、有打勾标准的整块时间。涉及持续耗竭、失眠、长期低落或自伤先转专业支持；不评价是否自律。给浅层封顶或定固定下班点走 deepwork-shallow-shutdown，练专注走 deepwork-embrace-boredom。
input_schema:
  required: [work_end_time, unfinished_items, evening_pattern]
  optional: [inbox_load, ritual_attempts, weekend_pattern, fragmentation_source]
output_schema:
  primary: {closure_action, completion_phrase, no_incursion_rule}
  secondary: [downtime_reasons, weekly_review_prompt]
---

# 收工：先分清是哪一类“关不掉”，再把动作落到时间、地点和完成语

**来源**：《Deep Work》Rule #1: Work Deeply，子策略 *Be Lazy* ｜ **配套**：[来源地图与工作纸](references/deepwork-shutdown-ritual.md)

R 节 11 条为英文原文直引，逐条按归一化规则回核 `sources/deep-work.txt`。

## 触发条件

**应该触发**：
- “我六点下班，回家脑子还在转，根本关不掉。”
- “一停工我就内疚，总觉得还有事没做完。”
- “晚上老惦记没回的邮件，躺床上自动播放明天的待办。”
- “周末瞄一眼工作群，整个周末的心态就毁了。”
- “白天被会议和消息切得稀碎，一整天没有整块时间，只能晚上熬夜补。”

**不应触发 / 路由**：
- 要给每天浅层工作定比例上限、定固定下班点 → `deepwork-shallow-shutdown`（本 skill 管“到点那一刻怎么做”）。
- 要练“坐下来不分心”的专注力 → `deepwork-embrace-boredom`。
- 要选深度工作的排程方式 → `deepwork-depth-philosophy`。
- 要判断某个 App/工具该不该留 → `deepwork-craftsman-tools`。
- 只是下班后休闲时间空虚、被动刷手机 → `deepwork-quality-leisure`。
- 持续耗竭、失眠、长期低落，或出现自伤念头 → 🛑 STOP，先转专业支持，不继续时间管理。

## R：原文锚点

1. "In more detail, this ritual should ensure that every incomplete task, goal, or project has been reviewed and that for each you have confirmed that either (1) you have a plan you trust for its completion, or (2) it’s captured in a place where it will be revisited when the time is right."（Part 2, Rule #1, *Be Lazy*）
2. "The process should be an algorithm: a series of steps you always conduct, one after another."（Part 2, Rule #1, *Be Lazy*）
3. "When you’re done, have a set phrase you say that indicates completion (to end my own ritual, I say, “Shutdown complete”)."（Part 2, Rule #1, *Be Lazy*）
4. "This final step sounds cheesy, but it provides a simple cue to your mind that it’s safe to release work-related thoughts for the rest of the day."（Part 2, Rule #1, *Be Lazy*）
5. "This effect, which is named for the experimental work of the early-twentieth-century psychologist Bluma Zeigarnik, describes the ability of incomplete tasks to dominate our attention."（Part 2, Rule #1, *Be Lazy*）
6. "To succeed with this strategy, you must first accept the commitment that once your workday shuts down, you cannot allow even the smallest incursion of professional concerns into your field of attention."（Part 2, Rule #1, *Be Lazy*）
7. "If you need more time, then extend your workday, but once you shut down, your mind must be left free to encounter Kreider’s buttercups, stink bugs, and stars."（Part 2, Rule #1, *Be Lazy*）
8. "A shutdown habit, therefore, is not necessarily reducing the amount of time you’re engaged in productive work, but is instead diversifying the type of work you deploy."（Part 2, Rule #1, *Be Lazy*）
9. "Shutdown rituals can become annoying, as they add an extra ten to fifteen minutes to the end of your workday (and sometimes even more), but they’re necessary for reaping the rewards of systematic idleness summarized previously."（Part 2, Rule #1, *Be Lazy*）
10. "it should take a week or two before the shutdown habit sticks—that is, until your mind trusts your ritual enough to actually begin to release work-related thoughts in the evening."（Part 2, Rule #1, *Be Lazy*）
11. "When you work, work hard. When you’re done, be done."（Part 2, Rule #1, *Be Lazy*）

## I：核心解释

1. **为什么说一句“下班了”没用**：Zeigarnik 效应描述未完成的任务会支配注意力（R5）。五点一到直接宣布结束，脑子里没交接的义务会继续争夺注意力，而且常常赢。不是意志差，是缺一个把未完成事项交出去的动作。
2. **仪式只做两件事**：对每件未完成的事，确认“有一个你信得过的完成计划”或“记在一个之后会再看的地方”（R1）；整个过程固定成一套顺序，最后说一句固定完成语（R3、R4）。书里明说不需要给每项任务都写计划，但要把任务收进一份清单并逐项看过。
3. **收工后是硬边界**：哪怕最小的一个工作念头闯进来也不允许（R6）。真做不完就延长工作日，一旦收工就彻底放开（R7）。收工后查一次邮件、刷一次工作网站，都会生成一串自我强化的分心。
4. **休息不是偷懒**：停工会让无意识接手复杂问题、恢复定向注意力，而且晚上能做的多半是低价值浅层活；收工仪式是“换一种工作方式”，不是减少投入（R8）。它每次多花 10–15 分钟，通常要一两周大脑才信任它（R9、R10）。
5. **分工与补充**：固定下班点、浅层封顶属于 Rule #4 / `deepwork-shallow-shutdown`；本 skill 管“到点那一刻”的交接。用户白天被切碎、只能熬夜补时，先抢回一段具体整块时间，这是对书里收工机制的（补充）操作分支，不是原文的五步仪式。

## A1：来源应用 — 书里的收工仪式

- **书里的五步**：① 最后看一眼收件箱，确认没有今天必须马上回的；② 把脑子里或当天记下的新任务转入正式任务清单；③ 打开所有清单快速扫一遍每一项，再看未来几天日历；④ 用这些信息为第二天排一个粗计划；⑤ 说出固定完成语（作者用 “Shutdown complete”）。
- **固定完成语**：同一句话，认真说；书里承认它听起来“cheesy”，但它给大脑一个“可以放开工作念头”的线索。
- **收工后的硬规则**：不查邮件、不刷工作网站；实在需要更多时间就延长工作日，但收工后彻底放开。书里举例：周六早上瞄到一封让人不安的邮件，整个周末都被它缠住。
- **为什么值得**：书里给三条理由——离线助洞见（无意识思考）、恢复注意力（定向注意力需要休息）、晚间多做的是低价值浅层活（专家的高强度深度容量通常不超过每天四小时左右）。
- **时间预期**：每次多花 10–15 分钟，一两周才成习惯；一旦稳住，跳过仪式反而会不安。
- **（补充）两类分流**：把“停不下来”和“没整块时间”分开，是本 skill 的执行编排；书里主要处理收工仪式与离线边界。两类同时出现时，先处理用户说出的主诉，再单独给另一类方案，不混成一套。

## A2：典型触发场景

| 用户具体场景 | 先判到哪类 | 第一动作 |
|---|---|---|
| 下班回家脑子还在转，做梦都在排任务 | 停不下来 | 走书里的收工仪式，逐件交接 + 固定完成语 |
| 一停工就内疚，总觉得“还不够拼” | 停不下来 | 先说明休息为何有价值，再交接未完成事项；不评价自律 |
| 周末看了一眼工作群，整个人被搅乱 | 停不下来（边界失守） | 先写收工后零工作消息规则：免打扰、手机位置、紧急例外 |
| 白天会议和消息塞满，只能晚上十点后补正事 | 没整块时间 | 先抢回明天一个具体时段：起止、关什么、推什么会、只做哪件、打勾标准 |
| 自由职业/远程办公，没有硬性下班点 | 两类都可能 | 先用 `deepwork-shallow-shutdown` 定固定下班点，再走本仪式 |
| 持续很累、睡不着、什么都提不起劲 | 🛑 STOP | 停止时间管理，先转专业支持，不做诊断 |

## E：执行步骤

**先复述再出手**：开头用用户的原话复述具体细节——几点下班、卡在哪一步、被哪些会/群切碎、焦虑到几点、是否做梦都在排任务。复述不准就先不派方案。正文输出控制在 800 字内，不暴露内部术语；空白表与来源地图见 [references/deepwork-shutdown-ritual.md](references/deepwork-shutdown-ritual.md)。

1. **复述处境、安全核查与两类分流**　输入：用户原话中的下班时间、未完成事项、晚间模式、白天碎片来源 → 输出：2–3 句复述＋主分支判定（“停不下来” vs “没整块时间” vs 混合）。
   - 🔴 **CHECKPOINT 1（细节不足或安全信号）**：复述必须带用户具体细节且主分支明确；细节不足只问 1 个分流问题：“下班后最疼的是脑子停不下来，还是白天没整块时间只能熬夜补？”
   - 🛑 **STOP（临床／耗竭信号）**：出现持续耗竭、失眠、长期低落或自伤念头 → 立即停止时间管理，先陪伴并指向专业资源（心理援助热线 12356；紧急情况拨 120/110），不做诊断。
2. **停不下来分支：走书里的五步收工仪式**　输入：未完成事项、收件箱、日历、明日安排 → 输出：`closure_action`（五步时间/地点/动作）、`completion_phrase`（固定完成语）与 `downtime_reasons`（参照 R1–R5、R8、R9，填入 [references/deepwork-shutdown-ritual.md](references/deepwork-shutdown-ritual.md)）。
   - 按五步固定算法走（R2）：最后看一眼收件箱 → 转入正式任务清单 → 扫所有清单与未来几天日历 → 排明日 1–3 件粗计划 → 说出固定完成语（R3、R4）。
   - 🔴 **CHECKPOINT 2（缺步骤或以为要清空清单）**：必须给出完整五步与固定完成语，不得用“说句下班了”替代；若用户说“清单做不完、走仪式没意义”，按 R1 回应：仪式不要求做完，只要求每件有计划或有去处。
3. **钉住收工后的零闯入边界**　输入：步骤 2 的仪式、工作消息渠道与晚间模式 → 输出：`no_incursion_rule`（免打扰渠道清单、手机放置点、冲动替代动作与紧急例外，参照 R6、R7、R11）。
   - 真紧急 → 先延长工作日处理完，再从头走一遍仪式（R7）；常态性夜间侵入且老板要求随时在线 → 标注为岗位约束，转 `deepwork-shallow-shutdown` 或 `deepwork-why-valuable`。
4. **没整块时间分支：抢回明天一段具体时段**　输入：明日日历、会议、消息与最重要的一件事 → 输出：具体时段卡片（起止、免打扰入口、推/并哪场会、只做哪一件、可打勾完成标准与消息批处理时段）。
   - 🔴 **CHECKPOINT 3（时段空泛或两类混揉）**：必须写出明确起止、关/推什么、只做哪一件和打勾标准；只写“找一段不被打扰的时间”即退回重写。两类问题并存时先给主诉、再单列另一类，不揉成一套。
5. **接上固定下班点并设两周复盘**　输入：步骤 2–4 方案、`work_end_time` 与执行记录 → 输出：`weekly_review_prompt`（3 个追踪数：收工后碰工作消息次数、夜间反刍 0–10、整块时间是否打勾）＋第 7 天/第 14 天复盘日（参照 R10，记入 [references/deepwork-shutdown-ritual.md](references/deepwork-shutdown-ritual.md)）。
   - 头两天无效不放弃，书里明确需一两周大脑才信任仪式（R10）；两周后边界守住但失眠/焦虑持续 → 🛑 STOP，转专业支持。
6. **收口与相邻问题分流**　输入：步骤 1–5 产出 → 输出：今天/明天各一个具体动作＋剩余问题路由（浅层封顶走 `deepwork-shallow-shutdown`、练专注走 `deepwork-embrace-boredom`、排程走 `deepwork-depth-philosophy`、工具取舍走 `deepwork-craftsman-tools`）。

**书里的收工仪式（可直接照做）**：

```text
1. 收件箱最后一眼：确认没有今天必须马上回的 → 关掉邮箱。
2. 清空脑袋：把新任务和随手记全部转入一份正式任务清单。
3. 快速扫过所有清单的每一项 + 未来 3 天日历：看有没有漏掉的急事、截止日期、约会。
4. 写明日粗计划：只定 1–3 件优先事项和顺序，不排分钟级细节。
5. 说固定完成语：“Shutdown complete”（或固定中文“收工”）。同一句，说完就停。
```

**“没整块时间”分支模板（直接照填）**：

```text
[周X] [HH:MM–HH:MM]｜免打扰：[企业微信/钉钉/Slack＋日历忙碌]｜推/并：[会议名]
只做：[一件具体事]｜打勾标准：[到点前交付什么、给谁]｜消息集中处理：[11:00–11:30]、[16:30–17:00]
```

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 只喊“下班了”不交接 | 人到家了，脑子还在批量播放未完成事项 | 回到五步仪式（R1–R5）：收任务→扫清单日历→写明日粗计划→固定完成语 |
| 清单做不完就放弃 | “反正永远做不完，走形式没意义” | 按 R1 说明只要求每件有计划或有去处；全部收进清单，只给明日 1–3 件写下一步 |
| 省掉完成语或收工后偷看 | 嫌完成语傻就省掉，或“只看一眼工作群” | 补回固定完成语（R3、R4）与免打扰边界（R6）；真紧急先延长工作日再重新收工（R7） |
| 用仪式合理化熬夜或两类混揉 | 白天没整块时间却只讲完成语，或拿熬夜当“延长工作日” | 回步骤 1 重判主诉；没整块时间走步骤 4 抢回具体时段，仪式只放真正下班点 |
| 仪式越做越重或两天就弃 | 超过 15 分钟变焦虑源，或头两晚没效就停 | 缩成 10 分钟版；按 R10 跑满 14 天再看 3 个追踪数 |
| 持续耗竭／失眠／低落 | 长期疲惫、睡不着、提不起劲、自伤念头 | 🛑 停止时间管理，先确认安全，指向 12356（紧急 120/110），不做诊断 |

**如果 X 失败 → Y**：
- 如果用户未提供下班点、未完成事项或白天碎片来源 → 停在步骤 1 只问 1 个分流问题，不硬套模板。
- 如果用户核心诉求是浅层工作封顶、选排程、练专注或休闲刷手机 → 分别转 `deepwork-shallow-shutdown`、`deepwork-depth-philosophy`、`deepwork-embrace-boredom` 或 `deepwork-quality-leisure`。
- 如果仪式步骤或边界口径与原书（R1–R11）不符 → 回到 `sources/deep-work.txt` 与 [references/deepwork-shutdown-ritual.md](references/deepwork-shutdown-ritual.md) 核对，明确标注“没整块时间”分支为补充操作。
- 如果岗位结构上零自主权且常态夜间必须在线 → 如实指出岗位约束，转 `deepwork-shallow-shutdown` 或 `deepwork-why-valuable`，不硬说仪式能解决。
- 如果出现持续耗竭、失眠、长期低落或自伤念头 → 🛑 停止收工设计，只做陪伴与提醒，指向专业资源（12356；紧急 120/110）。

**边界规则**：

1. 不评价自律、工作狂或懒；本 skill 只调“收工那一刻”的动作与边界。
2. 不把仪式当逃避职责的借口：需要更多时间就延长工作日，但一旦收工就彻底放开（R7）。
3. 不发明“疗效”：仪式通常要一两周才稳（R10）；不承诺第一晚就关掉思绪。
4. 固定下班点、浅层封顶属于 `deepwork-shallow-shutdown`；需要时先定下班点，再回来走仪式。

**自查清单**：
- [ ] 已分清“下班停不下来”与“白天没整块时间”哪一个是主诉
- [ ] 停不下来分支包含完整五步交接与固定一句完成语
- [ ] 收工后免打扰渠道、手机位置与真紧急例外已写清
- [ ] 没整块时间分支包含明确起止、免打扰入口、唯一任务与打勾标准
- [ ] 已设 7 天/14 天复盘与 3 个追踪数，且无临床危险信号

## 📖 练习手册

1. **7 天固定收工实验**：连续 7 天在同一时间、同一地点走完整五步 + 同一句完成语。每天只记 3 个数：收工后看工作消息次数、夜间反刍 0–10、明日 1–3 件事是否写下。第 14 天再判断是否有效，不在第 2 天放弃。
2. **10 分钟交接演练**：今天收工前用 10 分钟：把所有未完成事项倒进一份清单；只给明天最重要的 3 件各写一个下一步；其余只登记；说完成语。目标不是做完，是“每件都有安置”。
3. **一次“边界替代”**：今晚想查工作消息时，先在一张纸上写“我在担心什么、明天几点处理”，把它放进明日清单，至少等 10 分钟再决定。记录冲动强度 0–10；不把“忍住”当意志比赛，只练替代动作。
4. **抢回一个 45–90 分钟块**：选明天或后天最可动的一档，按模板写清起止、免打扰、推/并哪场会、只做哪件、打勾标准。到点后记两件事：有没有开始？完成标准打勾了吗？

## 🚫 反例黑名单（不要做的事）

1. **“到家就别想了，放松点”**：没有交接未完成事项，Zeigarnik 效应（R5）会继续占住注意力；必须走五步仪式收进清单并写明日粗计划。
2. **收工后“只看一眼”工作消息**：最小闯入也会生成自我强化的分心（R6）；真紧急先延长工作日处理完再重新收工（R7）。
3. **嫌完成语太傻就省掉**：丢掉给大脑“可以放开工作”的完成线索（R3、R4）；选一句固定完成语每天认真说。
4. **以为“清单做不完，仪式没意义”**：R1 明说不要求清空，只要求每件有计划或有去处。
5. **把“白天没整块时间”揉进收工仪式或拿熬夜当延长工作日**：两类机制不同，必须先分流；白天抢回具体时段，仪式只放真正下班点。
6. **用“自律／工作狂／懒”评价自己或他人**：把机制问题道德化只会加重羞耻，应只查清单、边界、时段与完成语哪步缺失。
7. **第一晚没效就放弃，或承诺立刻治好反刍**：书里明确需一两周形成信任（R10）；先跑满 14 天再按 3 个追踪数调整。

## 灰色地带

- **自由职业/远程办公，没有硬性下班点**：先用 `deepwork-shallow-shutdown` 的 fixed-schedule productivity 钉一个下班点，再走本仪式；没有“到点”这个动作无从启动。
- **管理者/值班/随时待命**：允许预先把“真紧急”的时段、渠道和响应标准写清楚；在该时段内处理完，再重新走收工仪式。例外若变成每晚常态，属于岗位/人手问题，不归因于仪式不灵。
- **两类问题同时存在**：以用户说出的主诉为先。比如“下班关不掉”为主 → 先走仪式与边界；再单列一条“明天抢回一个 45–90 分钟块”。两套动作分开，不互相替代。
- **白天实在挤不出整块时间，且没有会议自主权**：先争取最早固定安排前的 30–45 分钟或协商一段无会窗；若岗位结构上零自主权，如实指出“这个岗位可能不支持深度工作”，把去留决定交还用户，转 `deepwork-why-valuable` 做任务层面检查。
- **在治疗中或处于耗竭恢复期**：优先休息与遵医嘱；本 skill 只作恢复后重建节奏的参考，不拿仪式替代治疗。
- **周末看一眼工作群就毁掉心情**：这属于收工后的硬边界问题，先写免打扰、手机位置、紧急例外；不要只做“深呼吸/转移注意力”。
