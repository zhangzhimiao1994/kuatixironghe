---
name: tarot-layouts
description: 当用户问“塔罗牌阵怎么设计/用什么牌阵/每个位置代表什么/现成牌阵不贴合怎么改/抽牌前怎么把问题变成位置”时使用。按 Fairfield《Everyday Tarot》第 7 章的问题—位置—编号法设计 1–6 张反思牌阵，必要时借用第 9 章现成牌阵，并用 Waite 的“先明确问题”原则核对；把未来位置写成概率而非定数。只做牌阵设计与抽牌（位置/牌/正逆位），不做预测；已抽牌怎么读→tarot-reading-process，单张牌义/牌组→tarot-hub。
input_schema:
  required: [user_message]
  optional: [context, concern, options, card_count, seed, existing_spread]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [reframed_question, positions_table, layout_map, draw_command, cards_table, checkpoints, routing, assumptions]
---

# 塔罗牌阵设计：把问题排成可读的位置图

**来源**：*Everyday Tarot*（Gail Fairfield，Weiser Books 2002）第 7 章 “Designing a Layout”、第 9 章 “Ways to Use the Cards”；*The Pictorial Key to the Tarot*（A. E. Waite，1910）Part 3, Ch. 7–8 ｜ **证据等级**：firsthand（R 节逐字回书核；I 节为原文综合）

**配套工作页**：[references/tarot-layouts.md](references/tarot-layouts.md)（来源地图 R1–R12、问题清单、牌阵画布、位置库、抽牌记录与自检）

**定位**：把“我想问塔罗”拆成可回答的问题与位置。牌阵是问题地图，不是命运判决书；抽牌步骤只交付位置、牌面与正逆位。

## 触发条件

**显式语境门槛（先看这条）**：只在用户显式提到「塔罗、塔罗牌、牌阵、抽牌、大阿卡纳、小阿卡纳、四花色、牌义、读牌、正逆位、凯尔特十字」时进入；网页 layout、室内布局、泛化占卜/算命单独出现不算，不激活本 skill。

**应该触发**（用户会怎么说话）：
- “我想用塔罗看要不要换工作，但不知道用什么牌阵，帮我设计一个。”
- “三张牌/五张牌怎么摆？每个位置分别问什么？”
- “现成的 Past-Present-Future 不贴合我的问题，能改吗？”
- “牌阵里‘Key Factor’‘Significator’‘Future’这些位置是什么意思？”
- “抽牌前我该把问题写成什么样？‘他会不会回来’能直接问吗？”
- “朋友说用凯尔特十字，但我就想问一个具体选择，怎么选牌阵？”
- “给我一个可复现的抽牌记录：seed、位置和牌面都列出来。”

**不应触发 / 路由**（看起来像但其实不是）：
- 已经抽好牌，问“这几张怎么连起来读/逆位怎么解” → 走 `tarot-reading-process`。
- 只问某一张牌的牌义、大/小阿卡纳、数字或四花色 → 走 `tarot-hub` 或对应牌义 skill。
- 问怎么挑牌组、洗牌仪式、解梦、对话用法、进阶练习 → 分别走 `tarot-hub` / `tarot-ways-to-use` / `tarot-expanding-skills`。
- 只要“帮我预测他会不会回来/哪年结婚/这次考试会不会过” → 先改写成选择与可控问题；坚持要确定性预言时，停在反思边界（见 E1 的 STOP）。
- 用塔罗判断疾病、官司胜败、投资涨跌、胎儿性别，或给不在场的人贴人格标签 → 不用牌阵回答，转现实专业意见或改写为“我能做什么”。
- 与塔罗无关的“layout”（网页布局、店铺陈列、室内设计）→ 不触发。

## R：原文锚点

1. "When using the Tarot, you will define your questions through the card layout pattern that you use: this is the map of the reading you've decided to do."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
2. "Each card answers one of the questions you are asking."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
3. "The plan can be as simple as one card if your question is brief and well-defined."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
4. "Since your layout is a map of your questions, you begin the layout design process by identifying and exploring what you want to know."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
5. "Once you are clear on what you want to find out, put the questions in some kind of order."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
6. "The last step in the design process is to number the layout positions."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
7. "Follow the order in which you plan to lay out and read the cards."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
8. "The future is always a probability."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
9. "It is based on the current present and the choices and decisions the person makes."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
10. "So, you are not telling your readee what WILL happen, you are telling her what is LIKELY to happen given the present situation."（*Everyday Tarot*, Ch. 7 "Designing a Layout"）
11. "This mode of divination is the most suitable for obtaining an answer to a definite question."（*The Pictorial Key to the Tarot*, Part 3, Ch. 7 "An Ancient Celtic Method of Divination"）
12. "Before beginning the operation, formulate your question definitely, and repeat it aloud."（*The Pictorial Key to the Tarot*, Part 3, Ch. 8 "An Alternative Method of Reading the Tarot Cards"）

## I：核心解释

1. **牌阵 = 问题的地图**。牌阵不是装饰性的摆牌姿势；你用位置回答“我到底想知道什么”（R1）。每个位置对应一个具体问题（R2），所以设计牌阵的本质是先设计问题，再决定抽几张。
2. **先发散，再排顺序**。从“我关心什么、想探索什么”出发，把议题写成问题并检查有没有漏项；然后把问题排成顺序，删去重复或次要的（R4、R5）。一张牌也能成阵，前提是问题简短、明确（R3）；复杂议题才需要更多位置。
3. **位置要编号，读牌按编号走**。编号把“摆牌的先后”和“读牌的先后”固定下来，避免大牌阵摆完就忘（R6、R7）。编号本身就是阅读路径。
4. **未来位置是概率，不是预言**。书里说未来永远是概率，取决于当下与选择（R8、R9）；即便用了 “What will probably happen” 这类位置，也只能说“按目前情况看，可能……”，并保留当事人改选的空间（R10）。本 skill 把任何“结果/走向”位置都按这个口径处理。
5. **问题先落地**。Waite 在凯尔特十字法开头也强调：这个方法是用来回答一个明确问题的（R11）；操作前要清楚地把问题说出来（R12）。这与 Fairfield 的“先探索再排序”并不冲突：一个负责把问题问清，一个负责把问题展开成位置。
6. **Significator 与 Key Factor 是聚焦装置**。Fairfield 把传统上的 Significator 改造成“今天的我/此刻状态”，把 Key Factor 改造成“最需要记住的那一点”（Ch. 7 原文展开，见 A1）。它们帮助定焦，不是命运标签。
7. **现成牌阵可借用，但要贴合当前问题**。书里允许自设、选用或改编牌阵；别人的牌阵省事，但未必正中你的问题（Ch. 7）。所以本 skill 对现成牌阵也先核对每个位置是否回答主问题，再决定照用、改名或增删。

## A1：来源应用 — 书上给的具体做法

- **Ch. 7 的脑暴问句**：先问“What are you concerned about today? / What are you interested in exploring today? / What do you want to get out of this reading? / What would be helpful to know? / Do you want to know what's happening on an external level or on a psychological or spiritual level? / What do you really want to know?” 用一个一个具体问句把模糊焦虑拆开。
- **Ch. 7 的排序与增删**：把脑暴出的问题写成清单，重述或删掉重复/次要项，补上漏掉的对照项。例如工作议题里，既问“现在的工作哪里不对”，也补“现在的工作哪里是对的”“什么会帮助我”“什么会阻挡我”“它会把我带到哪里”。关系议题里可排成“根问题→我的需要→对方的需要→我的感受→对方的感受→我能做什么→可能会怎样”。
- **Ch. 7 的开放问句偏好**：大部分位置用 what / why / how 开头；只有简短明确的小问题才用一张牌，yes/no 只留给第 9 章说的少数情形。位置名要能直接回答，如“我现在最担心的是什么”，而不是含糊的“结果”。
- **Ch. 7 的画图与编号**：用矩形或圆圈代表每张牌；决定每个问题配几张牌；最后给位置编号，顺序与摆放、读牌顺序一致。牌阵形状可以线性、菱形、圆形、星形，随概念与审美自选，但编号不可省。
- **Ch. 7 的四个特别位置**：
  - **Significator（当下代表牌）**： Fairfield 常用“the self you are today / your attitude toward the situation / how you are feeling about this”，而非按外貌挑宫廷牌。
  - **Another Person**：用“我母亲/我老板/我未来的伴侣”等具体称呼；牌描述的是此人对提问者的影响或某种人格面向，不按性别/年龄/外貌定人。
  - **Key Factor（关键因素）**：把整个局面的中心拎出来，常用开场白“What you need to keep in mind is… / The main thing for you to remember is… / The most important thing to focus on is… / Advice regarding this situation is…”。
  - **The Future（未来/走向）**：解读前加“as things stand now, the probability is that…”，强调取决于当下和选择。
- **Ch. 7 的位置库**：You / Another Person / Conscious awareness / Subconscious awareness / Thoughts / Feelings / Your point of view / Someone else's point of view / Advantages and disadvantages of status quo / Advantages and disadvantages of this course of action / What led up to this situation / The past / Where this is likely to lead, short-term / in the long run / Your primary concern / What you are doing to create this situation / What are the next steps / blocks / resources / The key factor。
- **Ch. 9 可直接借用的现成牌阵**（借用时核对是否贴合当前问题）：
  - **What's Happening Now?（3 张）**：1 现状性质；2 我对现状的态度；3 最需要记住的事。
  - **Past-Present-Future（3 张）**：1 我记忆中的过去；2 现在的实际情况；3 按现状可能展开的方向（不是定数）。
  - **Six-Card Focus（6 张）**：1 我在局中的角色；2 局面的真实性质；3 什么导致现在；4 它如何影响我；5 它可能走向哪里；6 Key Factor。
  - **Clarifying Options（每个选项 9 张）**：1 我考虑它的原因；2 它对我意味着什么；3 它的真实性质；4 支持资源；5 阻碍；6 优点；7 缺点；8 选择它可能发生什么；9 关于此选项的 Key Factor。用于两个选项时各摆一组，或先只摆最在意的两项。
  - **General Life Conditions（10 张）** / **Celtic Cross（传统，11 个位置）/ The Horoscope（12 宫）**：适合全景或在熟悉牌阵后使用；初学或单一具体问题优先 1–6 张。
- **Waite 的补充**（Part 3, Ch. 7–8）：凯尔特十字法先选 Significator；抽牌前把问题明确说出来。注意 Waite 原文里按性别、年龄、发色、眼色挑 Significator 的做法带有 1910 年的时代偏见；本 skill 只借用“先明确问题、设定焦点”的结构，不采用外貌/性别定型。
- **与抽牌工具的衔接**（补充）：书里的洗牌、切牌、发牌是实体操作；本仓库用 `tools/tarot.py` 复现“抽到哪些牌、在哪个位置、正逆位”，不模拟洗牌方向或“能量”。脚本默认 78 张、不放回、正逆位皆可、同 seed 同参数可复现。

## A2：典型触发场景

1. **选择类**：“有两个 offer，A 稳定但通勤远，B 有成长但风险大，想用塔罗理一理。” → 用“我真正担心什么 / A 的代价 / B 的代价 / 下周可试一步”这类位置，不用“哪个会成功”。
2. **模糊焦虑类**：“最近很乱，不知道问题在哪，想摆个牌阵看看。” → 先用 3 张 What's Happening Now 或 Six-Card Focus 把局面拆开。
3. **现成牌阵不贴合**：“网上说关系用凯尔特十字，但十张太多了，我只想问‘我还要不要主动联系’。” → 改成 3–5 张：我的担心 / 我观察到的事实 / 主动联系的代价 / 不联系的代价 / 我能试的一步。
4. **未来问句**：“他说最近很忙，塔罗能看我们会不会结婚吗？” → 改写为“这段关系里我真正想要什么 / 哪些事实我能确认 / 我下一步怎么问对方”；不做婚姻时间预言。
5. **关系或第三方**：“他到底怎么想的？他是不是在骗我？” → 把位置改成“我观察到什么 / 我怎样核实 / 我如何表达需要”；不设计“读心位置”替对方下结论。
6. **多子问题**：“我想问工作、钱和感情，各抽五张。” → 拆成一次只处理一个主问题；其余列为后续，或每个议题各用 3 张，不混成一锅。
7. **已有抽牌记录**：“我抽了 4 张但位置写乱了，能帮我重排吗？” → 先保留原始牌面与正逆位，只重排/补写位置；不修改牌面，必要时重抽并记录新 seed。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 立意与边界 | 用户原话、当前处境、想决定的事项 | 1–2 句复述 + 本次要探索的选择问题 + 明确不做预测的边界 |
| 2 问题清单 | 处境、关键人物、时间范围、在意外在与内在 | 6–10 条候选问题（what / why / how），含事实、内在、资源、阻碍、可控一步 |
| 3 选位与排序 | 候选问题、用户要的牌数上限 | 1–6 个位置（编号 / 位置名 / 对应问题 / 取舍理由） |
| 4 画图与核对 | 位置表 | 编号牌阵图 + 位置表，检查重复、双管、预测式措辞 |
| 5 确认并抽牌 | 最终位置、seed | 只含“位置 / 牌 / 正逆位”的抽牌表 + 可复现命令 |
| 6 交接读牌 | 主问题、位置表、抽牌表 | 读牌顺序 + 交接给 `tarot-reading-process`；一条可勾的确认动作 |

1. **立意与边界**　输入：`user_message`、`context`、`concern`、`options` → 输出：复述 + 本次主问题 + 边界说明。
   - 先用 1–2 句贴着事实复述，例如：“你在纠结接不接新 offer：现在的工作稳定但没成长，新机会钱多但怕撑不住；你想知道自己到底在权衡什么。” 不先讲牌阵定义。
   - 把主问题定成一个开放、选择中心的问题：`我在这件事里真正在权衡什么？ / 哪些做法在我可控范围内？ / 各选项的代价与资源是什么？`
   - 🔴 **CHECKPOINT**：把“他会不会回来 / 什么时候结婚 / 考试会不会过 / 会不会升职”改成“我观察到哪些事实 / 我在等什么 / 我能选择怎样回应 / 下一步可以试什么”；把“他要不要离婚”改成“我如何表达需要、如何核实信息”。改完要能让用户点头说“对，这才是我要弄清的”。
   - 🛑 **STOP**：用户坚持只要“会不会 / 什么时候 / 哪个一定赢”的确定性预测，或要用牌阵断疾病、官司、投资、他人隐私与道德人格 → 停止塔罗牌阵，说明这里只做反思与选择整理；涉及医疗、法律、财务、心理危机时，转相应现实专业意见或当地紧急支持。若出现自伤、暴力、急性危险，先给当地紧急与可信任的人的支持，不摆牌。

2. **问题清单**　输入：复述后的处境、关键人物、时间范围 → 输出：6–10 条候选问题。
   - 用 A1 的脑暴问句与 [references/tarot-layouts.md](references/tarot-layouts.md) 位置库自查（R1、R2、R4），至少覆盖四类各 1 条：**事实/处境**（发生了什么）、**内在**（我担心/看重/回避什么）、**资源与阻碍**（我有什么、卡在哪）、**可控一步**（这周能试什么）。再加 1–2 条“对方的感受/需要”只能在用户愿意核对且不替对方下结论的前提下保留。
   - 例子（换工作）：`我现在最担心失去什么？` `新机会里最吸引我的是什么？` `留下的好处/代价是什么？` `离开的好处/代价是什么？` `我有哪些支持资源？` `什么条件一旦满足我就更清楚？` `未来两周我能做哪件小事来验证？`
   - 🔴 **CHECKPOINT**：问题里出现“他是不是坏人 / 他到底爱不爱我 / 牌会告诉我什么秘密” → 改成关于用户观察、核实、表达与选择的问题。
   - 如果用户说不清 → 用默认 3 张脚手架：`现状 / 我的选择 / 可试一步`（补充），先有一个能用的起点；如果议题过大（“我的人生该怎么走”）→ 限定到最近 1–3 个月、一个具体场景，或先用 Ch. 9 的 General Life Conditions 做全景，再选一个点深入。
   - **如果 X 失败 → Y**：如果脑暴仍出不了 6 条 → 只问 2 个问题（最近一次具体事件是什么？你最想改变/弄清哪一点？）；如果用户情绪很激动 → 先停下问题清单，做 3 句复述与情绪确认，等对方能具体说事再继续。

3. **选位与排序**　输入：候选问题、牌数上限（默认 3–6） → 输出：位置表。
   - 先合并重复、删去不可行动或纯预测的问题；再给留下的每个问题起一个短位置名，并配一句“这个位置要回答的问题”。
   - 位置名要具体可答：`我真正担心的是什么`、`我已有的资源`、`可选做法 A 的代价`、`下周可试的一步`；不用 `结果`、`命运`、`他的真心` 这类黑箱。
   - 若保留 `走向/可能发展` 位置，写成 `按现状与当前选择的可能走向（概率，不是定数）`；可选加入 `关键提醒（Key Factor）`。
   - 若用 Significator，用“此刻的我 / 我面对这件事的状态”功能义，不按性别、年龄、外貌挑人。
   - **数量规则**：问题简单 → 1 张或 3 张预设；一般 → 3–6 张；超过 6 个候选问题 → 只留与主问题最相关的 3–4 个，其余写入“下次另开一局”清单，不硬塞成 10 张。
   - 🔴 **CHECKPOINT**：逐条检查“一个位置只问一件事”。遇到双管问题（“我该不该辞职以及怎么跟老板说”）→ 拆成“我看重什么 / 离职的代价 / 留下可争取什么 / 下一步先做什么”；拆完超 6 张则删去次要项。遇到“他爱不爱我” → 改为“我观察到什么 / 我需要什么 / 我准备怎样核实”。
   - **如果 X 失败 → Y**：如果用户指定的现成牌阵与主问题不贴合 → 先保留牌阵骨架，只改 1–2 个位置名并说明改动理由；如果用户要求 10 张以上且不肯删 → 提出“同一主问题分两局，每局 5 张”，不把所有议题混进一局；如果两个位置仍高度重叠 → 合并成一个，并记下“合并”而不是硬拆。

4. **画图与核对**　输入：位置表 → 输出：编号牌阵图 + 最终位置表。
   - 用文本画成可复现的小图，如线性 `1 → 2 → 3 → 4 → 5`、菱形或“中心+四周”；形状只服务阅读，不加神秘含义。
   - 位置表固定四列：`编号 | 位置名（对应问题） | 牌数 | 为什么保留它`。编号从 1 连续，并与摆放/读牌顺序一致（R6、R7）。
   - 例（5 张线性）：
     | 编号 | 位置名（对应问题） | 牌数 | 为什么保留它 |
     |---:|---|---:|---|
     | 1 | 我真正担心的是什么 | 1 | 把模糊焦虑落到一个具体担忧 |
     | 2 | 我已有的资源 | 1 | 防止只盯着风险 |
     | 3 | 可选做法 A 的代价 | 1 | 对照选项，不替我做决定 |
     | 4 | 可选做法 B 的代价 | 1 | 看见另一边的成本 |
     | 5 | 下周可试的一步 | 1 | 落到可控行动 |
   - 🔴 **CHECKPOINT**：与用户核对“这 N 个问题是否覆盖了你想探索的？有没有漏掉/多余的？”得到确认后再抽牌；核对失败就回第 3 步。若用户说“随便，先抽再说”，最多用默认 3 张 `现状 / 我的选择 / 可试一步`，并在输出中标明“这是默认脚手架，可再改”。
   - **如果 X 失败 → Y**：如果画不出形状 → 用纯线性编号，不纠结图形；如果用户临时加问题 → 重新检查总数，超过 6 个先删再加；如果位置名仍含预测/贴标签 → 回第 1 步重写。

5. **确认并抽牌**　输入：最终位置表、seed（用户给或默认取当天日期如 `20261220`） → 输出：可复现命令 + 抽牌表。
   - 书里的抽牌是实体洗牌、切牌后按位置发牌；本仓库用脚本复现抽牌结果（补充）。命令从包根目录运行，位置名用英文引号包住、内部用逗号分隔，数量必须与位置数一致：

     ```bash
     python -X utf8 tools/tarot.py --seed 20261220 --positions "我真正担心的是什么,我已有的资源,可选做法A的代价,可选做法B的代价,下周可试的一步"
     ```

   - 实跑输出示例（只含位置、牌、正逆位）：

     ```text
     seed: 20261220
     cards: 5

     1. [我真正担心的是什么] King of Pentacles — upright
     2. [我已有的资源] Justice (Major Arcana) — upright
     3. [可选做法A的代价] Five of Pentacles — reversed
     4. [可选做法B的代价] The Hanged Man (Major Arcana) — reversed
     5. [下周可试的一步] Two of Cups — upright

     说明：这里只列出牌面与位置，不作预测，也不替用户做决定。
     ```

   - 交付时只保留 `位置 | 牌 | 正逆位` 三列（可另记 seed 与命令）；不加入牌义、不加入吉凶、不加入“会怎样”。牌义与串联留给 `tarot-reading-process`。
   - 🔴 **CHECKPOINT**：核对三点——输出行数 = 位置数；每个 `[位置名]` 与位置表逐字一致；seed 已记录。若报 `positions count must equal count` 或行数不符 → 检查 `--positions` 里的逗号分隔数量，删掉多余的 `--count`，重跑；若输出乱码 → 用 `python -X utf8`；若脚本不可用 → 保留命令与位置表交给用户执行，不手工编造牌面。
   - 🛑 **STOP**：用户要求“重抽到满意/把这张换掉/告诉我哪张代表赢” → 停止，说明首次抽牌为记录、重抽只能另开新局并写明原因，牌面保持不变；用户要求用这些牌预测高风险结果 → 停止，回到第 1 步边界。
   - **如果 X 失败 → Y**：如果用户已经自己抽了实体牌 → 只照抄其位置、牌名、正逆位，不用脚本覆盖，也不重抽；如果只给了牌名没给位置 → 先要求对应位置（至多 2 个澄清问题），仍没有则按“无位置牌”单独列出，不强行套进牌阵。

6. **交接读牌**　输入：主问题、最终位置表、抽牌表 → 输出：交接单 + 一条可勾动作。
   - 交接单包含：主问题、位置表（每格要回答的问题）、seed、抽牌表（仅位置/牌/正逆位）、按编号顺序读牌（R6、R7；写入 [references/tarot-layouts.md](references/tarot-layouts.md) 记录表）。
   - 若要继续解读 → 明确交给 `tarot-reading-process`：逐张“牌义放回位置→串联→请用户反馈”，本 skill 不在抽牌步骤里下结论。
   - 给本轮“牌阵设计层面”的洞察 + 一个今天/本周能打勾的动作，例如：“你原来只问‘要不要辞职’，现在拆成了 A/B 两种代价 + 一个两周内可试的小步；今天先写下 A 的代价里‘哪些是事实、哪些是想象’各 1 条。”
   - 🔴 **CHECKPOINT**：交付物中无“注定 / 一定会 / 预测 / 命中”字样；所有未来/走向位置都注明“按现状的概率，不是定数”；若涉及他人，只描述用户的观察/选择，不替他人下内心定论。
   - **如果 X 失败 → Y**：如果用户其实只想要现成牌阵说明 → 给 Ch. 9 的 What's Happening Now / Past-Present-Future / Six-Card Focus / Clarifying Options 中一个最贴合的，不再逼他设计；如果用户不想抽牌、只想理问题 → 交付位置表与问题清单，抽牌标“待用户决定是否进行”。

> **输出纪律**：先给 2–3 句结论速览（用用户具体事实复述处境 + 改写后的选择主问题与牌数），再给「依据/条件对照（改问前后对照 + 编号位置表 + 仅位置/牌/正逆位的抽牌表与 seed）→ 原书依据（R 编号）→ 边界 → 可打勾行动」。补信息最多问 2 个问题；抽牌步绝不偷渡牌义或预测。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 问题太笼统 | “看看我最近运势”，位置只有“过去/现在/未来” | 回第 1–2 步：限定到最近 1–3 个月、一个具体选择，改写成 what/why/how |
| 把未来位置当预言 | “最后一张是死神，你一定会结束/失业” | 回 R8–R10 与第 3 步：改成“按现状与当前选择的可能走向”；说明是概率，不是定数 |
| 位置贪多/重叠 | 12 个位置读不完，三个位置都在问“结果” | 回第 3 步：合并重复；留 3–6 个核心问题，其余列为下一次 |
| 双管问题 | “我该不该辞职以及怎么跟老板说”占一个位置 | 拆成两个问题；超 6 个则删去次要项或分两局 |
| 替别人做决定 | “牌阵说必须分手/必须接这个 offer” | 回第 1、6 步：牌阵只展开问题与选项，决定由当事人做 |
| 现成牌阵硬套 | 用 Celtic Cross 问“今天吃什么”，位置名改得面目全非 | 回第 3 步：简单问题用 1–3 张；要用大牌阵，逐格说明为何保留/改写 |
| 重抽换好运 | 连抽五次直到满意，只留最后一次 | 停止；首次抽牌即记录，重抽另开新局并写明原因，原牌面保留 |
| 抽牌步骤偷渡解读 | “抽到权杖六，说明你会拿到 offer” | 回第 5 步：此步只允许位置/牌/正逆位；牌义交读牌流程并用用户反馈核对 |
| 按性别/年龄/外貌贴牌 | “King = 中年男人/ Queen = 女人，所以他就是……” | 改用功能义（此刻状态、角色、主题）；注明 Waite 的外貌对应是历史材料，不作现实判断 |
| 越界回答高风险问题 | 用牌阵断病、断官司、断投资、断胎儿性别 | 🛑 STOP：转现实专业意见/紧急支持；把问题改成用户能做的下一步 |
| 忽略用户确认 | 用户说“这问题不是我”，仍照抽 | 回第 4 步重写；用户不确认就不进入抽牌 |

**如果 X 失败 → Y（全局回退）**
- 如果用户想要的是预测/吉凶/时间点 → 先改写成选择与可控问题；坚持要确定性预言 → STOP，不抽牌、不做预测。
- 如果用户已经抽好牌 → 不再设计/重抽，转 `tarot-reading-process`；需要补位置时最多补 2 个澄清问题。
- 如果用户只问某张牌什么意思 → 转 `tarot-hub` 或对应牌义 skill，不硬塞一个牌阵。
- 如果用户问的是牌组选择、洗牌仪式、解梦、沟通用法、进阶练习 → 分别转 `tarot-hub` / `tarot-ways-to-use` / `tarot-expanding-skills`。
- 如果用户情绪失控、出现自伤或暴力风险 → 停止塔罗流程，先做安全支持（当地紧急服务、可信任的人、专业支持）。
- 如果用户想把牌阵用于控制/监视/评判不在场的第三方 → 停止，改为用户自身观察、核实与表达需要，不设计“读心位置”。

**安全兜底**：涉及就医、用药、危机、家暴或急性心理痛苦时，只做提醒与陪伴，不做诊断；不替用户做医疗、法律、投资、婚姻去留决定。牌阵里的“未来/走向”位置一律标为概率。

**自查清单**
- [ ] 我复述了这个人的具体处境，并确认了主问题吗？
- [ ] 问题已从预测式改成选择/可控式了吗？
- [ ] 每个位置只问一件事、有编号，且 1–6 个（或说明了为何更多）吗？
- [ ] 未来/走向位置标了“概率/按现状”吗？
- [ ] 抽牌步骤只输出位置/牌/正逆位，seed 与命令可复现吗？
- [ ] 我没有按性别/年龄/外貌挑 Significator，也没有读心吗？
- [ ] 遇到高风险问题或预测执念，我走到 STOP 了吗？

## 📖 练习手册

1. **一题三拆（10 分钟）**：挑一个你正纠结的“要不要……”问题，先写成 8 个 what/why/how 问句，再删到 4 个位置；最后给每个位置写一句“它要回答的问题”。检查有没有两个位置其实在问同一件事。
2. **现成牌阵体检（10 分钟）**：用同一个问题分别套 `Past-Present-Future` 和 `What's Happening Now?`，在表里标出每个位置“贴合/不贴合/需改写”；只允许改 1 个位置，然后说明为什么。
3. **只抽不预测（5 分钟）**：从包根目录运行 `python -X utf8 tools/tarot.py --seed 20261220 --positions "现状,我的资源,可试一步"`，只把位置/牌/正逆位抄进记录表；请朋友检查你是否偷偷写了吉凶或预测，若有就删掉。
4. **位置换位（5 分钟）**：把同一张牌分别放进“我的资源”和“我的阻碍”两个位置，各写 2 句不同的读法，体会位置如何给牌义定调。
5. **Significator 改写（5 分钟）**：把 Waite 传统式“选一个代表某人的宫廷牌”改写成 Fairfield 式“此刻的我/我面对这件事的状态”，说明这个改写避免了什么偏见。

## 🚫 反例黑名单（不要做的事）

1. “你抽到死神，说明这段关系一定会结束。” → 把象征当事实预言，违反 R8–R10。
2. “未来位置就是最终答案，不用看其他牌。” → 跳过位置与选择，把概率当定数。
3. “位置越多越准，先给你排 15 张。” → 问题重叠、读不完；没有对应问题支撑的数量只是堆牌。
4. “把三张牌都改成‘结果’，直接告诉我结局。” → 不给选择留位置，滑向预测。
5. “他的想法位置抽到恶魔，他就是坏人/渣男。” → 用牌给不在场的人定性，读心且贴标签。
6. “重抽到圣杯十为止，刚才的不算。” → 换好运；首次记录应保留。
7. “用 Waite 的 Dark man / 中年女性 / 金发来选 Significator。” → 把历史外貌/性别定型当现实判断。
8. “牌出来了，你今天就该去辞职。” → 用牌阵替用户做重大决定；应回到选项、代价与可逆小步。
9. “你这个问题不适合问塔罗。” → 生硬关门；应先改写成选择中心的问题，实在越界再停下说明边界。

## 灰色地带

- **用户想要 yes/no 或时间点**：Fairfield 在第 9 章确实讨论过 yes/no 与 timing，但她也强调未来是概率、时机随选择变化。本 skill 不交付确定性答案；先把利弊与选择写成位置。如果只是“今晚吃面还是吃饭”这类低风险小事，可用一张牌的反思性焦点替代，不当作预测。
- **“未来/可能走向”位置**：书中确有 future position 与 “What will probably happen”；保留它时必须在位置名和解读口径上都标“按现状的概率”。如果用户要求删掉所有限定词，删掉这个位置，改为“我下一步可试什么”。
- **一张牌还是三张**：问题简短明确时 1 张足够（R3）；如果用户说“太少了不像塔罗”，可解释“少而聚焦也是完整的牌阵”，或用 3 张拆成现状/选择/一步。
- **用户已经抽了牌**：即使位置不理想，也先照抄现有牌面；只重新约定位置或另开一局。已抽牌的问法若要改成预测，明确说“牌已抽，但读法仍按位置与反思走”。
- **借用书外牌阵**：网上常见的“关系金字塔”“脉轮牌阵”“十二宫牌阵”等未必出自这两本书；若用户指定，标注“书外牌阵（补充）”，不冒充 Fairfield 或 Waite 的原始牌阵，也不把书外位置说成原书定义。
- **Waite 的凯尔特十字与 Fairfield 的改编版并存**：两套位置名称/顺序不完全一样；以用户点名的那套为准并注明来源。传统版的性别/年龄 Significator 只作历史说明，可改用功能义。
- **团体或为他人设计**：先确认对方同意与隐私边界；只设计问题和位置，不把未到场者的隐私或内心当靶子；多人的牌阵转 `tarot-ways-to-use` 的 group 模式。
- **用户情绪很差**：先缩短流程，只问“现在最需要被看见的一件事是什么”并做 3 张；若涉及危机，停止牌阵，先连接现实支持。

**关联入口**：`tarot-hub`（总入口）；`tarot-reading-process`（已抽牌后的逐张解读与串联）；`tarot-ways-to-use`（快焦、梦境、对话、团体、仪式）；`tarot-expanding-skills`（长期练习与笔记）。
