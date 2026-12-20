---
name: attach-anxious-style
description: 焦虑型依恋自助与情绪降噪。当用户出现「他一冷淡我就心慌、一热情就狂喜」「一天刷十次手机等消息」「反复琢磨他一句话什么意思」「忍不住连环发消息或故意冷战」「遇到稳定诚实的人却觉得没火花」时使用；依据《Attached》第 5 章的敏感化依恋系统、morph-movie 抢跑误读、激活策略与抗议行为（protest behavior），帮用户接住具体处境、给出正面判断并落出可打勾的慢一拍动作与直说话术。不做临床诊断，不对原生家庭下硬断言，遇暴力控制或自伤危机优先安全出口。
input_schema:
  required: [activated_moment, the_trigger, my_reaction]
  optional: [relationship_stage, protest_log, partner_availability]
output_schema:
  primary:
    activated_pattern: string
    mechanism: string
    action: string
  secondary: [uncertainty_flags, follow_up_questions]
---

# 焦虑型依恋自助：看懂你被拉响的警报，把系统调回安全区

**来源**：`sources/attached.txt`（《Attached》第 5 章「Living with a Sixth Sense for Danger: The Anxious Attachment Style」）｜证据等级：firsthand｜速查与工作纸：[references/attach-anxious-style.md](references/attach-anxious-style.md)

## 触发条件

**应该触发**：
- 「他一冷淡我就心慌，他一热情我又特别开心，我是不是太黏了？」
- 「我一天刷十次手机等他消息，这根本不是平时的我」
- 「他一句话我能琢磨一整晚，总往坏处想」
- 「我忍不住发一长串消息，或者故意不理他让他来找我」
- 「遇到一个稳定、诚实的人，我却觉得没火花」

**不应触发**：
- 想判断约会对象身上的回避红灯、值不值得继续投入 → 转 `attach-dating-signals`
- 想系统判读自己或对方的两轴依恋风格 → 转 `attach-style-reading`
- 回避倾向本人的自助（一靠近就想跑、挑刺、怀念前任）→ 转 `attach-avoidant-style`
- 已陷在焦虑-回避循环、老为同一件生活小事反复争吵 → 转 `attach-anxious-avoidant-trap`
- 只需写一段完整沟通脚本 → 转 `attach-secure-communication`
- 存在暴力、控制或急性自伤危机 → 优先安全出口与专业资源

## R：原文锚点

1. "If you have an anxious attachment style, you possess a unique ability to sense when your relationship is threatened. Even a slight hint that something may be wrong will activate your attachment system, and once it’s activated, you are unable to calm down until you get a clear indication from your partner that he or she is truly there for you and that the relationship is safe."（《Attached》· 第 5 章 · 第 127 行）
2. "The study showed that people with an anxious attachment style tend to jump to conclusions very quickly, and when they do, they tend to misinterpret people’s emotional state."（《Attached》· 第 5 章 · 第 129 行）
3. "If you just wait a little longer before reacting and jumping to conclusions, you will have an uncanny ability to decipher the world around you and use it to your advantage. But shoot from the hip, and you’re all over the place making misjudgments and hurting yourself."（《Attached》· 第 5 章 · 第 129 行）
4. "Activating strategies are any thoughts or feelings that compel you to get close, physically or emotionally, to your partner."（《Attached》· 第 5 章 · 第 129 行）
5. "Protest behavior is any action that tries to reestablish contact with your partner and get their attention."（《Attached》· 第 5 章 · 第 141 行）
6. "Remember, an activated attachment system is not passionate love."（《Attached》· 第 5 章 · 第 149 行）
7. "“Still waters run deep” is a good way of characterizing it."（《Attached》· 第 5 章 · 第 149 行）
8. "Don’t let emotional unavailability turn you on."（《Attached》· 第 5 章 · 第 157 行）
9. "By using the abundance philosophy, you maintain your ability to evaluate potential partners more objectively. What you are actually doing is desensitizing your attachment system and tricking it into being easier on you."（《Attached》· 第 5 章 · 第 169 行）
10. "But the abundance philosophy loses its effectiveness if you fail to recognize a keeper when you find one."（《Attached》· 第 5 章 · 第 173 行）

## I：核心解释

1. **敏感化的依恋系统**：焦虑倾向者的雷达极灵敏，一点细微变化就会拉响警报；一旦拉响，在收到「我在这儿、关系安全」的明确信号前很难静下来（R1）。
2. **敏感是优势，问题在「抢跑」**：morph-movie 实验证明焦虑者捕捉情绪变化很快，但立刻下结论时极易误读；多等一会儿、拿到更多信息再反应，敏感就会变成优势（R2、R3）。
3. **被拉响的警报 ≠ 真爱**：忽冷忽热制造的「焦虑＋琢磨＋偶尔狂喜」过山车是被激活的依恋系统，不是激情真爱；真正的爱更像「静水流深」的安心（R6、R7）。
4. **激活策略与抗议行为**：脑海里反复想他、只记他的好、神化对方属激活策略（R4）；狂发消息、冷暴力、记账式回消息、威胁离开、故意让对方吃醋属抗议行为（R5），两者都会把关系推向失控。
5. **别把「不可得」当心动，也别把平静当无聊**：对忽冷忽热上头是被不可得勾住（R8）；单身未定关系时可用丰裕心态给系统脱敏（R9），但遇到稳定可靠的人须给足时间辨认（R10）。

## A1：来源应用

- **回答铁律（先于理论，面向用户输出时强制执行）**：
  1. **先用用户原话复述具体处境**：只用用户给出的事实，**严禁虚构任何用户没说过的场景或对话**；用户没给的具体场合，改用邀请式问回（如「如果你记得最近一次被当面点到的情形：他当时原话是什么、你当时怎么回的？」）。
  2. **三层齐备、正文目标 ≤700 字、去说教与术语降级**：必须齐备「① 接住（贴用户原话）→ ② 一句正面判断（先定能定的，不能定的交回用户，**只给做法不给判断＝不合格**）→ ③ 1 个本周可打勾动作 + 1 句能直接说出口的话术」。全文最多用 1 句大白话点明机制（如「被冷落时自动拉响的警铃」），禁堆叠术语，禁「你要知道/你应该明白」等教训句，删节只删重复与说教、绝不删判断。
  3. **两类场景各走各的骨架**：关系类（回消息慢/忽冷忽热）贴「连发消息的当下 + 联系节奏」；职场类（严厉领导）贴「具体被审视的原话 + 当场如何应」，严禁套用同一副模板。
  4. **原生家庭与童年边界**：不对原生家庭下因果硬断言，最多说「可能和早年经验有关，需要你自己对照」；一旦涉及童年被忽视或虐待创伤联想，明确转介专业心理咨询师/治疗师。
  5. **关系状态闸门**：R9 的「多线接触、不早早锁定」**仅限尚未确定关系的单身/约会初期**；若用户已有伴侣、已互认或同居，一律禁提多线接触，改走关系内部直说需要与重建可预测联系。
- **清单与工作纸**：激活策略清单、七类抗议行为清单与两类场景对照表详见 [references/attach-anxious-style.md](references/attach-anxious-style.md)。

## A2：典型触发场景

- 对方回消息越来越慢，一天刷十次手机，没忍住连发一串后更慌
- 他一冷淡就心慌失眠，他一热情又瞬间狂喜，反复坐过山车
- 反复琢磨对方一句话的潜台词，总往「他是不是不要我了」想
- 忍不住发长文质问、故意不回消息、记账或说狠话试探
- 遇到稳定坦诚的对象却觉得「没火花、太无聊」
- 职场里总遇严厉领导，一被点名就心里发紧、事后反复复盘每句话

## E：执行步骤

1. **用用户原话接住具体处境，并核查关系状态与安全线**　输入：用户原话中的触发时刻、关系状态与当下反应 → 输出：1–2 句贴原话复述 + 场景归类（关系类 vs 职场类）+ 关系状态标定（单身未定 vs 已有伴侣）。
   - 严禁补写用户未提及的对话或细节；缺具体场合时用邀请式把空位留给用户填写。
   - 🔴 **CHECKPOINT**：若准备输出理论却尚未复述用户具体处境，或发现自己编造了用户没说过的场景 → 立即停住重写，先贴原话接住，空位改邀请式。
   - 🛑 **CHECKPOINT（安全闸）**：若涉及伴侣暴力、威胁、控制，或用户出现自伤/伤人意念与严重崩溃 → 立即停止自我调节练习，转 B 节安全出口与专业资源。
2. **给出一句正面判断，把体验命名为人话「警铃」而非「真爱」**　输入：步骤 1 的具体事件与用户核心疑问 → 输出：1 句正面判断（先定能定的事实，如「他慢回≠他不要你，那是联系节奏的事，不是你不值得」；不能定的如「是否源于原生家庭」交回用户）+ 1 句大白话机制点明（R1、R6、R7）。
   - 关系类点破「过山车不是真爱」（R6、R8）；职场类区分「挑那件事」与「否定你这个人」，并对童年创伤联想保留专业咨询转介。
   - 🔴 **CHECKPOINT**：若草稿只给了做法、缺了回答用户核心疑问的那句正面判断，或堆砌了「依恋系统/敏感化/去激活」等术语 → 立即补齐正面判断并将术语降级为 1 句大白话。
3. **拆出「抢跑误读」与「抗议行为」，换成慢一拍的直说话术**　输入：用户的应激念头与冲动动作 → 输出：激活念头/抗议行为辨认（R4、R5，对照 [references/attach-anxious-style.md](references/attach-anxious-style.md)）+ 「慢一拍再拿信息」校准（R2、R3）+ 1 句可直接说出口的话术。
   - 出现威胁离开、冷暴力、查岗、记账、制造嫉妒等抗议行为（R5）时，立刻改写为直接表达需要（深度脚本可转 `attach-secure-communication`）。
4. **按关系状态落出唯一可打勾的本周动作**　输入：步骤 1 标定的关系状态 + 步骤 3 的话术 → 输出：唯一 1 个本周可打勾的具体动作（≤700 字收口）。
   - 仅当明确为单身未定关系时，方可启用 R9 脱敏思路并提醒 R10（给稳定的人时间）；若已在确定关系中，一律落在关系内部重建可预测连接（如约定联系节奏、想连发时先记一笔不按发送）。
   - 🔴 **CHECKPOINT**：若用户已有伴侣/已互认/同居，草稿中却出现「同时多接触几个人/别早早锁定」→ 立即删除，改回关系内部可预测连接动作。

> **输出纪律**：先给 2–3 句结论速览（含贴原话接住与正面判断），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 唯一可打勾行动与话术」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 虚构用户没说过的具体经历 | 替用户编「上次他把你叫进办公室说……」 | 🛑 删掉一切虚构叙事，改用邀请式请用户自填原话与反应 |
| 只给做法、缺正面判断 | 用户问「他慢回是不是不要我」，只答「慢一拍记一笔」 | 🛑 补齐正面判断（先定能定的，不能定的交回用户）；删节只删说教不删判断 |
| 对已有伴侣者套用多线约会 | 已互认恋爱却照搬 R9 让其「多接触几个人」 | 🛑 先核关系状态；已有伴侣一律禁提多线，改走关系内部约定联系节奏 |
| 对原生家庭下硬断言或漏转介 | 「你就是因为小时候没人管才黏人」 | 🛑 改「可能与早年经验有关，由你自己对照」；涉童年创伤联想明确转介专业咨询 |
| 堆术语、长说教或两类同骨架 | 满篇「敏感化/抢跑/你要知道…」，关系类与职场类同壳 | 🛑 压至 ≤700 字、术语降级为 1 句大白话、按关系类与职场类各自事实重写 |
| 拿「焦虑型」豁免查岗与失控 | 「我太爱他、我是焦虑型，所以连环 call 没错」 | 🛑 引 R5 纠偏：类型解释自动倾向，绝不豁免抗议行为的伤害责任 |

**如果 X 失败 → Y**：
- 如果用户未给出具体触发时刻或职场原话 → 不编造经过，用邀请式追问最近一次具体细节，同时给出可先落地的记录动作。
- 如果用户将「没火花」误判为不合适而想立刻淘汰稳定对象 → 引 R6、R7、R10 提醒「静水流深」与过山车的区别，把决定权留给用户。
- 如果涉及伴侣暴力/控制或用户出现自伤/伤人意念与严重崩溃 → 立即停止自助练习，转安全出口与专业资源（中国大陆 110/120，心理援助热线 12320 转精神卫生；美国 988 / 反家暴热线 1-800-799-7233）。
- 如果用户引用的书内机制未在 R1–R10 命中 → 回查 `sources/attached.txt` 第 5 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **不做诊断与宿命标签**：焦虑倾向不是病，敏感在慢一拍后可转化为优势（R3）。
2. **绝不虚构、必给判断**：只用用户原话事实，三层（接住 → 正面判断 → 唯一动作与话术）缺一不可。
3. **不越原生家庭与临床边界**：不对童年做因果定论；涉创伤或确诊焦虑优先专业心理治疗师。
4. **人身安全高于一切**：暴力、控制或急性自伤危机立即转安全出口。

**自查清单**：
- [ ] 我先用用户原话复述了具体处境，且零虚构细节
- [ ] 我给出了正面回答用户核心疑问的一句判断，没有只给做法
- [ ] 全文术语不超过 1 句大白话，无「你要知道/你应该明白」式说教
- [ ] 我已核对关系状态，没有对已有伴侣者提「多线接触」
- [ ] 结尾只给了一个本周可打勾动作 + 一句直接话术，且核对了安全底线

## 📖 练习手册

1. **激活策略与抗议日志**：用 [references/attach-anxious-style.md](references/attach-anxious-style.md) 记录本周每次想连发消息/冷战的时刻，先记一笔不按发送，再写 1 句直说话替代。
2. **慢一拍实验（morph-movie 原则）**：下次对一条消息瞬间起慌时，设定 15 分钟冷静窗，多拿一条客观事实后再决定怎么回（R3）。
3. **「静水流深」对照**：写下最近让你觉得「心跳加速」和让你觉得「踏实放松」的两个瞬间，分辨哪一个才是真正的安心（R6、R7）。
4. **单身专属脱敏（仅未定关系者）**：在未互认前保持正常社交与多线认识，观察自己的警报是否不再被单一个人轻易拉满（R9、R10）。

## 🚫 反例黑名单（不要做的事）

1. **替用户虚构没说过的经历、对话或职场细节**——必须只用用户原话，缺项改邀请式提问。
2. **只给做法不给正面判断，或为压字数把判断删掉**——接住、判断、动作与话术三层缺一不可。
3. **对已在确定关系中的用户提「同时多接触几个人/别早早锁定」**——R9 仅限未定关系的单身期。
4. **拿「我是焦虑型」为查岗、连环打、冷暴力、威胁离开等抗议行为开脱**——违背 R5 责任边界。
5. **对原生家庭/童年下因果硬断言，或遇到童年创伤联想不给专业转介**——越界且有风险。
6. **反复堆叠「依恋系统/敏感化/去激活」术语或使用「你要知道…」长篇说教**——把自助工具变成冷冰冰的模板课。
7. **在存在暴力、控制或急性自伤危机时继续做自我调节练习**——必须立即转安全出口。

## 灰色地带

- **真焦虑风格 vs 情境性应激**：分手、丧亲、高压裁员期人人都可能短暂警报拉满，须看跨时间长期模式，不以单段低谷定性。
- **混合型（高焦虑 + 高回避）**：既渴望极度靠近又在靠近后本能退缩，须同时看两条线，不硬塞进单纯焦虑框架。
- **已在心理咨询或服药治疗中**：若本自助练习与治疗师/医生方案冲突，优先遵循专业人员安排。
- **对方确实长期忽冷忽热且拒绝沟通**：先停下「是我太敏感」的自我归因，转 `attach-dating-signals` 或 `attach-anxious-avoidant-trap` 评估对方回应能力。
