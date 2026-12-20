---
name: marriage-gridlock-dreams
description: 当用户说“同一件事吵了几年都没用”“一谈到生孩子/买房/和父母住/宗教/回老家就崩”“谁都不肯让，让步就像背叛自己”“我们已经懒得吵了，各过各的”，或想分辨是僵局还是可解决的问题时使用。按 Gottman 第六原则：识别僵局四特征 → 找出争论背后的梦想与核心价值 → 每人 15 分钟轮流讲、只听不驳 → 安抚 → 两圈法临时妥协（试约两个月）→ 三句具体感谢。不替代夫妻治疗或诊断；涉及家暴、虐待或即时危险先转当地紧急与专业支持；不把性别或群体统计套到个人。
input_schema:
  required: [user_message]
  optional: [context, gridlocked_topic, both_positions, duration, goals]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [is_gridlock, dream_a, dream_b, dream_catcher_questions, temporary_compromise, review_date, three_thanks, fallback_if_flooding, cautions]
---

# 走出僵局：看见争吵背后的梦，先理解，再共存

**来源**：*The Seven Principles for Making Marriage Work*（John Gottman & Nan Silver，rev. ed. 2015）；*Why Marriages Succeed or Fail*（John Gottman with Nan Silver，1994）｜**证据等级**：firsthand（R 节逐字回书核；I 节为原文综合）

**配套工作页**：[references/marriage-gridlock-dreams.md](references/marriage-gridlock-dreams.md)（来源地图、僵局自查表、梦想地图、梦想捕手问题、两圈法临时方案与两个月复盘表、安全核对单）

**定位**：处理“多年同一议题、双方越站越远、妥协像出卖自己”的永久性冲突。目标不是替谁“解决”或“赢”，而是让两人能不带伤害地谈、看见彼此的梦、做出可试的临时安排。

## 触发条件

**应该触发**（用户会怎么说话）：
- “要不要生孩子/生二胎，我们吵了三年，谁也说服不了谁。”
- “他/她想回老家发展，我想留在大城市；每次谈到就陷入死循环。”
- “一说到钱怎么花、和公婆住、宗教信仰、孩子上什么学校就翻脸，或者干脆不提。”
- “我们的分歧已经很多年没变过，每次都是同样的话，问题一点没动。”
- “我一让步就觉得自己在背叛自己/丢掉自我。”
- “我们已经不吵了，但各过各的，像室友；一碰那个话题就绕开。”
- “我怎么才能让TA理解，这件事对我到底意味着什么？”

**不应触发 / 路由**（看起来像但其实不是）：
- 具体、情境性、能谈出方案的问题（周三谁接孩子、周末家务、每月预算数目）→ `marriage-solvable-problems`。
- 一开口就是批评、轻蔑、防御、冷战 → 先 `marriage-four-horsemen`（僵局对话前至少要有基本尊重；若轻蔑成主模式，先处理）。
- 一谈就心跳加速、脑子空白，或冷战几天 → 先 `marriage-flooding-distance`（先能稳定对话，再谈梦想）。
- 只是“我不了解对方最近在想什么、朋友/压力/喜好” → `marriage-love-maps`。
- 长期一人拍板、听不进不同意见，但还没有到“核心价值对立” → 先 `marriage-accept-influence`。
- 日常小邀请总落空、越像室友 → `marriage-turn-toward-repair`。
- 用户要“直接告诉我该不该离/该不该生/帮我说服TA” → 不替用户决定，也不当说客；帮看清双方梦想与可行安排，决定权在用户。
- 对方以威胁、自伤、控制逼用户让步 → 🛑 安全出口（这不是“梦想对话”能处理的）。
- 出轨、成瘾、精神健康危机、性暴力 → 超出本 skill，转介专业评估与支持。
- 只借“婚姻/僵局”谈法律、影视、学术问题 → 不触发。

## R：原文锚点

1. "All couples have some irreconcilable differences. But when partners can’t find a way to accommodate these perpetual disagreements, the result is gridlock."（*The Seven Principles for Making Marriage Work*, Ch. 11 "Principle 6: Overcome Gridlock"）
2. "Compromise seems impossible because it would mean selling out—giving up something important and core to your beliefs, values, or sense of self."（*The Seven Principles for Making Marriage Work*, Ch. 11 "Principle 6: Overcome Gridlock"）
3. "Remember that you don’t have to solve the problem to get past gridlock. Neither of you has to “give in” or “lose.” The goal is to be able to acknowledge and discuss the issue without hurting each other."（*The Seven Principles for Making Marriage Work*, Ch. 11 "Principle 6: Overcome Gridlock"）
4. "To navigate your way out of gridlock, you have to first understand that no matter how seemingly insignificant the issue, gridlock is a sign that you each have dreams for your life that the other isn’t aware of, hasn’t acknowledged, or doesn’t respect."（*The Seven Principles for Making Marriage Work*, Ch. 11 "Principle 6: Overcome Gridlock"）
5. "By dreams I mean the hopes, aspirations, and wishes that are part of your identity and give purpose and meaning to your life."（*The Seven Principles for Making Marriage Work*, Ch. 11 "Principle 6: Overcome Gridlock"）
6. "Each person gets fifteen minutes as the speaker and fifteen minutes as the listener. Do not try to solve this problem."（*The Seven Principles for Making Marriage Work*, Ch. 11 "Principle 6: Overcome Gridlock"）
7. "Listener’s job: Suspend judgment. Don’t take your spouse’s dream personally even though it clashes with one of yours. Don’t spend your time thinking up rebuttals or ways to solve the problem."（*The Seven Principles for Making Marriage Work*, Ch. 11 "Principle 6: Overcome Gridlock"）
8. "There are three different levels of honoring your partner’s dreams—all of which are beneficial to your marriage."（*The Seven Principles for Making Marriage Work*, Ch. 11 "Principle 6: Overcome Gridlock"）
9. "Working together, and using the skills you learned in chapter 9, come up with a temporary compromise. Try it for about two months, and then review where you stand."（*The Seven Principles for Making Marriage Work*, Ch. 11 "Principle 6: Overcome Gridlock"）
10. "Have you and your spouse ever planned a big romantic getaway only to find that once alone together, you fall into the same argument you’ve had twenty times before?"（*Why Marriages Succeed or Fail*, Ch. 1 "What Makes Marriage Work?"）
11. "In a sense, conversations like Joe and Sheila’s are standoffs. They reach some understanding that they disagree but do not explore the precise emotional nature of their differences."（*Why Marriages Succeed or Fail*, Ch. 2 "Marriage Styles: The Good, The Bad, and the Volatile"）
12. "Softening Persuasion Attempts. If you sense you’re heading for gridlock, try backing off from taking a strong stand."（*Why Marriages Succeed or Fail*, Ch. 8 "Strengthening the Foundations"）

## I：核心解释

1. **僵局不是“谁太固执”，是两种“不可让步”撞在一起**。每对伴侣都有消除不了的差异；当双方找不到容纳这些永久性分歧的方式，结果就是僵局（R1）。僵局里，妥协听起来像“出卖自己”——要放弃对信念、价值或自我认同很重要的东西（R2）。所以用“各让一步”硬压，通常只会让双方更 entrenched。
2. **表面议题是冰山尖，底下是“梦”**。书里说，不管议题看起来多小（整洁、迟到、钱、宗教、要不要孩子、和父母住），僵局都说明双方各有一个对方不知道、没承认或没尊重的梦（R4）。这里的“梦”不是浪漫幻想，而是身份、意义、渴望与恐惧：想被尊重、想自由、想安全、想成为某种人、想忠于某段过去（R5）。
3. **目标不是解决，而是“解开”**：不需要谁给谁让步或认输，而是能承认并讨论这个议题而不互相伤害（R3）。把问题当成“过敏/老毛病”来管理——它可能一直在，但可以不主导婚姻。书里把这套对话叫 “Dreams Within Conflict”。
4. **先听，后说；听的时候不解决问题**。工作对话的第一步是各 15 分钟：说的人讲自己的立场、背后的故事与象征意义；听的人只负责理解、鼓励对方讲下去、不反驳、不急着想方案（R6、R7）。这是最难的一步，因为大多数人一听到不同意见，脑子里已经在准备“怎么驳倒/怎么解决”。
5. **尊重梦想有三档，不是每对都要走到最高档**：第一档，表示理解并对对方的梦好奇；第二档，主动支持/提供资源；第三档，参与对方的梦（R8）。很多夫妻停在第一档就已经能松动僵局。
6. **临时妥协 + 说谢谢**：先安抚（洪水就停 20 分钟以上），再用两圈法：内圈（不可让步的核心）尽量小，外圈（可灵活的部分）尽量大；拼一个临时方案，试约两个月再复盘（R9）。最后各说 3 句具体感谢，让对话在正面情绪里收尾。
7. **WM 的补充**：书里开篇就写“计划二人浪漫出游，结果一独处又陷入那场吵过二十遍的架”（R10）；回避型夫妻常停在“我们就是不同”的 standoff（R11），没有探索差异背后的情感本质；而一心想说服对方时，要主动“软化说服的架势”（R12）。
8. **边界**：僵局对话很耗情绪，不等于治疗。涉及暴力、控制、威胁、自伤，或一方以“梦想”为名要求另一方放弃工作/信仰/身体自主，先走安全与专业支持；不把性别角色或收入高低当作谁的梦想更该被满足的裁判。

## A1：来源应用 — 书上给的具体做法

- **僵局自查 4 条**（SP Ch. 11）：① 同一个争论反复发生、没有进展；② 双方都没法用幽默、共情或亲密来谈；③ 议题随着时间越来越极化；④ 妥协像“出卖”——要放弃对信念/价值/自我很重要的东西。另加书里 Ch. 8 的观察：僵局中双方会越来越把对方妖魔化、更听不进、更极端，最后情感疏离。中 2 条以上就按僵局处理。
- **“Dreams Within Conflict”四步**（SP Ch. 11）：
  1. **Explore the dreams**：各写自己的立场、背后的故事/来源/象征意义；轮流 15 分钟说、15 分钟听；听者不问“怎么解决”，只问“梦想捕手问题”。
  2. **Soothe**：留意心跳、情绪；若出现洪水，停至少 20 分钟，做平静活动；有修复信号就用上。
  3. **临时妥协（两圈法）**：内圈 = 不可让步的核心（尽量小），外圈 = 可灵活的部分（尽量大）；合起来拼一个临时方案，试约两个月再复盘。目标不是“解决”，是让问题不再那么痛。
  4. **Say “Thank you”**：各说 3 句具体的感谢。
- **梦想捕手问题**（SP Ch. 11）：What do you believe about this issue? / What are all the things you feel about this issue? / What does your position mean to you? / What is your ideal dream here? / Tell me the story of your dream. Does it relate to your history or childhood in some way? / What do you want? What do you need? If I could wave a magic wand and you’d have exactly what you needed, what would that look like?
- **三档尊重你的伴侣的梦**（SP Ch. 11）：第一档——表达理解、表示好奇、愿意多听；第二档——主动支持（提供时间、资源、学费、帮忙照看孩子等）；第三档——参与其中（一起去做、去喜欢）。先从不花钱、不承诺的第一档开始。
- **两圈法例子**（SP Ch. 11，Sally 与 Gus）：Sally 的梦是自由、松弛、亲近自然——核心是“必须有一个小木屋”，可灵活的是“小一点、晚几年”；Gus 的梦是财务安全——核心是“必须存够 3 万美元”，可灵活的是“晚一点存够、两人一起按比例存”。临时方案：三年后买小木屋；储蓄一半做首付、一半进股票基金；约两个月后复盘。
- **软化说服的架势**（WM Ch. 8）：发现自己又在“必须说服对方”时，先退一步：“也许这一点你是对的，我们能否找找中间地带？”
- **WM 提醒**（WM Ch. 2、Ch. 8）：很多分歧只是“两个人有不同需求、口味、兴趣”（书里举例：整洁 vs 自由、情绪外放 vs 理性克制、爱社交 vs 想独占伴侣）。承认差异、别把差异道德化，才谈得下去。
- **结束对话**：僵局往往一次谈不完；书里的 Jeff 与 Katherine 在实验室谈出第一步后，继续一起寻求咨询。一次只求“比昨天多理解一点”。

## A2：典型触发场景

1. **生育**：一方想要孩子/二胎，另一方不想或不确定；吵了多年，一提就冷战。
2. **居住/职业**：留大城市 vs 回老家；一方想创业/读博/换轨，另一方要稳定与安全感。
3. **钱与安全感**：一方想买房/享受当下，另一方要存钱/极简（书里 Sally & Gus 的小木屋）。
4. **宗教/信仰/育儿价值观**：是否给孩子受洗/上宗教学校、要不要无神论教育、过节按谁家的规矩。
5. **与原生家庭/姻亲的边界**：和父母同住、过节回谁家、资助亲戚、父母介入小家庭决策。
6. **生活方式/性格差异**：整洁 vs 随性、社交 vs 宅家、情绪表达多 vs 少（书里 Brandon & Ashley、Kyle & Nicole、Ava & Thomas 的例子）。
7. **已经“不吵了”但各过各的**：回避型僵局——不再争论，也不再亲密，像室友。
8. **“让步就是背叛”**：一谈到某个议题，用户就说“如果这次让了，我就不是我了/我就愧对我家人”。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 复述与安全筛查 | 用户原话、僵持议题、持续多久、双方立场 | 1–2 句贴合原话的复述 + 安全判断（继续 / 🛑 STOP） |
| 2 判定是否僵局 | 议题细节、4 条僵局特征、是否触及核心价值/梦想 | 类型判定（僵局 / 可解决 / 需先稳定 / 信息不足）+ 依据与路由 |
| 3 定议题、定时间与规则 | 一个僵局议题、双方作息与情绪状态 | 一次对话安排（约 70 分钟：各 15 分钟 ×2 + 缓冲）+ 暂停信号 + “只理解、不说服”的约定 |
| 4 梦想探测（说 15′/听 15′，交换） | 双方立场背后的故事、童年、恐惧、象征 | 双方各一段“这个议题对我的意义/来源/我最怕失去什么”；听者的复述与梦想捕手提问 |
| 5 安抚 + 两圈法临时妥协 | 各自内圈（不可让步）与外圈（可灵活）、可投入资源 | 一个临时方案（含谁做什么、试多久）+ 约两个月后的复盘日 + 双方“能试着接受”的确认 |
| 6 感谢收尾与复发计划 | 三句具体感谢、未来可能的触发点 | 3 句感谢 + 下一次怎么谈/找谁/何时转专业支持 |

1. **复述与安全筛查**　输入：用户原话、僵持议题、持续多久、双方立场 → 输出：1–2 句贴合原话的复述 + 安全判断（继续 / 🛑 STOP，对照 [references/marriage-gridlock-dreams.md](references/marriage-gridlock-dreams.md) 安全核对单）。
   - 用 1–2 句复述僵持的具体样子（议题、持续多久、双方立场、最近一次怎么收场），例如“为要不要回你老家发展，你们吵了四年；每次他说‘你不为这个家想’，你就哭，最后各自不说话”。同时筛查殴打、推搡、掐脖、性强迫、威胁、跟踪、限制自由、自伤意念，以及“以分手/自伤/伤害对方逼妥协”的情况。
   - 🛑 **STOP**：出现暴力、威胁、控制或即时危险 → 停止僵局对话，明确引导立即联系当地紧急服务与专业支持（中国大陆 110/120；其他地区当地急救号码），并联系可信任的人；不替用户决定去留。
   - 🔴 **CHECKPOINT**：如果这是重大且不可逆的决定（生育、离婚、移民、卖房），只帮用户看清双方梦想与选项，不替任何一方做决定；如果某一方被强迫同意，先停（同意必须在没有威胁的情况下作出）。
   - **如果用户要“教我怎么赢/怎么让TA同意”** → 先校准：本 skill 的第一步是理解，不是说服（R3、R12）；只有双方都愿意先听，才继续。

2. **判定是否僵局**　输入：议题细节、4 条僵局特征、是否触及核心价值/梦想 → 输出：类型判定（僵局 / 可解决 / 需先稳定 / 信息不足）+ 依据与路由（对照 R1、R2、R10、R11 与 [references/marriage-gridlock-dreams.md](references/marriage-gridlock-dreams.md) 僵局自查表）。

   | 判断项 | 更可能是僵局 | 更可能是可解决 | 需先稳定 |
   |---|---|---|---|
   | 时间 | 多年同一吵、每次一样的话（R10） | 最近才出现、随情境变化 | — |
   | 议题 | 核心价值/身份/梦想/信仰/要不要孩子（R1、R4） | 具体安排、金额、时间、做法 | — |
   | 互动 | 难以带幽默/共情/亲密谈；越来越极化（R11） | 还能开玩笑、有基本尊重 | 一谈就洪水/冷战/轻蔑 |
   | 妥协 | 像出卖自己/丢自我（R2） | 各让一步可以接受 | — |
   | 处理 | 转本 skill | 转 `marriage-solvable-problems` | 先转 `marriage-flooding-distance` / `marriage-four-horsemen` |

   - 🔴 **CHECKPOINT**：如果用户只想“快点让对方同意我的方案” → 纠正目标：这一步只理解，不说服；如果对方有暴力/控制/威胁 → 走安全出口。
   - **如果证据不足**（用户只说“我们三观不合”）→ 先要一个具体议题和最近一次对话的样子；不凭标签判僵局。
   - **如果这是“对方必须变成另一个人”的期待**（如“他要是爱我就会想要孩子/会信教”）→ 直接按僵局/核心差异处理，不承诺“谈完对方就会改”。

3. **定议题、时间与规则**　输入：一个僵局议题、双方作息与情绪状态 → 输出：一次对话安排（约 70 分钟：各 15 分钟 ×2 + 缓冲）+ 暂停信号 + “只理解、不说服”的约定（R6、R7）。
   - 一次只选**一个**僵局议题；约一次 60–70 分钟的对话（各 15 分钟 ×2，中间留缓冲）；若用户实际只能腾出 30 分钟，就只做“一人说 15 分钟、另一人只听 15 分钟”，下一次交换。
   - 规则写下来：不打断、不反驳、不给方案、不翻旧账、不嘲笑；任一方出现洪水信号（心跳快、脸热、想逃、空白）→ 喊暂停至少 20 分钟，约定回来时间。
   - 写下一个双方认得的停止信号（举手/说“暂停”/捏一下对方的手）。
   - 🔴 **CHECKPOINT**：如果两人现在正在冷战、刚吵完，或一方情绪还在高位 → 改期；不要在情绪高峰做梦想对话。
   - **如果一方不愿参加** → 不逼；用户可先做第 4 步的“我自己的梦想地图”，并邀请对方在愿意时听 15 分钟；同时评估关系里的权力/安全。

4. **梦想探测（说 15′ / 听 15′，交换）**　输入：双方立场背后的故事、童年、恐惧、象征 → 输出：双方各一段“这个议题对我的意义/来源/我最怕失去什么”+ 听者的复述与梦想捕手提问（对照 R4–R8 与 [references/marriage-gridlock-dreams.md](references/marriage-gridlock-dreams.md) 梦想地图与梦想捕手问题）。
   - 先各自写 10 分钟（不讨论）：① 我的立场是什么（一句话，不攻击对方）；② 它对我意味着什么（身份、价值、意义）；③ 它从哪来（童年、经历、家庭、榜样、某段往事）；④ 我最怕失去什么；⑤ 如果这个梦成真，我的生活会是什么样？
   - 然后 A 说 15 分钟（只讲自己的立场、故事与象征意义，不控诉对方），B 只听、只提问（用梦想捕手问题），并在结束时复述：“我听到这对你意味着……，对吗？你最怕的是……，对吗？”交换角色（R6、R7）。
   - 🔴 **CHECKPOINT**：如果听者开始反驳、给方案、嘲笑或说“这太幼稚/不现实” → 停，提醒“现在只理解”；如果讲述者变成控诉对方（“你就是自私/你从来不……”） → 拉回“说你自己：你在意什么、怕什么”。
   - **如果某一方说不出“梦想”** → 允许“不知道”，从“这件事让你想起什么/你最怕什么/你希望被怎样对待”开始；仍然说不出就只记录，不逼。
   - **如果双方一开口就发现彼此其实是在争“谁更爱谁/谁更有理”** → 把“谁对”放下，回到“这个议题对你意味着什么”。

5. **安抚 + 两圈法临时妥协**　输入：各自内圈（不可让步）与外圈（可灵活）、可投入资源 → 输出：一个临时方案（含谁做什么、试约两个月）+ 复盘日 + 双方“能试着接受”的确认（对照 R8、R9 与 [references/marriage-gridlock-dreams.md](references/marriage-gridlock-dreams.md) 两圈法临时方案表）。
   - 先各自用一句话说“我现在感觉……”；若有人仍在情绪里，暂停 20 分钟再回来。然后各写两圈：内圈（不可让步的核心，最多 2–3 项，越具体越好，写清为什么放不下）；外圈（可灵活的部分，尽量多写：时间、地点、频次、金额、方式、谁参与）。
   - 交换着读，只问“为什么这对你重要”，不评价；先找双方都同意/都担心的点，再拼 **一个** 临时方案：写清 `做什么 + 不做什么 + 谁负责 + 从何时开始 + 试多久（书里约两个月，R9） + 哪天复盘`。
   - 例（回老家 vs 留大城市）：内圈——A“每年至少有两个长假回老家陪父母”；B“孩子的教育和我的工作在 X 市，搬不回去”。外圈——A 可接受平时视频、可接受先试一年；B 可接受每年安排两次探亲预算、可接受未来申请远程办公。临时方案：先留在 X 市一年；每年春节+暑假回老家各两周；每月给父母固定视频日；设一个共同旅游基金；两个月后复盘探亲与工作的感受。
   - 🔴 **CHECKPOINT**：如果拼不出方案 → 先只保留“双方都同意继续谈”与“下一次的对话时间”，或缩小到一个可逆的小实验（如“先按这个安排过两个月”）；如果一方说“行吧”但明显抵触 → 不视为同意，回到第 4 步问“你最担心失去什么”；如果对方寸步不让且以惩罚/威胁相逼 → 不是技巧问题，评估控制/暴力并转介专业咨询。
   - **如果议题涉及不可逆承诺（生孩子、移民、卖房）** → 临时方案不得要求任何一方先做不可逆行动；可先做可逆步骤（咨询、体检、试住、信息收集），把最终决定留到双方都真心同意时。
   - **如果发现其实是可以算账解决的具体问题** → 转 `marriage-solvable-problems`。

6. **感谢收尾与复发计划**　输入：三句具体感谢、未来可能的触发点 → 输出：3 句具体感谢 + 下一次复发怎么谈/找谁/何时转专业支持的计划。
   - 请双方各说 3 句具体的感谢（感谢对方今天讲了什么/听了什么/没有打断、没有反驳、愿意来谈），不敷衍、不借机提要求；写下一句“这个议题可能还会复发，下次我们这么谈……”（谁来约时间、用什么暂停信号、从哪里接着谈）；把复盘日写进日历（约两个月后）。
   - 🔴 **CHECKPOINT / STOP**：如果复盘的结论是“试了两个月还是不行”→ 不指责，回到第 4 步看有没有新的信息；若多次仍完全谈不下去、或每次都以轻蔑/冷战/威胁收场 → 转介专业伴侣治疗（书里的 Jeff 与 Katherine 也是在谈出第一步后继续寻求咨询）；若出现暴力/控制 → 🛑 安全出口。
   - **如果临时方案运行中某一方多次不遵守** → 先当作可解决执行问题（转 `marriage-solvable-problems`），不马上上升为“你不爱我/你不尊重我的梦”；如果背后是对梦想的抵触，则回第 4–5 步。
   - **如果用户已在做伴侣治疗** → 把本流程当 homework 思路，带进治疗讨论，不替代治疗师方案。

> **输出纪律**：先给 2–3 句结论速览（复述僵局议题、年数、双方立场与分诊结论），再给「依据/条件对照（四特征判定 + 双方可能梦想假设）→ 原书依据（R 编号）→ 边界 → 可打勾行动（2–3 个梦想捕手提问 + 两圈临时方案与复盘日 + 3 句感谢提纲）」，最多问 2 个补信息问题。全文贴住用户的事实写；若换成另一个人的故事也能原样照搬，回第 1 步重写。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把僵局当可解决硬谈方案 | “我们直接定个分工/预算就好了” | 回第 2 步：多年极化、核心价值、妥协像背叛 → 按僵局走第 4–5 步（梦想探测 + 两圈法）；如果其实是具体事务，转 `marriage-solvable-problems` |
| 想说服/逼对方放弃梦想 | “你就是自私/不现实，听我的” | 回第 3–4 步：目标只理解、不说服；说服的冲动上来时先退一步（R12） |
| 听的时候忙着想反驳/给方案 | 对方还没说完就“可是……”“你可以……” | 回第 4 步：用复述句“我听到这对你意味着……对吗？”；把方案讨论留到第 5 步 |
| 只谈表面议题，不谈心 | 全程在争“回不回老家/买不买房”的细节 | 回第 4 步：用梦想捕手问题，找立场背后的故事、恐惧与象征意义（R4、R5） |
| 劝一方“你就让让吧” | 单方放弃核心需求来换和平 | 违背“不让任何人放弃梦想”的原则；回第 5 步两圈法：内圈尽量小但必须真实，外圈尽量大 |
| 把“临时妥协”当永久解决 | “定了，以后就这么办” | 回第 5 步：写明试运行期（约两个月）与复盘日；它是临时安排，不是终局 |
| 在洪水/冷战/轻蔑时做梦想对话 | 一边哭/一边冷笑，还在“听你讲梦想” | 先转 `marriage-flooding-distance` / `marriage-four-horsemen`；回第 2 步，等能稳定对话再做 |
| 用性别/收入/“谁是户主”压人 | “你又不挣钱，你的梦想靠边站” | 立刻收回；梦想对话不按收入或性别分高下；回到具体梦想与需要 |
| 把对方梦想当“幼稚/不切实际” | 嘲笑“都多大年纪了还……” | 书里说这种标签不会让渴望消失，只会让它在冲突里变形；先理解来源（第 4 步） |
| 有暴力/控制还做“共同妥协” | 用户说被威胁，回答却教两圈法 | 🛑 STOP：走安全出口，不做“共同决定”练习 |
| 替用户做重大决定 | “这种分歧离了吧/生了就好了” | 收回；给双方梦想、可逆步骤与复盘，不替决定；不预测个人结局 |
| 信息太少就贴“僵局”标签 | 用户只说“我们总为钱吵” | 先要具体议题、持续时间、最近一次对话；能谈出方案的按可解决处理 |

**如果 X 失败 → Y（全局回退）**
- 如果出现即时危险、家暴/虐待、跟踪威胁或自伤 → 🛑 STOP：停止对话，先支持用户联系当地紧急服务与专业机构，优先人身安全。
- 如果一谈就洪水或冷战 → 先转 `marriage-flooding-distance`。
- 如果轻蔑/四骑士主导 → 转 `marriage-four-horsemen`。
- 如果其实是具体、可算账的议题 → 转 `marriage-solvable-problems`。
- 如果一方根本不愿听/长期单方拍板 → 先转 `marriage-accept-influence`；若对方完全不愿对话且关系痛苦 → 专业咨询。
- 如果缺日常友谊/了解 → 转 `marriage-love-maps` / `marriage-turn-toward-repair` / `marriage-fondness-admiration`。
- 如果对方不愿参与 → 用户单方可先做“写自己的梦想地图 + 尝试理解对方立场”；不逼；评估控制/暴力；必要时专业咨询。
- 如果用户已在做伴侣治疗 → 带进治疗讨论，不替代。

**安全边界（必须遵守）**
1. 本 skill 只做基于书籍的婚姻教育，**不替代夫妻/家庭治疗、心理诊断或医疗意见**；不诊断抑郁、焦虑、人格障碍或“虐待关系”，只做风险提醒与转介。
2. **亲密伴侣暴力/虐待或即时危险优先**：只要出现殴打、推搡、掐脖、性强迫、威胁、跟踪、限制自由、摔砸物品等，停止对话流程，明确引导立即联系当地紧急服务（中国大陆 110/120；其他地区拨当地急救号码）、当地家暴援助/专业机构，并联系可信任的人；是否报警、是否离开由当事人决定，不替其下指令。
3. **不做性别刻板印象**：不把“男人如何、女人如何”“丈夫都逃避、妻子都情绪化”当规则；书里的性别平均值是特定样本的统计，个体差异极大；同性/非传统关系同样可用此框架，但不硬套异性恋规范。
4. 不替用户做离婚、复婚、生育、搬离等重大决定；不预测个人婚姻结局；不把群体研究结果当伴侣人格鉴定。
5. 保护隐私：不要求用户提供姓名、住址等身份信息；不把聊天内容用于本分析之外的用途。

**自查清单**
- [ ] 我先做了安全筛查，再判断是不是僵局吗？
- [ ] 我是否用 4 条僵局特征核对，而不是凭“三观不合”一句判？
- [ ] 我是否把目标从“解决/说服”改成“理解 + 临时共存”？
- [ ] 我是否安排了各 15 分钟的说/听、暂停信号与“不反驳、不给方案”的规则？
- [ ] 我给的两圈临时方案是否写明试运行期与复盘日，并确认双方“能试着接受”？
- [ ] 我是否提醒了 3 句感谢与复发时的处理？
- [ ] 我是否避开了性别/收入刻板印象，没有替用户做重大决定？
- [ ] 我提醒了本 skill 不替代治疗，并在需要时提供专业支持路径吗？

## 📖 练习手册

1. **梦想侦探练习**（SP Ch. 11 Exercise 1）：选 2 个书里/别人的僵局例子（如整洁 vs 自由、情绪 vs 理性、社交 vs 专属），分别替双方写“可能的梦想故事”：这个立场代表什么、从哪来、最怕失去什么。练“立场背后是什么”。
2. **我的梦想地图**：选一个僵局议题，各写 5 行：我的立场 / 它代表什么 / 来源（童年、经历、榜样）/ 我最怕失去什么 / 理想画面。然后请对方只听、只问问，不反驳；15 分钟后交换。
3. **两圈 + 两个月实验**：各写内圈（尽量少）外圈（尽量多），共同拼一个临时方案，写下复盘日期（约两个月后）与“运行得还行”的标准（如“这两个月没有为此吵过夜/双方都按约定做了”）。
4. **三句感谢**：每次僵局对话结束前，互相说 3 句具体感谢（“谢谢你今天没有打断我”“谢谢你愿意讲你爸的事”“谢谢你没有马上给方案”）。不敷衍、不夹带要求。
5. **梦想捕手问题卡**：把“What does your position mean to you? / Tell me the story of your dream. / What are you most afraid of losing? / If I could wave a magic wand…”写在卡片上，下次对话只挑 2 个问。

## 🚫 反例黑名单（不要做的事）

1. **“这事没法解决，你们三观不合，趁早分。”** → 僵局的目标是共存与理解，不是“解决”或替用户决定去留；回 R3。
2. **“你必须放弃你的梦想，才是爱对方。”** → 书里说幸福夫妻不会要求对方放弃梦想、也不操控对方；回两圈法，内圈必须真实。
3. **“只要这次让了，以后就永远压你一头。”** → 把关系当零和；临时妥协有时间限制与复盘日，不是永久投降。
4. **“TA不愿让步就是自私。”** → 这是用户视角的标签；背后可能是没被看见的梦；先做第 4 步，不贴人格标签。
5. **“先拖着/别谈，过几年就好了。”** → 回避会让情感疏离（书里说 avoidance 带来 disengagement）；谈不了就先稳定，再谈。
6. **“男人事业优先/女人就该为家庭让步。”** → 性别刻板印象；梦想不按性别或收入排座次。
7. **“生不生孩子、信什么教，谁挣钱多谁定。”** → 用收入/权力裁定核心价值，违背共享权力；这类决定需要双方真实同意。
8. **“聊一次就该解决；没解决就是没爱。”** → 僵局往往需要多次对话；一次只求多理解一点、多一个可试的小安排。
9. **“拿‘梦想’当理由，逼对方接受任何要求。”** → 梦想对话是说出自己，不是控制对方；以自伤/威胁/分手逼同意 → 安全边界。
10. **“照书里的问卷给他打个分，看看谁更成熟。”** → 这是理解工具，不是评判对方人格的尺子。

## 灰色地带

- **一方梦想涉及不可逆或第三方利益**（生孩子、移民、卖房、孩子上哪所学校）：理解不等于同意。你可以理解对方的渴望，同时坚持自己不生/不卖；临时方案只做可逆步骤（咨询、信息、试住、预算），不逼任何一方做不可逆承诺；最终决定由当事人自己作出。
- **涉及第三方**（孩子、老人、前任、朋友、宗教团体）：不可借“梦想”之名忽视对他人的责任与法律/安全边界；涉及抚养、财产、移民等，转介咨询相应专业人士。
- **一方长期不肯做任何对话，且伴随控制或暴力**：这不是“还没找到梦想”，安全优先；不要用“多做几次梦想对话”掩盖危险。
- **出轨、成瘾、精神健康问题**：常被误当成“僵局议题”；这些需要专业评估与治疗，靠梦想对话或两圈法不够。
- **文化/宗教冲突**：可以尊重彼此的差异与仪式；如果一方要求另一方改宗/放弃信仰/放弃自己家庭，这触及核心自我，强求不来；按两圈法找共存方式，或承认“这个差异目前不可调和”，由当事人决定下一步，必要时专业咨询。
- **同性/非传统关系、丁克、跨文化伴侣**：框架同样适用；不套“标准家庭”的剧本，不把“该生孩子/该跟谁信教”当默认。
- **“不知道该不该继续这段关系”**：本 skill 帮看清双方的梦与可行安排，不替用户做去留决定；若长期痛苦、被贬低或恐惧，引导联系专业咨询/当地支持资源。

**关联 skill**：`marriage-hub`（总入口）、`marriage-what-works`（总框架）、`marriage-solvable-problems`、`marriage-accept-influence`、`marriage-four-horsemen`、`marriage-flooding-distance`、`marriage-turn-toward-repair`、`marriage-love-maps`、`marriage-fondness-admiration`、`marriage-shared-meaning`、`marriage-styles`、`marriage-distress-thoughts-history`、`marriage-diagnosis-selfcheck`、`marriage-his-hers-hotspots`。
