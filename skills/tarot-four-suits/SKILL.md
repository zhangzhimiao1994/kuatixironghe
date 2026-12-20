---
name: tarot-four-suits
description: 当用户明确使用塔罗，并询问权杖、圣杯、宝剑、星币四个花色各自代表的生活领域，或需要在具体处境里判断一组塔罗牌落在哪一领域、数字处于什么阶段、正逆位呈现公开还是私下层面时使用；只做反思与选择，不作预测，不替代医疗、法律、财务或人生决定。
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

# 塔罗四花色：把牌读回生活的四个领域

**来源**：Everyday Tarot (Gail Fairfield)；The Pictorial Key to the Tarot (A. E. Waite) ｜ 证据等级：firsthand（原书原话）/ inference（推断，均标注）

> 配套：[四花色来源地图与练习表](references/tarot-four-suits.md)（R 引文定位、四花色对照表、正逆位强调表、可填写练习纸）。

**定位**：本 skill 只解“花色领域”及“花色 × 数字/阶位 × 朝向”的读法；牌阵设计、整盘读牌流程和大牌主题分别交给对应的 tarot skill，不在这里一次讲完。

**证据标注**：R 节为两书英文原句（逐字回源）；I 节与 A1 的机制来自 Fairfield ch. 2/4/5 与 Waite Part 1 ch. 3 / Part 3 ch. 2；E 节的表格、提问模板、动作与边界操作为落地做的编排（补充），不冒充原书原文。

## 触发条件

**应该触发**（用户会怎么说话）：
- “我抽到权杖三、圣杯五和星币二，正纠结要不要接新项目，想看看这几张牌分别落在哪些生活领域。”
- “做塔罗自我复盘时，怎么判断我的问题是权杖（自我）还是星币（现实资源）？”
- “同样一张五，在权杖、圣杯、宝剑、星币里为什么读法不同？”
- “请解释塔罗四花色，并把它用在我这件事上：和合伙人沟通总是卡住，抽到了宝剑二和圣杯四。”
- “星币牌是不是只讲钱？它可以用来看身体和安全感吗？”

**不应触发**（看起来像但其实不是）：
- “帮我算他下周会不会主动联系我。”——纯预测请求；本 skill 只做反思，先改写问题，改写不成立就只保留牌面事实。
- “塔罗牌一共 78 张，大阿卡纳和小阿卡纳怎么分？”——牌组结构问题，走 `tarot-deck-structure`。
- “只用大阿卡纳看死神牌是什么主题。”——大牌主题问题，走 `tarot-major-arcana`。
- “我最近工作压力很大，帮我分析一下。”——没有明确塔罗语境，走总入口 hub 或其他维度。
- “帮我设计一个五张牌的牌阵。”——牌阵设计，走 `tarot-layouts`。
- “只想系统研究 1–10 的三循环与数字阶段理论，不涉及具体花色和处境。”——走 `tarot-numbers`；本 skill 只把数字阶段当作花色读法的一层坐标。

## R：原文锚点

1. "Because each suit governs or represents its own area of life, the basic concepts of the numbers are adapted and applied to each of those areas."（Everyday Tarot, ch. 4 “The Four Suits”）
2. "However, once you thoroughly understand the number concepts and the suit concepts, you can actually combine the meanings and create the interpretations for yourself."（Everyday Tarot, ch. 4 “The Four Suits”）
3. "Each suit represents a broad range of issues."（Everyday Tarot, ch. 4 “The Four Suits”）
4. "Wands represent the growth and awareness of the SELF and all its potential."（Everyday Tarot, ch. 4 “The Four Suits”, “The Suit of Wands”）
5. "Cups represent the growth and awareness of the UNCONSCIOUS and the feelings that arise from it."（Everyday Tarot, ch. 4 “The Four Suits”, “The Suit of Cups”）
6. "Swords represent the growth and development of the CONSCIOUS MIND."（Everyday Tarot, ch. 4 “The Four Suits”, “The Suit of Swords”）
7. "Pentacles represent the growth and development of GROUNDEDNESS in the material, physical world."（Everyday Tarot, ch. 4 “The Four Suits”, “The Suit of Pentacles”）
8. "Reversed cards, on the whole, show that the concept is being experienced in a more subtle, private, or secret way."（Everyday Tarot, ch. 2 “The Structure of a Tarot Deck”, “Orientation: Upright or Reversed”）
9. "There is a difference between insight and prediction."（Everyday Tarot, Introduction）
10. "There remain the four suits, being Wands or Sceptres--ex hypothesi, in the archæology of the subject, the antecedents of Diamonds in modern cards"（The Pictorial Key to the Tarot, Part 1, ch. 3 “Class II. The Four Suits, Otherwise Lesser Arcana”）
11. "the symbolism resides in their rank and in the suit to which they belong."（The Pictorial Key to the Tarot, Part 1, ch. 3 “Class II. The Four Suits, Otherwise Lesser Arcana”）
12. "The Wands throughout this suit are always in leaf, as it is a suit of life and animation."（The Pictorial Key to the Tarot, Part 3, ch. 2 “The Lesser Arcana Otherwise, The Four Suits Of Tarot Cards”, “Wands: Queen”）

## I：核心解释

1. **花色是“领域主语”，数字/阶位是“阶段谓语”。** 一个花色先回答“这件事落在生活的哪一块”，数字或宫廷阶位再回答“这一块正处在什么过程”。Fairfield 明说四花色的数字概念要“adapted and applied”到各自领域（R1），并且两者可以合起来自己生成解读（R2）。只背花色、不看数字，读出来的是半句话。
2. **四花色的基本领域**（R4–R7）：权杖＝自我、身份、角色、创造力与行动；圣杯＝潜意识、情绪、关系与情感连接；宝剑＝意识、想法、信念、沟通与生活方式；星币＝物质与身体层面的落地、安全感、工作、金钱、居所与资源。Fairfield 同时提醒每个花色覆盖“a broad range of issues”（R3），所以不要用“权杖＝事业、圣杯＝恋爱”这种单格表硬套。
3. **正逆位是“呈现层面”，不是吉凶开关。** 正位偏公开、清楚、向外显现；逆位偏私下、内隐、主观，或尚未公开（R8）。同一张牌的基本含义不因逆位翻转成反义；逆位只改变“这个主题正在怎样被经历”。若用户自己的牌阵约定正逆位另有规则，先写明采用哪一种约定。
4. **两个来源各管一层，不要混成一句。** Waite 把四花色视为小阿卡纳的四类，强调“rank + suit”与“number + suit”的象征结构（R10–R12），并细读牌面图像（如权杖是“life and animation”）；Fairfield 把同一结构接到心理与选择上（R1–R8）。引用时标明哪本书、哪一章；若两家说法冲突（元素、方向、扑克牌对应），保留差异，不悄悄调和。
5. **塔罗是反思工具，不是未来扫描仪。** “insight”和“prediction”是两件事（R9）。牌面只能提供假设、隐喻和可核对的问题；事实来自用户给出的处境，行动来自用户自己的选择。所有“说明天就会……”的句子都改写成“如果按现在这个方向走，可能会……；你还可以选择……”。

**四花色速查（Fairfield ch. 4；正逆位强调取自 ch. 2）**

| 花色 | 领域 | 正位强调 | 逆位强调 |
|---|---|---|---|
| 权杖 Wands | 自我、身份、角色、创造力、行动 | 公开的自我、别人看到的角色 | 私下自我形象、内在自我概念 |
| 圣杯 Cups | 潜意识、情绪、关系、灵性感受 | 公开表达的情感、公开承认的关系 | 隐藏的情绪/关系、内在感受、直觉 |
| 宝剑 Swords | 意识、想法、信念、沟通、日常方式 | 公开可见的生活方式、沟通与作息 | 个人信念、态度、内在对话 |
| 星币 Pentacles | 物质世界、身体、工作、金钱、居所、安全感 | 可触碰的物质安全、财物与外在条件 | 内在的安全感、与身体/现实的连接感 |

## A1：来源应用

1. **先分开学，再合并用（R1–R2）。** 拿一张小牌，先只说“花色＝哪块生活”，再说“数字/阶位＝哪个阶段”，最后合成一句：“在这件事的 X 领域，正处在 Y 阶段。”Fairfield 说熟悉以后可以自己创造解读；这比背 56 条固定释义更贴近她的原方法。
2. **用“公开/私下”重读正逆位（R8）。** 把“逆位＝坏”改成：“这个主题目前更偏内在/私下，还是已经公开显现？公开出来要付什么代价？私下消化还缺什么条件？”
3. **用用户反馈校准领域。** 说完领域后，请用户用一句自己的事实确认：“你说的是‘想被看见’（权杖），还是‘合同与收入’（星币）？”两样都像就并列，不抢着替对方选。
4. **Waite 的补充读法（R10–R12）。** 先看牌面属于哪个花色、哪个阶位/数字，再看该花色图像本身（例如权杖带叶、充满生长感）；若使用 Waite 的象征层，标明这是“象征读法”，不要和 Fairfield 的心理读法混成同一句。

## A2：典型触发场景

1. **职业选择**：用户纠结“要不要接这个项目”，牌里有宝剑（沟通/规则）、星币（报价/时间）、权杖（想成为的角色）、圣杯（对团队的感受）——先把四块分开，再决定议题重心。
2. **关系冲突**：用户只问“他怎么想”，牌面却落在圣杯（感受/关系）、宝剑（说法/信念）、权杖（自尊/角色）。把“读心”改成“我在关系里公开表达了什么、私下又压着什么”。
3. **创作或项目卡住**：权杖＝表达欲/身份认同，宝剑＝构思与计划，星币＝时间/预算/体力，圣杯＝热情、恐惧或对反馈的感受。
4. **钱、身体、安全感**：同属星币，但分别是收入、身体状态、居住安全感、消费习惯。涉及身体症状、投资或合同，塔罗只用于整理问题，事实核验与专业意见另行处理。
5. **同花色多张牌**：例如三张圣杯。说明议题集中在情感/关系领域，但仍要逐张看数字阶段与正逆位；不可把“多”直接当吉凶或数量预测。

## E：执行步骤

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 定题与边界 | 用户原话、处境、提问方式 | 一句反思式问题；进入/改写/停止的决定 |
| 2 取牌与登记 | 用户已有牌面，或抽牌请求 | position / card / orientation 三列表；没有真抽牌就留空 |
| 3 标花色与领域 | 牌面、用户事实 | 每张小牌的花色、候选领域、数字/阶位；大牌标记转交 |
| 4 合并三要素 | 花色 + 数字阶段 + 朝向 + 事实 | 每张牌 2–3 句可核对读解，至少一个备选读法 |
| 5 交叉校验 | 全部读解、牌面、来源 | 保留/降级为假设/删去的解释；来源差异说明 |
| 6 反思与行动 | 校验后的解释 | perspective / insight / action、反思问题、来源编号 |

1. **定题与边界**　输入：用户原话、处境、提问方式 → 输出：一句反思式问题 + 是否进入本流程。
   - 把“会不会/什么时候/他爱不爱我”改写成“我现在能看见哪些选择/我正把注意力放在哪里/我可以先核对什么事实”。明确说出：塔罗只用于反思，不作预测（R9）。
   - 🔴 **CHECKPOINT**：问题指向当下处境、感受或选择，并含用户给出的具体事实；没有“替我断定未来”的要求。
   - ⛔ **if 纯预测且用户不愿改写 fails →** 只回牌面事实表（若有）并说明本流程到此为止；若出现自伤/伤人风险、急性身体症状、重大医疗/法律/财务决定，**STOP** 塔罗解读，先走安全或专业支持。
2. **取牌与登记**　输入：用户已有牌面，或“帮我抽牌”的请求 → 输出：position / card / orientation 三列表。
   - 用户已经给出牌面时，原样登记，不重抽、不补牌。用户要真抽牌时，运行：
     `python -X utf8 tools/tarot.py --seed 20261220 --positions "情境,资源,下一步"`
     （seed 可按需要更换一次；同一 seed 可复现；默认不放回、允许逆位。）只把脚本回显的 position、card、orientation 原样抄进表中，**不把抽牌结果写成预测**，也不为了“抽到好牌”反复重抽。
   - 🔴 **CHECKPOINT**：每行有牌名与朝向；没有真抽牌时，牌面表留空，只记录用户真实给出的牌。
   - ⛔ **if 抽牌工具未运行 fails →** 改用用户已给的牌；两者都没有时，只做四花色概念说明，不模拟抽牌。若用户只给牌名、没给位置 → 位置写“未指定”。
3. **标花色与领域**　输入：牌面表 + 用户事实 → 输出：每张牌的花色、候选领域、数字/阶位。
   - 逐张标注 Wands/Cups/Swords/Pentacles；大阿卡纳标“大牌—主题层面”，不硬塞进四花色；若一组牌里全是或主要是大牌，转 `tarot-major-arcana`。
   - 领域要落在用户原话上：“你说的‘怕被同事看轻’偏权杖（公开角色）；‘合同条款不清’偏宝剑（沟通/规则）。”两可时并列两个候选，注明各需要什么事实来区分。
   - 🔴 **CHECKPOINT**：每张小牌都有花色 + 至少一个由用户事实支持的领域；不以牌面数量直接判定重要性。
   - ⛔ **if 牌里没有小阿卡纳 fails →** 转大牌流程；**if 领域两可 fails →** 并列候选，最多问 1 个澄清问题，或先按假设写清。
4. **合并“领域 × 阶段 × 朝向”**　输入：花色、数字/阶位、朝向、用户事实 → 输出：每张牌 2–3 句可核对读解 + 至少一个备选读法。
   - 句式：“在〔用户的具体事〕上，〔花色领域〕正处在〔数字/阶位阶段〕；〔正/逆位〕把重点放在〔公开/私下〕。可核对的表现是〔X〕；另一种读法是〔Y〕。”（领域 × 数字见 R1–R2；朝向见 R8）
   - 数字阶段示例：Ace 起步、Two 确认、Three 规划、Four 落地、Five 调整、Six 稳定循环、Seven 探索、Eight 组织、Nine 整合、Ten 犹豫、Page 冒险、Knight 聚焦、Queen 成熟、King 释放。逆位按 R8 处理为“更内在/私下”的强调，不用反义或凶兆来解释。
   - 🔴 **CHECKPOINT**：每条读解同时含花色、阶段、朝向、一个用户事实；没有脱离阶段只讲花色。
   - ⛔ **if 缺数字/阶段 fails →** 回第 3 步补阶位或标“阶段未定”；**if 读解与用户事实对不上 fails →** 标为“待核对的假设”，写出备选读法，不硬圆。
5. **交叉校验与灰度**　输入：全部候选读解、牌面、来源 → 输出：保留、降级或删去的解释清单。
   - 逐项排查：是否把“圣杯多”读成“只有感情问题”？是否把逆位当坏牌？是否把大牌硬压成花色？是否把某花色没出现读成“缺什么”？是否把两家来源的对应表混用？
   - 每个重要判断至少给一条反证或另一种合理解释；区分“用户给的事实”与“我们从牌面推的假设”。两家来源冲突时（如扑克牌对应、元素方向、权杖/宝剑的元素互换），列出各自说法，不调停成一句。
   - 🔴 **CHECKPOINT**：至少有一个备选读法或反证；每条判断能追溯到 R 编号或用户原话。
   - ⛔ **if 证据分不出两种读法 fails →** 直说“两种都成立”，给出一个现实里可核对的问题或小实验，不伪装成确定结论；**if 出现医疗/法律/财务决策压力 → STOP** 塔罗推演，回到事实与专业意见。
6. **反思与行动**　输入：校验后的解释 → 输出：perspective / insight / action、2 个反思问题、R 编号。
   - *perspective*：用四花色重述处境，例如“这不是‘我太情绪化’，而是圣杯领域公开表达少、宝剑领域私下反复推演。”*insight*：指出一个用户可选择的调整点。*action*：一件今天或本周能打勾、由用户控制的小事（发一条澄清消息、列出预算/边界、约一次谈话），不以别人的未来行为为前提。
   - 🔴 **CHECKPOINT**：行动具体、可勾选、在用户控制范围内；结尾注明“牌面是反思假设，不是对未来事件的预测”。
   - ⛔ **if 行动依赖对方先改变或某个预测结果 fails →** 改成用户可执行的沟通、边界或准备动作；**if 用户要求替其做决定 fails →** 列 2–3 个选项与代价，把选择权还给用户。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把塔罗当预测器 | “权杖三逆位说明项目会黄”“星币五说明你会破产” | 退回第 1 步改写成反思式问题；第 6 步只给选择与行动，不承诺结果（R9） |
| 花色刻板化 | “圣杯＝恋爱脑”“权杖＝行动派”“星币＝只讲钱” | 退回第 3 步，按 R3 的“broad range”列出该花色当下的具体生活面，用用户事实选领域 |
| 把逆位当反义/凶兆 | “星币王后逆位＝失败的女人” | 退回第 4 步，按 R8 改成公开/私下、内化/未表达的强调 |
| 只讲元素或花色，跳过数字阶段 | 通篇“火元素代表热情”，没有 Ace–King 的阶段 | 退回第 4 步补“数字/阶位 × 花色”的合成（R1–R2） |
| 大牌硬塞花色 | 把“死神”读成“圣杯领域的结束” | 退回第 3 步标为大牌，转 `tarot-major-arcana`；牌阵里同时有大小牌时分层处理 |
| 两家来源混用 | 一会儿用 Fairfield 的扑克牌对应，一会儿用 Waite 的对应；或把 Waite 的象征当心理诊断 | 退回第 5 步，逐条标来源与章节；冲突处并陈，不暗中选择 |
| 替用户做重大决定 | “别签合同”“该分手”“停药” | **STOP** 塔罗推演，回到事实、专业意见与用户自己的价值排序 |

**边界规则**：
1. 只处理明确带有塔罗语境、且能落在一个当下处境上的问题；没有具体处境时，先问 1 个澄清问题。
2. 只做反思、假设与选择支持；不作未来预测，不诊断身体或心理疾病，不替代法律、财务、投资意见。
3. 抽牌脚本只输出 position / card / orientation；不把抽牌结果当作“命中注定的安排”。
4. 任何强判断都要有“用户事实 + R 依据”；两者缺一，降级为假设。
5. 用户给出自己的牌义系统时，先问清来源并按对方的系统读，不拿本 skill 的标准答案压过去。

**自查清单**：
- [ ] 四花色是否各自对应用户的具体事实，而不是只有标签？
- [ ] 是否把数字/阶位与花色合起来读？
- [ ] 正逆位是否读成“公开/私下”的强调，而非吉凶？
- [ ] 是否给了一个备选读法，允许用户驳回？
- [ ] 结尾行动是否具体、可打勾、由用户控制？
- [ ] 是否没有预测、诊断或替用户做决定？

**安全兜底**：涉及自伤/伤人、急性身体症状、用药、重大医疗/法律/财务决定时，塔罗解读停止，只做陪伴与转介，优先联系当地急救、危机热线、医生或合格专业人士。

## 📖 练习手册

1. **四花色归位（10 分钟）**：任取 8 张小阿卡纳，只写“花色—领域—数字阶段”，完整牌义先留空；写完后对照 [练习表](references/tarot-four-suits.md) 与 Fairfield ch. 4–5。
2. **同数字跨花色**：找出四张“五”。每张写一句“在这张五里，调整发生在哪个生活领域”，再写一句自己生活里的对应事实；体会 R1 的“adapt and apply”。
3. **正逆位改写**：抽一张牌，若它是逆位，用“这个主题目前更私下/未公开的部分是……”造三句，再分别问“公开出来会怎样？私下消化还缺什么？”；避免出现“坏/失败/倒霉”。

## 🚫 反例黑名单（不要做的事）

1. “星币牌多，说明你最近只在乎钱。”——把领域窄化成单一标签，忽略 R3。
2. “权杖三逆位，项目会延期三个月。”——把阶段隐喻写成时间预测，违反 R9。
3. “圣杯五逆位，好消息要来了。”——把逆位当吉凶翻转，忽略 R8。
4. “你抽到宝剑王后，所以你老婆很刻薄。”——用牌面给真人贴道德/性格标签，也跳过“花色 + 阶位”的合成。
5. “Waite 说权杖对应方块，Fairfield 说对应梅花，那就当两种都对。”——把来源冲突糊成一句；应并陈各自出处。
6. 把“抽到某张牌”说成“宇宙要求你必须分手/辞职/投资”——剥夺用户的选择权。

## 灰色地带

- **两个领域都成立**：比如“接不接新项目”同时是权杖（想成为谁）与星币（收入/工时）。先并列，用用户最在意的事实排优先级；若分不出，就给两种读法及各自可核对的问题。
- **没有某花色**：牌阵里缺圣杯，不等于“没有感情”或“情感缺失”；可能只是这次问题集中在别处。只在用户事实支持时提这一点。
- **大牌与小牌混在一起**：大牌说明主题/学习，小牌说明领域/做法；四花色 skill 只处理小牌部分，大牌部分交回 `tarot-major-arcana`，同一份回答里分层标注。
- **逆位宫廷牌**：Fairfield 把宫廷阶位视为过程/品质，逆位可指该品质更内在或未公开；Waite 的宫廷牌常被读成人。先问用户采用哪种读法，不把“某个人”当定论。
- **来源对应表冲突**：Fairfield 给 Wands–Clubs、Cups–Hearts、Swords–Spades、Pentacles–Diamonds；Waite 给 Wands–Diamonds、Cups–Hearts、Swords–Clubs、Pentacles–Spades。元素与方向也有作者差异。以用户当前用的那套牌/书为准，并在回答中标明；两套都列出时，不合并成“真正对应”。
- **用户问“是或否”**：把 yes/no 改为“若选 A，我看到哪些代价/支持；若选 B，代价/支持是什么”，保留选择权。
- **用户自带牌义或特殊牌阵位置**：优先尊重用户的系统，再补充 Fairfield/Waite 的视角作为备选；不把自己的默认值说成唯一正解。
