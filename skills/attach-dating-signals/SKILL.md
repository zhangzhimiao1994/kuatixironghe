---
name: attach-dating-signals
description: 约会初期红灯信号判读与投入决策。当用户单身或刚交往，想判断「他值不值得继续投入」「这些表现算不算回避红灯（Smoking Guns）」「他说喜欢我却从不明确关系」「表达需要后他说我太敏感」时使用；依据《Attached》第 4、5、11 章的红灯清单、多点取证与有效沟通试金石（litmus test），把模糊直觉转成可观察的实时回应与止损标准。只判读对方信号与投入决策，不做焦虑型本人的情绪自助（转 attach-anxious-style），遇暴力或恐吓优先安全出口。
input_schema:
  required: [dating_stage, the_signals, user_feelings]
  optional: [partner_history, past_patterns, specific_incidents]
output_schema:
  primary:
    signal_reading: string
    litmus_test: string
    decision_criteria: string
  secondary: [smoking_gun_flags, safety_notes, follow_up_questions]
---

# 约会红灯判读：他值不值得投入的观察框架

**来源**：`sources/attached.txt`（《Attached》第 4 章 Golden Rule 3/4 + 第 5 章「Smoking Guns That Indicate You’re Dating Someone Avoidant」+ 第 11 章「Judging the Response」）｜证据等级：firsthand｜速查与工作纸：[references/attach-dating-signals.md](references/attach-dating-signals.md)

## 触发条件

**应该触发**：
- 「约会几次了，怎么判断他值不值得我继续投入？」
- 「他嘴上说要找理想关系，却总暗示那个人不是我，这算红灯吗？」
- 「他无视我的感受，被指出来还照旧，这正常吗？」
- 「我怕自己又选错人，怎么早点看出来回避信号？」
- 「他偶尔很甜，但总体让我一直不确定，要不要止损？」

**不应触发**：
- 核心是用户自己「一恋爱就焦虑、反复琢磨、忍不住查岗/连环发消息」→ 属焦虑型自助，转 `attach-anxious-style`
- 想系统判读自己或伴侣的两轴依恋风格 → 转 `attach-style-reading`
- 回避倾向本人的自助（一靠近就想跑、挑刺）→ 转 `attach-avoidant-style`
- 已长期在一起、核心是生活争吵拉扯 → 转 `attach-anxious-avoidant-trap`
- 只需写一段完整沟通脚本 → 转 `attach-secure-communication`
- 纯外形穿搭/约会去哪玩 → 不属本 skill

## R：原文锚点

1. "Instead of thinking how you can change yourself in order to please your partner, as so many relationship books advise, think: Can this person provide what I need in order to be happy?"（《Attached》· 第 5 章 · 第 161 行）
2. "Sends mixed messages —about his/her feelings toward you or about his/her commitment to you."（《Attached》· 第 5 章 · 第 163 行）
3. "Longs for an ideal relationship — but gives subtle hints that it will not be with you."（《Attached》· 第 5 章 · 第 163 行）
4. "Disregards your emotional well-being —and when confronted, continues to disregard it."（《Attached》· 第 5 章 · 第 163 行）
5. "Suggests that you are “too needy,” “sensitive,” or “overreacting” —thus invalidating your feelings and making you second-guess yourself."（《Attached》· 第 5 章 · 第 163 行）
6. "Addresses your concerns as “in a court of law” — responding to the facts without taking your feelings into account."（《Attached》· 第 5 章 · 第 163 行）
7. "Note that it is not specific behaviors that threaten to become smoking guns but rather an emotional stance—an ambiguity about the relationship that goes hand in hand with a strong message that your emotional needs are not so important to him or her."（《Attached》· 第 5 章 · 第 163 行）
8. "Don’t rely on one “symptom,” look for various signs."（《Attached》· 第 4 章 · 第 103 行）
9. "However, expressing your needs and true feelings can be a useful litmus test of the other person’s capacity to meet your needs."（《Attached》· 第 4 章 · 第 103 行）
10. "Try giving several people a chance, without settling on one person very early on, making sure to give a wide berth to those with potential smoking guns."（《Attached》· 第 5 章 · 第 167 行）

## I：核心解释

1. **评估核心换方向**：不再问「我怎么改才能讨好他」，而是问「这个人能不能提供让我幸福所需的亲密与回应」（R1）。
2. **红灯是一种「情绪立场」，不是孤立一句话**：真正危险的是对关系含糊不清，同时持续传递「你的情绪需要没那么重要」的立场（R7）。
3. **最硬红灯是「被指出后仍无视」**：单次疏忽可能是偶然，必须看跨次模式（R8）；但若反复发混合信号（R2）、暗示你不是理想人选（R3）、说你太敏感（R5）、只像法庭一样抠事实不接感受（R6），尤其被当面指出后继续无视你的情绪安好（R4），就属高危红灯。
4. **有效沟通是最准试金石**：把一条真实需要不带指控地说出口，对方在实时里的回应比任何口头承诺都更有信息量（R9）。
5. **未确定关系前的丰裕心态（abundance philosophy）**：在还没互认关系前，不早早单押一个人，给多位合适对象机会，同时主动绕开亮出红灯的人（R10）。

## A1：来源应用

- **Smoking Guns 红灯核对清单（第 5 章 · 第 163 行）**：逐条对照混合信号、理想关系但不是你、持续无视情绪、贬低你太敏感、法庭式只讲事实、忽略你说的话等项，完整表见 [references/attach-dating-signals.md](references/attach-dating-signals.md)。
- **有效沟通试金石（第 4 章 · 第 103 行 + 第 11 章 · 第 373 行）**：用「诚实 + 聚焦需要 + 具体 + 不责备 + 坚定」说出 1 条真实需要，例句：`"I need to feel confident in the relationship. When you chat up the waitress, I feel like I’m on thin ice."`
- **实时回应三档判读（第 11 章 · 第 357 行）**：接住感受并愿找折中（绿灯） vs 需再观察一次（黄灯） vs 逃避/防御/法庭式抠字眼/贬低你太黏（红灯）。

## A2：典型触发场景

- 约会几次后想尽早看出对方值不值得继续投入
- 对方口头说喜欢，却始终回避明确关系或未来安排
- 你认真表达不适，对方回「你想太多/你太敏感了」
- 约会时很甜、分开就失联，拿不准算不算红灯
- 每次指出某个问题，对方只辩论事实对错，完全不接你的感受

## E：执行步骤

1. **提取 2–3 个具体约会互动，拒绝单点或泛化**　输入：约会阶段与用户感受 → 输出：2–3 个可核对的具体互动事实（何时、对方做了什么、被提醒后怎么反应）。
   - 核对是否属于重复模式而非单次疏忽（R8）。
   - 🔴 **CHECKPOINT**：若用户只说「他忽冷忽热」「感觉怪怪的」却给不出具体事件 → 停在取证层，追问最近两次具体场景；若只约会 1–2 次且样本极少，明示信息不足，不急于贴红灯。
2. **逐条对照 Smoking Guns 红灯清单并做安全核查**　输入：步骤 1 的具体互动 → 输出：命中的红灯条目清单（R2~R7，详见 [references/attach-dating-signals.md](references/attach-dating-signals.md)），0 条也如实记录。
   - 重点识别 R4（被指出后继续无视情绪）与 R7（整体含糊且轻视你情绪的立场）。
   - 🛑 **CHECKPOINT（安全闸）**：若对方已出现恐吓、跟踪、强迫、羞辱贬低或限制自由 → 立即停止「设计试探」，直接转入 B 节安全出口与止损保护。
3. **设计 1 次不带操控的「有效沟通试金石」**　输入：用户 1 条真实未满足的需要 → 输出：2–3 句直接表达话术 + 三档回应判读标准（R9）。
   - 话术必须聚焦自身感受与需要，不含指责或最后通牒；提前写清「对方怎么回算接住、怎么回算红灯」。
   - 🔴 **CHECKPOINT**：若用户想用「故意不回消息、装忙、晒异性让他吃醋」来试探 → 立即拦停，点明这是操控而非试金石（R9），改写为坦诚直说。
4. **按实时回应做投入决策，而非无限「再等等」**　输入：试金石的实时回应（或已明确命中的硬红灯）→ 输出：三选一决策基准（继续推进 / 限期再观察一次 / 停止投入），并按关系状态决定是否启用丰裕心态（R1、R10）。
   - 仅当用户尚未确定关系时提示 R10（不早早单押一人）；若对方已反复命中 R4/R5/R6，直接标出止损依据，选择权交还用户。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 凭单一失误给对方判死刑 | 「他昨晚没秒回，肯定是回避型红灯」 | 🛑 引 R8 纠偏：单次症状不算数，须观察跨次模式与情绪立场（R7） |
| 把试金石做成操控游戏 | 「我故意三天不理他，看他慌不慌」 | 🛑 引 R9 纠偏：试金石是直说真实需要并看回应，严禁钓鱼、冷战或制造嫉妒 |
| 替对方下人格或临床诊断 | 「他就是冷血自恋、永远不会爱人」 | 🛑 只描述可观察的约会信号与回应能力（R1），不诊断人格 |
| 命中硬红灯仍无限「再给机会」 | 被反复说「太敏感」、被指出仍无视却想感化对方 | 🛑 引 R1、R4 明确止损判据：评估他能不能满足你，不是改造他 |
| 对已确定关系者套用多线约会 | 双方已互认恋爱，却照搬 R10 让用户同时接触别人 | 🛑 R10 仅限未确定关系的单身阶段；已确立关系转 `attach-secure-communication` 或 `attach-anxious-avoidant-trap` |
| 存在恐吓/控制仍安排试探 | 对方已有威胁或暴力倾向，还去约谈试探 | 🛑 立即安全出口，停止一切试探 |

**如果 X 失败 → Y**：
- 如果用户只给泛化印象或仅约会一两次、样本不足 → 列出需要补充观察的 2 个具体问题，暂不定性，不硬套红灯清单。
- 如果用户核心困扰其实是自己「遇到稳重对象觉得没火花、一冷就慌」 → 判定偏题，路由至 `attach-anxious-style` 处理自身情绪警报。
- 如果核查中出现恐吓、跟踪、羞辱、限制自由或肢体风险 → 立即中止判读与试探，转安全出口（中国大陆 110；美国全国反家暴热线 1-800-799-7233）。
- 如果用户提到的某条红灯未在 R1–R10 命中 → 回查 `sources/attached.txt` 第 5 章核验；书外内容明说边界，不编造出处。

**边界规则**：
1. **试金石用于取样，不用于逼迫改变**：目的是拿实时信息做决定（R1、R9），不是改造对方。
2. **模式优先于单次事件**：一次疏忽可给观察窗口，同一红灯重复 2–3 次才作决策依据（R8）。
3. **只给判据，不代为拍板**：清晰摆出绿/黄/红灯证据，最终去留由用户决定。
4. **人身安全高于一切**：遇暴力、跟踪、威胁立即转安全出口。

**自查清单**：
- [ ] 我手上是 2–3 个具体互动，不是抽象猜测
- [ ] 我逐条对照过 Smoking Guns 清单并记下了命中条数
- [ ] 我的试金石是一句不带指控的真话，不含操控或冷战
- [ ] 我提前写清了「接住 / 中性 / 红灯」三档回应标准
- [ ] 我已核对不存在暴力、威胁或控制等安全红线

## 📖 练习手册

1. **红灯清单打勾**：用 [references/attach-dating-signals.md](references/attach-dating-signals.md) 对正在接触的对象逐条核对 Smoking Guns，写下对应具体事件。
2. **试金石草稿**：把 1 条最让你不安的需要写成 2 句不带责备的话（R9），先写下「对方怎么回我才算接住」。
3. **实时回应归档**：说出试金石后 24 小时内，如实记录对方原话与后续行动，核对是否出现「口头道歉、行动照旧」。
4. **选人视角切换**：写下 3 条你最看重的亲密需要，用 R1 提问：「以他目前展现的能力，能满足哪几条？」

## 🚫 反例黑名单（不要做的事）

1. **用装忙、故意不回、晒异性制造嫉妒做「试探」**——属操控与抗议行为，违背 R9。
2. **仅凭约会一两次的小插曲就下终身定论**——样本不足，违背 R8。
3. **把「平静稳定、没有过山车」直接判为「没火花不合适」**——易误杀安全型对象，相关自助转 `attach-anxious-style`。
4. **在对方已反复贬低、无视情绪（R4、R5）后仍试图用「更懂事」感化对方**——违背 R1。
5. **给约会对象贴病理或人格诊断标签**——只评估回应能力与匹配度。
6. **在存在威胁、跟踪或暴力风险的关系里继续设计「试探」**——立即转安全出口。

## 灰色地带

- **害羞慢热 vs 回避红灯**：初期腼腆或慢热的人，在你直接温和说出需要时往往愿意倾听并调整；真正回避者则会防御、拖延或贬低你的需要——用 1 次试金石即可分辨。
- **用户自身需要尚未理清**：若用户自己都说不清「到底想要对方做什么」，先转 `attach-secure-communication` 澄清需要，再回本 skill 做试探。
- **口头嘴甜 vs 行动缺席**：以对方在关键时刻的持续行动与被指出后的调整为准（R4、R7），不被零星甜言蜜语抵消长期失联。
- **借红灯清单泛化「所有异性都不靠谱」**：若用户连续在无具体事实时给所有对象打红灯，停下清单核对，回到具体事实与自身择偶模式复盘。
