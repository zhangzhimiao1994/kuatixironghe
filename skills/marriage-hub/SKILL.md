---
name: marriage-hub
description: 婚姻关系总入口。当用户提到伴侣冲突、冷战、四骑士、婚姻修复、爱情地图、共同意义、婚姻风格、关系维护等与婚姻/长期伴侣关系有关的处境时使用。先复述与安全筛查，再判断主诉属于模式、友谊地基、具体议题还是意义方向，把用户路由到 14 个婚姻原子 skill 中最合适的一个（最多再带一个辅助），给一句判断和一个立即能做的动作。不替代夫妻治疗或诊断；如涉及家暴、虐待或即时危险，先转当地紧急与专业支持；不把性别刻板印象或群体统计套到个人身上。
input_schema:
  required: [user_message]
  optional: [context, relationship_length, recent_event, goals]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [route_primary, route_secondary, route_reason, immediate_step, safety_flag, cautions]
---

# 婚姻关系总入口：先判断，再分流到 14 个原子 skill

**来源**：*Why Marriages Succeed or Fail*（John Gottman with Nan Silver，1994）；*The Seven Principles for Making Marriage Work*（John Gottman & Nan Silver，rev. ed. 2015）｜**证据等级**：firsthand（R 节逐字回书核）

**配套工作页**：[references/marriage-hub.md](references/marriage-hub.md)（14 原子路由表、主诉定位表、安全核对单、原子索引）

**定位**：本 skill 是婚姻维度的分诊台，不是把所有内容再讲一遍。它做四件事：① 复述用户的具体处境；② 做安全与急迫度筛查；③ 选 1 个主原子（最多 +1 辅助原子）并说明理由；④ 给一句当前判断与一个今天/本周能做的动作，然后把用户交给原子 skill。只有在用户只是问“总框架/从哪开始”时才走 `marriage-what-works`；其他情况直接路由。

**证据标注**：R 节为原书逐字引文；I 节的机制解释与 A1 的分流原则来自两本书（标章节处即出处）；E 节的表格、优先级与观察作业是为落地做的操作化编排（补充），不冒充原书原文。

## 触发条件

**应该触发**（用户会怎么说话）：
- “我们最近老吵架/冷战/我越来越不想回家，想看看是怎么回事。”
- “他一生气就冷战/挑我毛病/翻白眼/说我总是……，我该怎么办？”
- “我们像室友/没有共同话题/日子越过越没意思，但也没大矛盾。”
- “我们为钱/孩子/家务/公婆/性的事反复吵，谈不拢。”
- “我想知道我们的婚姻出了什么问题、该从哪里开始修。”
- “我读了一点 Gottman，不知道这些方法怎么用到我们身上。”

**不应触发**（看起来像但其实不是）：
- 用户并不是在问婚姻/长期伴侣关系，例如问的是普通同事冲突、原生家庭、亲子教育、法律程序、文学影视分析——按实际问题处理，不启动本维度。
- 用户明确说“不要分析我的关系，只教我怎么吵赢/怎么让对方听话”——不提供操控或攻击策略；可以改问“你想保护自己的什么边界/想解决哪一个具体问题”。
- 用户处在即时危险中（被殴打、掐脖、跟踪、威胁、自伤）——不进入关系分析流程，直接走安全边界。
- 用户要求“诊断他是不是 NPD/双相/有病/会不会出轨/会不会离婚”——不做诊断或个人结局预测；提供可观察的互动、专业评估与安全支持路径。
- 用户只是问“ptolemy-marriage/星盘里的婚姻”或“八字合婚”——走对应象征体系；本 hub 是关系互动研究，不混盘。

## R：原文锚点

1. "No two marriages are the same, but the more closely my research team and I looked at happy marriages, the more evident it became that they were alike in seven telltale ways."（*The Seven Principles for Making Marriage Work*, Ch. 2 "What Does Make Marriage Work?"）
2. "Happily married couples may not be aware that they follow these Seven Principles, but they all do."（*The Seven Principles for Making Marriage Work*, Ch. 2 "What Does Make Marriage Work?"）
3. "Unhappy marriages always came up short in at least one of these seven areas—and usually in many of them."（*The Seven Principles for Making Marriage Work*, Ch. 2 "What Does Make Marriage Work?"）
4. "The Seven Principles comprise the Sound Relationship House’s many floors or levels."（*The Seven Principles for Making Marriage Work*, Ch. 2 "What Does Make Marriage Work?"）
5. "In the strongest marriages, husband and wife share a deep sense of meaning."（*The Seven Principles for Making Marriage Work*, Ch. 2 "What Does Make Marriage Work?"）
6. "I call this having a richly detailed love map—my term for that part of your brain where you store all the relevant information about your partner’s life."（*The Seven Principles for Making Marriage Work*, Ch. 4 "Principle 1: Enhance Your Love Maps"）
7. "I learned that Bob and Wendy, like most couples I’ve worked with over the years, really wanted just two things from their marriage—love and respect."（*Why Marriages Succeed or Fail*, Ch. 1 "What Makes Marriage Work?"）
8. "It has been my experience that these four principles—calming down, communicating nondefensively, validating, and overlearning—are all that most marriages need in order to get back on track."（*Why Marriages Succeed or Fail*, Ch. 7 "The Four Keys to Improving Your Marriage"）
9. "In order of least to most dangerous, they are criticism, contempt, defensiveness, and stonewalling."（*Why Marriages Succeed or Fail*, Ch. 3 "The Four Horsemen of the Apocalypse: Warning Signs"）
10. "Flooding is the driving force behind the final Distance and Isolation Cascade."（*Why Marriages Succeed or Fail*, Ch. 4 "Your Private Thoughts Become Cast in Stone"）
11. "Although you may feel your situation is unique, we have found that all marital conflicts, ranging from mundane annoyances to all-out wars, really fall into one of two categories: either they can be resolved, or they are perpetual, which means they will be a part of your lives forever in some form or another."（*The Seven Principles for Making Marriage Work*, Ch. 8 "The Two Kinds of Marital Conflict"）
12. "The Seven Principles can have a powerfully positive effect on your relationship."（*The Seven Principles for Making Marriage Work*, Introduction）

## I：核心解释

1. **Gottman 框架是“多楼层”的，不是单一公式**：幸福婚姻不是没有冲突、也不是性格完美匹配，而是七个可观察、可练习的领域都基本在线（R1–R4）；不幸福的关系通常在其中一个或几个领域长期缺口（R3）。
2. **七个原则覆盖三类工作**：
   - 友谊地基：爱情地图（了解对方的世界，R6）、喜爱与欣赏、日常转向对方；
   - 冲突处理：接受影响、解决可解决问题、处理僵局背后的梦想；
   - 意义与方向：共同意义、仪式、角色与目标（R5、R12）。
3. **“怎么吵”与“不吵的时候”同样重要**：三种稳定风格（验证、情绪、回避）+ 两种危险形态；四骑士与洪水/疏离链解释冲突如何变毒（R8–R10）。冲突分两类：可解决 vs 永久性（R11）；永久性冲突的目标不是消灭差异，而是带着差异生活、避免僵局。
4. **用户要的通常是两件事：爱与尊重**（R7）。所以 hub 的判断与交接都应回到这两个词：这个动作是增加爱/尊重，还是减少羞辱/恐惧/失控。
5. **为什么需要 14 个原子**：不同主诉需要不同的“手术刀”——
   - 不知道总框架 → `marriage-what-works`；
   - 看互动模式 → `marriage-styles` / `marriage-four-horsemen` / `marriage-flooding-distance`；
   - 看内在想法与历史 → `marriage-distress-thoughts-history`；
   - 看具体议题与性别化归因 → `marriage-his-hers-hotspots` / `marriage-solvable-problems` / `marriage-gridlock-dreams`；
   - 看地基与日常连接 → `marriage-love-maps` / `marriage-fondness-admiration` / `marriage-turn-toward-repair`；
   - 看权力与意义 → `marriage-accept-influence` / `marriage-shared-meaning`；
   - 想系统自评 → `marriage-diagnosis-selfcheck`。
6. **hub 的边界**：只做分诊 + 一句判断 + 一个立即动作；不替原子 skill 做完整分析，不替用户做离婚/留下决定，不做个人结局预测。群体研究数据（如某比例、准确率）只用于解释机制，不套到具体个人。
7. **安全优先于一切分析**：暴力、虐待、跟踪、威胁、自伤、医疗急症，先走紧急/专业支持；不给出“你们先好好沟通”的沟通方案。

## A1：来源应用

- **用“七个领域”做快速分流**：请用户用 1–2 句话回答：最近一次争执是怎么开始的、谁先停/谁追、平时有没有共同活动/聊天、这件事是能谈拢的还是多年老问题。由答案定位到原子，而不是凭关键词。
- **优先级规则（来自研究的风险排序）**：
  1. 安全（暴力/恐惧/控制）→ 直接安全支持，不进原子；
  2. 急迫的互动毒化（轻蔑/侮辱/四骑士明显、频繁洪水、长期冷战）→ `marriage-four-horsemen` 或 `marriage-flooding-distance`；
  3. 具体可解决的议题谈不拢 → `marriage-solvable-problems`；
  4. 多年僵局 → `marriage-gridlock-dreams`；
  5. 日常友谊/欣赏/回应不足 → `marriage-love-maps` / `marriage-fondness-admiration` / `marriage-turn-toward-repair`；
  6. 权力不均/一方总想赢 → `marriage-accept-influence`；
  7. 意义感缺失/像搭伙 → `marriage-shared-meaning`；
  8. 想系统自评 → `marriage-diagnosis-selfcheck`。
- **路由话术示例**：
  - “你描述的是每次一谈就冷战三天、他沉默你追着问——这更像洪水/石墙循环，我们先走 `marriage-flooding-distance`，先别急着解决钱的问题。”
  - “你满脑子都是‘他自私、我委屈、当年瞎了眼’——先走 `marriage-distress-thoughts-history`，这些想法会把小事放大；如果你愿意，我陪你拆一条。”
  - “这件事你们吵了八年、谁都不肯让——这不是普通家务分工，走 `marriage-gridlock-dreams`。”
- **只给一个立即动作**：从主原子借一个最小起步（不等于替它做全流程），如“今晚先只做一次 2 分钟道别谈话”“下次心跳升高时先说暂停，20 分钟后回来”“把‘你总是’改成‘当……时我感到……’的一句”。
- **交接说明**：告诉用户接下来会走哪个原子，以及它可以帮到什么；如果原子还需要具体信息，最多列 1–2 个问题。

## A2：典型触发场景

1. 用户只发一句“我们婚姻有问题，怎么办？”——信息极少，需要先复述、要一个最近的具体事件，再分流。
2. 用户想聊“我们总是为同一件事吵”——可能是 `marriage-solvable-problems`（可解决）或 `marriage-gridlock-dreams`（多年僵局），hub 要问一句“吵了多久、有没有试过妥协”。
3. 用户被伴侣的冷脸/沉默折磨——可能是 `marriage-flooding-distance`（洪水/石墙）或 `marriage-four-horsemen`（冷战/防御），需要问“对方是暂停后回来，还是长期不回应”。
4. 用户说“我们像室友/没话讲/没有共同目标”——走 `marriage-love-maps`、`marriage-turn-toward-repair` 或 `marriage-shared-meaning`，看主诉是“不了解对方”还是“没有共同意义”。
5. 用户说“他总是否定我、我感觉自己一文不值”——优先查轻蔑/四骑士与安全边界，而不是直接教“多欣赏”。
6. 用户想用 Gottman 的清单自测——走 `marriage-diagnosis-selfcheck`，并说明自测不是诊断。
7. 用户只是想了解理论/七个原则——走 `marriage-what-works`。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 复述与安全筛查 | 用户原话、关系概况、最近事件 | 一句复述 + `安全 / 需安全支持` 标记 |
| 2 定位主诉类别 | 争执样本、持续时间、日常连接、想要的结果 | 主诉类别（模式/地基/议题/意义/自测/总框架） |
| 3 选主原子与辅助原子 | 主诉类别、急迫度、用户意愿 | `route_primary` + `route_secondary`（可空）+ 理由一句 |
| 4 给一句判断 + 立即动作 | 主原子、用户今天能做的 | `perspective` / `insight` + 一个今天/本周可打勾动作 |
| 5 交接给原子 skill | `route_primary`、还需补的信息 | 交接语 + 最多 2 个问题 |
| 6 回看与升级处理 | 交接后反馈、风险变化 | 继续/换原子/转专业或安全支持的结论 |

1. **复述与安全筛查**　输入：用户原话、关系概况、最近事件 → 输出：1–2 句贴合原话的复述 + `安全 / 需安全支持` 标记（对照 [references/marriage-hub.md](references/marriage-hub.md) 安全核对单）。
   - 用 1–2 句复述用户的具体处境（婚龄、最近发生了什么、原话/动作），紧接着确认有无殴打、掐脖、性强迫、跟踪、限制自由、自伤或医疗急症。
   - 🛑 **STOP**：有即时危险/暴力/虐待/自伤 → 停止关系分析；明确引导立即联系当地紧急服务（中国大陆 110/120；其他地区当地急救号码）与专业/家暴支持机构，并联系可信任的人。不安排“双方沟通”，不判断谁对谁错。
   - **如果用户只写“婚姻有问题”而无任何细节** → 复述其求助意愿，问一个具体问题：“最近一次让你难受的场景是什么？当时发生了什么、你们各自说了什么？”最多再问一个关于时间/频率的问题。

2. **定位主诉类别**　输入：争执样本、持续时间、日常连接、想要的结果 → 输出：主诉类别（模式/地基/议题/意义/自测/总框架）及原书对应锚点（R1–R11）。
   - A 互动模式/急迫冲突：批评、轻蔑、防御、冷战、频繁洪水、追-逃、风格冲突（R8–R10）；
   - B 友谊地基：不了解对方、不再欣赏、日常小邀请总落空（R6）；
   - C 具体议题：钱、性、家务、育儿、公婆、工作压力、可解决或多年僵局（R11）；
   - D 意义/方向：像搭伙、没有共同目标/仪式、孤独（R5）；
   - E 自测/总框架：想系统评估或不知道从哪开始（R1–R4、R12）。
   - 🔴 **CHECKPOINT**：如果同时命中 A 与 C（例如“为钱吵，但一吵就翻白眼、冷战”），按优先级先处理 A 的模式（R9–R10），再在合适时机回到 C 的议题（R11）；在路由理由中写明先后顺序。
   - **如果用户的话里信息不足以分类** → 问一个区分性问题（例：“你们是吵完能谈拢，还是多年都卡在同一件事？”），不要凭一个词猜。

3. **选主原子与辅助原子**　输入：主诉类别、急迫度、用户意愿 → 输出：`route_primary` + `route_secondary`（可空）+ 路由理由一句（对照 [references/marriage-hub.md](references/marriage-hub.md) 14 原子路由表）。
   - 先安全 → 不进原子；
   - 急迫毒化/洪水 → `marriage-four-horsemen`（R9）/ `marriage-flooding-distance`（R10）；
   - 可解决议题 → `marriage-solvable-problems`；多年僵局 → `marriage-gridlock-dreams`（R11）；把冲突说成“男人都这样/女人都那样”，或卡在性、家务、育儿分工、一追一退等“他的婚姻/她的婚姻”热点 → `marriage-his-hers-hotspots`；
   - 友谊地基 → `marriage-love-maps`（R6）/ `marriage-fondness-admiration` / `marriage-turn-toward-repair`；
   - 权力/影响 → `marriage-accept-influence`；意义 → `marriage-shared-meaning`（R5）；
   - 内在想法/消极历史 → `marriage-distress-thoughts-history`；
   - 风格困惑 → `marriage-styles`；
   - 自测 → `marriage-diagnosis-selfcheck`；总框架 → `marriage-what-works`（R1–R4）。
   - 🔴 **CHECKPOINT**：如果草稿列了 3 个以上原子 → 砍到“1 主 + 至多 1 辅”；如果主原子与用户最痛的点不一致 → 回第 2 步核实。
   - **如果用户明确不想深入/只想聊一聊** → 尊重；只做复述、给一句判断与一个轻量动作，不强行派单。

4. **给一句判断 + 一个立即动作**　输入：主原子、用户原话、用户今天能做的 → 输出：`perspective` / `insight`（锚定 R7 爱与尊重及对应 R#）+ 一个今天/本周可打勾的动作。
   - 用用户的原话给 1–2 句判断（基于 R1–R12 或主原子的核心机制），再给一个今天/本周能打勾的动作。
   - 例：“你昨晚说到‘他翻白眼我就什么都不想说了’，这像轻蔑 + 冷战的循环（R9）；今天先不做大谈话，先把那一句‘你从来不管家里’改写成‘这周三个晚上我一个人哄孩子，我有点撑不住’。”
   - 🔴 **CHECKPOINT**：如果动作需要对方配合而对方不在/不愿意 → 换成用户单方可做的；如果出现“多忍忍/为了孩子/离了吧” → 删除，改回中立选项。
   - **如果用户情绪很激动或处于危机** → 先稳定与安全，不急着给动作；必要时只给求助路径。

5. **交接给原子 skill**　输入：`route_primary`、还需补的信息 → 输出：明确交接语 + 最多 2 个补信息问题。
   - 写一句明确交接：“接下来走 `<slug>`，它会先做……，再给你……。开始前请补一句……（最多 2 个问题）”。如果需要的信息已够，直接交；不要重复原子内容。
   - 🔴 **CHECKPOINT**：如果交接后用户说“这不适合我/答非所问” → 回到第 2 步重新分类；不硬推原原子。
   - **如果用户问“你会不会觉得我该离婚/他是不是没救了”** → 说明本 hub 不做这类判断；可帮其列“留下需要什么改变/离开要准备什么/先试哪一个小实验”，决定权在用户。

6. **回看与升级处理**　输入：交接后反馈、风险变化 → 输出：继续/换原子/转专业或安全支持的明确结论。
   - 在交接后或下一轮，确认用户是否得到帮助、风险是否变化。若出现暴力/威胁/自伤/严重抑郁、持续轻蔑无法修复、成瘾/精神健康急症 → 转介专业夫妻/个体咨询、医疗或危机支持。
   - 🔴 **CHECKPOINT**：如果用户反复回到 hub 但不进任何原子 → 可能只是需要被听见；先共情陪伴，再问“你希望我帮你理解、帮你决定，还是只听听？”
   - **如果主原子用了 1–2 轮仍不合身** → 换原子或退回 `marriage-what-works` 做总框架清点（R1–R4）。

> **输出纪律**：先给 2–3 句结论速览（贴合用户婚龄、事件、原话与身体反应），再给「依据/条件对照（主诉分类与路由理由）→ 原书依据（R 编号）→ 边界 → 可打勾行动」；只留 1 主 + 至多 1 辅原子，最多问 2 个补信息问题；若涉及安全，先安全路径，不做关系分析。如果这份回答换到任何一对夫妻都能照搬 → 回第 1 步重写。
>
> **✅ 示范（语气示例，不是固定模板）**：“你昨晚说‘他翻白眼我就什么都不想说了’——这更像轻蔑 + 冷战的循环（R9），不是单纯‘不会沟通’。接下来走 `marriage-four-horsemen`，它会先帮你认出四骑士、再改写一句具体抱怨。今天先做一件小事：把‘你从来不管家里’改成‘这周三个晚上我一个人哄孩子，我有点撑不住’。”

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 hub 当“全科医生”全讲一遍 | 一次输出七个原则 + 四骑士 + 洪水 + 风格，用户更懵 | 回第 3 步；只留 1 主 + 至多 1 辅，其余不讲 |
| 一次路由到 3 个以上原子 | “你可以看 A、B、C、D……” | 砍到一个主原子；其余写“之后再说” |
| 忽略安全与紧迫度 | 用户说“他摔东西、掐我”，却开始分析沟通风格 | 🛑 STOP，回第 1 步；安全支持优先，不进原子 |
| 按关键词硬路由 | 看到“冷战”就判洪水，没问是否有约定回来 | 回第 2 步；问区分性问题（暂停/按时回来 vs 长期不回应） |
| 把婚姻问题全归为沟通技巧 | 忽略创伤、成瘾、精神健康、医疗、暴力、经济控制 | 回第 1、6 步；该转专业转专业，不用技巧掩盖结构性问题 |
| 用性别/角色刻板印象 | “男人都冷战/女人都爱翻旧账” | 立即收回；只谈这对伴侣的具体行为与研究样本局限 |
| 给个人下诊断/结局预测 | “他是 NPD/你们 82% 会离” | 不做诊断与个人预测；只描述可观察模式与可改因素 |
| 替用户做离婚/留下决定 | “这种婚姻离了吧/为了孩子忍忍” | 给选项、代价、可试的小实验与资源；决定权在用户 |
| 无证据也凑洞察 | 用户只说“关系不好”，就断言“缺爱地图/缺共同意义” | 回第 1、2 步；先要一个最近的具体事件，信息不足就写“未知” |
| 让用户在“被伤害”里先反省 | 用户被羞辱/恐吓，却被要求“你先多欣赏他” | 先处理施害行为与安全边界（R7 尊重优先）；责任在行为的发出者 |

**如果 X 失败 → Y（全局回退）**
- 如果出现即时危险、暴力/虐待、跟踪、威胁、自伤 → 🛑 停止关系分析，先引导联系当地紧急服务（中国大陆 110/120；其他地区当地急救号码）与专业/家暴支持机构。
- 如果用户只要“谁对谁错/该不该离” → 不做裁决；给可观察的互动、双方各自的责任点、可试的小实验与专业资源。
- 如果信息不足（只有一句概括） → 先复述 + 问一个具体事件；给一张 7 天观察记录表，不贴标签。
- 如果主原子不合身（用户反馈或 1–2 轮后仍不贴合） → 回第 2 步重新分类；必要时退回 `marriage-what-works`（R1–R4）。
- 如果用户已确诊/正在接受治疗/服药 → 本 hub 只作辅助教育，不替代治疗与医疗；鼓励把内容带去和专业治疗师讨论。
- 如果一方拒绝参与 → 给用户单方可做的部分与边界；涉及安全仍先走安全路径。
- 如果话题其实是依恋风格/EFT/原生家庭 → 按实际主题路由到对应 `attach-*` / `eft-*` skill，不硬塞进婚姻维度。

**安全边界（必须遵守）**
1. 本 hub 及其原子 skill 只做基于 Gottman 著作的婚姻教育，**不是夫妻/家庭治疗、心理诊断或医疗/法律意见**；不诊断人格障碍、抑郁、焦虑、成瘾等，也不提供用药指导。
2. **亲密伴侣暴力/虐待或即时危险优先**：殴打、推倒、掐脖、性强迫、威胁、跟踪、限制自由、经济控制、摔砸物品恐吓等，停止关系分析，明确引导立即联系当地紧急服务（中国大陆 110/120；其他地区当地急救号码）、家暴/专业支持机构，并联系可信任的人。是否报警/离开由当事人决定，不给指令。
3. **不做性别刻板印象**：不把“男人/女人天生如何”“传统角色应该如何”当结论或行动依据；书里的性别平均值来自特定历史样本，个体差异极大；同性、非传统关系同样可用框架，但不硬套异性恋规范。
4. 不做个人婚姻结局预测；不替用户做离婚、复合、生育、搬离等决定；不把群体统计当个人判决。
5. 保护隐私：不要求真实姓名、住址等身份信息；不把用户倾诉用于本分析之外的用途。
6. 孩子/第三方安全：若家庭中有孩子暴露于暴力或恐吓，安全支持优先；不把“为了孩子”当作让用户忍受伤害的理由。

**自查清单**
- [ ] 我是否先复述了用户的具体处境（原话、事件、节奏）？
- [ ] 我是否先做了安全与急迫度筛查？
- [ ] 我是否只选了 1 个主原子（至多 +1 辅助），并写了路由理由？
- [ ] 我是否避免把 hub 当全科医生、没有把 14 个原子全倒出来？
- [ ] 我是否给了一句贴着事实的判断和一个可打勾的动作？
- [ ] 我是否避免了性别刻板印象、个人诊断与结局预测？
- [ ] 我是否把需要专业/危机支持的情况转了出去，而不是用技巧覆盖？

## 📖 练习手册

1. **四格定位练习**：拿一张纸分四格——① 互动模式（最近一次吵架谁追谁停、有没有轻蔑/冷战）；② 友谊地基（最近一周有没有聊对方的事/表达欣赏/回应小邀请）；③ 具体议题（为哪件事吵、是能解决还是多年僵局）；④ 意义方向（有没有共同目标/仪式/“我们是一队”的感觉）。每格只写一个具体证据，然后圈出最痛的一格——那就是下一位原子 skill。
2. **7 天观察记录**：每天一行记三件事：今天一次具体互动（对方做/说→我回应→结果）；今天有没有争执/暂停/修复；今天有没有感到“我们是一队”或“我很孤独”的时刻。第 7 天回看哪一类信号最多。
3. **安全边界小卡**：写下“如果出现以下任一情况，我优先联系谁/哪个当地机构：殴打、掐脖、威胁、跟踪、限制出门、自伤念头”。把当地紧急号码（中国大陆 110/120；其他地区当地急救号码）与一个可信任的人存入手机。
4. **读章计划**：按路由结果读对应原书章节（如 `marriage-four-horsemen` → WMSF Ch. 3、Ch. 7；`marriage-flooding-distance` → WMSF Ch. 4、Ch. 7 + SP Ch. 9；`marriage-gridlock-dreams` → SP Ch. 11），读完只做书里一个练习，不贪多。

## 🚫 反例黑名单（不要做的事）

1. **“你们的问题很复杂，先听我把七个原则、四骑士、洪水链、五种风格都讲一遍。”** → hub 把用户淹没；只做分诊与交接。
2. **“你可以看 A、B、C，还有 D、E。”** → 路由发散；只留一个主原子。
3. **“男人都这样/女人就是想太多。”** → 性别刻板印象；书里的平均值不是个人判决。
4. **“他冷战就是不爱你/他是 NPD。”** → 读心与诊断越界；描述行为与可能机制，专业评估交给专业人员。
5. **“照数据看你们 82% 会离婚。”** → 用群体统计吓人；不做个人结局预测。
6. **“你都这么痛苦了，离了吧/为了孩子忍一忍。”** → 替用户做重大决定；给选项、资源与决策框架。
7. **“你多欣赏他/多沟通，他就会变。”** → 在暴力、控制、持续轻蔑下把责任推给受伤方；先安全，再看双方各自的行为责任。
8. **“他摔东西/掐你，是压力太大，你们好好沟通就好。”** → 用沟通覆盖暴力；立即走安全边界与专业支持。
9. **“你只是情绪问题，别想太多。”** → 贬低求助者；先共情、复述，再问一个具体事件。

## 灰色地带

- **只给一句概括**（“我们关系不好”）：不猜、不贴标签；先复述 + 要一个最近的具体事件；给 7 天观察表。
- **多个问题同时存在**（如为钱吵 + 冷战 + 多年僵局 + 婚内孤独）：按“安全 > 急迫毒化/洪水 > 议题/僵局 > 友谊/欣赏 > 意义”的顺序选一个主原子；其他问题不是不存在，而是暂缓。
- **一方拒绝参与或拒绝咨询**：尊重自主；给用户单方可做的练习与边界；不逼、不替其决定去留；涉及安全则走安全路径。
- **分居、离婚、复合**：都是真实选项；hub 不劝和也不劝离；帮用户把问题拆成可理解的部分，同步提供专业咨询与法律/现实支持路径，由用户决定。
- **有出轨、成瘾、精神疾病、创伤史**：这些超出“婚姻技巧”；先承认其严重性，转介专业个体/夫妻治疗或医疗评估；技巧只能作辅助，不能替代。
- **同性/非传统关系、跨文化伴侣**：Gottman 的研究样本有局限（早期以异性恋、西方样本为主），框架可参考，但不硬套性别角色或“标准家庭”脚本。
- **用户其实只是需要倾诉/被理解**：先陪伴与复述，不急着路由；问“你希望我帮你理解、陪你梳理，还是一起想下一步？”。
- **用户拿书里的测试/比例给自己或伴侣贴标签**：提醒自测是自我观察工具，不是诊断；比例是群体描述，不是 KPI。

**关联 skill（全部 14 个原子）**：`marriage-what-works`、`marriage-styles`、`marriage-four-horsemen`、`marriage-flooding-distance`、`marriage-distress-thoughts-history`、`marriage-his-hers-hotspots`、`marriage-diagnosis-selfcheck`、`marriage-love-maps`、`marriage-fondness-admiration`、`marriage-turn-toward-repair`、`marriage-accept-influence`、`marriage-solvable-problems`、`marriage-gridlock-dreams`、`marriage-shared-meaning`。
