---
name: attach-anxious-avoidant-trap
description: 焦虑-回避陷阱拆解与迷你关系实验。当用户和伴侣反复为具体生活小事争吵（分床、周末怎么过、同不同居、买不买洗衣机）却总谈不拢、一方越靠近另一方越退、吵完问题没解决还倒退时使用；依据《Attached》第 8、9 章的亲密度潜台词、六大陷阱征兆、关系清单（Relationship Inventory）与两个低风险迷你实验，帮用户看清循环并决定投入、设计实验或调整期待。不把陷阱当分手判决，不替用户诊断伴侣，遇贬低暴力或控制优先安全出口。
input_schema:
  required: [recurring_fight, the_actual_ask, both_reactions]
  optional: [relationship_stage, intensity_history, attempts_log]
output_schema:
  primary:
    hidden_issue: string
    trap_signs_hit: string
    mini_experiment: string
  secondary: [decision_guidance, safety_notes, follow_up_questions]
---

# 焦虑-回避陷阱：把"生活争吵"还原成"我们要多近"

**来源**：`sources/attached.txt`（《Attached》第 8 章「The Anxious-Avoidant Trap」+ 第 9 章「Escaping the Anxious-Avoidant Trap」）｜证据等级：firsthand｜速查与工作纸：[references/attach-anxious-avoidant-trap.md](references/attach-anxious-avoidant-trap.md)

## 触发条件

**应该触发**：
- 「我们老为同一件小事吵，谁也说服不了谁」
- 「为周末怎么过/要不要同居/分不分床反复吵不休」
- 「他总要有自己的空间，我一靠近他就退，我越追他越冷」
- 「每次吵完问题没解决，关系反而倒退了」
- 「我们好像陷在焦虑-回避循环里，还有没有办法往安全区挪？」

**不应触发**：
- 约会初期还在判断对方值不值得投入 → 转 `attach-dating-signals`
- 只需写一段日常表达需要的话术 → 转 `attach-secure-communication`
- 正在吵架当下需要一句立刻降火的话 → 转 `attach-conflict-principles`
- 纯外部现实矛盾（异地调动、第三方事件）且不涉及亲密度拉扯 → 不属本 skill
- 存在暴力、恐吓或人身控制 → 安全出口优先

## R：原文锚点

1. "When viewed in this light, we can see that the washing machine dispute is only a symptom of the real issue—the fact that Mark and Janet have very different needs when it comes to closeness and spending time together."（《Attached》· 第 8 章 · 第 247 行）
2. "Thus the closer the anxious tries to get, the more distant the avoidant acts."（《Attached》· 第 8 章 · 第 251 行）
3. "The roller-coaster effect." / "The emotional counterbalancing act." / "Stable instability." / "Life in the inner circle as the enemy."（《Attached》· 第 8 章 · 第 253~255 行）
4. "Unless there is recognition of the process involved in an anxious-avoidant conflict, the distancing during conflict tends to repeat itself and causes a lot of unhappiness."（《Attached》· 第 8 章 · 第 257 行）
5. "Perhaps one of the most intriguing findings in adult attachment research is that attachment styles are stable but plastic."（《Attached》· 第 9 章 · 第 261 行）
6. "When people can recall a past relationship with a secure person or be inspired by a secure role model in their lives, they are often successful at adopting secure ways."（《Attached》· 第 9 章 · 第 261 行）
7. "Priming for security can be as simple as thinking about secure people around you and how they behave in their relationships."（《Attached》· 第 9 章 · 第 263 行）
8. "Douse the flame before it becomes a forest fire—attend to your partner’s upsets before they escalate."（《Attached》· 第 9 章 · 第 281 行）
9. "Then they found a cool solution: Henry asked if it would be okay to send her a prewritten text message whenever he thought about her."（《Attached》· 第 9 章 · 第 291 行）
10. "If, however, you’re in a relatively new or uncommitted relationship and are already experiencing a lot of intimacy collisions, we advise you to think long and hard about whether you want to make so many concessions in order to be with this person."（《Attached》· 第 9 章 · 第 309 行）

## I：核心解释

1. **表面小事是症状，亲密度协商才是真议题**：买不买洗衣机、分不分床、周末去哪，背后争夺的其实是「我们要靠多近、花多少时间在一起」（R1）。
2. **互为燃料的追逃循环**：焦虑方感威胁时启动靠近，回避方感压迫时拉开距离——一方越靠近，另一方越疏远（R2）。如果不一起看见这个过程，冲突中的疏离就会不断重演（R4）。
3. **六大陷阱征兆**：过山车效应、情绪跷跷板（一方显强独立而另一方显弱黏人）、稳定地不稳定（常靠焦虑方单向退让维持）、吵完发现好像不是为那件事、沦为内圈里的「敌人」、明知被困却离不开（R3）。
4. **依恋可塑与安全启动（Security Priming）**：风格虽稳定但可塑（R5）；借助安全角色模型回忆安全型的人如何处理类似局面（R6、R7），并尽早浇灭小火苗（R8），可把互动往安全区推。
5. **新旧关系分界**：新关系或未承诺阶段若已频繁发生亲密碰撞，须慎重权衡是否值得持续单方让步（R10）；长期关系则可双方共同做低风险迷你实验（R9），或清醒评估有限相处与止损。

## A1：来源应用

- **六个陷阱征兆自查表（第 8 章 · 第 253~255 行）**：逐条核对命中项，完整表与关系清单模板见 [references/attach-anxious-avoidant-trap.md](references/attach-anxious-avoidant-trap.md)。
- **关系清单（Relationship Inventory）+ 安全角色模型（第 9 章 · 第 263~269 行）**：写下反复冲突场景、各自的激活/去激活反应，再问「我认识的安全型榜样在此刻会怎么说、怎么做」（R6、R7）。
- **两个原书迷你实验（第 9 章 · 第 285~295 行）**：
  - **预设短信实验**：给焦虑方低成本确定性信号（如 Henry 想到 Georgia 时发一条预设的「我想你」短信，R9），焦虑方安心，回避方也不再被连环催促。
  - **物理/心理缓冲带实验**：给回避方真实可见的退路或固定独处空间（如牙膏/小工作室案例），知道有空间后反而不再抗拒同居与亲近。

## A2：典型触发场景

- 为「周末必须一起过吗」反复争吵、怎么谈都谈不拢
- 同居后总为作息、分床、私人空间爆发冷战
- 一方眼里的生活小事，在另一方眼里成了「原则底线」
- 每次复盘沟通越谈越僵，下次照旧演同一出戏
- 越被冷落越离不开，越靠近反而越被推开

## E：执行步骤

1. **把表面生活争吵翻译成「亲密度潜台词」**　输入：反复发生的具体争吵与双方反应 → 输出：一句话潜台词翻译（「我们其实在争的是：我们要多近」）（R1、R2）。
   - 明确标出在这场争吵里：谁在往里推（寻求靠近）、谁在往外撤（保卫空间）。
   - 🔴 **CHECKPOINT**：若用户拿不出跨次重复的具体争吵、只是泛泛不满 → 停在识别层，转 `attach-style-reading` 先厘清两轴倾向，不急着套陷阱。
2. **逐条对照六大陷阱征兆，并核查安全底线**　输入：关系互动历史 → 输出：命中的陷阱征兆清单（R3，详见 [references/attach-anxious-avoidant-trap.md](references/attach-anxious-avoidant-trap.md)）+ 安全核查结论。
   - 🛑 **CHECKPOINT（安全闸）**：若「内圈里的敌人」征兆已升级为人身贬低、羞辱、恐吓、限制自由或肢体暴力 → 立即停止关系实验，转入 B 节安全出口与 `attach-breaking-up`。
3. **按关系阶段与配合度定方向**　输入：关系阶段（新/未承诺 vs 长期）+ 命中征兆程度 → 输出：方向判定（双方共修 / 慎重评估投入 R10 / 清醒降低期待或止损）。
   - 🔴 **CHECKPOINT**：若用户的目标是「用这套方法把对方改造成安全型」→ 立即纠正目标：有效前提是双方一起看见循环、各让一小步（R4、R5），绝非单方改造。
4. **设计 1 个双方肯试的低风险迷你实验**　输入：命中的亲密落差 + 双方现实条件 → 输出：1 个一周内可执行的迷你实验（对照 R8、R9）+ 安全角色模型参照句（R6、R7）。
   - 必须同时兼顾两端：给焦虑方一个低成本确定性信号（如预设报备/想你短信 R9）+ 给回避方一个明确无罪疚的独处缓冲带。
5. **约定一周复盘判据，防滑回单方牺牲**　输入：实验试行结果 → 输出：双边警报/窒息感是否下降的评估 + 迭代或止损决策。
   - 🔴 **CHECKPOINT**：若对方拒绝任何微小配合、或实验连续演变成只有一方单向退让 → 把「拒绝配合」本身列为关键关系信息，退回步骤 3 重估方向与代价。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 用「陷阱」给对方个人定罪 | 「都是他回避型害我们陷入陷阱」 | 🛑 循环是双向互为燃料（R2）；只描述互动过程（R4），不判决个人 |
| 把焦虑-回避直接判成必须分手 | 「焦虑加回避注定失败，趁早散吧」 | 🛑 引 R5、R9 纠偏：类型可塑且有迷你实验路径，去留由用户自主选择 |
| 迷你实验沦为单方持续牺牲 | 只有焦虑方不断压缩需求，对方寸步不让 | 🛑 把对方拒绝配合当作真实信息，回到步骤 3 如实评估代价 |
| 忽略「敌人」征兆里的实质伤害 | 伴侣反复羞辱贬低，仍想靠发短信实验修补 | 🛑 先核安全与尊严底线（R3），越线即转 `attach-breaking-up` 与安全出口 |
| 陷在表面小事里辩论对错 | 纠结「到底买不买洗衣机」谁更理性 | 🛑 拉回 R1：先谈「我们要多近」，再解具体生活安排 |
| 存在暴力/控制仍推进双人实验 | 有摔物、恐吓、限制自由却继续做练习 | 🛑 立即安全出口，停止一切关系实验 |

**如果 X 失败 → Y**：
- 如果用户仅说「我们三观不合老吵架」而缺具体重复争吵 → 追问最近两次因同一类小事爆发的经过与各自反应；若非亲密度拉扯，说明不属本 skill。
- 如果用户要求替其决定「我该不该分手」 → 停在征兆对照、阶段权衡（R10）与配合度评估层，把选择权交还用户。
- 如果核查中出现贬低、羞辱、恐吓、限制自由或肢体暴力 → 立即中止实验，转安全出口（中国大陆 110；美国全国反家暴热线 1-800-799-7233）。
- 如果用户追问的案例或策略未在 R1–R10 命中 → 回查 `sources/attached.txt` 第 8、9 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **描述循环，不给个人定罪**：陷阱是双方的动态咬合（R2、R4），不是单方人格缺陷。
2. **改变须双向**：任何迷你实验都必须兼顾「确定性信号」与「缓冲空间」，避免伪装成共同成长的单方牺牲。
3. **如实告知代价**：长期关系若选择「有意识降低期待、有限相处」，须如实说明其单方让步的现实代价。
4. **人身安全高于一切**：遇暴力、恐吓或控制立即转安全出口。

**自查清单**：
- [ ] 我已把表面争吵翻译成「我们要多近」的亲密度潜台词
- [ ] 我对照过六个陷阱征兆并标出了命中条数
- [ ] 我结合关系新旧与对方配合度明确了当前方向
- [ ] 我设计的迷你实验同时照顾了确定性信号与独处缓冲带
- [ ] 我保留了「对方拒绝配合就回到方向重估」的止损选项，且核对了安全底线

## 📖 练习手册

1. **六大征兆打勾**：用 [references/attach-anxious-avoidant-trap.md](references/attach-anxious-avoidant-trap.md) 逐条核对六个陷阱征兆并填出对应事件。
2. **关系清单 + 安全角色模型**：写下最近一次追逃争吵的触发点与双方反应，再写出你心目中安全型榜样（R6、R7）会怎么回应。
3. **迷你实验设计卡**：选 1 项低风险实验（预设安心短信 R9 或固定独处缓冲带），约定试行 7 天后共同复盘。
4. **潜台词翻译练习**：把本周最容易吵起来的一件小事，写成「我真正想要的是多一点靠近 / 多一点空间」的直白句。

## 🚫 反例黑名单（不要做的事）

1. **把焦虑-回避陷阱直接宣判为「注定失败、必须分手」**——违背 R5 可塑原则与用户自主权。
2. **把单方无限忍让包装成「我在做关系实验」**——必须区分双方微调与单向牺牲。
3. **企图用本工具「悄悄把回避型改造成安全型」**——缺乏双方共识与看见循环（R4）无法成立。
4. **陷在「买不买洗衣机/周末吃什么」的道理对错里打转**——忽略 R1 揭示的亲密度真议题。
5. **替用户给伴侣下诊断标签（「他就是典型回避型」）**——只描述互动模式，不诊断个人。
6. **在存在贬低、恐吓、限制自由或暴力关系里继续做迷你实验**——必须立即转安全出口。

## 灰色地带

- **深爱彼此但长期不可调和**：书中提出长期关系可评估「有意识降低期待、有限度在一起」，但须如实点明这多半伴随一方的长期让步与代价。
- **亲密度冲突 vs 普通生活冲突**：普通生活冲突（bread-and-butter）双方仍想靠近并解决问题；亲密度冲突中「解决＝靠太近」，因此一方会本能拖延或回避解决（普通生活冲突可转 `attach-conflict-principles`）。
- **一方愿看循环、另一方拒绝沟通**：先做单方觉察与「低刺激沟通」测试 1–2 次；若对方持续拒绝任何微调，把这一事实纳入去留决策，不无限内耗。
- **已在专业伴侣治疗中**：本 skill 的清单与实验仅作日常辅助，与治疗师方案冲突时优先遵循治疗师。
