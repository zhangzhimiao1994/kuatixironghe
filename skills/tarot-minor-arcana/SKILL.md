---
name: tarot-minor-arcana
description: 当用户明确使用塔罗并询问小阿卡纳 56 张牌的读法，包括 Ace 到 Ten 的数字阶段、Page/Knight/Queen/King 的宫廷阶位、某张小阿卡纳在具体处境中的含义、同数字不同花色的差别或正逆位时使用；只做反思与选择，不作预测，不替代医疗、法律、财务或人生决定。
input_schema:
  required: ["user_message"]
  optional: ["context", "spread", "cards"]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [card_positions, reflection_questions, source_refs]
---

# 小阿卡纳：用数字阶段与宫廷阶位读日常处境

**来源**：Everyday Tarot (Gail Fairfield)；The Pictorial Key to the Tarot (A. E. Waite) ｜ 证据等级：firsthand（原书原话）/ inference（推断，均标注）

> 配套：[小阿卡纳来源地图与练习表](references/tarot-minor-arcana.md)（R 引文定位、14 阶位速查、正逆位对照、可填写练习纸）。

**定位**：本 skill 解“具体小阿卡纳牌在处境里的读法”：把一张或一组小牌拆成“花色领域 × 阶位阶段 × 正逆位强调”，再落回用户事实。纯数字三循环理论、牌组结构、牌阵设计与整盘流程分别交给 `tarot-numbers`、`tarot-deck-structure`、`tarot-layouts`、`tarot-reading-process`。

**证据标注**：R 节为两书英文原句（逐字回源）；I 节与 A1 的机制来自 Fairfield ch. 2/3/5 与 Waite Part 1 ch. 3；E 节的表格、提问模板、动作与边界操作为落地做的编排（补充），不冒充原书原文。

## 触发条件

**显式语境门槛（先看这条）**：只在用户显式提到「塔罗、塔罗牌、小阿卡纳、小牌、宫廷牌、数字牌、四花色、抽牌、牌阵、牌义、读牌、正逆位」或具体小阿卡纳牌名（如圣杯八、星币王后、宝剑侍从）时进入；泛化词（卡牌、抽卡、运势、占卜、算命）单独出现不算，不激活本 skill。

**应该触发**（用户会怎么说话）：
- “小阿卡纳的圣杯八和宝剑侍从怎么读？我在考虑要不要离开现在的团队。”
- “我抽到 Ace of Cups、Three of Pentacles 和 Page of Swords，想看清这件事从起步到冒险的节奏，该怎么读？”
- “逆位的星币王后是什么意思？是不是说明我很失败？”
- “权杖五和星币五都是五，为什么一个像冲突、一个像匮乏？”
- “这张宝剑九在我的处境里怎么用？别给我念词典，帮我对到具体事情上。”

**不应触发**（看起来像但其实不是）：
- “高塔牌是不是预示灾难？”——大阿卡纳主题，走 `tarot-major-arcana`。
- “权杖、圣杯、宝剑、星币四个花色分别代表什么领域？”——花色层，走 `tarot-four-suits`。
- “帮我设计一个五张牌的牌阵。”——走 `tarot-layouts`。
- “帮我算他什么时候求婚 / 这件事下个月会不会成。”——预测请求；只做反思，先改写问题，改写不成立就只保留牌面事实。
- “塔罗牌一共多少张，怎么分大牌和小牌？”——走 `tarot-deck-structure` 或总入口 hub。
- “只想系统学 1–10 的三循环、重复数字模式或宫廷品阶理论，不涉及具体小牌在处境里的读法。”——走 `tarot-numbers`；本 skill 只把阶位当作读牌坐标。

## R：原文锚点

1. "When we explore the meaning of number concepts, we are exploring the meaning of the number, the meaning of “six-ness: the quality of being six,” not the numeral 6 or the picture of six wands."（Everyday Tarot, ch. 3 “The Development of Number”）
2. "Within the nine energies, each number concept builds on the concept of the number that comes before it and leads to the one that comes after it."（Everyday Tarot, ch. 3 “The Development of Number”）
3. "In this chapter, you'll find interpretations of the Minor Arcana cards. They are organized by number so that you can easily see the correspondences between all the Twos, Eights, and so forth."（Everyday Tarot, ch. 5 “The Minor Arcana”）
4. "As you work with these interpretations, be conscious of the overall area of life that is ruled by each suit and the concept that is embodied in each number."（Everyday Tarot, ch. 5 “The Minor Arcana”）
5. "Your intuition and your readee's feedback will tell you how to combine the suit and number concepts in the interpretation of any particular card."（Everyday Tarot, ch. 5 “The Minor Arcana”）
6. "All the Aces initiate new beginnings. They show that something fresh is starting. The seed for a whole new form is being planted."（Everyday Tarot, ch. 5 “The Minor Arcana”, “The Aces: Beginning”）
7. "The Twos represent the affirmation and confirmation of new directions that were begun at the Ace level."（Everyday Tarot, ch. 5 “The Minor Arcana”, “The Twos: Affirming”）
8. "The Fours show the manifestation of plans into reality."（Everyday Tarot, ch. 5 “The Minor Arcana”, “The Fours: Manifesting”）
9. "The Fives demonstrate the need for change and adjustment."（Everyday Tarot, ch. 5 “The Minor Arcana”, “The Fives: Adjusting”）
10. "All the Queens represent competency."（Everyday Tarot, ch. 5 “The Minor Arcana”, “The Queens: Fulfilling”）
11. "The Kings appear when you are closing out patterns and releasing the past: You are completing or ending what has gone before because it no longer works for you."（Everyday Tarot, ch. 5 “The Minor Arcana”, “The Kings: Releasing”）
12. "So also the smaller cards, which--until now--have never been issued pictorially in these our modem days, depend on the particular meaning attaching to their numbers in connexion with the particular suit."（The Pictorial Key to the Tarot, Part 1, ch. 3 “Class II. The Four Suits, Otherwise Lesser Arcana”）

## I：核心解释

1. **小阿卡纳不是 56 条散装词典，而是“14 个阶段 × 4 个领域”。** 56 张 = 四个花色 × 十四个阶位（Ace–Ten 加 Page、Knight、Queen、King）。Fairfield 在 ch. 5 按数字编排，正是为了让人看见不同花色之间的对应（R3）；Waite 也说小牌的意义取决于“number + suit”的组合（R12）。所以一张牌至少要读出：**哪个生活领域 × 哪个阶段**。
2. **数字是“性质/阶段”，不是数量，也不是时间表。** “six-ness”指的是“六的性质”，不是数字 6 或画面里六根权杖（R1）；后一阶段从前一阶段长出来（R2）。这意味着 5 不等于“五件坏事”，10 也不等于“十全十美”或“倒计时”。同一个人可以同时在 A 领域处于 Two、在 B 领域处于 Queen 阶段，不必按顺序走完整条线。
3. **每个阶位有中性任务，也有“合不合时宜”的信号。** Fairfield 在每一阶下分 Neutral / Positive / Negative，讲的是这个阶段此刻是否合宜（例如 3 规划过度、5 调整过头、10 犹豫太久），不是把牌分成吉牌凶牌。读法应是：“这张牌落在哪个阶段？这个阶段此刻是在帮忙，还是被用过头/还没到时候？”（R6–R9 给出四个数字阶段的例子，R10–R11 给出两个宫廷阶位的例子。）
4. **花色与阶位要一起说。** “Five”只给出“需要调整”；在圣杯是情感/关系的调整，在星币是现实资源/身体安全感的调整，在权杖是自我/角色的调整，在宝剑是想法/沟通的调整。Fairfield 说最终要靠直觉与对方的反馈来组合（R5）；这等于要求把解读落回用户的事实，而不是背固定句。
5. **宫廷牌是阶位/品质，不必是某个真人。** Page＝冒险，Knight＝聚焦，Queen＝成熟/胜任，King＝释放旧模式（R10–R11；完整四阶见下表）。Fairfield 明确把它们读成过程与品质，不绑定性别。Waite 的宫廷牌 divinatory meanings 常以具体人物、外貌、性别角色表述；用哪一套要先说明，避免把一张牌变成对现实中某人的定性。
6. **正逆位是“公开/私下、外显/内化”的强调。** 以 Fairfield ch. 2 为默认：正位偏公开、清晰、向外表现；逆位偏私下、内在、未公开、主观。逆位不把牌义翻成反义，也不等于凶。若用户用 Waite 的逆位 divinatory meanings，标明这是另一套系统。
7. **塔罗只用于反思与选择。** 小阿卡纳描述的是日常过程，不是命运判决。牌面给出可核对的假设与选项；未来取决于当下选择，不把“牌面阶段”说成必然发生的事件。

**14 阶位速查（阶段词取自 Fairfield ch. 5 各节标题；中文为摘要）**

| 阶位 | 阶段词 | 这一阶段的中心任务（摘要） |
|---|---|---|
| Ace | Beginning | 新开始、种子、潜能刚刚出现 |
| Two | Affirming | 确认方向、对比选项、说出“是” |
| Three | Planning | 规划、细化、听取意见，为行动做准备 |
| Four | Manifesting | 把计划落地，变成可见的行动或结构 |
| Five | Adjusting | 收到反馈后调整；变化可能带来不适 |
| Six | Cycling | 稳定循环、习惯节奏、风暴后的平静 |
| Seven | Imagining | 探索可能性、试验、扩展选择 |
| Eight | Organizing | 排序、组织、评估、做取舍 |
| Nine | Integrating | 整合、顺畅运作、把经验变成持续方向 |
| Ten | Hesitating | 在已运作的现状与更大风险之间犹豫 |
| Page | Risking | 重新下注、踏出一步、承担不确定 |
| Knight | Focusing | 高度聚焦、全力投入，也可能变窄 |
| Queen | Fulfilling | 熟练、成熟、胜任、能承载与指导 |
| King | Releasing | 收束旧模式、完成、放下并腾出空间 |

## A1：来源应用

1. **Fairfield 的组合练习（R3–R5）**：把一组小牌按数字放在一起，看同一阶位落在不同花色时的差别；再对单张牌说：“花色领域是〔X〕，这个阶位正在做〔Y〕。”最后请对方用一句现实反馈校正：“这像你现在的处境吗？哪里不像？”
2. **“合时/过度/未到”检查**：借用 ch. 5 每节的 Neutral / Positive / Negative 结构，问三句：这个阶段现在是否合适？是被用过头了，还是还没到时候？如果换一个花色领域看，会不会更贴切？
3. **Waite 的阶位 + 花色读法（R12）**：先确定 rank/number 与 suit，再读该牌图像与象征；不要把 Waite 的 divinatory meanings 当成 Fairfield 心理读法的同义句。使用图像细节时，说明来自哪一部分。
4. **正逆位改写**：把“逆位＝坏”改成“这个主题更私下/内化/未公开的部分是什么？公开出来会怎样？”（Fairfield ch. 2；与 R 节配合使用）。

## A2：典型触发场景

1. **单张牌落在一件具体事上**：用户想离职，抽到圣杯八。“圣杯＝情感/关系，Eight＝组织/评估；你在整理这段关系里哪些还值得、哪些已经在心里离开。”同时给备选：也可能是在组织团队里的情感边界。
2. **同数字多张牌**：抽到四张五，用户问“是不是要倒大霉”。改成四个领域的“调整”分别在发生：权杖（角色/自我）、圣杯（情绪/关系）、宝剑（想法/沟通）、星币（现实资源）。不是灾难预告。
3. **宫廷牌问身份/能力**：用户抽到星币王后逆位，担心“我是不是很失败”。先读 Queen＝成熟/胜任，逆位＝这份能力更内在、未被公开承认或尚未感到踏实；不把它读成“失败的女人”。
4. **阶段进度**：用户问项目卡在哪里，牌面出现 Ace、Three、Five。Ace＝起步，Three＝规划，Five＝调整；不把三张牌当作确定的三个月时间表，而是问“现在最像缺规划、缺落地，还是需要根据反馈调整？”
5. **权杖五 vs 星币五**：同一 Five，前者在权杖领域是自我/角色/公开立场的调整，后者在星币领域是现实资源/安全感/身体的调整；具体含义以用户事实核对。

## E：执行步骤

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 定题与边界 | 用户原话、处境、提问方式 | 一句反思式问题；进入/改写/停止的决定 |
| 2 取牌与登记 | 用户已有牌面，或抽牌请求 | position / card / orientation 三列表；无真抽牌则留空 |
| 3 拆出花色与阶位 | 牌面、用户事实 | 每张牌的 suit + number/rank；大牌标记转交 |
| 4 合成“领域 × 阶段 × 朝向” | 花色、阶位、朝向、事实 | 每张牌 2–3 句可核对读解 + 备选读法 |
| 5 交叉校验 | 全部读解、牌面、来源 | 保留/降级为假设/删去的解释；来源差异说明 |
| 6 反思与行动 | 校验后的解释 | perspective / insight / action、反思问题、来源编号 |

1. **定题与边界**　输入：用户原话、处境、提问方式 → 输出：一句反思式问题 + 是否进入小阿卡纳流程。
   - 识别用户要的是“小阿卡纳在处境里的读法”，还是纯牌义百科、牌阵设计、大牌主题、预测；后三类按触发条件分流。把“会不会/什么时候”改写为“我现在能看见哪些阶段与选择”。
   - 🔴 **CHECKPOINT**：问题落在当下处境或选择，含至少一条用户事实；没有要求塔罗断定未来。
   - ⛔ **if 纯预测且用户不愿改写 fails →** 只回牌面事实表（若有）并结束解读；**if 出现自伤/伤人风险、急性身体症状或重大医疗/法律/财务决定 → STOP** 塔罗流程，先给安全支持或专业转介。
2. **取牌与登记**　输入：用户已有牌面，或“帮我抽牌”的请求 → 输出：position / card / orientation 三列表。
   - 用户已给牌时，按原牌登记，不重抽、不补牌。要真抽牌时运行：
     `python -X utf8 tools/tarot.py --seed 20261220 --positions "情境,节奏,下一步" --json`
     （seed 可更换一次；同一 seed 可复现；默认不放回、允许正逆位。）只抄脚本回显的 position、card、orientation；**不把抽牌结果写成预测**，也不为得到喜欢的牌重抽。
   - 🔴 **CHECKPOINT**：每行有牌名与正/逆位；没有真抽牌时牌面表留空，只记录用户真实给出的牌。
   - ⛔ **if 抽牌工具未运行 fails →** 改用用户已给的牌；两者都没有时，只做阶位/花色教学，不虚构牌面。**if 用户只给牌名、没给位置 →** 位置标“未指定”。
3. **拆出花色与阶位**　输入：牌面表 + 用户事实 → 输出：每张牌的花色、数字/阶位、领域候选。
   - 逐张对照 [references/tarot-minor-arcana.md](references/tarot-minor-arcana.md) 14 阶位速查分类：Ace–Ten 为数字牌，Page/Knight/Queen/King 为宫廷牌（R3、R4）；大阿卡纳单列为“主题层面”，交回 `tarot-major-arcana`（若一组牌全是大牌，转该 skill）。
   - 宫廷牌先按阶位读：Page＝冒险、Knight＝聚焦、Queen＝成熟/胜任、King＝释放；只有当用户明确在问某个人，且事实支持时，才并列“人物读法”和“品质读法”两个候选，不直接把牌指认为某个真人。
   - 🔴 **CHECKPOINT**：每张牌有“花色 + 阶位”；没有把大牌硬算进小阿卡纳，也没有给宫廷牌直接指定性别。
   - ⛔ **if 牌面全是大牌 fails →** 转 `tarot-major-arcana`；**if 某张牌阶位待核 fails →** 只保留可确认的花色，阶位标“待核”，不猜牌名。
4. **合成“领域 × 阶段 × 朝向”**　输入：花色、阶位、朝向、用户事实 → 输出：每张牌 2–3 句读解 + 至少一个备选读法。
   - 句式：“在〔用户事实〕里，〔花色领域〕正处在〔阶位阶段〕；可核对的表现是〔X〕。〔正/逆位〕把重点放在〔公开/私下〕。另一种读法是〔Y〕。”（阶段性质见 R1–R2，合成依据见 R4、R12；R6–R11 是阶段示例）
   - 用“合时/过度/未到”检查阶段是否适合当下（Fairfield ch. 5 的 Neutral / Positive / Negative 结构），不把 5、9、10、逆位直接贴成“凶”。
   - 🔴 **CHECKPOINT**：每条读解同时含花色领域、阶位阶段、朝向强调与一条用户事实；不出现只有牌名和词典句的“空读”。
   - ⛔ **if 缺阶段或阶段与事实对不上 fails →** 回第 3 步补阶位；仍对不上就标为“待核对的假设”并给备选，不硬圆。
5. **交叉校验与灰度**　输入：全部候选读解、牌面、来源 → 输出：保留、降级或删去的解释清单。
   - 检查：是否把数字当数量/时间？是否把逆位当反义？是否把多个 Five 读成灾难？是否把宫廷牌当现实人物定性？是否跳过花色只看阶位？是否把 Waite 的附加 divinatory meanings 和 Fairfield 的阶段读法混成同一句？
   - 每个重要判断至少有一条反证或备选解释；区分事实与推断。来源冲突时并列并标出处（R12 与 Waite Part 3 的两组 meanings 均可为例）：例如 Waite 的 Part 3 “Some Additional Meanings” 与前面的 divinatory meanings 有时彼此不同，和 Fairfield 的阶位心理读法也不完全同调。
   - 🔴 **CHECKPOINT**：至少有一个备选读法或反证；每条判断能追溯到 R 编号、来源章节或用户原话。
   - ⛔ **if 两种读法都成立 fails →** 明说两者并列，给一个现实中可核对的问题或小实验；**if 出现诊断/投资/法律决定压力 → STOP** 塔罗推演，回到事实与专业意见。
6. **反思与行动**　输入：校验后的解释 → 输出：perspective / insight / action、2 个反思问题、R 编号。
   - *perspective*：用阶位重述处境（“不是‘我很失败’，而是 Queen 阶段的胜任感目前更多在内在、还没被公开承认”）。*insight*：指出一个可选择的调整点。*action*：今天/本周能打勾、由用户控制的一小步，不以别人的未来行为或某个预测结果为前提。
   - 🔴 **CHECKPOINT**：行动具体、可勾选、在用户控制范围内；结尾注明“牌面是反思假设，不是对未来事件的预测”。
   - ⛔ **if 行动依赖对方先改变或预测结果 fails →** 改成用户自己的沟通、边界、准备或核对动作；**if 用户要求替其做决定 fails →** 列 2–3 个选项与代价，把选择权还给用户。

> **输出纪律**：先给 2–3 句结论速览（小牌的花色领域 + 阶段落点），再给「依据/条件对照（领域 × 阶位 × 朝向对照表）→ 原书依据（R 编号）→ 边界 → 可打勾行动」。宫廷牌默认读品质/阶段，不把数字当日期或吉凶。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把数字当数量/时间 | “五张五＝五重灾难”“十个月后就会发生” | 退回第 4 步，按 R1–R2 读“阶段性质”，不读数量、不报时间表 |
| 把逆位当反义/凶兆 | “星币王后逆位＝失败的女人”“圣杯八逆位＝不会离开” | 退回第 4 步，按 Fairfield ch. 2 改成私下/内化/未公开的强调 |
| 只讲花色，不讲阶位 | 通篇“星币代表钱”，没有 Five 或 Queen 的阶段 | 退回第 3–4 步补“阶位 × 花色”合成（R4、R12） |
| 只讲阶位，不讲花色 | “Five 就是调整”放之四海而皆准 | 退回第 4 步，在每个具体领域里重说一遍；请用户反馈校准（R5） |
| 宫廷牌人物化/性别化 | “宝剑王后就是你那个刻薄的女上司” | 退回第 3 步，先读阶位品质；人物读法列为备选，需用户事实支持 |
| 把来源混成一句 | 用 Waite 的 Reversed 词条解释，却说是 Fairfield 的“私下强调”；把附加 meanings 当唯一真义 | 退回第 5 步，逐条标来源与章节；冲突处并陈，不静默调和 |
| 用牌面做医疗/法律/财务决定 | “这张牌说你该停药/离婚/全仓买入” | **STOP** 塔罗推演，回到现实事实、专业意见与用户自己的价值排序 |

**如果 X 失败 → Y（全局回退）**：
- 如果牌面全是大阿卡纳 → 转 `tarot-major-arcana`，不把大牌硬套小阿卡纳阶位。
- 如果缺少用户具体处境或牌阵位置 → 最多问 1 个澄清问题；仍缺则只给“花色领域 × 阶位阶段”对照并标“位置未定”。
- 如果用户要求日期/结果预测、宫廷牌指认现实人物或替其做重大决定 → 改写为阶段反思与选项对照（R1、R2、R5）；坚持预测则停止推演，只留牌面事实表。
- 如果 Fairfield 与 Waite 的宫廷/逆位/附加牌义冲突或引文未命中 → 并陈两家出处（R3–R11 vs R12），未核实处标“待核”并删去无据断言。
- 如果涉及自伤/伤人、急性身体症状、用药、医疗/法律/财务高风险决策 → 🛑 停止塔罗解读，直接转为安全与专业支持指引。

**边界规则**：
1. 只在明确塔罗语境和具体处境下进入；没有具体处境时，最多问 1 个澄清问题。
2. 只做反思、假设与选择支持；不作未来预测，不诊断身体或心理疾病，不替用户做重大决定。
3. 抽牌脚本只输出 position / card / orientation；不把抽牌说成“命中注定”。
4. 宫廷牌默认读作品质/阶段，不默认指认某个真人；要读人物时需用户明确发问并给出事实依据。
5. 两家来源、两套逆位规则、两种宫廷读法同时存在时，标明采用哪一种；不混用。

**自查清单**：
- [ ] 每张牌是否都说清了“花色 + 阶位”？
- [ ] 是否把数字读成阶段性质，而不是数量或日期？
- [ ] 是否检查了阶段在当下“合时/过度/未到”？
- [ ] 逆位是否读成公开/私下强调，而非反义？
- [ ] 宫廷牌是否避免了默认人物化与性别化？
- [ ] 是否至少给了一个备选读法，并落到用户可控的小行动？

**安全兜底**：涉及自伤/伤人、急性身体症状、用药、重大医疗/法律/财务决定时，小阿卡纳解读停止，只做陪伴与转介，优先联系当地急救、危机热线、医生或合格专业人士。

## 📖 练习手册

1. **14 阶位自己的话（15 分钟）**：遮住下表，用 [练习表](references/tarot-minor-arcana.md) 的 14 行，把 Ace–King 各写一句自己的话；再对照 ch. 5 的 Neutral 段校正。重点是“阶段性质”，不是背关键词。
2. **同阶位四花色**：抽四张同数字牌（如四个 Seven），为每张写“在〔领域〕里，探索/试验正在发生什么”；再写一个自己生活中真实对应的例子。
3. **宫廷牌双读法**：抽一张宫廷牌，分别写“作为品质/阶段”的一句和“如果指一个人”的一句；问自己：哪一句有用户事实支持？另一句需要什么证据才能成立？

## 🚫 反例黑名单（不要做的事）

1. “抽到四张五，说明你接下来会遭遇四重打击。”——把数字当数量与灾难预告。
2. “星币王后逆位，说明你是个失败的女人。”——把阶位+逆位变成人格羞辱。
3. “宝剑王后就是你那个刻薄的女上司。”——用牌面给现实中的第三人定性，且跳过“品质读法”这一主读法。
4. “Ace 就是 1，所以只剩一个月。”——把数字性质降格成计时器。
5. “圣杯五逆位就是好运来了。”——把逆位当吉凶翻转，忽略领域与阶段。
6. 只引 Waite 的某条附加含义，却说是 Fairfield 的结论；或反过来——来源混用、误导用户。

## 灰色地带

- **同一张牌在不同位置/不同问题里阶段感不同**：同一张 Five 可以在“工作调整”里读出反馈与改进，也可以在“关系”里读出需要改变互动模式。位置与用户事实优先；阶段只是提问的起点。
- **宫廷牌到底指人还是品质**：Fairfield 主读品质/过程；Waite 的 divinatory meanings 常以人物写。用户明确问“他是什么样的人”且给出现实事实时，可把人物读法作为备选并列，不当作照妖镜。
- **Waite 的附加 meanings 彼此/与前文冲突**：例如同一条目在 Part 3 ch. 2 与 ch. 4 的侧重不同。把“用于哪一问、采用哪一段”说清楚；必要时把两说都列出，不合并。
- **多个相同数字**：先看它们分别落在哪些花色；若是四花色同数字，按四个领域各自调整来读，不自动组成“灾祸套餐”。
- **大牌混入小牌牌阵**：大牌是主题/学习，小牌是领域/做法；小阿卡纳 skill 只读小牌部分，大牌交回 `tarot-major-arcana`，在回答里分层。
- **逆位规则由用户自带**：有的牌阵不用逆位，有的用 Waite 的逆位词条。先采用用户规则并说明；本 skill 默认 Fairfield 的“私下/内化”强调。
- **用户问“是不是/会不会”**：改成“如果按现在这个阶段走，我看到哪些代价与支持？我还能调整什么？”保留选择权。
- **牌面很少或只有一张**：不硬凑“完整故事”；一张牌就给一个阶段假设、一个备选、一个可核对问题，足够。
