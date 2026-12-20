---
name: deepwork-collaboration
description: 协作式深度工作——拆开“碰灵感”和“深挖”，判断何时该找人并排深推。当用户说“深度工作是不是必须一个人躲起来”“两个人一起推反而更快”“开放办公室能不能用”“想找人啃难题又怕只是聊天”时使用。用 hub-and-spoke 布局与白板效应，产出周课表与白板试跑；不是排程选择、浅层减负或减少同事打断。
input_schema:
  required: [problem_type, collaboration_goal, environment]
  optional: [partner_profile, sync_mode, current_layout]
output_schema:
  primary: {hub_spoke_layout, whiteboard_fit, collaboration_form}
  secondary: [solo_quota, overload_signal, environment_fallback]
---

# 协作式深度工作：hub 管碰灵感，spoke 管深挖

**来源**：《Deep Work》Rule #1 Work Deeply · Don't Work Alone ｜ 证据等级：firsthand。R 节 12 条英文句均逐字取自 `sources/deep-work.txt`；操作阈值标“（补充）”，可按实际改动。

**输出形状**：定性一件事的 hub/spoke 需求 → 画出分开的周课表 → 判定白板效应是否成立 → 排一轮来回深推 → 守住独处配额 → 7 天试跑后保留或回滚。

**配套工作单**：[references/deepwork-collaboration.md](references/deepwork-collaboration.md)（来源地图、周课表与白板回合记录表）。

## 触发条件

**应该触发**：
- “深度工作是不是就得一个人躲起来做？我总觉得和别人一起就不算。”
- “我和同事两个人一起推一个难题，反而比我一个人快，这是为什么？”
- “开放办公室到底能不能用？团队想要头脑碰撞，也想要整块专注时间。”
- “我想找人一起啃这个难题，但怕最后只是聊天。”
- “我们天天在开放工位并排做事，一问一答很热闹，可两人各自的方案越写越慢。”

**不应触发**：
- 问该选禁欲／双峰／节奏／新闻记者哪种排程 → `deepwork-depth-philosophy`
- 核心是浅层事务太多、下班关不掉 → `deepwork-shallow-shutdown`
- 只想减少被同事频繁打断、定通讯纪律 → 先走 `deepwork-shallow-shutdown`，不做白板设计
- 只是想把已有的深度时段养成习惯 → `deepwork-execute-4dx`
- 问题是“一专注就摸手机”，不是协作安排 → `deepwork-embrace-boredom`

## R：原文锚点

1. “For some types of problems, working with someone else at the proverbial shared whiteboard can push you deeper than if you were working alone.” — Rule #1 Work Deeply · Don't Work Alone
   中译：对某些类型的问题，和另一个人站在俗称的共享白板前一起做，能把你推得比独自工作时更深。
2. “The presence of the other party waiting for your next insight —be it someone physically in the same room or collaborating with you virtually—can short-circuit the natural instinct to avoid depth.” — Rule #1 Work Deeply · Don't Work Alone
   中译：对方在等你下一个洞察——无论是同处一室还是线上协作——都能短路你回避深度的本能。
3. “The success of Building 20 and Bell Labs indicates that isolation is not required for productive deep work.” — Rule #1 Work Deeply · Don't Work Alone
   中译：Building 20 和 Bell Labs 的成功说明，高产出深度工作并不以隔离为必要条件。
4. “Indeed, their example indicates that for many types of work—especially when pursuing innovation—collaborative deep work can yield better results.” — Rule #1 Work Deeply · Don't Work Alone
   中译：它们说明，许多类型的工作——尤其追求创新时——协作式深度工作能带来更好的结果。
5. “This combination of soundproofed offices connected to large common areas yields a hub-and-spoke architecture of innovation in which both serendipitous encounter and isolated deep thinking are supported.” — Rule #1 Work Deeply · Don't Work Alone
   中译：隔音办公室连上大型公共区，形成 hub-and-spoke 的创新架构：偶遇与独处深想同时得到支持。
6. “Expose yourself to ideas in hubs on a regular basis, but maintain a spoke in which to work deeply on what you encounter.” — Rule #1 Work Deeply · Don't Work Alone
   中译：定期到 hub 里接触想法，但保留一个 spoke，用来深挖你碰到的东西。
7. “Separate your pursuit of serendipitous encounters from your efforts to think deeply and build on these inspirations.” — Rule #1 Work Deeply · Don't Work Alone
   中译：把“寻找偶遇”和“深入思考并发展这些灵感”分开来做。
8. “This division of efforts, however, is not the full story, as even when one returns to a spoke, solo work is still not necessarily the best strategy.” — Rule #1 Work Deeply · Don't Work Alone
   中译：但只分工还不够：即使回到 spoke，独自工作也不一定是最优策略。
9. “By working side by side with someone on a problem, you can push each other toward deeper levels of depth, and therefore toward the generation of more and more valuable output as compared to working alone.” — Rule #1 Work Deeply · Don't Work Alone
   中译：并肩处理同一个问题，你们能互相把对方推向更深的层次，产出比独自工作更多、更有价值。
10. “When it comes to deep work, in other words, consider the use of collaboration when appropriate, as it can push your results to a new level.” — Rule #1 Work Deeply · Don't Work Alone
    中译：也就是说，合适时就用协作；它能把结果推到一个新水平。
11. “At the same time, don’t lionize this quest for interaction and positive randomness to the point where it crowds out the unbroken concentration ultimately required to wring something useful out of the swirl of ideas all around us.” — Rule #1 Work Deeply · Don't Work Alone
    中译：同时，别把“互动和正向随机”捧到挤掉不间断专注的程度——最终要从满屋想法里拧出有用东西，靠的正是那种专注。
12. “You should try to optimize each effort separately, as opposed to mixing them together into a sludge that impedes both goals.” — Rule #1 Work Deeply · Don't Work Alone
    中译：两类努力应分别优化，而不是搅成一锅粥，同时拖累两个目标。

## I：核心解释

1. **独处不是深度的必要条件，协作也不是默认答案。** 书里先拆掉“深度＝闭关”：Bell Labs 与 Building 20 都同时支持偶遇和独处（R3）；对追求创新的许多工作，协作式深度工作甚至更好（R4）。但“可以协作”不等于“随时协作”，它要看问题类型（R1）。
2. **hub 与 spoke 是两套动作，不能混着做。** hub 负责定期接触想法，spoke 负责关门深挖；两者要分开优化，而不是把聊天和干活塞进同一段时空（R5–R7、R12）。开放式布局错在把 hub 当成工作区；正确的结构是隔音办公室＋公共通道（R5），或同一空间里明确分时。
3. **白板效应的机制是“有人在等你的下一个洞察”。** 对方在场会逼你交出下一步，而不是舒服地停在已知处（R1、R2）。形式可以是同屋，也可以线上；关键是来回：一个人把对方的最新洞察变成实验或方案，另一个人再把结果纳入下一轮（R8、R9）。
4. **白板效应有门槛，会议不算。** 它要求两人同时深投入、围绕同一个可交付物来回推进（R1、R9）。松散的多方会议、各说各话的“头脑风暴”属于 hub；只有泛泛反馈、不逼出下一步的搭档不满足条件（R10）。
5. **配比的目标是保住 unbroken concentration。** 书里明确警告：别让互动和正向随机挤掉最终必需的整段专注（R11）。所以先锁独处配额，再放协作；白板回合结束后必须回到可独自推进的产物，否则协作会变成新的打扰。

## A1：来源应用 — 书里的三个范本

1. **Bell Labs（Murray Hill）**：Mervin Kelly 拒绝“各部门各一栋楼”，用超长走廊把不同部门连起来，走廊尽头的食堂像磁铁吸铁屑一样让人相遇；战后几十年产出激光、太阳能电池、通信卫星、光纤等。它说明**hub 只负责相遇**，不是办公室本身有魔力（§ Don't Work Alone）。
2. **Building 20（MIT）与 Stata Center**：战时木结构楼便宜、可改，把核科学、语言学、电子学、钢琴修理铺挤在一起，带来大量偶遇与创新；后来 Frank Gehry 设计的 Stata 里，教授们坚持在门框加隔音垫，明确拒绝开放式工作区。这是“共享通道 ＋ 关得上的门”的双重证据（§ Don't Work Alone）。
3. **晶体管（Brattain 与 Bardeen）**：1947 年一个月里，实验家 Brattain 与理论家 Bardeen 在一间小实验室并肩工作：一个拼命把对方的新理论做成实验，另一个拼命用新实验结果扩展理论。这是白板效应的原型——**来回、具体、互相逼出下一步**（§ Don't Work Alone）。
4. **可直接照抄的两条准则**：① 先把“碰灵感”与“深挖”分开（R7、R12）；② 回到 spoke 后，若问题适合来回深推，就用白板效应（R10）。

## A2：典型触发场景

- 要做一份很难的系统方案或研究，团队又希望你多参加讨论，你在“全锁独处”和“多开会”之间摇摆。
- 团队在开放式办公与独立空间之间改布局，想知道怎样既不压抑灵感又不毁掉专注。
- 和同事结对攻关两周，产出比各自单干好，但你不确定这算不算深度工作、是否该继续。
- 两人远程结对：共享文档开了很久，却总在同步、聊天、等回复，没形成来回深推。
- 一个人卡在难题上一个月，想找搭档，又怕对方只会问进度、给泛泛意见。
- 公司把“多协作”写进文化，结果日程全是讨论，没人有整块时间把结论做成东西。

## E：执行步骤

🛑 **STOP — 先分流**：如果核心问题是选排程、浅层过载或专注训练，不进入本流程，按触发条件转对应 skill。出现持续焦虑、失眠、人际压迫或自伤念头，停止协作设计，仅做安全兜底（心理援助热线 12356；紧急情况拨 120/110）。

**输入 → 输出表**

| 步骤 | 输入 | 可验收输出 |
|---|---|---|
| 1 定性 | 一个具体难题、本轮截止时间 | 一句 hub/spoke 需求判断 + 一个可验收交付物 |
| 2 周布局 | 现有日历、可用空间与门禁条件 | 填好的 7 天 hub/spoke 周课表 |
| 3 白板适配 | 问题、候选搭档 | 适合／不适合判定 + 3 个逼问式问题 |
| 4 来回节奏 | 适配的问题与搭档 | 一份 90 分钟白板回合脚本与回合记录表 |
| 5 独处配额 | 第 2 步课表 | 至少 2 个 90 分钟不间断 spoke 块（补充门槛） |
| 6 7 天试跑 | 以上全部产出 | 试跑日志 + 保留／调整／回滚结论 |

1. **判定 hub 需求与 spoke 需求**　输入：一个具体难题、本轮截止时间 → 输出：一句 hub/spoke 需求判断＋一个可验收交付物（先填入 [references/deepwork-collaboration.md](references/deepwork-collaboration.md) B 表）。

让对方填完这句话，不能留空：
> “我要解决的具体问题是 ____；本轮（__ 周内）的验收交付物是 ____；需要外部灵感／反馈的部分是 ____；必须由我独自深挖的部分是 ____。”

- 偏创新、需要跨领域灵感 → hub 权重高；偏把已有方向推到极限 → spoke 权重高。
- 🔴 **CHECKPOINT 1 — 交付物缺失或题目错配**：说不清 1–2 周内可验收的交付物 → 先停下写交付物，不进入步骤2；核心其实是“选哪种排程方式” → 转 `deepwork-depth-philosophy`，停止本流程；用户坚信“深度＝必须独处” → 先用 R3、R4、R8 纠偏，再继续。

2. **画一张把 hub 与 spoke 分开的 7 天课表**　输入：现有日历、可用空间与门禁条件 → 输出：一张填满的 7 天 hub/spoke 周课表（参照 R5–R7、R12，写入 [references/deepwork-collaboration.md](references/deepwork-collaboration.md) C 表）。

照抄下表并填实际时间。默认门槛（补充）：hub 每周 1–3 次、每次 30–60 分钟；spoke 每周至少 2 个 90 分钟块，排在最前，不排会、不开通知。

| 日期 | 时段 | 模式（hub／spoke／白板） | 地点与“门” | 参与者 | 开始动作 | 结束动作 |
|---|---|---|---|---|---|---|
| 周一 | 09:00–10:30 | spoke | 会议室 A，门牌“勿扰”，手机放柜 | 仅自己 | 写本轮唯一问题 | 写下下一步 |
| 周一 | 15:00–16:00 | hub | 公共区／共享走廊 | 任何路过的人 | 带问题去问 3 个人 | 只记线索 |
| 周三 | 10:00–11:30 | spoke | 图书馆／降噪耳机＋状态牌 | 仅自己 | 从线索里选 1 个 | 产出草稿 |
| 周三 | 14:00–15:30 | 白板 | 小房间／线上共享白板 | 固定 1 位搭档 | 交一版半成品 | 约定下次交付 |
| 周五 | 15:00–16:00 | hub | 公共区／同行交流 | 团队或同行 | 汇总本周新线索 | 选入下一轮 |
| 周六 | 09:00–10:30 | spoke | 家里关门／咖啡馆角落 | 仅自己 | 处理周一留下的问题 | 写周复盘 |

- 🔴 **CHECKPOINT 2 — hub 与 spoke 混在同一段时空**：同一时间／同一开放区既聊又深挖 → 立刻拆开：给 hub 单独时段，给 spoke 一道能关上的门（房间、耳机＋状态牌、离线时段均可）；用户环境无法改造 → 不要求装修，改走“时间上的 spoke”（固定 90 分钟、拉群免打扰、延后回消息）。
- **如果**课表排不出至少 2 个 90 分钟 spoke 块 → **则**先删 1 个 hub 或改成异步，再排一遍；连续两轮仍排不出 → 判定为排程／浅层问题，转 `deepwork-depth-philosophy` 或 `deepwork-shallow-shutdown`。

3. **判定是否值得用白板效应**　输入：问题、候选搭档 → 输出：适合／不适合判定＋三个逼问问题（参照 R1、R2、R9、R10，填入 [references/deepwork-collaboration.md](references/deepwork-collaboration.md) D1 表）。

逐项打勾，三项全过才进入步骤4（补充门槛）：
- [ ] 问题的下一步取决于对方的最新结果或反馈（实验、设计、论证、方案都行）。
- [ ] 对方能在 **10 分钟内**提出一个关于“下一步做什么”的具体问题，而不是只说“挺好／再改改”。
- [ ] 对方愿意在本次回合交付一句可验证的结论、一版文本或一个实验设计。

把这三句写在纸上，作为对方的问题清单：
1. “你从我这版拿到了什么新事实或新约束？”
2. “下一步你要用什么实验／论证回答它？”
3. “如果结果相反，你的方案怎么改？”

- 🔴 **CHECKPOINT 3 — 会议、闲聊或泛泛反馈冒充白板**：一屋子人各说各话、没有共享交付物 → 归为 hub，不按白板计时；搭档给不出具体下一步 → 不进入步骤4，改回独处或换人。**如果**对方只想听进度、不愿交自己的东西 → **则**停止配对，别把“陪同办公”当白板效应。
- **如果**这是线上协作 → **则**照样按以上三项验证；书里明确把线上协作算进白板效应（R2），只是必须实时来回、共享同一块白板或文档。

4. **排一轮 90 分钟白板回合**　输入：适配的问题与搭档 → 输出：回合脚本＋填好的回合记录（参照 R2、R8、R9，记入 [references/deepwork-collaboration.md](references/deepwork-collaboration.md) D2 表）。

脚本（补充；可按 60–120 分钟缩放，但四段不能省）：
- 0–5 分钟：两人写下**本轮唯一问题**和结束时各交什么。
- 5–30 分钟：A 静默深做，产出半成品；B 同时想自己的版本或准备追问。
- 30–35 分钟：A 交半成品，B 只问“新事实／新约束是什么”。
- 35–60 分钟：B 基于 A 的产物深做，A 旁观并准备下一问。
- 60–85 分钟：角色互换再来一轮；每人必须写下对方逼出的**一个新洞察或下一步**。
- 85–90 分钟：各自写下“下一次见面前我独自要交的产物”。

回合记录表：

| 回合 | 谁主做 | 带进来的对方成果 | 本次交付物 | 对方逼出的下一步 | 下一轮问题 |
|---|---|---|---|---|---|
| 1 | A／B |  |  |  |  |
| 2 | A／B |  |  |  |  |

- 🔴 **CHECKPOINT 4 — 连续两轮没有新洞察／新下一步**：停止本轮，不延长、不靠加时凑深度；回落独处或换问题。**如果**双方都在重复自己的旧观点 → **则**把“下一步问题”收窄成一个是非题或 30 分钟可验证的小实验，再试一轮；仍无进展 → 判定不适配白板，转步骤6 的回滚分支。
- **如果**远程连接导致听不清、等消息 → **则**改为同一共享文档内 25 分钟静默＋5 分钟交接的轮流制；仍不成立 → 回独处。

5. **先锁独处配额，再放协作**　输入：第 2 步课表 → 输出：至少 2 个 90 分钟不间断 spoke 块已进日历（补充门槛，守住 R11）。

- 先在日历上锁 spoke 块，再安排 hub 与白板；不要反过来用会议填满后“找时间”。例：周一、周三、周六上午各 90 分钟；白板只放在周三下午；hub 每周最多 1–3 次。
- 写一句“协作触发不变量”：`如果本周任一个 90 分钟 spoke 块被会议占用 → 先移走该会议或改约，不用下一个空档临时补。`

- 🔴 **CHECKPOINT 5 — 独处被协作挤没**：出现“这周都排满了讨论、没有任何 uninterrupted 块” → 回到 R11：先恢复 spoke，再谈白板；**如果**用户不愿减少任何 hub → **则**明确告知这不是时间不足，而是配比选择，请其在“少一点偶遇”与“少一点深度”之间选一个，不能两头都要。

6. **7 天试跑，按数据保留／调整／回滚**　输入：以上全部产出 → 输出：试跑日志＋保留／调整／回滚三选一结论（记入 [references/deepwork-collaboration.md](references/deepwork-collaboration.md) E 表）。

每天只记 5 格（补充）：

| 日期 | hub 分钟 | spoke 不间断分钟 | 白板回合数 | 新洞察／可验证下一步数 | 被打断次数 |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

7 天后的判定（补充门槛）：
- **保留**：完成 ≥2 个 90 分钟 spoke 块，白板回合累计 ≥2 轮且每轮至少产出 1 个新洞察或下一步。
- **调整**：spoke 达标但白板无产出 → 换搭档或换问题；白板有产出但 spoke 未达标 → 先砍 hub；两者都未达标 → 回到步骤1 重写交付物，不继续加码。
- **回滚**：连续 2 次白板无新洞察，或协作已挤掉全部 spoke → 停白板与新增 hub，回到独自深挖，7 天后再评估。

- 🔴 **CHECKPOINT 6 — 试跑失灵**：按上表结论执行；**如果** 7 天后仍说不清“该保留哪种协作” → **则**把范围缩到“1 个交付物＋1 位搭档＋1 个 90 分钟块”重跑 7 天，不同时试多种形式。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把深度理解为必须独处 | 拒绝一切协作，错失适配问题上的白板效应 | 用 R3、R4、R8 纠偏；先试一次 90 分钟白板，再决定是否继续。若试后协作只增打扰 → 回到独处，保留 spoke。 |
| hub 与 spoke 混用 | 同一开放区既聊又干，两头落空 | 先分时／分地，再分人；若没有能关上的门 → 改时间上的 spoke；仍被打断 → 减少 hub，转 `deepwork-shallow-shutdown` 处理通讯纪律。 |
| 会议冒充白板 | 多人各说各话、没有共享交付物 | 归为 hub，不按白板效应计时；要保留就收窄到 1 个问题、2 个人、1 份交付物。仍无来回 → 停止该形式。 |
| 搭档只给泛泛反馈 | 10 分钟内提不出具体下一步 | 不进入白板回合；改回独处或换人。若换两人仍如此 → 先检查问题是否真需要协作。 |
| 协作过载 | 日程全是讨论，spoke 块为 0 | 先恢复第一个 90 分钟 spoke 块，再把 hub 压到每周 1 次；连续 7 天仍为 0 → 回滚全部新增协作，转排程问题。 |
| 独处过久、没有新线索 | 连续两周只在同一思路打转 | 加 1 次 hub 或 1 轮白板；没有搭档 → 去讲座、同行交流或读一篇跨领域材料，只记 3 条新线索。 |
| 工作必须秒回 | 无法离线，hub 变成全天在线 | 不要求断网：采用更密的上网块并保护块间离线（见 `deepwork-embrace-boredom`）；把“秒回”降为固定检查时段，若岗位不允许 → 只做白板与独处配额，不安排整段离线。 |
| 开放工位无处可去 | 每 90 分钟被打断 ≥3 次 | 先用会议室、图书馆、耳机＋状态牌；仍不行 → 把关键深挖移到上班前／下班后并缩短块；若长期无任何可控时段 → 诚实判定为环境问题，不把失败归因于个人。 |
| 人际压迫或心理危机 | 被排斥、持续焦虑、失眠、自伤念头 | 🛑 停止一切协作设计，先做安全兜底，指向专业资源（心理援助热线 12356；紧急情况拨 120/110）。 |

**如果 X 失败 → Y**：
- 如果缺具体交付物或截止时间 → 停在步骤 1 先写出 1–2 周内可验收交付物，不排周课表与白板回合。
- 如果问题本质是排程选择、浅层过载或专注时长不足 → 立即分流到 `deepwork-depth-philosophy`、`deepwork-shallow-shutdown` 或 `deepwork-embrace-boredom`，不硬套白板设计。
- 如果协作安排与原文（R1–R12）冲突或找不到对应依据 → 回到 `sources/deep-work.txt` 与 [references/deepwork-collaboration.md](references/deepwork-collaboration.md) 核对，不把“补充门槛”写成原书原话。
- 如果连续 2 轮白板无新洞察或 spoke 配额归零 → 立即回滚新增协作，先恢复至少 2 个 90 分钟 spoke 块（R11）。
- 如果出现持续焦虑、失眠、人际压迫或自伤念头 → 🛑 停止协作设计，只做提醒与陪伴，指向心理援助热线 12356（紧急情况拨 120/110）。

**边界规则**：
1. 不把“协作式深度”当社交借口；白板效应必须产出下一步（R1、R2）。
2. 不劝人全天开放；没有门就没有 spoke（R5）。
3. 不要求所有人都协作；独处与协作按问题配比（R1、R10）。
4. 不把线上等同于不行；线上同样可做，但必须实时来回（R2）。
5. 不改造用户无法控制的办公室；先做时间与工具上的 fallback。

**验收清单**（全部打勾才进入执行）：
- [ ] 能说出具体交付物，以及 hub／spoke 各自要解决什么
- [ ] 课表里 hub、spoke、白板是不同的时间块
- [ ] spoke 块已进日历，至少 2 个 90 分钟（补充门槛）
- [ ] 白板搭档通过了三项适配检查
- [ ] 已准备回合记录表与 7 天日志
- [ ] 已写明“什么情况停止白板／砍 hub”
- [ ] 没有把“多开会”当成白板效应

任一项未打勾 → 回到对应步骤，不进入试跑。

## 📖 练习手册

本周做一次成对实验（各至少 90 分钟）：① **白板回合**：按步骤4 的脚本找一个搭档深推一个具体问题，结束时各自写出“对方逼出了我哪个下一步”；② **关门深挖**：关掉 hub，用同样 90 分钟独自处理上一轮的产物。第二天对照两段记录：哪类问题在哪个模式里推进更快？把结论写进 [references/deepwork-collaboration.md](references/deepwork-collaboration.md) 的周课表下方。

## 🚫 反例黑名单（不要做的事）

1. **把“深度工作”等同于“永远独处”** → 书里明确说隔离不是高产出深度的必要条件（R3、R4）。
2. **用开放办公“兼顾”协作与专注** → 书里要求把两类努力分开优化（R7、R12）；混着做两个目标都受损。
3. **把一切会议／闲聊都算作白板效应** → 白板效应要两人同时深投入、彼此逼出下一步（R1、R2、R9）。
4. **推崇互动到挤掉整块独处** → 违反 R11；先锁 spoke，再排 hub。
5. **找个只会分散注意力的搭档硬凑** → 不产生“对方在等你交付”的压力就换人或回独处（R2）。
6. **因为“线上不算”而放弃远程协作** → 书里明确线上协作也是白板效应的一种（R2）。

## 灰色地带

- **用户真正的问题是排不进独处，而不是要不要协作** → 先转 `deepwork-depth-philosophy`；协作形式不能替代排程。
- **环境完全无法改变（大开放办公、没有空房间）** → 不要求改造建筑；用固定时段＋降噪＋状态牌＋延后回复制造时间上的 spoke，另排独立 hub 时段。
- **远程协作达不到面对面效果** → 先保证“两人同时深投入、实时来回、共享同一产物”；工具只服务于这个结构，达不到就回退异步交接，不硬撑。
- **团队强推“多协作”，但关键产出靠个人深度** → 先给关键少数人锁 spoke 配额，再安排 hub；如果管理者拒绝任何独处 → 把“无门可关”的代价写清楚（交付延误、返工），用数据谈，而不是硬扛。
- **问题需要跨部门政治协调，不是知识难题** → 白板效应不适用；属于组织协作／沟通问题，别用“深度工作”包装。
- **用户或同事出现持续焦虑、失眠、人际压迫** → 只做提醒与陪伴，不做诊断；指向 12356（紧急 120/110）。

**依据说明**：A1 的 Bell Labs／Building 20／Stata／晶体管细节来自 Rule #1 · Don't Work Alone；本页标注“（补充）”的门槛、表格、60/90 分钟脚本与 7 天判定是执行设计，不是书里原话。
