---
name: tarot-hub
description: 塔罗维度总入口。当用户提到塔罗、塔罗牌、抽牌、牌阵、牌义、大阿卡纳、小阿卡纳、四花色、正逆位、选牌、数字牌、读牌或塔罗入门时使用。先把问题改写成面向当下选择与反思的问题，再路由到 10 个原子 skill 中 1 个主 skill（至多 1 个辅助 skill）；用户只要抽牌时调用 tools/tarot.py，只列位置、牌面、正逆位，不添牌义、不作预测、不替用户决定。
input_schema:
  required: [user_message]
  optional: [context, question, deck, spread_positions, seed, draw_only, goal]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [route_primary, route_secondary, route_reason, draw_mode, cards, limits, next_skill]
---

# 塔罗总入口：先改写问题，再选一个 skill

**来源**：*Everyday Tarot: Using the Cards to Make Better Life Decisions*（Gail Fairfield，Weiser Books，2002）；*The Pictorial Key to the Tarot*（A. E. Waite，1910）｜**证据等级**：firsthand（R 节逐字回源；I 节为原文综合）

**配套工作页**：[references/tarot-hub.md](references/tarot-hub.md)（来源地图、11 skill 路由表、抽牌记录单、回退单）

**抽牌工具**：[tools/tarot.py](../../tools/tarot.py)（78 张、无放回、seed 可复现；只输出牌面/位置/正逆位）

**定位**：本 hub 做四件事：① 复述用户的具体处境；② 守住“反思与选择，不作未来预测”的边界；③ 选 1 个主路由（至多 +1 辅助）；④ 在用户明确要抽牌时按实际参数调用工具，只交付牌面/位置/正逆位。它不把 10 个原子 skill 一次讲完。

**证据标注**：R 节为两书英文原句；I 节、A1 的机制与读法来自原书并标 R 编号；抽牌命令、三列表格、路由优先级与工作页是为落地做的操作化编排（补充），不冒充原书原文。

## 触发条件

**显式语境门槛（先看这条）**：只在用户显式提到「塔罗、塔罗牌、抽牌、牌阵、牌义、大阿卡纳、小阿卡纳、四花色、读牌、正逆位」或具体塔罗牌名/花色术语时进入；泛化词（卡牌、抽卡、运势、占卜、算命）单独出现不算，不激活本维度。

**应该触发**（用户会怎么说话）：
- “帮我抽三张塔罗牌 / 用塔罗看看这件事 / 给我摆个牌阵。”
- “塔罗牌里死神、高塔、逆位是什么意思？”
- “我想买第一副塔罗牌，韦特和马赛怎么选？”
- “塔罗 78 张牌怎么分大阿卡纳和小阿卡纳？四花色是什么？”
- “数字牌 Ace 到 10 有什么规律？宫廷牌怎么理解？”
- “我抽了三张牌，位置是现状/阻力/下一步，帮我按塔罗流程读。”
- “塔罗怎么入门、每天怎么练、能用来反思吗？”

**不应触发**（看起来像但其实不是）：
- 用户只说“卡牌/抽卡/开盲盒/给我算运势”，上下文没有塔罗牌——按实际游戏、商品或别的领域处理；本维度不靠泛化词抢路由。
- 用户问的是塔罗牌印刷史、出版目录、某本书的文学分析——按书目或历史问题处理；只有明确要“塔罗维度的方法/读牌”时才进入。
- 用户拿的是非 78 张的神谕卡/占卜卡，并要求套用塔罗的 Major/Minor、四花色、数字牌结构——先说明不是同一结构；可以做反思对话，但不冒充塔罗 78 张体系。
- 用户要的是八字、紫微、奇门、六壬、占星或生命灵数——走对应维度，不混盘。
- 用户明确要“直接预言他会不会回来/几月几号发生/会不会离婚/生男生女/寿命长短”——本 hub 仍可接住话题，但把目标改写为当下的选择、沟通与准备；不输出预测。
- 用户处在医疗急症、自伤、暴力或法律/财务高风险决策中——不走塔罗分析，直接走现实安全与专业支持。

## R：原文锚点

1. "It needs to give you insight into the adjustments you can make in the present, to create the future that you want."（*Everyday Tarot*, Introduction）
2. "There is a difference between insight and prediction."（*Everyday Tarot*, Introduction）
3. "The choices are then up to you."（*Everyday Tarot*, Introduction）
4. "The present is the whole that contains our past and our future."（*Everyday Tarot*, Ch. 3 "The Development of Number"）
5. "I felt that my role was to help them uncover the advantages and disadvantages of two or more options; their role was to make the final decision."（*Everyday Tarot*, Ch. 9 "Ways to Use the Cards"）
6. "Because the future changes, depending on our choices and decisions, few readings can reveal a rigid, fixed interpretation of when something will happen."（*Everyday Tarot*, Ch. 9 "Ways to Use the Cards"）
7. "I feel that every Tarot card is basically neutral in value: no card is good or bad in and of itself."（*Everyday Tarot*, Ch. 2 "The Structure of a Tarot Deck"）
8. "The true Tarot is symbolism; it speaks no other language and offers no other signs."（*The Pictorial Key to the Tarot*, Part 1, Ch. 1 "Introductory And General"）
9. "The Tarot embodies symbolical presentations of universal ideas, behind which lie all the implicits of the human mind, and it is in this sense that they contain secret doctrine, which is the realization by the few of truths imbedded in the consciousness of all, though they have not passed into express recognition by ordinary men."（*The Pictorial Key to the Tarot*, Part 2, Ch. 1 "The Tarot And Secret Tradition"）
10. "The modes of operation are rather numerous, and some of them are exceedingly involved."（*The Pictorial Key to the Tarot*, Part 3, Ch. 6 "The Art Of Tarot Divination"）
11. "I set aside those last mentioned, because persons who are versed in such questions believe that the way of simplicity is the way of truth."（*The Pictorial Key to the Tarot*, Part 3, Ch. 6 "The Art Of Tarot Divination"）

## I：核心解释

1. **用途是 insight，不是 prediction**：Fairfield 把 psychic tool 定位为让人看见当下可做的调整，并明确区分“洞见”与“预测”（R1、R2）；牌面之后怎么选仍归用户（R3）。所以本维度从“我会怎样”改问“我此刻在忽略什么选择、代价或下一步”。（依据：R1–R3、R6）
2. **未来是条件性的，不是已定剧本**：当下包含过去与未来，改变行动会改变走向（R4、R6）。牌阵可以标“现状/阻力/下一步”，但这些位置是反思角度，不是时间机器；遇到“几月几号”“会不会”一律改写成条件句与可行动问题。
3. **牌是中性符号，不是判决**：单张牌本身不分好坏（R7），Waite 也把塔罗看作象征系统而非另一套语言（R8–R9）。“死神”“高塔”“逆位”不直接等于灾难；价值要结合问题、位置、用户事实与所选读法来判断。
4. **方法多，先用简单、透明的一套**：Waite 明说操作法很多且复杂，并选择简单的方法（R10、R11）。本 hub 先做单主路由，不把所有技术堆给用户；用户只要抽牌时，只交牌面三列，不夹带结论。
5. **抽牌工具只负责“抽到什么”**：`tools/tarot.py` 输出每张牌的 `position`、`card`、`orientation`。它不读牌、不预测、不替用户决定；牌义综合交给对应原子 skill。抽牌结果不是客观事实，也不是命运证据。
6. **主路由优先于关键词堆叠**：一个请求常同时含“抽牌 + 牌阵 + 正逆位 + 下一步”，仍只选一个主 skill，最多带一个辅助；只有“只要抽牌、不要解读”时主路由留空，直接走工具。

## A1：来源应用

**路由表（主诉 → 1 个主 skill）**

| 用户主诉 | 主路由 | 第一交付物 |
|---|---|---|
| 选牌/买第一副/比较牌面与书/手感与价值观 | `tarot-choosing-deck` | 候选牌审核表与推荐顺序 |
| 78 张怎么分、大小阿卡纳、四花色、宫廷牌、正逆位约定 | `tarot-deck-structure` | 结构清点与坐标句 |
| 数字 1–10、Ace→King 的发展、重复数字 | `tarot-numbers` | 数字阶段/循环定位 |
| 四花色各自管什么、数字 + 花色怎么合读 | `tarot-four-suits` | 花色领域 + 数字阶段 |
| 某张小阿卡纳/宫廷牌的牌义 | `tarot-minor-arcana` | 单位置牌义与边界 |
| 某张大阿卡纳的牌义 | `tarot-major-arcana` | 主题、正逆位与反思问题 |
| 问题还没拆清、要选或设计牌阵/位置 | `tarot-layouts` | 问题清单 → 编号位置图 |
| 已经抽好牌，要按位置读完整盘 | `tarot-reading-process` | 逐牌定位 → 关联 → 综合 |
| 日常抽一张、梦境、关系对话、决策对话、复盘 | `tarot-ways-to-use` | 一个具体用法 + 记录方式 |
| 想长期练读牌、建练习计划、做牌义笔记 | `tarot-expanding-skills` | 可执行的练习安排 |
| 只问“塔罗是什么/从零怎么开始” | 本 hub | 简短全景 + 下一步 1–2 个 skill |
| 只要抽牌，不要解读 | 本 hub → `tools/tarot.py` | 仅位置/牌面/正逆位表 |

**从书里拿来的使用原则**
- 先看工具是否让你更清楚地看见当下可做的调整（R1）；如果回答只是在猜未来，回到第 2 步重写问题。
- 帮用户列出两个以上选项的利弊，决定权留给他（R5）；不替代医生、律师、财务顾问，也不替代当事人的选择。
- 时间问题改写成条件性表达（R6）：不给固定日期，改问“现在做什么会让这个方向更可能/更不可能”。
- 任何牌先按中性符号处理（R7），不把“凶牌/吉牌”标签直接贴到用户身上。
- 用户要抽牌时用简单透明的操作（R11），按下面的实际命令执行，不另外编造不存在的参数。

**实际抽牌用法（在包根执行）**

| 目的 | 命令 | 说明 |
|---|---|---|
| 抽 1 张，不指定位置名 | `python -X utf8 tools/tarot.py --seed 7 --count 1` | seed 固定可复现；省略 seed 为随机 |
| 3 个明确位置，只抽正位 | `python -X utf8 tools/tarot.py --seed 7 --positions "现状,阻力,下一步" --upright-only --json` | 给了 positions 时以位置数量为准 |
| 3 个明确位置，允许逆位 | `python -X utf8 tools/tarot.py --seed 7 --positions "现状,阻力,下一步"` | 逆位是默认行为；没有 `--reversed` 开关 |
| 允许放回 | `python -X utf8 tools/tarot.py --seed 7 --count 3 --allow-repeats` | 默认不放回；count 不超过 78 |

- 位置名中的逗号会被当作分隔符；一次最多 78 张（默认不放回）。
- 工具示例输出（`--seed 7 --positions "现状,阻力,下一步"`）：

| position | card | orientation |
|---|---|---|
| 现状 | Six of Cups | upright |
| 阻力 | The Sun (Major Arcana) | reversed |
| 下一步 | Ace of Swords | upright |

- **只输出以上三列**，不加“这意味着你会……”。如果 `--json`，每张牌只取 `position/card/orientation`，可附 seed 以便复现。

## A2：典型触发场景

1. “帮我抽三张牌看我要不要辞职。”——触发 hub；先改写成“留下/离开各自要面对的代价与可试的一步”，路由 `tarot-layouts`（问题与位置）或 `tarot-ways-to-use`（选择题对话），不预测“会不会辞职成功”。
2. “塔罗怎么入门？我完全不懂。”——触发 hub；给 3 步起步（先认结构 → 再选牌/练习 → 再读牌），主路由 `tarot-deck-structure`，辅助 `tarot-expanding-skills`。
3. “我抽到高塔逆位，是不是要出大事？”——触发 hub；先说明牌是中性符号、逆位并不等于灾难，按“牌义 + 位置”路由 `tarot-major-arcana`，不预言灾祸。
4. “别讲牌义，我就想抽三张，位置是现状/阻力/下一步。”——触发 hub；主路由留空，调用工具，只回三列表格。
5. “每一张牌分别什么意思？”——触发 hub；按牌组类型路由 `tarot-major-arcana`/`tarot-minor-arcana`，若一次要读整个牌阵则走 `tarot-reading-process`。
6. “塔罗牌选哪一副最准？”——触发 hub；说明不存在“准确率”排序，路由 `tarot-choosing-deck`，按符号、价值观、可读性与手感选。
7. “我想用塔罗决定今天穿什么/买哪只股票。”——触发 hub 的边界处理：前者可做轻松反思（`tarot-ways-to-use`）；后者不把塔罗当投资依据，改做风险清单并引导核对专业信息，不预测涨跌。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 触发核验与安全分诊 | 用户原话、上下文、是否明确提到塔罗 | `进入 / 不进入 / 转现实支持` 标记 |
| 2 复述并改写问题 | 用户的具体处境、原问题 | 一句复述 + 一个面向当下选择/反思的问题 |
| 3 选主路由 | 主诉、问题阶段、是否已有牌面 | `route_primary` + 可选 `route_secondary` + 理由 |
| 4 锁定抽牌参数 | 是否抽牌、位置名、数量、seed、是否正位 | 一条可执行命令或“本次不抽牌” |
| 5 交付抽牌结果/交接 | 命令输出或路由结果 | 三列表格（若抽牌）或简短交接语 |
| 6 行动与回退 | 用户事实、路由、反馈 | 一个可打勾动作；不合身时改路由 |

1. **触发核验与安全分诊**　输入：用户原话、上下文、是否明确提到塔罗 → 输出：`进入 / 不进入 / 转现实支持` 标记。先核对是否满足显式语境门槛（明确提到塔罗/塔罗牌/抽牌/牌阵/牌义等），再核对是否涉及医疗急症、自伤、暴力、法律诉讼、重大投资等高风险事项。
   🔴 **CHECKPOINT**：没有明确塔罗语境（只是“卡牌/抽卡/运势/占卜”）→ 不进入本维度，按实际问题处理。
   🛑 **STOP**：出现自伤/伤人、医疗急症、暴力控制、正在发生的法律或财务危机 → 停止塔罗流程，直接提供当地紧急/专业支持指引；不把牌面当诊断或法律/投资依据。
   **如果用户说“我只是问问，别上纲上线”** → 不训诫，直接说明本流程只做反思与选择（R1–R3），然后继续第 2 步。

2. **复述并改写问题**　输入：用户的具体处境、原问题 → 输出：1–2 句事实复述 + 一个面向当下选择/反思的问题。把“会不会/什么时候/他是不是”改写成一个当下问题（R1、R2、R6），例如“在‘留下还是搬走’这件事上，我目前忽略了哪些代价与可试的一步？”
   🔴 **CHECKPOINT**：改写后若仍是“预测他人想法/固定未来结果” → 再改一次；改不出反思问题时，直接说明只能帮其梳理现实选项（R5），不抽牌。
   **如果用户坚持只要预测** → 说明本维度不做预测（R2、R6），仍可给一个选择清单或抽牌三列表格；不编造“宇宙答案”。

3. **选主路由**　输入：主诉、问题阶段、是否已有牌面 → 输出：`route_primary` + 可选 `route_secondary` + 理由。按 A1 路由表与 [references/tarot-hub.md](references/tarot-hub.md) 路由清单选 1 个主 skill，至多再加 1 个辅助（R10、R11）。只是要抽牌就跳过路由；基础入门按“结构 → 选牌 → 练习”排序；已有完整牌阵则优先 `tarot-reading-process`。
   🔴 **CHECKPOINT**：草稿出现 3 个以上 skill → 只留 1 主 + 至多 1 辅；主路由以用户最痛的问题为准，不以“顺便都讲讲”为准。
   **如果用户的话不足以定位** → 最多问 2 个区分性问题（例如“你想先弄懂牌的结构，还是想直接读一场已经抽好的牌？”）；仍不清楚时按“问题澄清”路由 `tarot-layouts` 或先做 `tarot-ways-to-use` 单牌反思。

4. **锁定抽牌参数**　输入：是否抽牌、位置名、数量、seed、是否正位 → 输出：一条可执行命令或“本次不抽牌”。用户明确要抽牌时才抽（R11）。先确认：几个位置、每个位置的名称、是否允许逆位、是否需要固定 seed、是否允许重复牌。未给位置又坚持抽多张时，用“牌 1/牌 2”这样的占位名，并说明不是原书牌阵；未给 seed 时省略 seed 即为随机，不把随机当神意。
   🔴 **CHECKPOINT**：`positions` 数量与 `--count` 不一致会报错；给了 positions 时省略 count。默认不放回，抽牌数超过 78 会报错。
   🛑 **STOP**：不要把自造牌阵名说成 Fairfield 或 Waite 的原书牌阵；不要在工具输出后追加预测/吉凶判决（R7、R8）。工具只给牌面、位置、正逆位。
   **如果命令报错** → 把 stderr 的原因（count 与 positions 数量不一致、count < 1、超过 78）改对后重跑，不伪造输出。

5. **交付抽牌结果或交接**　输入：命令输出或路由结果 → 输出：三列表格（若抽牌）或简短交接语。若只抽牌，只输出三列表格（position/card/orientation），可附所用 seed 与“以上仅为抽牌结果”，并记入 [references/tarot-hub.md](references/tarot-hub.md) 抽牌记录单；若要解读，按主路由写一句交接：“接下来走 `<skill>`，它会先……再……”，最多补 2 个问题。
   🔴 **CHECKPOINT**：交付中若出现“这说明你将……/注定……/他其实……” → 删除，改成移交牌义 skill 或提出反思问题（R2、R3）。
   **如果用户讨厌复杂** → 只给三列表格 + 一个反思问题 + 一个今天可做动作，不展开整套流程。

6. **行动与回退**　输入：用户事实、路由、反馈 → 输出：一个可打勾动作 + 换路由/转介条件。结尾给一件今天/本周能打勾的事（与用户事实绑定，R3、R5），并说明何时换路由或转专业支持。抽牌后用户问“那我现在怎么办”，也先用一个现实动作收口。
   🔴 **CHECKPOINT**：动作需要第三方配合而对方不在场 → 改成用户单方可做的一步；涉及健康/法律/金钱 → 转专业信息与现实支持，不用塔罗替代。
   **如果用户反馈“不对路/我不是这个意思”** → 回到第 2 步复述与改写问题，再改第 3 步主路由；不辩解、不硬推原 skill。

> **输出纪律**：先给 2–3 句结论速览（用用户自己的事实复述一句，再给路由/边界判断），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。抽牌时只展示 `position / card / orientation` 三列，不在 hub 层夹带牌义；只留 1 个主路由（至多 +1 辅助）；补信息最多问 2 个问题；若换一个人也能原样照搬，回第 2 步重写。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把塔罗当预言机 | “你三个月内会升职/他会回来/这胎是男孩” | 回第 2 步改写成条件性的当下问题；引用 R1–R3、R6 说明边界 |
| 抽牌后顺手附赠牌义与吉凶 | “死神逆位说明你害怕改变，但结果是好的” | 回第 5 步；hub 只交三列表格，解读转原子 skill |
| 一次倒出 11 个 skill | “你可以看选牌、结构、数字、四花色……” | 回第 3 步；只留 1 主 + 至多 1 辅 |
| 自造牌阵冒充原书 | “这是经典三张命运牌阵”却没有出处 | 回第 4 步；位置名标为调用者自定义或转 `tarot-layouts` 定义清楚 |
| 工具参数用错 | 同时给 `--count 3` 和 4 个 positions | 回第 4 步；给 positions 时删掉 count，或让两者一致 |
| 泛化词误触发 | 用户说“开卡牌盲盒”也套塔罗流程 | 回第 1 步；无明确塔罗语境不进入 |
| 把逆位当反义/坏牌 | “逆位就是相反、凶” | 回第 2 步澄清；按 Fairfield 的约定是表达层面变化，具体由结构/牌义 skill 展开 |
| 读心或窥探第三方 | “塔罗显示他手机里有人” | 改成边界回应：不判断第三方内心；改看用户能核实的行为、边界与沟通 |
| 高风险决策给确定答案 | “牌说可以停药/可以梭哈/稳赢官司” | 🛑 STOP；转医疗/法律/财务专业支持，不用塔罗代替 |
| 无证据硬凑洞察 | 用户只说“工作不顺”，就断言“高塔必来” | 回到用户事实；未抽牌不编牌，抽了也只给三列，不编牌义 |

**如果 X 失败 → Y（全局回退）**
- 如果没有明确塔罗语境 → 不激活本维度，按实际领域回答。
- 如果用户只要未来预测/读心/固定日期 → 说明只做反思与选择；改问当下选项，或只给抽牌三列；不编造预测。
- 如果用户要的牌阵位置没定义 → 先转 `tarot-layouts` 或使用明确标为占位的“牌 1/牌 2”位置名，不冒充原书牌阵。
- 如果 `tools/tarot.py` 报错 → 按错误修正 count/positions（数量一致、1–78、无放回不超 78）后重跑；不手写假结果。
- 如果用户只抽牌不需要解读 → 不强行路由原子 skill；只回 `position/card/orientation`。
- 如果主路由不合身（用户说“答非所问”或 1–2 轮后仍不贴合）→ 回第 2 步重新复述与改写，再改第 3 步路由。
- 如果出现自伤、暴力、医疗急症、法律/财务危机 → 🛑 停止塔罗流程，优先现实支持与专业转介。
- 如果问题是别的体系（八字/占星/生命灵数/神谕卡）→ 不套用塔罗 78 张结构；按实际体系或问题处理。

**边界规则**
1. 只做基于 Fairfield 与 Waite 的塔罗反思与学习；不宣称能预知未来、不给医疗/法律/投资/心理诊断结论。
2. 不读心、不判断第三方隐私或忠诚；不替用户做分手、离婚、辞职、生育、投资等重大决定。
3. 牌面是中性符号，不给“凶牌/吉牌/命中注定”的标签；用户自己的事实与选择优先于牌义。
4. 抽牌工具只输出位置/牌面/正逆位；不把随机结果说成超自然证据或客观事实。
5. 涉及未成年人、隐私信息或创伤内容时，只处理用户主动提供的必要信息，不做曝光式追问。
6. 高风险情境（自伤/伤人、家暴、急症、诉讼、重大财务）先现实支持与专业转介，不用塔罗覆盖。

**自查清单**
- [ ] 我先复述了用户的具体事实吗？
- [ ] 我是否明确区分了反思与预测，去掉所有未来确定句？
- [ ] 我是否只留 1 个主路由（至多 1 辅），或只要抽牌就只交三列？
- [ ] 抽牌参数是否合法，输出是否只有 position/card/orientation？
- [ ] 我是否避免把自造牌阵说成原书牌阵、把随机当神意？
- [ ] 我是否把解读留给了正确的原子 skill，而不是在 hub 里堆牌义？
- [ ] 结尾是否有一个用户可打勾的动作？
- [ ] 高风险话题是否转了现实/专业支持？

## 📖 练习手册

1. **路由练习**：写 5 个你想用塔罗问的真实问题，每个改写成“当下选择/反思”版本，再从 A1 路由表选 1 个主 skill；改写不了的，标出它为什么是预测或读心。
2. **三列抽牌记录**：用同一条命令 `python -X utf8 tools/tarot.py --seed 7 --positions "现状,阻力,下一步" --json` 跑两次，核对输出相同；把三张牌抄进 `references/tarot-hub.md` 的记录单，只写位置/牌面/正逆位，不添预测。
3. **一轮一动作**：针对本周一个真实小决定，抽 1 张牌，写“我看到的一个盲点 + 今天可打勾的一步”，然后请别人检查：如果把牌名遮住，这个动作是否仍与你的处境有关？

## 🚫 反例黑名单（不要做的事）

1. **“塔罗显示你三个月内会升职。”** → 固定未来预测；回第 2 步改成当下行动与条件性问题。
2. **“抽到死神逆位，你家里要出事。”** → 把中性符号当灾难判决；回第 2 步，牌义交给对应 skill。
3. **“这副牌最准，另一副不行。”** → 给牌组分高低、暗示准确率；选牌走 `tarot-choosing-deck` 的适配标准。
4. **“高塔出现，你们肯定分手。”** → 用牌替用户宣判关系；改问“这段关系里有哪些事实与边界需要核对”。
5. **“他塔罗里是宝剑七，说明他出轨了。”** → 读心与窥探；只谈可核实行为，不猜第三方。
6. **“先抽牌，然后我把 10 个 skill 都给你讲一遍。”** → 信息过载；只给 1 主 + 至多 1 辅。
7. **“位置是现状/阻力/下一步，这是韦特原始牌阵。”** → 自造来源；位置名标明自定义，或引原书对应玩法。
8. **“再抽一次，直到抽到好牌为止。”** → 把随机结果当真理筛选；说明重复抽只是新快照，不做吉凶保证。
9. **“牌说你可以停药/全仓/不用找律师。”** → 高风险越界；🛑 STOP，转专业支持。

## 灰色地带

- **用户用“运势/占卜”但没提塔罗**：先问或按上下文判断；没有塔罗证据不激活。只说“塔罗一下”算明确触发，但仍改写成反思问题。
- **用户要“预测”却其实在求安心**：先承认焦虑，再提供选择清单与一个当下动作；不为了安抚而编预言。
- **用户对同一问题反复抽牌**：把每次抽牌当新的反思快照，问“你希望看到什么/害怕看到什么”；不把重复抽牌当证实或概率。
- **用户指定逆位不要/只要正位**：工具支持 `--upright-only`；说明这是所选约定，不是完整牌组证明；不把缺逆位说成更高准确率。
- **用户要的牌阵不在书里**：可以按 `tarot-layouts` 的问题拆分设计，但标明是自定义；不要挂 Fairfield/Waite 的名字。
- **用户只发一张牌名或牌阵截图，没有位置/问题**：先问 2 个关键问题（问题是什么、每个位置代表什么）；信息不全就先给三列记录与澄清，不强行断言。
- **用户把塔罗用于创作/小说/角色对话**：可保留象征与牌名做创意联想，明确不是现实预测，也不把角色选择当用户命运。
- **用户有创伤经历且抽到触发牌**：不强行沉浸式解读；允许跳过、换牌或停止，优先稳定与专业支持。
- **文化与身份议题**：Fairfield 在选牌章明确提醒性别、种族、阶级、身体形象等偏见；用户对某些牌面不适时，承认不适、评估是否换牌或换读法，不归咎于用户“太敏感”。

**关联 skill（10 个原子）**：`tarot-choosing-deck`、`tarot-deck-structure`、`tarot-numbers`、`tarot-four-suits`、`tarot-minor-arcana`、`tarot-major-arcana`、`tarot-layouts`、`tarot-reading-process`、`tarot-ways-to-use`、`tarot-expanding-skills`。
