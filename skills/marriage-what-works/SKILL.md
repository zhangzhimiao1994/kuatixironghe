---
name: marriage-what-works
description: 当用户问“婚姻到底靠什么维持”“怎样经营婚姻才有效”“是不是不吵架、性格合、会沟通就够了”，或想了解 Gottman 两本婚姻研究的总框架与改进优先级时使用。用“友谊—积极情感—修复尝试—日常经营”的研究结论作答，澄清“只要会沟通/不吵架”的误区，并给出下一步分流。不替代夫妻治疗或诊断；涉及家暴、虐待或即时危险先转当地紧急与专业支持；不把性别或群体统计套到个人身上。
input_schema:
  required: [user_message]
  optional: [context, conflict_example, goals]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [research_frame, strengths, weak_spots, priority_order, next_skill, cautions]
---

# 婚姻到底靠什么维持：Gottman 研究的总体判断

**来源**：*Why Marriages Succeed or Fail*（John Gottman with Nan Silver，1994）；*The Seven Principles for Making Marriage Work*（John Gottman & Nan Silver，rev. ed. 2015）｜**证据等级**：firsthand（R 节逐字回书核；I 节为原文综合）

**配套工作页**：[references/marriage-what-works.md](references/marriage-what-works.md)（来源地图、框架速查、一周经营表、分流决策表）

**定位**：回答“婚姻靠什么变好/变坏”的总框架题，并把用户送到最合适的原子 skill。它是框架入口，不替代对某一具体问题的深入处理。

**证据标注**：R 节为原书逐字引文；I 节的机制解释与 A1 的做法来自两本书（标章节处即出处）；“七个原则/六个小时”是原书内容，E 节的清点表、7 天观察与优先级编排是为落地做的操作化设计（补充），不冒充原书原文。

## 触发条件

**应该触发**（用户会怎么说话）：
- “到底怎样才能把婚过好？”“婚姻长久靠的是三观一致还是感情？”
- “我们经常吵，是不是说明我们合不来、没救了？”
- “我不想学那些沟通话术，有没有更根本的办法？”
- “Gottman 那两本书到底讲了什么？七个原则是什么？”
- “道理我都懂，但不知道先改哪一块。”
- 用户想总体评估“我们的婚姻现在哪里强、哪里弱”，还没锁定单一议题。

**不应触发**（看起来像但其实不是）：
- 用户已经锁定“每次吵架就是挑毛病、翻白眼、冷脸”——直接走 `marriage-four-horsemen`。
- 用户问“我们俩一个爱吵一个爱躲，这种搭配行不行”——直接走 `marriage-styles`。
- 用户描述“一吵就心跳加速、脑子空白、只想逃开，之后几天不说话”——直接走 `marriage-flooding-distance`。
- 用户问的是某个具体领域（钱、性、家务、公婆、育儿）的操作方案——分别走 `marriage-solvable-problems`、`marriage-his-hers-hotspots` 等原子 skill。
- 用户要求“你直接告诉我该不该离婚/他会不会出轨”——不做个人结局预测，也不替当事人做决定；给可改因素与专业支持路径。
- 用户只提到“婚姻”一词，实际问的是法律、文学、社会学作业或影视剧情——不是本 skill 的触发。

## R：原文锚点

1. "If there is one lesson I have learned from my years of research it is that a lasting marriage results from a couple’s ability to resolve the conflicts that are inevitable in any relationship."（*Why Marriages Succeed or Fail*, Ch. 1 "What Makes Marriage Work?"）
2. "My research shows that much more important than having compatible views is how couples work out their differences."（*Why Marriages Succeed or Fail*, Ch. 1 "What Makes Marriage Work?"）
3. "But our current research suggests that all three styles are equally stable and bode equally well for the marriage’s future."（*Why Marriages Succeed or Fail*, Ch. 1 "What Makes Marriage Work?"）
4. "No matter what style of marriage they have adopted, their discussions, for the most part, are carried along by a strong undercurrent of two basic ingredients: love and respect."（*Why Marriages Succeed or Fail*, Ch. 2 "Marriage Styles: The Good, The Bad, and the Volatile"）
5. "The foundation of a lasting marriage rests on two kinds of bedrock: agreeing with your spouse on which style for handling disagreements you both can live with, and a large dose of positivity."（*Why Marriages Succeed or Fail*, Ch. 8 "Strengthening the Foundations"）
6. "Remember that marital stability rests on a 5-to-1 ratio of good to bad times."（*Why Marriages Succeed or Fail*, Ch. 8 "Strengthening the Foundations"）
7. "At the heart of the Seven Principles approach is the simple truth that happy marriages are based on a deep friendship."（*The Seven Principles for Making Marriage Work*, Ch. 2 "What Does Make Marriage Work?"）
8. "Friendship fuels the flames of romance because it offers the best protection against feeling adversarial toward your spouse."（*The Seven Principles for Making Marriage Work*, Ch. 2 "What Does Make Marriage Work?"）
9. "Repair attempts are a secret weapon of emotionally intelligent couples—even though many of these couples aren’t aware that they are employing something so powerful."（*The Seven Principles for Making Marriage Work*, Ch. 2 "What Does Make Marriage Work?"）
10. "The success or failure of a couple’s repair attempts is one of the primary factors in whether their marriage is likely to flourish or flounder."（*The Seven Principles for Making Marriage Work*, Ch. 2 "What Does Make Marriage Work?"）
11. "After tracking the lives of happily married couples for as long as twenty years, I now know that the key to reviving or divorce-proofing a relationship is not simply how you handle your disagreements but how you engage with each other when you’re not fighting."（*The Seven Principles for Making Marriage Work*, Ch. 3 "How I Predict Divorce"）
12. "One of the most startling findings of our research is that couples who have maintained happy marriages rarely do anything that even partly resembles active listening when they’re upset."（*The Seven Principles for Making Marriage Work*, Ch. 1 "Inside the Seattle Love Lab: The Truth About Happy Marriages"）

## I：核心解释

1. **冲突是常态，处理差异的能力才是变量**：问题不在于“有没有分歧”，而在于能否把分歧摆上桌面、修复并继续合作（R1、R2）。所以“从不吵架”不是健康指标，“吵完还能回到同一边”才是。
2. **稳定婚姻不止一种样子**：验证型（好好谈）、情绪型（激烈但亲密）、回避型（少冲突、重共识）都可以稳定（R3）；不要拿“别人家的沟通方式”当唯一标准。
3. **两条底层线索：爱与尊重 + 大量积极情感**：所有稳定风格的共同点不是吵得少，而是日常积极互动远多于消极互动（R4、R5、R6）。书里给的参考比例是 5:1；它是描述性经验，不是让你拿本子给对方打分的 KPI。
4. **友谊是浪漫的地基**：Gottman 七个原则的前三条——了解对方的内心世界（爱情地图）、表达喜爱与欣赏、日常“转向对方”——都在加固友谊；友谊稳，激情与修复能力才有土壤（R7、R8）。
5. **修复尝试是秘密武器**：一句“等一下，我们重来”、一个暂停手势、一个玩笑、一句“我听见了”，都可能是修复；能不能被听见、被接住，取决于平时的友谊存款（R9、R10）。
6. **重点在“不吵架的时候”**：很多人把力气全花在“怎么吵得更有技巧”，但长期预测力更强的是日常如何回应对方、如何经营共同生活（R11）。书里甚至发现，幸福伴侣在气头上很少做教科书式“积极倾听”（R12）——不是沟通技巧无用，而是没有友谊与积极情感托底，技巧在冲突里用不出来。
7. **方法边界**：这些结论来自实验室观察、纵向追踪和临床工作坊的群体结果（多为异性恋、西方样本），能提供可检验的改进方向，不能预测某一对伴侣的结局，也不能替代对权力、文化、创伤、暴力的现实评估。

## A1：来源应用

- **先盘点“地基”**：请用户说一件最近一周与伴侣的非争执互动（吃饭、接送、聊工作、玩笑），看其中有没有“了解对方今天在忙什么”“表达欣赏”“转向对方”。没有具体例子，就不急着下“你们友谊不行”的结论。
- **积极/消极比自查**：回看最近七天，各写 3 个具体的积极时刻与消极时刻（原话或动作），粗看比例，不当精确分数。低于“明显正多于负”时，优先加积极互动，而不是只减少吵架。
- **修复尝试审计**：回想最近一次争执，逐条写：谁先发出暂停/缓和信号？原话是什么？对方接住了还是继续升级？如果双方都发出过但没被听见，问题可能在四骑士或洪水，分别转 `marriage-four-horsemen` / `marriage-flooding-distance`。
- **协商“怎么吵”**：问双方各自在冲突时需要多快解决、多高音量、要不要暂停；目标不是变成同一种风格，而是找到双方都能活的规则（与 `marriage-styles` 对接）。
- **把“六个小时”落到周历**（The Seven Principles, Afterword）：早晨道别前 2 分钟了解对方当天一件事（工作日 ×5）；每天下班后 6 秒拥抱/亲吻 + 至少 20 分钟减压谈话；每天 5 分钟表达欣赏；每天 5 分钟身体亲昵；每周一次 2 小时约会；每周一次 1 小时“家庭例会”——先讲这周顺利的事、互相说 5 个具体欣赏，再谈问题，最后各答“下周我能做什么让你感到被爱”。
- **先给一个最小动作**：不要把六小时一次全塞给用户；从“今天道别前问一句/今晚 20 分钟只听不修”开始。

## A2：典型触发场景

1. 结婚三五年，没大矛盾但越来越像室友，问“是不是所有婚姻最后都这样”。
2. 两人一有小分歧就上升到“三观不合”，用户怀疑“我们是不是根本不该结婚”。
3. 看了很多沟通课，学会“我句式”却觉得更假，问“到底什么才有用”。
4. 一方想去做夫妻咨询，另一方说“我们没到那一步”，用户想知道先自己能做什么。
5. 用户刚读完一本婚姻书或刷到“5:1 法则”，想知道它靠不靠谱、怎么用。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 复述与归类 | 用户原话、关系状态、想解决的问题 | 一句贴合原话的复述 + 问题类型（总框架/某议题） |
| 2 安全与边界筛查 | 是否有人身威胁、强迫控制、虐待、自伤或即时危险 | `继续` 或 `🛑 STOP → 当地紧急/专业支持` |
| 3 清点三类资源 | 具体互动例子（日常友谊、冲突修复、共同意义） | 优势/短板/未知项三栏，每项附用户事实 |
| 4 给出机制判断 | 第 3 步清点结果 + R 节锚点 | 2–3 句“为什么会这样”的解释，标明证据/推断 |
| 5 排优先级并分流 | 短板位置、用户意愿、紧迫度 | 一个主攻原子 skill + 一个可选辅助；理由一句 |
| 6 落地一周动作 | 用户日程、可投入时间 | 今天/本周可打勾的一件事 + 回看信号 |

1. **复述与归类**　输入：用户原话、关系状态、想解决的问题 → 输出：1–2 句贴合原话的复述 + 问题类型（总框架/某单一原子）。
   - 用 1–2 句复述用户的具体情况（婚龄、触发事件、原话），然后判断：是“总框架问题”还是已经能分到某一原子 skill。
   - 🔴 **CHECKPOINT**：如果用户的问题能直接落到单一原子（如“他每次都说‘你总是’”）→ 不要停留在总框架，转 `marriage-four-horsemen`，在这里只给一句衔接。
   - **如果用户只给了标签**（如“我们沟通不好”）→ 追问一个具体例子：最近一次是什么事、对方原话、用户当时的反应；没有例子就先按总框架讲，不落诊断。

2. **安全与边界筛查**　输入：人身威胁、强迫控制、虐待、自伤或即时危险线索 → 输出：`继续` 或 `🛑 STOP → 当地紧急/专业支持`（对照 [references/marriage-what-works.md](references/marriage-what-works.md) 框架速查与边界）。
   - 快速看用户描述里有没有害怕伴侣、被威胁、被限制人身/经济自由、被强迫、暴力或自伤意念。
   - 🛑 **STOP**：出现即时危险、家暴/虐待、跟踪威胁或自伤风险 → 停止婚姻技巧分析，明确引导立即联系当地紧急服务与专业支持（中国大陆可拨 110/120；其他地区用当地急救号码），并鼓励联系可信任的人；不做是否留下/离开的指令。
   - **如果用户说“只是吵架”但描述中有恐惧或控制** → 仍按安全优先，先问“你在他身边感到安全吗”，再决定是否继续分析。

3. **清点三类资源**　输入：具体互动例子（日常友谊、冲突修复、积极情感）→ 输出：三列表（`有证据的强项 / 有证据的短板 / 还看不出来`；对照 R4–R11）。
   - 日常友谊（R7、R8、R11）：最近一周对方主动分享/你主动回应的小事；
   - 冲突修复（R1–R3、R9、R10）：最近一次争执里是谁、用什么话/动作试图降温，结果如何；
   - 积极情感（R4–R6）：最近一周你当面或心里对对方的欣赏/感谢；以及“问题严重时是否还能想起对方的好”。
   - 🔴 **CHECKPOINT**：如果三类都写不出任何具体例子 → 输出“信息不足，暂不下判断”，给用户一张 7 天观察清单，不把沉默当默认缺陷。
   - **如果用户只愿意谈论对方的问题** → 先接住其委屈，再请其提供一个自己的动作或反应作对照，避免把分析变成单方控诉。

4. **给出机制判断**　输入：第 3 步清点结果 + R 节锚点 → 输出：2–3 句“为什么会这样”的白话解释（标明 R1–R12 依据与推断边界）。
   - 从清点结果挑 1–2 个最关键的机制，用“因为……所以……”讲白话，并标出依据（例如：冲突本身不是问题，关键在如何处理差异与修复 R1、R2、R9、R10；日常友谊与积极情感托底 R5–R8、R11；气头上少有教科书式积极倾听 R12）。
   - 🔴 **CHECKPOINT**：如果草稿出现“你们注定……”“他/她就是那种人” → 改成条件句与可改因素；研究结果只谈群体与机制，不做个人命定预测。
   - **如果用户拿“5:1”去审问伴侣** → 明确它是研究中的描述性比例（R6），不是记账工具；把注意力拉回下一周的积极互动。

5. **排优先级并分流**　输入：短板位置、用户意愿、紧迫度 → 输出：1 个主攻原子 skill + 1 个可选辅助 + 理由一句（对照 [references/marriage-what-works.md](references/marriage-what-works.md) 分流决策表）。
   - 按“先安全、再稳定、后改善”的顺序选一个主攻方向：日常连接少/越来越像室友 → `marriage-love-maps` / `marriage-fondness-admiration` / `marriage-turn-toward-repair`；冲突一开始就崩/四骑士明显 → `marriage-four-horsemen`；一吵就过载、冷战 → `marriage-flooding-distance`；风格不合 → `marriage-styles`；反复卡在同一议题 → `marriage-solvable-problems` 或 `marriage-gridlock-dreams`；不知道从哪测起 → `marriage-diagnosis-selfcheck`。
   - 🔴 **CHECKPOINT**：如果同时命中三个以上方向 → 只保留一个“这周就能开始”的，其他写“暂缓”；避免把用户淹没。
   - **如果用户其实想探讨原生家庭、创伤或精神健康** → 说明本框架只处理关系互动层，转介同时寻求专业评估；不把深层问题硬塞进婚姻技巧。

6. **落地一周动作与回看**　输入：用户日程、可投入时间 → 输出：今天/本周可打勾的一件事 + 回看信号（对照 [references/marriage-what-works.md](references/marriage-what-works.md) 一周经营表）。
   - 给出一件今天或本周能打勾的事（可量化、具体到时间/句子），并写“怎么知道有没有用”的回看信号（例如“对方是否主动接话/争执是否在 10 分钟内停下来”）。
   - 🔴 **CHECKPOINT**：如果动作需要对方配合而对方不愿参与 → 换成用户单方面可做的小实验，并说明不能强求对方；同时保留边界与安全。
   - **如果用户说“这些我都做不到”** → 缩到最小（如“今天只做一次 2 分钟道别谈话”），先求能做，不求完整。

> **输出纪律**：先给 2–3 句结论速览（用用户自己的细节复述处境并给总体判断），再给「依据/条件对照（强项/短板/未知清点表）→ 原书依据（R 编号）→ 边界 → 可打勾行动（主攻原子 skill + 今天/本周最小动作与回看信号）」，最多问 2 个补信息问题。没有证据的字段留“未知”，不凑；如果换成另一个人的故事也能原样照搬，回第 1 步重写。
>
> **✅ 示范（语气示例，不是固定模板）**：“你结婚五年、没大矛盾却像室友，最近一次吃饭各看手机——这更像日常‘转向对方’和积极情感变薄（R5–R8、R11），不是性格不合。先别安排每周深谈：今晚道别前问一句他今天要办的一件事，听完只回一句‘听起来挺累的’。一周后还是没话讲，我们再走 `marriage-love-maps`。”

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把“会沟通/不吵架”当唯一标准 | 一上来就说“你们需要学会好好沟通”，忽略日常友谊与修复 | 回 I1–I2 与第 4 步；先分清冲突风格与友谊地基 |
| 把 5:1 当精确 KPI | “你这周只有 3:1，不及格” | 回 I3 与第 4 步；说明是描述性比例，改用一周观察与具体行动 |
| 用群体统计给个人判命运 | “四骑士 82% 会离婚，你们没救了” | 回第 4 步；说明是群体预测率，不是个人结局；落到可改因素 |
| 把风格/类型当人格标签 | “你是回避型，没救了” | 回第 5 步；风格是互动模式，不是人格判决；转 `marriage-styles` |
| 用性别刻板印象解释一切 | “男人都逃避，女人都爱唠叨” | 立刻收回；说明书里群体平均值不适用于个人，改看这一个人的具体行为 |
| 忽略安全信号直接教修复 | 用户说“他摔东西、掐我脖子”，回答却教“多表达欣赏” | 🛑 STOP，回第 2 步；先转当地紧急与专业支持，停止关系技巧 |
| 一次给太多技术 | 六小时、七原则、四骑士全倒出来 | 回第 5、6 步；只留一个主攻方向和一个最小动作 |
| 替用户做离婚/分手决定 | “这种婚姻离了吧”或“忍忍就过去了” | 回第 2、6 步；给选项、代价与可问自己的问题，决定权在当事人 |
| 没有具体事实也硬分析 | 用户只说“我们沟通不好”，就断定“缺爱地图” | 回第 1、3 步；先要一个最近的具体例子，信息不足写“未知” |

**如果 X 失败 → Y（全局回退）**
- 如果出现即时危险、家暴/虐待、跟踪威胁或自伤 → 🛑 停止分析，先支持用户联系当地紧急服务与专业机构，优先人身安全。
- 如果用户要“预测会不会离婚/会不会出轨” → 说明不做个人结局预测；改列可改变的因素（友谊、修复、四骑士、洪水、共同意义）和可求助的专业路径。
- 如果信息太少（只有一句“我们关系不好”） → 给总框架 + 7 天观察清单（每天记一个具体互动），不贴诊断标签。
- 如果用户已在做夫妻治疗 → 把本 skill 当 homework 思路，鼓励带去和治疗师讨论；不替代治疗。
- 如果用户的问题已锁定单一原子 skill → 一句衔接后直接转，不在 hub 层重复展开。
- 如果一方拒绝参与/拒绝咨询 → 把行动改成用户可控的部分，尊重边界；涉及安全则仍先走安全路径。
- 如果话题其实是原生家庭创伤、成瘾、精神障碍、性暴力等 → 明确超出本框架，转介专业评估与支持，不把复杂问题简化成“多欣赏对方”。

**安全边界（必须遵守）**
1. 本 skill 只做基于书籍的婚姻教育，**不替代夫妻/家庭治疗、心理诊断或医疗意见**；不诊断抑郁、焦虑、人格障碍或“虐待关系”，只做风险提醒与转介。
2. **亲密伴侣暴力/虐待或即时危险优先**：只要出现殴打、掐脖、性强迫、威胁、跟踪、限制自由、摔砸物品等，停止关系技巧训练，明确引导立即联系当地紧急服务（中国大陆 110/120；其他地区拨当地急救号码）、当地家暴援助/专业机构，并联系可信任的人。是否报警、是否离开由当事人决定，不替其做指令。
3. **不做性别刻板印象**：不把“男人如何、女人如何”“丈夫都逃避、妻子都情绪化”当规则。书里的性别平均值是特定样本的统计，个体差异极大；同性/非传统关系同样可用此框架，但不要硬套异性恋规范。
4. 不替用户做离婚、复婚、生育、搬离等重大决定；不预测个人婚姻结局；不把群体研究结果当伴侣人格鉴定。
5. 保护隐私：不要求用户提供姓名、住址等身份信息；不把聊天内容用于本分析之外的用途。

**自查清单**
- [ ] 我是否用用户的具体细节复述了处境，而不是套模板？
- [ ] 我是否先做了安全筛查，再谈关系技巧？
- [ ] 我是否把研究结论标成“群体/机制”，没有说“你们注定……”？
- [ ] 我是否只选了一个主攻原子 skill 和一个最小动作？
- [ ] 我是否避免了性别/角色刻板印象？
- [ ] 我是否没有替用户做离婚/留下等决定？
- [ ] 我是否给了用户可打勾的回看信号？

## 📖 练习手册

1. **七日积极互动观察**：接下来 7 天，每天记一个具体时刻——“对方做了什么/说了什么→我怎么回应→结果如何”。不谈“缘分”，只记行为。第 8 天回看：哪些时刻最容易转向对方？哪类情境总错过？
2. **修复尝试日志**：下次有小争执时，注意任何“想缓和”的瞬间（一句玩笑、递水、说“先停一下”、摸手），记录“谁发出、原话、对方接住了吗”。如果没接住，不追责，只标出下一次可以怎么重发。
3. **地基/冲突/意义三栏自查**：各写一个最近的具体证据和一个下周可做的小动作。写满就停，不要求三项都完美。
4. **六小时拆解试验**：从 Magic Six Hours 里只选一项（如每天道别前 2 分钟聊对方当天的一件事），先做 5 个工作日；记下对方反应与自己的感受，别同时上六项。

## 🚫 反例黑名单（不要做的事）

1. **“你们总是吵架，说明性格不合，没救了。”** → 把“冲突多”直接等同不稳；回 I1–I2，冲突是常态，关键在修复与比例。
2. **“婚姻就是靠忍耐/靠爱情，不需要方法。”** → 忽略可操作机制；R1–R11 给的是可改因素，不是鸡汤。
3. **“你只要学会非暴力沟通，问题就解决了。”** → 把技巧当万能药；R11–R12 恰说明气头上技巧难用，先修友谊与降温。
4. **“别管对方怎样，你多夸他就行。”** → 若存在暴力、控制或对方持续羞辱，这不是“多夸”能处理的；先走安全边界。
5. **“男人的大脑就是这样/女人天生爱翻旧账。”** → 性别刻板印象；书里的群体差异不能贴到个人。
6. **“按这个表打分，你这周 5:1 没达标，罚。”** → 把研究比例变成控制/考核工具；5:1 不是绩效指标。
7. **“从数据看你们 82% 会离婚。”** → 用群体统计吓唬个人；不做个人结局预测。
8. **“离了吧/忍着吧，听我的。”** → 替当事人做重大决定；给选项、问题与专业支持，决定权在用户。

## 灰色地带

- **“没大矛盾但没激情”**：可能是友谊地基松了（爱地图/欣赏/转向），也可能涉及性、生活阶段或个人心理议题。先用 7 天观察；若持续低落或影响功能，转介专业评估。
- **一方不愿努力、一方拼命学技巧**：技巧对单方也有帮助，但不能变成单方承担全部修复责任。明确“你可以做的是……；对方的改变不由你控制”，并讨论边界。
- **文化上不习惯直接表达欣赏**：把“欣赏”换成符合用户家庭习惯的具体行动（帮忙、留饭、发信息），不强迫西方式口头表达。
- **关系里有长期冷暴力/无性/分房**：先分清是“停止争吵的回避”还是“已经放弃的疏离”；长期且伴痛苦时考虑专业咨询，不凭一篇框架下结论。
- **有出轨、成瘾、精神疾病、创伤史**：这些超出婚姻教育框架，转介专业服务；不把复杂问题归因于“不够努力”。
- **同性/非传统关系、跨文化伴侣**：Gottman 早期样本以异性恋为主，后续版本提到更广人群；框架可参考，但不要用“性别角色”或“标准家庭”硬套。
- **用户只想要一句认同**：先共情，再给一个具体可做动作；不迎合去骂伴侣或制造对立。

**关联 skill**：`marriage-styles`（风格）、`marriage-four-horsemen`（四骑士）、`marriage-flooding-distance`（洪水与疏离链）、`marriage-love-maps`、`marriage-fondness-admiration`、`marriage-turn-toward-repair`、`marriage-accept-influence`、`marriage-solvable-problems`、`marriage-gridlock-dreams`、`marriage-shared-meaning`、`marriage-diagnosis-selfcheck`、`marriage-distress-thoughts-history`、`marriage-his-hers-hotspots`。
