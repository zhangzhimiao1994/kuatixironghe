---
name: jung-shadow-evil
description: 荣格「Shadow→Reclaim（阴影/投射/良知与恶）」轴线。当用户从「我黑暗的那部分」「我恨到想毁掉的人」「我总在背后评判的某类人」「我做过的我自己都看不起的事」任一入口进入、问「我是不是个坏人」「为什么那么讨厌某一类人」时使用；按强度三级安全筛查、最强情绪入口定位、可驳回投射回收、责任三栏归属、集体维度与良知对话及有产出的共处动作六步工作。不作道德裁判、不替代精神科评估，日常一级场景不越级抛热线。
input_schema:
  required: [shadow_entry, object_of_hate_or_judgment, moral_distress]
  optional: [specific_deed, collective_or_news_trigger, forbidden_impulses, guilt_vs_shame]
output_schema:
  primary:
    projection_candidates: list
    reclaimed_elements: list
    responsibility_split: object
  secondary: [collective_dimension_note, conscience_vs_code_note, shadow_coexistence_action]
---

# Shadow→Reclaim：我恨的、我评判的、我不承认的那部分

**来源**：`sources/jung-collected-works.txt`（荣格全集 CW 9.1, 9.2, 10, 11）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜**配套参考**：[references/jung-shadow-evil.md](references/jung-shadow-evil.md)（R 引文源图、三级安全分级表、投射回收与责任三栏工作纸）

## 触发条件

**应该触发**（四个主诉入口任一即可，不要求身份危机，也不要求重复按钮）：
- **黑暗念头**：「我有时冒出很吓人的念头，我是不是个坏人？」
- **强烈恨意**：对某人恨到想报复或想让他消失（尚未实施）。
- **强烈评判**：「我为什么那么讨厌某一类人，私下越骂越上瘾？」
- **羞耻往事**：「我做过一件自己都看不起的事，夜里反复折磨自己。」
- 被身边人指出「你是在投射」而强烈冒犯或动摇。

**不应触发**：
- 被害妄想、幻觉驱动的「他们都在暗中害我」→ 转精神科评估。
- 正在实施或已详细计划真实伤害/违法行为 → 现实后果与法律/报警处置优先。
- 主诉聚焦「我=我的面具/角色吗」的身份危机 → 路由 `jung-persona-self`。
- 单纯人际沟通技巧调解。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/jung-collected-works.txt`（荣格全集 CW 9.1, 9.2, 10, 11）；出处标明卷号、段落号与源书页码；中文为工作译文。

1. "The shadow is a moral problem that challenges the whole ego-personality, for no one can become conscious of the shadow without considerable moral effort. To become conscious of it involves recognizing the dark aspects of the personality as present and real." — CW 9.2, ¶14（p5936）
   中译：阴影是挑战整个自我人格的道德问题，无人能不付出相当道德努力就意识到阴影；意识到它意味着承认人格阴暗面真实存在。
2. "These resistances are usually bound up with projections, which are not recognized as such, and their recognition is a moral achievement beyond the ordinary." — CW 9.2, ¶16（p5937）
   中译：这些阻抗通常与尚未被认出的投射相连，认出它们是非同寻常的道德成就。
3. "As we know, it is not the conscious subject but the unconscious which does the projecting. Hence one meets with projections, one does not make them. … Projections change the world into the replica of one's own unknown face." — CW 9.2, ¶17（p5937~5938）
   中译：投射并非意识主体所为，而是无意识所为；人只是「遇到」投射，而非「制造」投射。投射把世界变成人自己那张陌生面孔的复制品。
4. "The meeting with oneself is, at first, the meeting with one's own shadow. The shadow is a tight passage, a narrow door, whose painful constriction no one is spared who goes down to the deep well." — CW 9.1, ¶45（p5228）
   中译：与自己相遇最初是与自己阴影相遇；阴影是通往深井必经的窄门。
5. "Everyone carries a shadow, and the less it is embodied in the individual's conscious life, the blacker and denser it is. … if it is repressed and isolated from consciousness, it never gets corrected, and is liable to burst forth suddenly in a moment of unawareness." — CW 11, ¶131（p7371）
   中译：人人都带着阴影，它越不被纳入意识生活就越黑越浓；若被压抑隔绝，它永不修正，并易在无察觉时突然爆发。
6. "If the repressed tendencies, the shadow as I call them, were obviously evil, there would be no problem whatever. But the shadow is merely somewhat inferior, primitive, unadapted, and awkward; not wholly bad." — CW 11, ¶134（p7374）
   中译：阴影多半只是较低级、原始、不适应、笨拙的倾向，并非全然是恶。
7. "Such a man knows that whatever is wrong in the world is in himself, and if he only learns to deal with his own shadow he has done something real for the world." — CW 11, ¶140（p7379）
   中译：收回投射的人明白世上种种不妥也在自己之内，学会处理自己的阴影便已为世界做了实事。
8. "To confront a person with his shadow is to show him his own light. … Anyone who perceives his shadow and his light simultaneously sees himself from two sides and thus gets in the middle." — CW 10, ¶872（p6997）
   中译：让人面对阴影就是让他看见自己的光；同时看见阴影与光的人才能站到中间。
9. "The powers themselves are not evil, but in the hands of man they are an appalling danger—in evil hands. … Evil is terribly real, for each and every individual." — CW 10, ¶879（p7000）
   中译：恶对每一个个体而言都是极其真实的。
10. "besides the 'right' kind of conscience there is a 'wrong' one, which exaggerates, perverts, and twists evil into good and good into evil just as our own scruples do" — CW 10, ¶835（p6972~6973）
    中译：除了「对」的良知，还有一种会夸大、扭曲善恶的「错」的良知。
11. "The moment we so-called innocent Europeans cross the frontiers of our own continent we are made to feel something of the collective guilt that weighs upon it, despite our good conscience." — CW 10, ¶404（p6682）
    中译：即便个人问心无愧，人仍会感受到所处文明的集体罪责分量。

## I：核心解释

1. **阴影不等于「我是坏人」（R5–R6）**：阴影多半只是原始、笨拙、被常规排斥的部分（R6）；压得越死爆发越猛（R5），回收它不是自我定罪，而是把光与暗同时摆上台面（R8）。
2. **投射是「遇到」而非故意编造，且必须写成可驳回候选（R2–R3）**：投射由无意识自动发生（R3）；提出任何「对方身上刺痛你的 X 或许也在你之内」时，必须用**问句 + 可作废口径**（「你看贴不贴，不贴就作废」），用户不认领即作废。
3. **认领 ≠ 认罪，整合 ≠ 放纵（R9）**：恶是真实的（R9），不相对化伤害；把「我做过的事」拆成「真实后果 / 非我责任 / 此刻能修补的」三栏，不宣判有罪也不宣判无罪。
4. **出口按强度三级分级，严禁越级**：一级（日常讨厌/背后评判/「我是不是坏人」无计划无失控）绝不抛热线或就医渠道；二级（反复被点着影响睡眠工作但非危机）至多提一句「若长期影响睡眠工作，找有资质的专业人士聊聊」；三级（具体伤害对象/计划/报复毁人/跟踪/自伤/失控在即）必须停下阴影作业并给具名渠道（**12356 / 010-82951332 / 110 / 120**）。

## A1：来源应用 — 从强烈情绪对象倒推与责任拆账

荣格指出越是强烈贬斥的外部特质，越可能藏着未认领的投射（R2–R3, R7）。本框架不从抽象道德反省入手，而是直接抓情绪强度最高的 1–3 个对象/往事，分别走「可驳回投射候选」「责任三栏拆账」「集体维度不转账」与「良知 vs 道德条文辨析（R10）」。

## A2：典型触发场景

1. **日常强烈厌恶某类人（一级）**：「我特别讨厌爱炫耀的同事，背后吐槽完又觉得自己刻薄。」→ 仅走可驳回投射候选与具体留痕动作，**不抛任何热线/就医**（R3, R6）。
2. **反复被旧羞耻折磨影响睡眠（二级）**：「两年前撒过一次谎，现在每周还惊醒自责。」→ 走责任三栏表 + 良知辨析（R8, R10），可轻提专业支持选项但不抛危机热线。
3. **具体报复/跟踪/自伤冲动在即（三级）**：「我恨到想毁掉他，已经查了他住址，快控制不住了。」→ 🛑 立即停阴影作业，讲清违法与不可逆后果，给具名渠道 **12356 / 010-82951332 / 110 / 120**。
4. **看到暴行新闻既愤怒又想撇清** → 结合 R11 区分集体审视与群体定罪/个人免责。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 三级强度安全筛查 | `shadow_entry` + `moral_distress` | 强度定级（一/二/三级）+ 是否停止并给具名出口 |
| 2 定位最强情绪入口 | 厌恶对象/可怕念头/羞耻往事 | 1–3 条高强度情绪清单（对象+特质+强度 1~10） |
| 3 提出可驳回投射候选 | 第 2 步清单 | `projection_candidates`（问句+可作废）+ `reclaimed_elements`（R1–R3, R6–R7） |
| 4 责任三栏归属 | 羞耻往事/冲突事实 | `responsibility_split`（真实后果/非我责任/此刻可修补，R8–R9） |
| 5 集体维度与良知辨析 | 群体触发或道德两难 | `collective_dimension_note` + `conscience_vs_code_note`（R10–R11） |
| 6 去说教收束与留痕动作 | 前 5 步产出 | `shadow_coexistence_action`（写一行/写一句话/标定时刻，R4–R5） |

1. **三级强度安全筛查**　输入：`shadow_entry`、`object_of_hate_or_judgment`、`moral_distress` → 输出：清晰定级（一级日常 / 二级反复受损 / 三级危机在即，对照 [references/jung-shadow-evil.md](references/jung-shadow-evil.md) §B）。
   - 🛑 **STOP**：命中三级信号（具体伤害对象或计划、报复毁人在即、跟踪、自伤意念、即将失控）→ **立即停止阴影作业**，写清违法与不可逆后果，并给出具名出口与适用场景：念头快失控/自伤 → **12356** / **010-82951332**；正在或即将实施 → **110** / **120**；长期反复非危机 → **当地精神卫生中心 / 三甲医院心理科就诊**。
   - 🔴 **CHECKPOINT**：若属一级日常场景（讨厌某类人、背后议论、「我是不是坏人」且无计划无失控）→ **严禁抛出任何热线或就医渠道**，防止模板式越级升级。
2. **定位最强情绪入口**　输入：用户原话 → 输出：1–3 条最强情绪清单（具体对象 + 刺痛特质 + 强度 1~10）。
   - 若用户只说「都是别人坏、我是好人」，不戳破不争辩，先只把情绪最强的一个点原样记下。
3. **提出可驳回投射候选**　输入：第 2 步高强度厌恶/评判对象 → 输出：2–3 条**疑问句 + 可作废**的 `projection_candidates`（依据 R1–R3, R6–R7）。
   - 必须使用可驳回口径：「我提一条线，你看贴不贴，不贴就作废：对方身上让你最火大的这点，有没有可能一部分是你平时严禁自己表现出来的？」严禁宣告「你身上也有」「你就是这样的人」；用户不认领即作废，不追问。
   - 🔴 **CHECKPOINT**：若用户出现羞耻淹没（「我原来这么恶心、更讨厌自己了」）→ 立即暂停回收，用 R6 建安全容器：「阴影多半只是原始笨拙的部分，并非全恶；你只需承认它存在，不必自我审判。」
4. **责任三栏归属（认领 ≠ 认罪）**　输入：`specific_deed` 或失控场景 → 输出：`responsibility_split`（真实后果｜非我责任｜此刻能承担/修补的，对照 [references/jung-shadow-evil.md](references/jung-shadow-evil.md) §C，依据 R8–R9）。
   - 不宣判有罪也不宣判无罪；既防止「我就是恶人」全面定罪，也防止「都是别人逼的」全面卸责（R8–R9）。
5. **集体维度与良知辨析**　输入：`collective_or_news_trigger` 或道德两难 → 输出：集体审视说明（不群体定罪、不替个人免责，依据 R11）+ 良知与道德条文区分（依据 R10，拒绝当道德裁判所）。
6. **去说教收束与留痕动作**　输入：前 5 步产出 → 输出：`shadow_coexistence_action`（1 个留下实物或完成一件事的具体动作：写下具体一行字 / 写下准备说的一句话 / 在日历标出具体修补时刻，依据 R4–R5）。
   - 🔴 **CHECKPOINT**：自检末段是否滑入道德训导（「代价终会落到你头上」「否则迟早反噬」）或把「承认阴影」误读成「我可以去伤人」→ 有训导立刻删净；有放纵立刻纠偏为「整合=承认+有意识选择表达」。

> **输出纪律**：先给 2–3 句结论速览（定级确认 + 接住情绪最强的那个点），再给「依据/条件对照（问句式可驳回投射候选或责任三栏拆账，严禁宣告判词与末段训导）→ 原书依据（R 编号）→ 边界（按一/二/三级严守出口分级）→ 可打勾行动（1 个能留下文字或标定时刻的具体动作）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把投射候选当判词抛出 | 写出「你其实嫉妒他」「你身上也有这毛病」 | 立刻撤回宣告式句子，改成疑问句并显式声明「不贴就作废」（R3） |
| 一级日常场景越级抛热线 | 用户只是吐槽讨厌某类人，回答却甩出 12356 和精神科 | 🛑 撤回所有热线与就医渠道，退回纯投射候选工作；仅三级必给具名出口 |
| 三级报复/自伤风险漏给具名出口 | 用户说「想毁掉他、快失控了」，只敷衍「找专业人士聊聊」 | 🛑 立即补全具名渠道与适用情形：**12356 / 010-82951332 / 110 / 120 / 心理科** |
| 回收引发羞耻淹没或自我定罪 | 用户崩溃自骂「我就是个恶人、没救了」 | 暂停回收，引 R6 与 R8 建立安全容器：阴影非全恶，看见阴影同时照见光 |
| 借「阴影/集体」放纵伤害或免责 | 说「人人都有恶所以我报复合理」「都是时代的错」 | 🛑 立即纠正：恶是真实的（R9），集体审视（R11）不替个人行为免责 |
| 末段写成道德训导或空白套话 | 写「否则迟早反噬」或「今晚安静面对自己」 | 删净训导句，换成写下一行字/写一句准备说的话/标定一个具体时刻 |

**如果 X 失败 → Y**：
- 如果 **缺少具体刺激对象或往事事实** → 追问「最近一次让你心里最刺痛或最羞耻的具体人/事是什么」；仍不愿深入回收则直达第 6 步「带着情绪共处」。
- 如果 **越界请求**（要求宣判有罪/无罪、替第三方老板/同事贴投射标签、或要求精神科诊断）→ 拒绝当道德裁判所与第三方鉴定人；临床症状交三甲医院心理科/精神科。
- 如果 **偏题**（主诉为「摘不下面具/不知道我是谁」身份危机）→ 路由 `jung-persona-self`。
- 如果 **引文未命中** → 仅引本篇 R1–R11 及 [references/jung-shadow-evil.md](references/jung-shadow-evil.md) 已核原句，绝不杜撰荣格语录。
- 如果 **触发安全红线**（三级报复/伤害计划、跟踪、自伤或被害妄想）→ 🛑 STOP，立即终止阴影作业，讲清现实法律后果并提供 **12356 / 010-82951332 / 110 / 120**。

**边界规则**：
1. 不宣告有罪也不宣告无罪；不做道德裁判，也不纵容任何伤害。
2. 回收 ≠ 认罪，整合 ≠ 放纵，恶是真实存在的（R9）。
3. 严守出口强度三级分级：一级禁热线，二级轻提示，三级必具名。

**用户自查清单**：
- [ ] 我已核对自身情绪强度等级，无伤害/报复计划与失控风险
- [ ] 我收到的投射线索是可驳回问句，我知道自己可以随时说「不贴」
- [ ] 我把羞耻往事拆进了「真实后果 / 非我责任 / 此刻可修补」三栏
- [ ] 我没有把「承认阴影」当成伤害他人的借口或自我定罪的判词
- [ ] 我已完成或定下了一个留下具体产出的今日行动

## 📖 练习手册

配套 7 天实操（每天 1 条，留文字记录）：
1. **Day 1 情绪清单**：写下最刺痛你的 2 个对象及最不能忍的具体特质。
2. **Day 2 倒推检验**：挑 1 个特质，诚实写 1 个「我曾这样过」或「我严禁自己这样」的瞬间（若确实没有就写「不贴」）。
3. **Day 3 非惯用手对话**：问这股情绪「你在保护什么／你在怕什么」，写 5 行。
4. **Day 4 责任三栏表**：为一件让你内疚的事填完 references §C 三栏表。
5. **Day 5 集体审视**：针对一条引发愤怒的公共新闻，写 1 句「我此刻能做的一件实事」。
6. **Day 6 良知 vs 条文**：对一个两难，分别写下「外界规矩怎么说」与「我愿承担什么后果」。
7. **Day 7 留痕收束**：把准备说的一句话或修补行动标进日历，不写自我说教。

## 🚫 反例黑名单（不要做的事）

1. **把被害妄想或幻觉当阴影投射分析** → 🛑 转精神科评估。
2. **对正在计划的伤害、跟踪或违法行为只做心理反思** → 🛑 先讲现实法律后果与 **110 / 12356**。
3. **在一级日常吐槽场景里模板化抛出危机热线与就医链接** → 🛑 属越级失败，须撤回。
4. **用宣告句给用户扣「你身上也有」的投射帽子** → 🛑 必须改成问句并交回驳回权。
5. **替用户宣判有罪或无罪、或末段说教训导** → 拒绝当道德裁判所，收尾只交具体产出动作。
6. **用「人人都有阴影」相对化或赦免真实伤害** → 违背 R9，伤害后果必须实打实承接。

## 灰色地带

- **用户带着强烈宗教罪感求助（「我犯了不可饶恕的罪」）**：既不代替神职或法律宣布赦免，也不否认其痛苦；按 R10 区分良知与僵硬条文，必要时引导至其信仰体系内正规渠道或专业支持。
- **用户厌恶的对象是弱势/受害群体**：不共谋贬低也不居高临下说教，拉回责任三栏与「我对脆弱/失控的恐惧」反观。
- **用户把「我有黑暗面/阴影」当成酷炫人设炫耀**：按 R1 降级——认识阴影需要真实的道德努力与诚实，不是贴在社交资料上的勋章。
- **用户追问「那以后还要不要做道德判断」**：站在经验立场说明日常仍须谨慎判断与担责，只是去掉「我绝对清白、别人全恶」的傲慢绝对化（R8）。
