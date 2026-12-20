---
name: eft-healing-trauma-with-love
description: 当童年虐待、丧亲、战争、事故、重病等"关系之外的大创伤"冲击一个人时，帮伴侣成为对方的安全基地与真正的见证人，把锁住的感受分享核心痛、把羞耻去毒、把混乱讲成连贯故事。当用户说"我一想起那件事就发抖可我不想让他看见""他出事之后整个人锁起来了我快撑不住""是我活该是我脏了""一谈那件事就吵他嫌我小题大做"时使用。本 skill 只做伴侣陪伴、理解与练习，绝不替代专业心理治疗或危机干预。
input_schema:
  required: [trauma_event, survivor_shutdown_pattern, partner_response]
  optional: [shame_beliefs, trauma_echoes, support_network]
output_schema:
  primary:
    safety_check: string
    core_pain_share: string
    witness_response: string
  secondary: [signal_phrases, coherent_story, professional_referral]
---

# 以爱疗伤：让伴侣成为大创伤中的安全基地与真正的见证人

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》PART THREE · Healing Traumatic Wounds — The Power of Love）｜证据等级：firsthand｜速查与工作纸：[references/eft-healing-trauma-with-love.md](references/eft-healing-trauma-with-love.md)

## 触发条件

**应该触发**：
- 用户经历过"关系之外"的重大创伤（童年虐待、袭击、丧亲、重病、事故、战争/出警），至今一有风吹草动就失衡
- 伴侣出事后把自己彻底锁起来、拒绝交流，用户说"我快撑不住了"
- 幸存者陷入羞耻："我不想让他看见我这个样子""是我活该、我脏了、我不配被爱"
- 两人一谈创伤就吵，一方催"你怎么还放不下"，另一方觉得被轻描淡写
- 用户想在不替代专业治疗的前提下，知道伴侣到底能做些什么

**不应触发**：
- 伤害来自**伴侣本人**（关键时刻被丢下、被背叛、被否定）→ 走 `eft-forgiving-injuries`
- 伴侣间日常反复争吵循环与雷区 → 走 `eft-demon-dialogues` / `eft-raw-spot-deescalation`
- 当下仍在被施暴、被控制，或存在严重成瘾、长期出轨 → 走 B 节安全出口并转专业
- 出现急性精神危机、自杀或自伤风险 → 立即走危机支持与专业转介
- 需要医疗诊断、药物治疗或司法处理 → 转专业资源

## R：原文锚点

1. "Trauma is any terrifying event that instantly changes the world as we know it, leaving us helpless and emotionally overwhelmed."（《Hold Me Tight》· PART THREE · Healing Traumatic Wounds）
2. "If you have a responsive love partner, you have a secure base in the chaos. If you are emotionally alone, you are in free fall."（《Hold Me Tight》· PART THREE · Healing Traumatic Wounds）
3. "trauma experts overwhelmingly agree that the best predictor of the impact of any trauma is not the severity of the event, but whether we can seek and take comfort from others."（《Hold Me Tight》· PART THREE · Healing Traumatic Wounds）
4. "Whether we explicitly share what has happened to us or not, trauma is always a couple issue."（《Hold Me Tight》· PART THREE · Healing Traumatic Wounds）
5. "Going it alone after trauma — shutting down all emotions in an attempt to control the emotional turmoil — is disastrous for survivors and their relationships."（《Hold Me Tight》· PART THREE · Healing Traumatic Wounds · Staying Isolated）
6. "We need to be able to thaw out our feelings and share them with our lovers. This means that our loved ones, for a moment, also have to see the dragon’s face."（《Hold Me Tight》· PART THREE · Healing Traumatic Wounds · Locking Up Feelings）
7. "But monsters don’t stay in boxes. They get out."（《Hold Me Tight》· PART THREE · Healing Traumatic Wounds · Locking Up Feelings）
8. "the biggest sticking point in relationship problems, in my opinion, is the feeling of shame that afflicts survivors."（《Hold Me Tight》· PART THREE · Healing Traumatic Wounds · The Biggest Obstacle）
9. "We need our partner to be a safe haven and also a true witness to our pain, to assure us we are not to blame for what happened and that we are not weak for being helpless and overwhelmed."（《Hold Me Tight》· PART THREE · Healing Traumatic Wounds · The Biggest Obstacle）

## I：核心解释

1. **这是"关系之外的大创伤"**：创伤是瞬间掀翻世界、把人推入无助与淹没的可怕事件（R1）。它区别于 Conversation 5 的关系内旧伤，但无论是否说出口，创伤永远是伴侣共同面对的事（R4）。
2. **能否向爱人求助，比事件本身更能决定走向**：有回应的伴侣是混乱中的安全基地，孤立则是自由落体（R2）；决定创伤影响的最佳预测因子，不是事件有多惨重，而是能否向他人寻求并接受安慰（R3）。
3. **锁死情绪会把怪物逼出来**：独自硬扛、冻住全部情绪对幸存者和关系都是灾难（R5），因为怪物不会乖乖待在盒子里（R7），闪回、暴怒与麻木迟早漏出来伤及亲密。
4. **最大障碍是羞耻，解药是"安全港湾 + 真正见证人"**：幸存者常背负"我脏了、我活该、我太弱"的毒羞耻（R8），因此需要伴侣勇敢看见一小刻"龙的脸"（R6），并以见证人身份确认"这不是你的错，你不是软弱"（R9）。
5. **伴侣是资源，绝非专业治疗替代品**：重度闪回、失眠、物质依赖或自伤念头必须由专业创伤治疗师介入。

## A1：来源应用

- **只说核心痛，不必交出全部细节**：像书里的士兵与幸存者那样，先说出痛的核心与对自己的影响，秘密羞耻只需揭露"够验证最深恐惧"的一点。
- **伴侣去羞耻见证回应**：明确说出"这不是你的错，你只是受了伤，这毫无羞耻之处"（R9）；若伴侣自己被淹没，坦白说出来比默默走开好。
- **三件日常共抗工具**（工作纸见 [references/eft-healing-trauma-with-love.md](references/eft-healing-trauma-with-love.md)）：① A.R.E. 安全基地对话；② "上头/开火"降温信号短语；③ 一起复盘已做的应对，把灾难整理成一段连贯故事。

## A2：典型触发场景

- 童年受虐或被忽视的人，成年后一被伴侣靠近就惊恐想逃或爆发
- 遭遇袭击的幸存者在亲密接触时突发闪回，伴侣误以为被嫌弃
- 失去亲人后，一方反复想倾诉、一方彻底沉默封锁
- 经历重病、事故或高危职业创伤后暴躁失眠，伴侣觉得"他变了个人"
- 幸存者深信"我不配被爱"，不断把伴侣的关心往外推

## E：执行步骤

1. **安全筛查、专业转介判断与内外伤分流**　输入：用户描述的创伤事件、症状与当前关系状态 → 输出：安全筛查结论 + 关系外创伤确认（R1、R4）+ 是否须立即转介专业服务。
   - 🛑 **CHECKPOINT（安全闸）**：若出现自杀/自伤/伤人念头、急性精神危机、当下仍处虐待/暴力/成瘾/长期出轨，或症状严重到无法入睡、频繁闪回、无法正常工作 → 立即停止自助练习，优先转介危机热线或专业创伤治疗师；若核心伤来自伴侣本人，改道 `eft-forgiving-injuries`。
2. **表达核心痛，邀伴侣看见"龙的脸"**　输入：创伤核心痛点与锁死情绪的模式（R5、R7） → 输出：一段只讲核心痛、不强求全部细节的表达（R6）。
   - 由幸存者自主决定说多少，绝不逼供细节；伴侣先只做一件事——在场听见。
   - 🔴 **CHECKPOINT**：若伴侣立刻跳入"行动/解决问题模式"（催振作、讲道理、轻描淡写）→ 温和叫停，提醒伴侣先停下修问题，留在现场接住痛（R2、R6）。
3. **伴侣做安全港湾与去羞耻见证人**　输入：步骤 2 的核心痛与隐藏的羞耻信念（R8） → 输出：一句明确"不是你的错 + 你不是软弱"的见证回应（R9）。
   - 借助 [references/eft-healing-trauma-with-love.md](references/eft-healing-trauma-with-love.md) 去羞耻句型拆解"我活该/我脏了/我不配"。
   - 🔴 **CHECKPOINT**：若伴侣听完后自己情绪淹没、发慌想躲 → 指导伴侣直接说出"我现在也有点被吓到了，但我不想丢下你"，坦白远胜默默离场。
4. **建立 A.R.E. 安全基地、信号短语与连贯故事**　输入：前 3 步的见证与信任 → 输出：1–2 句"快上头/闪回"预警信号语 + 一起复盘应对的连贯故事雏形 + 必要专业支持计划。
   - 明确症状回响不是针对伴侣的人身攻击，两人都是并肩作战的战士（R3、R4）。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 催人振作、轻描淡写 | "都过去了别想了，你要坚强点" | 🛑 叫停行动模式，回到在场听见与 R9 见证句（"不是你的错"） |
| 把创伤症状当人身攻击 | 伴侣因对方退缩或暴躁而反击防御 | 🛑 拆清闪回/易怒是创伤回响（R7），不是对伴侣的否定；定好预警信号语 |
| 逼幸存者交代全部细节 | "你不把细节全说出来就是不信任我" | 🛑 立即制止逼供：节奏由幸存者定，只讲核心痛即可（R6） |
| 拿本 skill 替代专业治疗 | 出现重度闪回、抑郁、物质依赖仍只靠伴侣硬扛 | 🛑 明确本 skill 仅作伴侣陪伴工具，必须配合专业创伤治疗师 |
| 把关系外创伤混成关系内旧账 | 在创伤表达中突然翻起伴侣的旧错 | 🛑 两类伤必须分开处理，关系内旧伤另走 `eft-forgiving-injuries` |
| 危机／自伤／持续暴力仍在发生 | 提到不想活、当下仍遭施暴或严重成瘾 | 🛑 立即中止练习，转危机干预与专业安全资源，不做任何诊断 |

**如果 X 失败 → Y**：
- 如果幸存者暂时完全说不出口 → 尊重节奏不施压，伴侣只需持续发出稳定在场的信号（"我在这儿，等你准备好了再说"，R2）。
- 如果伴侣自己也因照护而精疲力竭或出现二次创伤 → 承认伴侣同样是承受者，但不在幸存者表达时段插队，另找单独时段与外部支持。
- 如果出现自杀/自伤风险、重度闪回失能、暴力或成瘾 → 立即中止技术步骤，明确转介专业心理与医疗危机服务。
- 如果用户引用的原书说法不在 R1–R9 → 回查 `sources/hold-me-tight.txt` Part Three 核验；未见则明说，不编造出处。

**边界规则**：
1. **绝不替代专业心理治疗**：创伤与危机必须由专业服务介入，本 skill 只做伴侣陪伴、理解与练习，不做诊断。
2. **严分关系外与关系内创伤**：外部灾难/童年受虐走本 skill，伴侣造成的旧伤走 `eft-forgiving-injuries`。
3. **节奏完全由幸存者主导**：说多少、何时说由当事人定，伴侣只负责在场与见证（R9）。
4. **安全与危机永远第一**：任何自伤、急性危机、暴力、成瘾、长期出轨立刻走安全出口。

**自查清单**：
- [ ] 我已排除急性危机、自伤风险及当下暴力/成瘾，并清楚何时必须转专业治疗
- [ ] 我已分清这是关系外大创伤，而非伴侣造成的关系内旧伤
- [ ] 幸存者只按自己节奏表达了核心痛，未被逼问全部细节
- [ ] 伴侣做到了在场见证，并明确说出"不是你的错、你不是软弱"
- [ ] 我们约定了"快上头/闪回"时的信号短语，并开始一起把混乱理成故事

## 📖 练习手册

1. **安全与专业支持盘点**：确认是否存在危机或重度症状，写下可联系的专业求助渠道。
2. **两句核心痛**：不写创伤细节，只在 [references/eft-healing-trauma-with-love.md](references/eft-healing-trauma-with-love.md) 写下"最核心的痛是……它让我感到……"（R6）。
3. **去羞耻对照卡**：左侧写下自责/羞耻念头（R8），右侧写下一句见证人回应（R9）。
4. **预警信号短语**：共同定 1–2 句"我快被拉回当时/快上头了"的降温暗号。
5. **并肩应对清单**：列出事发至今你们已经做到的应对与支撑，拼成一段连贯故事。

## 🚫 反例黑名单（不要做的事）

1. **拿伴侣陪伴替代专业创伤治疗**——重度创伤与危机必须有专业治疗师介入。
2. **逼迫幸存者复述全部创伤细节**——强迫复述极易引发二次创伤闪回。
3. **把闪回、麻木、易怒当成针对伴侣的人身攻击**——误判症状会点燃新的恶魔对话。
4. **在幸存者表达伤痛时插入伴侣自己的委屈旧账**——伴侣的疲惫需另约时段被照顾。
5. **用"想开点、坚强点"的道德劝慰代替见证**——去羞耻靠的是被看见与 R9 明确保证。
6. **在存在自伤风险或持续暴力时继续做练习**——必须立刻走危机支持与安全出口。

## 灰色地带

- **幸存者暂时拒绝开口**：不强推，提醒 R5、R7 的同时完全尊重当事人节奏，伴侣以日常稳定在场慢慢积攒安全感。
- **秘密羞耻涉及现实过错或法律风险**：情感上只需揭露够验证最深恐惧的一点，但涉及现实安全或法律问题时须优先转专业与法律渠道。
- **创伤后的性亲密触发闪回**：关键在于当场说出"刚刚触发了闪回，不是讨厌你"，避免伴侣私人化为被拒绝，持续困扰须配合专业治疗。
- **伴侣同样出现失眠或噩梦**：承认双方都是战士，安排单独时段与外部支持照顾伴侣的耗竭。
