---
name: eft-raw-spot-deescalation
description: 找到伴侣冲突里一碰就失衡的"雷区"（raw spot），把表层的愤怒或麻木拆到底层的恐惧、悲伤、羞耻（书里的"2 Ds"：emotionally deprived / deserted）。当用户说"他一说那句话我就炸了""我自己都反应过头了""我表面发火，心里其实是怕""我整个人突然冷掉、麻木"时使用。若雷区已拆清、想把某次冲突重演一遍，转 eft-revisiting-rocky-moment；不适用于存在暴力、身体害怕伴侣、严重成瘾或长期婚外情的关系。
input_schema:
  required: [incident_description, surface_reaction, body_response]
  optional: [trigger_cue, catastrophic_meaning, suspected_origin]
output_schema:
  primary:
    raw_spot_name: string
    surface_vs_deep: string
    minimal_next_step: string
  secondary: [attachment_cue, two_Ds_pattern, soft_emotion_words]
---

# 雷区：把表层的愤怒或麻木，拆到底层的恐惧、悲伤、羞耻

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》PART TWO · Conversation 2: Finding the Raw Spots）｜证据等级：firsthand｜速查与工作纸：[references/eft-raw-spot-deescalation.md](references/eft-raw-spot-deescalation.md)

## 触发条件

**应该触发**：
- 用户描述"反应跟自己/情境不成比例"——一句小话却引爆大情绪
- 用户说"我表面上是生气，其实心里是怕／是空"
- 用户描述"突然冷掉、麻木、想逃"这类收得很快的反应
- 用户能讲出一个具体的"雷点"（某个词、某个语气、某次被丢下）
- 用户反复卡在同一个循环里，想找究竟是什么在点火

**不应触发**：
- 连冲突循环都还没看清 → 先走 `eft-demon-dialogues`
- 用户已能说清雷区、只想把某次冲突重演一遍 → 走 `eft-revisiting-rocky-moment`
- 关系创伤级别的事件（在最需要对方时被丢下、被背叛）→ 走 `eft-forgiving-injuries`
- 单纯的情绪管理／愤怒控制训练请求
- 用户只想学"怎么不被激怒"的技巧，不想理解关系里的依恋意义

## R：原文锚点

1. "What exactly is a raw spot? I define it as a hypersensitivity formed by moments in a person’s past or current relationships when an attachment need has been repeatedly neglected, ignored, or dismissed, resulting in a person’s feeling what I call the “2 Ds” — emotionally deprived or deserted."（《Hold Me Tight》· PART TWO · Conversation 2）
2. "The 2 Ds are universal potential raw spots for lovers."（《Hold Me Tight》· PART TWO · Conversation 2）
3. "Raw spots can occur during big transitions or crises — such as having a child, becoming ill, or suffering the loss of a job — when the need for support from our partner is particularly intense, but it doesn’t come."（《Hold Me Tight》· PART TWO · Conversation 2）
4. "Withdrawal and rage are the hallmarks of Demon Dialogues, and they mask the emotions that are central in vulnerability: sadness, shame, and, most of all, fear."（《Hold Me Tight》· PART TWO · Conversation 2）
5. "The key emotion here is fear, fear of the loss of connection."（《Hold Me Tight》· PART TWO · Conversation 2）
6. "There are two signs that tell you when your raw spot or your partner’s has been hit. First, there is a sudden radical shift in the emotional tone of the conversation."（《Hold Me Tight》· PART TWO · Conversation 2 · Recognizing When a Raw Spot Is Rubbed）
7. "Second, the reaction to a perceived offense often seems way out of proportion."（《Hold Me Tight》· PART TWO · Conversation 2 · Recognizing When a Raw Spot Is Rubbed）
8. "Another way of thinking about this is to ask yourself, when you feel pain from your raw spot, are there ghosts standing behind your lover?"（《Hold Me Tight》· PART TWO · Conversation 2）
9. "If you harbor real and substantial doubts about your lover’s good intentions, for example, if you physically fear your partner, then of course it is best not to confide."（《Hold Me Tight》· PART TWO · Conversation 2）

## I：核心解释

1. **雷区是依恋过敏点，落点是 "2 Ds"**：雷区源于过去或当下关系里依恋需要被反复忽略、无视或否定，让人感到被剥夺（emotionally deprived）或被丢下（deserted）（R1、R2）。
2. **雷区也可在当下长出**：不必全归因于童年；在生子、生病、失业等重大转变或危机期最需要支持却落空时，当下关系也能磨出新雷区（R3）。
3. **被磨到的两个可见信号**：一是谈话情绪基调突然剧烈变调（R6），二是反应与眼前冒犯明显不成比例（R7）。
4. **表层怒/冷盖住了底层脆弱**：抽离与暴怒是恶魔对话的标志，底下盖住的是悲伤、羞耻，而最核心的是害怕失去连接的恐惧（R4、R5）。
5. **脆弱披露有明确安全线**：若对伴侣善意有实质怀疑，甚至身体上害怕伴侣，则不要暴露脆弱（R9）。
6. **边界止于拆清与命名**：本 skill 做到"看清雷区、分清表层与底层、给雷区命名并给今晚最小一步"为止；要把冲突慢放重演，交由 `eft-revisiting-rocky-moment`。

## A1：来源应用

- **四层拆解现场**：依恋线索（看到/听到什么）→ 身体反应（胸紧、发冷、胃翻、发热）→ 大脑结论（"我不重要/他在评判我"）→ 行为动作（靠近/离开/对抗），详见 [references/eft-raw-spot-deescalation.md](references/eft-raw-spot-deescalation.md)。
- **表层→底层填空句**："On the surface, I probably showed _______. But deep down, I just felt _______ (sadness / shame / fear). What I longed for was _______."
- **软词圈选与源头核对**：从原书软性词单（lonely, dismissed, unimportant, scared, hurt, rejected, inadequate, shut out, ashamed 等）圈出贴合词；仅在情绪平稳时问"伴侣背后是否站着过去的鬼魂"（R8）。

## A2：典型触发场景

- 一句"我累了今天不想"，对方瞬间感到被彻底拒绝
- 对方用了某个熟悉的语气或叹气，整场谈话瞬间冰封
- 对方走神看手机，自己突然爆发不成比例的怒火
- 表面吵"碗怎么放/晚回 15 分钟"，底下在疼"我是不是不重要了"
- 在最需要安慰时听到"别想太多"，从此关门麻木

## E：执行步骤

1. **用用户原话复述现场，锁定具体依恋线索**　输入：用户描述的一次"反应过头"或"突然冷掉"的经过 → 输出：含用户细节的处境复述 + 具体触发线索 + 两个信号核对（R6、R7）。
   - 先用用户自己的细节复述谁和谁、因什么事、僵持或爆发了多久，再锁定具体画面（一个皱眉、一声叹气、转身），而非笼统评价。
   - 🔴 **CHECKPOINT**：若用户只给全局判断（"他一直看不起我"）而说不出具体瞬间 → 追问最近一次的表情、语气与动作；仍答不出则先退回 `eft-demon-dialogues` 看清循环。
2. **由表层拆到底层，查出 2 Ds 与核心恐惧**　输入：步骤 1 的触发线索与身体反应 → 输出：表层情绪（怒/麻木）vs 底层软情绪（悲伤/羞耻/恐惧 R4、R5）对照 + 2 Ds 归类（R1），可借助 [references/eft-raw-spot-deescalation.md](references/eft-raw-spot-deescalation.md) 软词表。
   - 按"线索 → 身体反应 → 大脑结论 → 动作"拆清，优先探查害怕失去连接的恐惧（R5）。
   - 🔴 **CHECKPOINT**：若用户在下潜时明显情绪升级、发抖、解离或想逃 → 立刻停止下潜，带回当下呼吸与房间安全感，今天就停在这里。
3. **给雷区起人话名字，并在安全时核对源头**　输入：步骤 2 的底层软情绪 → 输出：贴合本人的雷区命名（如"我不重要的雷区""被丢下的雷区"）+ 可选源头假设（R3、R8）。
   - 仅在状态平稳时轻问 R8（伴侣背后有没有过去的影子）；若用户明确表示以前没有、是最近危机期长出来的，直接按 R3 确认当下雷区。
   - 🛑 **CHECKPOINT（安全闸）**：若顺藤摸到童年虐待、重大创伤闪回、自伤念头，或用户表达身体上害怕伴侣 → 立即停止追溯与脆弱披露（R9），转 B 节安全出口与专业创伤治疗师。
4. **给出"今晚怎么收场"的最小一步并定向路由**　输入：步骤 3 的雷区命名与当前僵持状态 → 输出：一句当下就能用的具体原话或单步动作 + 后续路由。
   - 必须给出不翻旧账、当下可落地的最小动作（如递杯水说一句简短温和的话，对方接不接都先不管）。若雷区已清、事件已冷且想慢放重演 → 路由 `eft-revisiting-rocky-moment`；若底下是重大背叛/抛弃创伤 → 路由 `eft-forgiving-injuries`。

> **输出纪律**：先给 2–3 句结论速览（用用户自己的细节复述处境，不以方法名或术语开头），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动（必含今晚怎么收场的最小一步）」；面向用户正文禁用内部结构编号词（如"步骤1/2""两栏/四问"），目标控制在 800 字以内。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 只讲雷区原理、不给今晚一步 | 整篇解释 2 Ds 与恐惧，面对眼下冷战却一句用不上 | 🛑 立即补上一句今晚就能说/做的最小收场动作，删减冗余说理 |
| 开头抛术语、露结构名 | 第一句说"我们来拆 raw spot，分四步" | 🛑 改用用户自己的具体细节复述处境开场，所有结构名换自然语言 |
| 一人下潜、对方拿脆弱反击 | 抖出底层软情绪后被伴侣嘲讽或用来攻击 | 🛑 改做单人版觉察，停止向不安全的对方暴露脆弱（R9） |
| 下潜触发创伤闪回 | 出现解离、剧烈淹没、呼吸困难 | 🛑 立即停止追溯，带回当下呼吸与身体着陆，转专业创伤支持 |
| 拿雷区给伴侣贴标签 | "这就是你的童年雷区，你有毛病" | 🛑 收回矛头：雷区用于看清自己的过敏点，不是人格缺陷诊断 |
| 暴力／害怕伴侣／成瘾／长期出轨 | 存在恐吓、推搡或"不敢说真话怕被报复" | 🛑 走安全出口：按 R9 不得披露脆弱，转个体安全资源与专业治疗师 |

**如果 X 失败 → Y**：
- 如果用户给不出具体触发画面与身体反应 → 停在步骤 1，追问最近一次突然变调前的那句话或表情，必要时先退回 `eft-demon-dialogues`。
- 如果用户想直接重演冲突全过程 → 不在本 skill 现编重演流程，拆清雷区后明确转交 `eft-revisiting-rocky-moment`。
- 如果出现暴力、身体害怕伴侣、童年虐待闪回、严重成瘾、长期婚外情或自伤危机 → 立即中止拆解与脆弱披露（R9），转安全出口与专业求助。
- 如果用户引用的原书条目不在 R1–R9 → 回查 `sources/hold-me-tight.txt` Conversation 2 核验；未见则明说，不编造出处。

**边界规则**：
1. **职责止于拆清与命名**：拆出表层/底层、给雷区命名并给当下最小一步；重演冲突交 `eft-revisiting-rocky-moment`。
2. **脆弱披露守住 R9 红线**：对伴侣善意有实质怀疑或身体害怕对方时，严禁鼓励披露脆弱。
3. **不逼供、不强推下潜**：情绪过载时立刻停步稳住当下。
4. **不做心理诊断**：只做情绪拆解与命名，不替代创伤或临床治疗。

**自查清单**：
- [ ] 我锁定了具体的触发线索（一句话、语气或动作），而非笼统怨气
- [ ] 我写出了当时身体的真实反应
- [ ] 我分清了表层的怒气/麻木与底层的恐惧/悲伤/羞耻
- [ ] 我给这个雷区起了贴合自己的名字
- [ ] 我有一句今晚就能用、不翻旧账的最小收场动作

## 📖 练习手册

1. **身体地图**：回想最近一次被磨到，写下身体最先出现的 3 个感觉。
2. **表层→底层填空**：用 [references/eft-raw-spot-deescalation.md](references/eft-raw-spot-deescalation.md) 完成"表面上我表现了……但深处我感到……我渴望的是……"。
3. **软词圈选**：从工作纸软词表中圈出最贴合自己的 3 个词。
4. **源头轻问**：在平静时自问"痛的时候，伴侣背后有没有站着过去的影子，还是最近危机期磨出来的"（R3、R8）。

## 🚫 反例黑名单（不要做的事）

1. **跳级乱用**：还没认清循环就强挖童年，或雷区没拆清就硬推重演。
2. **在害怕伴侣的关系里鼓励暴露脆弱**——直接违背 R9 安全红线。
3. **把雷区定性为天生性格缺陷**（"我就是有毛病""他天生冷血"）——雷区是可安抚的依恋过敏点。
4. **只教理论不给今晚最小收场一步**——让用户在冷战现场手足无措。
5. **用本 skill 替代创伤治疗或危机干预**——涉及严重创伤、抑郁、成瘾必须转专业帮助。

## 灰色地带

- **当下重大转变或危机期长出的新雷区**：用户说"我童年没这问题"时，绝不硬套原生家庭，按 R3 确认当下危机同样会磨出雷区。
- **两人同时练习但进度不对称**：允许节奏不同，通常让更退开的一方按自己的步速先看清身体与表层反应。
- **用户只想分析童年、回避当下互动**：提醒过去能解释为何这么痛，但解药在当下互动里，拉回最近一次现场与今晚最小一步。
- **正在接受治疗的伴侣**：优先遵循治疗师安排，本 skill 仅作日常觉察补充。
