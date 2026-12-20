---
name: attach-avoidant-style
description: 回避型依恋自助与去激活策略松动。当用户发现「一靠近就想跑」「关系一稳定就开始挑对方小毛病」「总惦记前任的好、觉得现任差远了」「在等完美的 the one」「明明想要亲密却本能推开对方」时使用；依据《Attached》第 6 章的去激活策略（deactivating strategies）、幻影前任、过度自我依赖陷阱与八条停止推开爱的行动，帮用户分辨防御性否定与真实不合适，并落出可执行的靠近小步。不做临床诊断与宿命标签，遇暴力控制或急性危机优先安全出口。
input_schema:
  required: [pull_away_pattern, specific_trigger, aftereffect]
  optional: [partner_complaints, past_relationships, self_reliance_beliefs]
output_schema:
  primary:
    deactivating_pattern: string
    mechanism: string
    action: string
  secondary: [uncertainty_flags, follow_up_questions]
---

# 回避型依恋自助：看清你在用什么把爱推开

**来源**：`sources/attached.txt`（《Attached》第 6 章「Keeping Love at Arm’s Length: The Avoidant Attachment Style」）｜证据等级：firsthand｜速查与工作纸：[references/attach-avoidant-style.md](references/attach-avoidant-style.md)

## 触发条件

**应该触发**：
- 「我一觉得关系稳定就想跑，是不是我的问题」
- 「每次快确定关系，我就开始挑他各种毛病，看哪都不顺眼」
- 「我总是想起前任的好，觉得现任差远了」
- 「我在等那个对的人（the one），眼前的人总差点意思」
- 「明明想要亲密，可对方一靠近我就烦、好几天不想联系」

**不应触发**：
- 用户在判断「他是不是回避型」→ 转 `attach-style-reading` 或 `attach-dating-signals`
- 两人已陷在焦虑-回避循环、反复为同一琐事吵架 → 转 `attach-anxious-avoidant-trap`
- 只需写一段表达空间需求的沟通脚本 → 转 `attach-secure-communication`
- 伴侣存在暴力、控制或欺骗伤害 → 优先安全出口与事实核查，不做防御归因

## R：原文锚点

1. "A deactivating strategy is any behavior or thought that is used to squelch intimacy. These strategies suppress our attachment system, the biological mechanism in our brains responsible for our desire to seek closeness with a preferred partner."（《Attached》· 第 6 章 · 第 191 行）
2. "The more you use these tools, the more alone you’ll feel and the less happy you’ll be in your relationship."（《Attached》· 第 6 章 · 第 191 行）
3. "Many avoidants confuse self-reliance with independence. Even though it’s important for each of us to be able to stand on our own two feet, if we overrate self-reliance, we diminish the importance of getting support from other people, thus cutting ourselves off from an important lifeline."（《Attached》· 第 6 章 · 第 195 行）
4. "Once at a safe distance, the threat of intimacy is gone and you no longer feel the need to suppress your true feelings."（《Attached》· 第 6 章 · 第 203 行）
5. "Even though you’ll probably never get back together with your phantom ex, just the knowledge that they’re out there is enough to make any new partner seem insignificant by comparison."（《Attached》· 第 6 章 · 第 205 行）
6. "What you don’t realize is that this surge of negativity could in fact be a deactivating strategy, unconsciously triggered to turn off your attachment needs."（《Attached》· 第 6 章 · 第 205 行）
7. "As you read this chapter, it becomes apparent that being avoidant isn’t really about living a self-sufficient life; it’s about a life of struggle involving the constant suppression of a powerful attachment system using the (also powerful) deactivating strategies."（《Attached》· 第 6 章 · 第 207 行）
8. "Make them into your soul mate by choosing them out of the crowd, allowing them to get close (using the strategies we offer in this chapter) and making them a special part of you."（《Attached》· 第 6 章 · 第 211 行）
9. "As an avoidant, it’s easier to get close to your partner if there’s a distraction (remember the experiment with a distraction task)."（《Attached》· 第 6 章 · 第 211 行）

## I：核心解释

1. **回避不是「不需要爱」，而是持续压制依恋系统**：实验表明回避者同样拥有完整的依恋需求，只是用强力的去激活策略（deactivating strategies）不断把亲密渴望压下去（R1、R7）；一旦分心防御松动，真实依恋感受就会浮现。
2. **工具越顺手，内心越孤独**：挑小毛病、不承诺、亲密后消失、精神抽离、保持模糊这些去激活手段挡住的不只是伴侣，更是自己的亲密幸福——用得越多，越孤独、满意度越低（R2）。
3. **把「只能靠自己」误当成独立**：过度高估自我依赖（self-reliance）会切断求助与支持的生命线，让人只盯自己需要、错失双向支撑的快乐（R3）。
4. **幻影前任（Phantom Ex）的运作机制**：真正分开、进入安全距离后，亲密威胁消失，被压制的深情回潮，你会突然只记得前任的好、把前任供上神坛，从而让每个新人都显得黯淡无光（R4、R5）。
5. **靠近后突然涌出的厌烦与「the one」迷思**：关系刚升温就突然嫌弃对方吃相、说话方式，多半是无意识触发的去激活策略，被误读成「他不是灵魂伴侣」（R6）；真正的灵魂伴侣是主动选择并允许对方靠近「养出来」的（R8）。

## A1：来源应用

- **十条常见去激活策略对照（第 6 章 · 第 191 行）**：嘴上说没准备好承诺却拖着、盯小缺点、怀念幻影前任、与别人调情制造不安全、不说我爱你却暗示有感觉、顺利时突然冷淡、投入无未来的关系、伴侣说话时精神抽离、藏秘密留模糊空间、回避肢体亲近。完整清单见 [references/attach-avoidant-style.md](references/attach-avoidant-style.md)。
- **八条停止推开爱的行动（第 6 章 · 第 209~211 行）**：① 识别去激活策略；② 弱化过度自我依赖、转向互相支持；③ 寻找安全型伴侣；④ 觉察对伴侣行为的负面误读；⑤ 写关系感恩清单；⑥ 拆掉幻影前任；⑦ 放下「the one」改为主动选择（R8）；⑧ 采用共同活动分心法（如一起做饭、徒步、运动，R9）。

## A2：典型触发场景

- 关系刚变认真或刚过完很甜的周末，突然挑刺或好几天不想联系
- 分手很久后疯狂怀念前任，觉得「那才是真爱，现任差远了」
- 反复觉得「对的人还没出现」，拿着完美清单淘汰眼前的人
- 伴侣倾诉或要求明确关系时，大脑瞬间放空或想逃开
- 觉得伴侣要求太多、快被吞没，只靠自己才觉得安全

## E：执行步骤

1. **定位此刻正在触发的去激活策略**　输入：用户「想跑 / 挑刺 / 想前任」的具体时刻 → 输出：对应十条去激活策略中的具体条目（R1、R7，详见 [references/attach-avoidant-style.md](references/attach-avoidant-style.md)）。
   - 先复述具体触发时刻与之后的感受（如推开后短暂松口气、随后更孤独，R2）。
   - 🔴 **CHECKPOINT**：若用户把回避当成「我天生冷血、改不了」的宿命标签 → 立即去标签，引用 R7 说明依恋系统仍在运作，这只是可松动的自动防御。
2. **严格区分「真实硬伤」与「防御性否定」**　输入：用户列出的对方缺点列表 → 输出：逐项标定「关系初期即存在的硬伤」vs「靠近后才突然放大的小毛病」（R6）。
   - 核对时间线：这个缺点是在亲密升温后突然变得无法忍受的吗？
   - 🛑 **CHECKPOINT（安全闸）**：若对方确实存在暴力、反复欺骗、出轨、财务/情感剥削或根本性不靠谱，或用户有自伤/崩溃危机 → 严禁用「你在防御」解释，直接走事实核查、止损离开或 B 节安全出口。
3. **拆解「幻影前任」或「the one」完美清单**　输入：用户理想化的前任或完美伴侣标准 → 输出：幻影前任现实还原（写下当年受不了的三件事与分手真相，R4、R5）或「the one」主动选择改写句（R8）。
   - 点破「等完美的人」常是拖延承诺的防御机制，但不说教、不羞辱。
4. **选定 1 个低压力的逆向靠近动作**　输入：步骤 1 识别的缺口与双方当下状态 → 输出：从八条行动中选 1 个本周可打勾的小动作（如一起做有外部焦点的活动 R9、写 3 天关系感恩清单、想消失时先发一句「我需要独处两小时，晚上回你」）。
   - 🔴 **CHECKPOINT**：若该动作引发强烈窒息感或崩溃感 → 立即缩小步幅（例如从「谈深刻感受」退回「一起做饭/散步的分心活动」R9）；若长期卡死，提示配合专业心理咨询。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把伴侣真实硬伤当成「我在防御」 | 对方反复欺骗/贬低，却硬说「是我回避型在挑刺」 | 🛑 先核客观事实与安全底线；硬伤与暴力走止损或安全出口 |
| 用「回避型」给冷暴力消失开脱 | 「我就是回避型，失联三天你得理解」 | 🛑 明确类型解释自动冲动（R1），绝不豁免失联或冷暴力的伤害责任 |
| 陷入宿命论放弃调整 | 「回避型改不了，我注定孤独终老」 | 🛑 引 R7、R8 纠偏：依恋系统仍在，八条行动可逐步松动防御 |
| 拿「等 the one」合理化拖着不承诺 | 边享受陪伴边说「还没确定你是对的人」 | 🛑 引 R6、R8 点破去激活机制，促使诚实面对自己与对方 |
| 反向拿理论给伴侣定罪 | 「都怪你太黏，逼出我的回避」 | 🛑 只描述互动触发与自身反应，不互相贴标签定罪（循环转 `attach-anxious-avoidant-trap`） |
| 强推高强度亲密导致二次退缩 | 要求用户立刻每天深聊情绪 | 🛑 改小步走，启用 R9 共同活动分心法降低防御压力 |

**如果 X 失败 → Y**：
- 如果用户只说「我好像总是爱无能」而无具体退缩时刻 → 追问最近一次「本来挺好却突然想拉开距离」的具体事件；仍缺则先用工作纸记录一周。
- 如果用户其实是想判断「约会对象是不是回避型」 → 判定偏题，路由至 `attach-style-reading` 或 `attach-dating-signals`。
- 如果发现关系中存在暴力、威胁、控制或用户有严重孤独绝望/自伤意念 → 立即停止自助练习，转安全出口与专业资源（中国大陆 110/120，心理援助热线 12320 转精神卫生；美国 988 / 反家暴热线 1-800-799-7233）。
- 如果用户引用的策略未在 R1–R9 命中 → 回查 `sources/attached.txt` 第 6 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **不做诊断**：回避倾向不是病态人格，也不是终身不变的标签。
2. **事实优先于防御归因**：先排除对方真实硬伤与伤害，再谈自身去激活策略。
3. **小步可行**：改变依赖自我觉察与意愿，优先从低阻力行动（如 R9 共同活动、感恩清单）起步。
4. **人身安全高于一切**：暴力、控制或急性心理危机优先安全出口。

**自查清单**：
- [ ] 我已找到最近一次「想跑/挑刺/想前任」的具体时刻
- [ ] 我把它对应到了十条去激活策略中的具体条目
- [ ] 我核对并排除了对方存在欺骗、贬低、暴力等真实硬伤
- [ ] 我没有拿「我是回避型」为消失、冷暴力或拖延承诺开脱
- [ ] 我选定了 1 个本周可打勾的低压力靠近动作

## 📖 练习手册

1. **去激活策略日志**：用 [references/attach-avoidant-style.md](references/attach-avoidant-style.md) 记录一周内每次「想跑/挑刺/精神抽离」的情境、念头与对应策略。
2. **幻影前任现实清单**：写下当年最受不了前任的 3 件具体事实及分手真相，打破安全距离滤镜（R4、R5）。
3. **3 天关系感恩清单**：每晚写下 1 件伴侣今天（哪怕很小地）帮到你或让你舒服的小事，对冲负面放大镜（R6）。
4. **共同活动分心实验**：本周安排 1 次有外部焦点的双人活动（一起做饭、徒步、拼图），体会防御放松时的靠近感（R9）。

## 🚫 反例黑名单（不要做的事）

1. **给用户或伴侣贴「回避型没救、天生冷血」等宿命标签**——违背 R7、R8。
2. **用「我是回避型」为无故失联、冷暴力、劈腿或长期拖延承诺开脱**——类型不豁免行为责任。
3. **把伴侣的真实暴力、欺骗或持续贬低解释成「自己在挑刺」**——必须先核事实与安全底线。
4. **把伴侣当成需要你去「改造」的项目，或逼自己用高强度深聊硬扛窒息感**——改用小步与 R9 分心法。
5. **用「等 the one」无限吊着眼前认真付出的伴侣**——违背诚实原则与 R8。
6. **在急性崩溃或暴力控制关系中继续做回避风格自助**——立即转安全出口。

## 灰色地带

- **真回避风格 vs 情境性退缩**：刚经历分手、丧亲、重大职业变故或极度疲惫时，人会暂时退缩自我保护，须看跨时间模式而非单一时期。
- **混合型（高回避 + 高焦虑）**：既怕被吞没又怕被抛弃，须同时结合 `attach-anxious-style` 与本 skill 两条线观察。
- **硬伤与挑剔边界模糊**：一时分不清是原则不合还是防御放大时，暂停下结论，以客观事实清单与 2–4 周观察为准，优先排除伤害。
- **正在接受心理咨询**：若本练习与治疗师的节奏或判断冲突，优先遵循治疗师安排。
