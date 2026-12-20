---
name: attach-breaking-up
description: 分手困境、反弹效应拆解与安全离场规划。当用户在消耗型关系里反复走不了、追问「该不该离开」「明知道不好为什么离不开」「他对别人都好就对我最差」「分开后老想复合是不是我错了」时使用；依据《Attached》第 10 章的内圈（盟友 vs 敌人）信号、分离之痛与正面回忆劫持（rebound effect）、必要去活化及九条度过分手策略，帮用户看清处境、止住自责并规划支撑网与安全离场。不替用户拍板分手或复合，遇暴力、威胁、跟踪、控制或自伤危机优先安全通道。
input_schema:
  required: [relationship_harm, attempts_to_leave, current_stage]
  optional: [inner_circle_signs, rebound_experience, support_network]
output_schema:
  primary:
    inner_circle_read: string
    stuck_mechanism: string
    next_step: string
  secondary: [safety_flags, support_plan, uncertainty_flags]
---

# 当异常成为常态：判断处境、理解"离不开"、并安全离场

**来源**：`sources/attached.txt`（《Attached》第 10 章「When Abnormal Becomes the Norm: An Attachment Guide to Breaking Up」）｜证据等级：firsthand｜速查与工作纸：[references/attach-breaking-up.md](references/attach-breaking-up.md)

## 触发条件

**应该触发**：
- 「我明知道这段关系不好，可就是离不开，我是不是有病」
- 「我想分手，但每次都被他哄回去，怎么办」
- 「分开以后我天天想他、想复合，是不是我做错了决定」
- 「我到底该不该离开？我自己都分不清了」
- 「为什么他对别人都很客气，唯独对我最差」

**不应触发**：
- 用户只想倾诉情绪、暂不想评估处境 → 先倾听陪伴，不催着走
- 双方愿意配合修复关系、目标是如何往安全区挪 → 转 `attach-anxious-avoidant-trap` / `attach-secure-communication`
- 只是想判读对方依恋风格 → 转 `attach-style-reading`
- **存在暴力、威胁、跟踪、限制自由或经济控制 → 不停留关系分析，直接走 B 节安全通道**

## R：原文锚点

1. "Marsha wasn’t aware that Craig treated her so badly not in spite of her being closest but because she was closest."（《Attached》· 第 10 章 · 第 327 行）
2. "When our partners join our inner circle, we become close to them in a way that we can be only with our closest relatives—our spouse and kids (and as children, with our parents and siblings)."（《Attached》· 第 10 章 · 第 327 行）
3. "As painful as it is to be mistreated by your partner, severing an attachment bond is even more excruciating."（《Attached》· 第 10 章 · 第 333 行）
4. "Once your attachment system becomes activated, another interesting phenomenon is triggered: You will get overwhelmed by positive memories of the few good times you had together and forget the multitude of bad experiences."（《Attached》· 第 10 章 · 第 333 行）
5. "But only one intervention alleviated all the symptoms at once, and that was the reunion with their mother."（《Attached》· 第 10 章 · 第 335 行）
6. "Deactivating is a necessary process that must occur in order to get someone out of your (attachment) system."（《Attached》· 第 10 章 · 第 339 行）
7. "If you can’t decide to break up, ask yourself whether you are treated like royalty or like the enemy."（《Attached》· 第 10 章 · 第 339 行）
8. "Build a support network ahead of time."（《Attached》· 第 10 章 · 第 339 行）
9. "Don’t be ashamed if you slip up and go back to “the scene of the crime.”"（《Attached》· 第 10 章 · 第 341 行）
10. "When you get flooded with positive memories, ask a close friend for a reality check."（《Attached》· 第 10 章 · 第 341 行）
11. "Know that no matter how much pain you’re going through now, it will pass."（《Attached》· 第 10 章 · 第 343 行）

## I：核心解释

1. **内圈（inner circle）悖论**：进入最亲密的内圈后，在焦虑-回避组合里，对方对你刻薄往往不是「尽管你最亲」，而是「正因为你最亲」（R1、R2）；于是异常待遇逐渐变成日常。
2. **判断处境的核心坐标**：不要在零星甜蜜里迷失，直接对照内圈里你是被当「珍贵盟友（royalty）」还是「敌人（enemy）」（R7）。
3. **离不开不是软弱，而是三重生理与依恋机制**：① 切断依恋纽带的生理痛感比被虐待还剧烈，激活与断腿相同的脑区（R3）；② 正面回忆劫持——系统激活时只涌出少数好时光、自动屏蔽大量坏经历（R4）；③ 重逢即刻止痛效应——就像分离幼鼠只有重逢能一键缓解全部症状，所以人会反复回头（R5）。
4. **去活化是离开的必要阶段**：把一个人移出依恋系统，必须经历主动看见缺点、不再沉溺甜蜜的「去活化」过程（R6）。
5. **允许反弹、拒绝自责**：提前搭好亲友支撑网（R8），被正面回忆淹没时找好友做现实核对（R10）；就算一时滑回去也绝不自责（R9，越自责越激活依恋系统），记住再剧烈的痛终会过去（R11）。

## A1：来源应用

- **「敌人 vs 盟友」内圈九项信号对照（第 10 章 · 第 327~329 行）**：对外客气对你刻薄、羞于让亲友知道真实待遇、有急事不确定他会赶来、你的身心健康排位极低等，完整对比表见 [references/attach-breaking-up.md](references/attach-breaking-up.md)。
- **度过分手的九条实操策略（第 10 章 · 第 339~343 行）**：① 问自己是 royalty 还是 enemy（R7）；② 提前建支撑网（R8）；③ 头几晚住在有支持的住处；④ 用亲友、运动、饮食等满足依恋与安抚需要；⑤ 滑回去别羞耻（R9）；⑥ 像照顾断腿一样善待自己；⑦ 正面回忆涌上时找朋友 reality check（R10）；⑧ 写下所有想离开的理由清单随时翻看（R6）；⑨ 记住这阵痛终会过去（R11）。

## A2：典型触发场景

- 关系里反复哭泣、被贬低，却一次次下定决心又走不掉
- 分手后控制不住想复合、反复翻看对方动态或深夜发消息
- 对方对外人温柔体贴、唯独对自己冷漠刻薄，怀疑是不是自己不够好
- 明知道该离开，却总因为想起他偶尔的好而心软动摇
- 正在筹备离开，但独自硬扛、不知第一步先做什么

## E：执行步骤

1. **优先核查人身与现实安全红线**　输入：用户对当前关系伤害的描述 → 输出：是否存在暴力、威胁、跟踪、限制自由、经济控制或自伤/伤人风险。
   - 🛑 **CHECKPOINT（安全闸）**：一旦出现任何暴力、威胁、跟踪、限制人身自由、经济胁迫或自伤/伤人意念 → **立即停止「该不该分」的关系分析**，直接转入 B 节安全兜底与紧急求助渠道。
2. **对照内圈坐标，摆清处境而不代做决定**　输入：日常相处的具体待遇 → 输出：「敌人 vs 盟友」对照画像（R1、R7，详见 [references/attach-breaking-up.md](references/attach-breaking-up.md)）。
   - 🔴 **CHECKPOINT**：若用户逼问「你直接告诉我该不该分吧」 → 明确拒绝代做决定，只把内圈信号、继续留下的代价与离开的选项摆清，把最终选择权交还用户。
3. **拆解「离不开」的三重机制，先止住羞耻与自责**　输入：用户反复回头或想复合的经历 → 输出：用分离之痛（R3）、正面回忆劫持（R4）、重逢止痛（R5）三点解释，明确驳斥「我活该/我软弱/我有病」。
   - 🔴 **CHECKPOINT**：若用户正处强烈反弹期（刚滑回去复合或又联系了对方）→ 严禁指责或催促「你怎么又回去了」，引用 R9 止住自责，改给「找亲友现实核对（R10）+ 翻离开理由清单（R6）」。
4. **若用户选择离场，落出支撑网与安全离场清单**　输入：用户的居住、亲友与现实约束 → 输出：离场行动卡（提前向 1 位可信亲友说清实情 R8 + 头几晚有支持的住处 + 离开理由清单 R6 + 照顾身体与饮食 + 反弹应对卡 R10、R11）。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 替用户拍板分手或复合 | 「照你说的，你今天必须马上分手」 | 🛑 只摆内圈事实与选项（R7），最终去留由用户本人决定 |
| 在暴力/控制关系里分析依恋 | 对方有摔物、恐吓或跟踪，仍在聊内圈理论 | 🛑 立即安全出口，停止关系分析，优先人身安全 |
| 把分离之痛轻描淡写为矫情 | 「别矫情了，赶紧狠心忘了他」 | 🛑 引 R3、R11 校准：痛是真实生理性的，像照顾断腿一样允许恢复 |
| 谴责用户「去活化太冷血」 | 指责用户开始罗列对方缺点不够体面 | 🛑 引 R6 纠偏：去活化是把人移出依恋系统的必要过程 |
| 因滑回去复合而羞辱或定性失败 | 「你又联系他了，彻底没救了」 | 🛑 引 R9 纠偏：反弹是常态，越自责越激活系统；拿出现实核对卡重来 |
| 给受害者贴「活该/自虐」污名 | 「正常人早走了，你离不开肯定你有问题」 | 🛑 明确驳斥污名：依恋机制力量极强（R3~R5），与人格缺陷无关 |

**如果 X 失败 → Y**：
- 如果用户面临孩子抚养、经济依赖、住房或身份等沉重现实约束 → 不轻飘飘喊「快走」，先盘点可调动的现实支持、法律/社工资源与分步安全缓冲。
- 如果用户要求替其起草报复、公开曝光或羞辱对方的方案 → 拒绝报复与曝光，拉回保护自身安全与顺利离场。
- 如果出现暴力、威胁、跟踪、控制、限制自由或自伤/伤人意念 → 立即中止分析，提供安全求助渠道：中国大陆 **110（报警）**、**12338（妇女维权）**、心理援助热线 **12320** 转精神卫生；美国全国反家暴热线 **1-800-799-7233**、危机热线 **988**。
- 如果用户引用的书内细节未在 R1–R11 命中 → 回查 `sources/attached.txt` 第 10 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **不代做决定**：本 skill 负责看清内圈处境、解释反弹机制与规划安全离场，绝不替用户拍板。
2. **人身安全至上**：任何暴力、恐吓、跟踪、控制或自伤危机高于一切分析。
3. **尊重生理痛感**：不轻视、不催促「快点走出来」，允许反复并防范自责（R3、R9）。
4. **拒绝报复与污名**：不羞辱用户，也不鼓励报复或公开曝光对方。

**自查清单**：
- [ ] 我已第一时间核查并排除了暴力、威胁、跟踪、限制自由等安全红线
- [ ] 我对照内圈「敌人 vs 盟友」摆清了处境，没有替用户拍板决定
- [ ] 我用三重机制解释了「离不开」，帮用户撤掉了自责与污名
- [ ] 我已帮用户列出提前支撑网与离开理由清单
- [ ] 我预设了反弹应对卡，并明确滑回去不等于失败

## 📖 练习手册

1. **内圈待遇盘点**：用 [references/attach-breaking-up.md](references/attach-breaking-up.md) 逐条对照「敌人九信号」与「盟友五信号」，划出真实发生项。
2. **离开理由清单（去活化工具）**：写下所有让你想离开的具体事件，保存在手机备忘录置顶，想复合时先翻 3 遍（R6）。
3. **支撑网预热**：今天向至少 1 位可信亲友说出关系的真实处境，打破「羞于启齿」的孤立状态（R8）。
4. **反弹应对卡**：写下「当我被少数好回忆淹没想联系他时，我要先发消息给 ____ 做现实核对，再等 24 小时」（R10）。

## 🚫 反例黑名单（不要做的事）

1. **替用户下达「必须分手」或「必须复合」的命令**——剥夺用户自主权。
2. **在暴力、威胁、跟踪或限制自由关系中停留于依恋分析**——必须立刻转安全出口。
3. **用「你太软弱」「你活该」「正常人早走了」羞辱陷入关系的人**——违背 R3~R5 科学事实。
4. **把「滑回去联系对方」定性为彻底失败并加重自责**——违背 R9，会反向激活依恋系统。
5. **鼓励报复、羞辱、私密曝光或恶意纠缠前任**——增加安全与法律风险。
6. **忽视孩子、经济、住房等现实约束，空口喊「直接拎包走人」**——必须结合现实资源分步规划。

## 灰色地带

- **坏关系 vs 阶段性剧烈冲突**：不轻易一棍子打死，重点看是否存在反复的贬低、情绪无视与长期排位垫底，还是偶发冲突且双方均愿修复。
- **用户仍在犹豫摇摆**：不催促、不施压，只持续提供清晰的事实对照与支撑网准备，尊重用户自己的离场时机。
- **叠加现实约束（经济、育儿、住房、身份）**：把现实约束纳入离场准备清单，必要时同步接入法律咨询、社工或妇联/社区资源。
- **伴随自伤或重度抑郁风险**：安全优先于关系决策，先稳定当下生命安全并衔接专业医疗与危机干预。
