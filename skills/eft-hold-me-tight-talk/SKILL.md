---
name: eft-hold-me-tight-talk
description: 帮用户准备并进行一次"抱紧我"（Hold Me Tight）深度连接对话——说的人先说出"我最怕什么"，再直接说出"我最需要你什么"（发出清晰的 A.R.E. 邀请）；听的人学会在场、不反驳、不急着修问题。当用户说"我想跟他好好谈一次但一开口就吵""我不知道怎么说出我真正想要的""我需要他但说不出口""TA 一表达需求我就想解释或逃"时使用。需在具备基本安全前提下进行；不适用于暴力、身体害怕伴侣、严重成瘾或长期婚外情关系。
input_schema:
  required: [what_user_longs_for, attachment_fear, role_who_speaks]
  optional: [handles_from_earlier_talks, terrible_ifs, listener_reaction_pattern]
output_schema:
  primary:
    fear_statement: string
    need_statement: string
    are_invitation: string
  secondary: [handles_list, terrible_ifs_list, listener_presence_script]
---

# 抱紧我：说出"我最怕什么"，再直接说"我最需要你什么"

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》PART TWO · Conversation 4: Hold Me Tight — Engaging and Connecting）｜证据等级：firsthand｜速查与工作纸：[references/eft-hold-me-tight-talk.md](references/eft-hold-me-tight-talk.md)

## 触发条件

**应该触发**：
- 用户想"认真谈一次"，但每次一开口就变成争吵或沉默
- 用户知道自己需要对方，却说不出口，或一开口就变成指责／要求
- 用户想接住伴侣，但一听到对方表达情绪就本能地想讲道理、解释或反驳
- 双方已做过前面的循环/雷区工作，想迈向更深的连接对话
- 用户问"我到底该怎么说出我的需要，才不会被当成发牢骚"

**不应触发**：
- 关系还在反复争吵循环里打转、基本安全尚未建立 → 先走 `eft-demon-dialogues` / `eft-raw-spot-deescalation`
- 未愈合的重大伤害（关键时刻被丢下、被背叛）挡在前面 → 先走 `eft-forgiving-injuries`
- 用户想找"话术套路"去操控或逼对方当场表态
- 有暴力、害怕对方、严重成瘾或长期婚外情 → 走 B 节安全出口

## R：原文锚点

1. "Conversation 4 has two parts. The first — What Am I Most Afraid Of? — requires further exploring and elaborating on the deeper feelings you tapped into in the previous conversations."（《Hold Me Tight》· PART TWO · Conversation 4）
2. "The second part — What Do I Need Most from You? — is crucial, the tipping point encounter in EFT."（《Hold Me Tight》· PART TWO · Conversation 4）
3. "It involves being able to openly and coherently speak your needs in a way that invites your partner into a new dialogue marked by accessibility, responsiveness, and engagement, an A.R.E. conversation."（《Hold Me Tight》· PART TWO · Conversation 4）
4. "If we don’t learn to let our partner really see our attachment needs in an open, authentic way, the chances of getting these needs met are minuscule. We have to send the signal loud and clear for our partner to get the message."（《Hold Me Tight》· PART TWO · Conversation 4）
5. "Handles are descriptive images, words, and phrases that open the door into your innermost feelings and vulnerabilities, your emotional reality."（《Hold Me Tight》· PART TWO · Conversation 4）
6. "Fear and longing are two sides of the same coin."（《Hold Me Tight》· PART TWO · Conversation 4）
7. "The truth is, no one takes the risk of being rebuffed by disclosing, like Charlie has, unless the other person really matters."（《Hold Me Tight》· PART TWO · Conversation 4）
8. "Being present is the secret here, rather than responding in any set way."（《Hold Me Tight》· PART TWO · Conversation 4 · Play and Practice）
9. "I need to feel, to sense that: • I am special to you and that you really value our relationship."（《Hold Me Tight》· PART TWO · Conversation 4）

## I：核心解释

1. **这是一次"连接"对话，不是"解决问题"的谈判**：目标是让两人情感对频，进入以可及、回应、投入为特征的 A.R.E. 对话（R3）。
2. **两半结构环环相扣**：第一半问 **What Am I Most Afraid Of?（我最怕什么）**，把深层情绪探到底（R1）；第二半问 **What Do I Need Most from You?（我最需要你什么）**，是 EFT 的临界点时刻（R2）。恐惧与渴求本是一枚硬币两面，说清最怕的，需要就浮出水面（R6）。
3. **依恋信号必须响亮清晰**：抱怨、沉默或指责是扭曲的信号；如果不敞开真实地说出依恋需要，被满足的概率微乎其微（R4）。
4. **善用"把手（Handles）"与"可怕的如果（Terrible Ifs）"**：把手是能打开内心深处感受的意象或短语（R5）；列出"如果承认对方感受最糟会怎样"，能直抵核心恐惧。
5. **倾听方的秘诀是"在场"而非标准答案**：不必背完美台词，只要真正在场、确认听见并珍视对方冒的险（R7、R8）。通常由更退开的那一方先说，再交换角色。

## A1：来源应用

- **第一半（找把手 + 可怕的如果）**：把抽象大词拆成具体意象与感受（R5），写下"我最怕的是______"。
- **第二半（原书需求句清单）**：从 [references/eft-hold-me-tight-talk.md](references/eft-hold-me-tight-talk.md) 圈选最贴合的句型（如"我需要感到我对你很特别……""我需要知道在我最需要你时你不会丢下我……"，R9）。
- **倾听方三动作**：① 确认听见了什么；② 感谢对方愿意冒被拒绝的险（R7）；③ 表达愿意靠近回应，之后交换角色并各自抄下本轮最关键的几句话。

## A2：典型触发场景

- 想求安慰，一开口却变成"你到底在不在乎这个家"
- 对方哭或说难受时，自己本能地开始讲道理、列解决方案
- 两人已经不吵了，但谁也不敢先迈出真正靠近的一步
- 长期用做事、沉默或性代替直接说出情感需要
- 一方递出台阶，另一方因怕再受伤而瞬间僵住

## E：执行步骤

1. **确认安全前提与先后角色**　输入：用户当前关系状态与谈话意图 → 输出：前置安全核查结论 + 谁先说谁先听的安排。
   - 核查基本安全：循环能否喊停、雷区语言是否听得懂；按原书次序由更退开的一方先说，另一方先任倾听者。
   - 🛑 **CHECKPOINT（安全闸）**：若存在未处理的重大背叛/抛弃创伤挡在前面 → 转 `eft-forgiving-injuries`；若存在暴力、害怕伴侣、严重成瘾或长期婚外情 → 立即中止，转 B 节安全出口。
2. **第一半：借"把手"说出"我最怕什么"**　输入：前期积累的意象/把手（R5）与"可怕的如果" → 输出：一句直抵底层的核心恐惧陈述（R1、R6）。
   - 把抽象抱怨拆成具体感受（借助 [references/eft-hold-me-tight-talk.md](references/eft-hold-me-tight-talk.md) 句型骨架），收束为"我最怕的是……"。
   - 🔴 **CHECKPOINT**：若说话方一直停在愤怒或分析、碰不到恐惧 → 温和追问一次"这块怒气底下压着什么怕？"；仍碰不到则不强逼，直接转入步骤 4 清晰说需要，或退回 `eft-raw-spot-deescalation`。
3. **倾听方在场回应，不反驳不修问题**　输入：步骤 2 的恐惧陈述 → 输出：一句包含「确认听见 + 感谢冒险（R7）+ 愿意在场（R8）」的回应。
   - 禁止立刻辩解、给建议或翻旧账，只需接住对方此刻的真实感受。
   - 🔴 **CHECKPOINT**：若倾听方滑入防御反驳（"可是你也有错"）→ 立即喊停，说明这碰到了倾听方的雷区，先记下，待交换角色时再由对方完整说出。
4. **第二半：发出清晰的"我最需要你什么"A.R.E. 邀请**　输入：步骤 2 的核心恐惧 + 步骤 3 的在场回应 → 输出：一句具体、此刻、只有对方能给的需要陈述（R2、R3、R4、R9）。
   - 用"我 + 此刻 + 具体动作"改写所有泛泛指责（如"我需要你现在抱抱我，告诉我我对你很重要"）。
   - 🔴 **CHECKPOINT**：若用户把需要说成控诉或命令（"你以后能不能多关心我"）→ 立即按 R4、R9 改写为清晰的 A.R.E. 邀请，不含指责与强迫。
5. **交换角色并留存关键句**　输入：第一轮两半对话成果 → 输出：双向各一句恐惧句与需要句 + 可复用的关键句备忘 + 下次开启信号语。
   - 交换角色让另一方完整走一遍步骤 2–4，各自记下最触动自己的关键句以便日后延续。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 倾听方抢话辩解或反攻 | "可是你上次也……""那我的需要谁管？" | 🛑 立即暂停，先复述听见了什么（R8），承诺交换角色时完整听对方的委屈 |
| 把需要说成控诉或命令 | "你从来不管我""你必须改掉这个毛病" | 🛑 按 R3、R4 改写为"我 + 此刻 + 具体动作"的 A.R.E. 邀请 |
| 当成一次性终极手术 | 谈完一次就期待从此再无摩擦 | 🛑 校准：这是需要反复创造的正向连接时刻，不是一次性修补 |
| 披露脆弱后被嘲讽反击 | 对方把你最怕的事拿来当武器攻击 | 🛑 立即停止继续披露，守住安全边界，评估是否需要专业陪伴 |
| 一方长期拒绝倾听 | 拒绝参与、转身走开 | 🛑 不追逼；改做单人版写清自己的恐惧与需要，避免反复单方掏心消耗 |
| 暴力／害怕伴侣／成瘾／长期出轨 | 担心说真话会被报复或关系受暴力控制 | 🛑 立即走安全出口：身体害怕伴侣时严禁披露脆弱，转专业治疗师或安全支援 |

**如果 X 失败 → Y**：
- 如果基本安全未建立、一开口就进恶魔对话 → 暂停本对话，先退回 `eft-demon-dialogues` 或 `eft-raw-spot-deescalation`。
- 如果倾听方持续防御无法在场 → 缩短单轮时长，先由倾听方做单句复述练习（R8），或分两次进行。
- 如果出现暴力、害怕伴侣、严重成瘾、长期婚外情或自伤危机 → 立即中止对话与脆弱披露，转安全出口与专业求助。
- 如果用户引用的原书说法不在 R1–R9 → 回查 `sources/hold-me-tight.txt` Conversation 4 核验；未见则明说，不编造出处。

**边界规则**：
1. **前置顺序不可跳过**：需在能喊停循环、拆清雷区的基础上开展。
2. **目标是连接而非说服**：说清楚是为了被听见（R4），不是为了逼对方认错或赢下争论。
3. **在场重于标准答案**：倾听方不必完美表达，真实在场即有效（R8）。
4. **严守安全红线**：身体害怕对方或对伴侣善意有实质怀疑时，绝不做脆弱披露。

**自查清单**：
- [ ] 我确认了基本安全前提，没有带着未处理的暴力或重大背叛硬推对话
- [ ] 我说出了"我最怕的是什么"，而不是指责对方哪里做错
- [ ] 我发出的是一句具体、此刻、不含控诉的 A.R.E. 需要邀请
- [ ] 作为倾听方，我做到了确认听见、感谢冒险、不急着辩解或给方案
- [ ] 我们完成了角色交换，并写下了关键句与下次开启信号

## 📖 练习手册

1. **把手清单**：写下 3 个你形容痛苦时常脱口而出的意象词（如"掉进冰窖""像被关在门外"），逐个翻译成底层感受（R5）。
2. **可怕的如果**：写下 3 条"如果我停下防御、承认对方感受，最糟会怎样"。
3. **需求句改写**：在 [references/eft-hold-me-tight-talk.md](references/eft-hold-me-tight-talk.md) 圈出最贴合的 2 句，改成你自己的口吻（R9）。
4. **空椅预演**：独自出声把两半说一遍，记下哪一句让你喉咙发紧。
5. **实战与留句**：完成一次双向对话，各自抄下最关键的 2 句话并定好下次开启暗号。

## 🚫 反例黑名单（不要做的事）

1. **把"抱紧我"当成操控或逼表态的话术**——以脆弱之名施压，本质仍是控制。
2. **跳过前三次对话直接硬上深层披露**——没有安全容器的暴露极易导致二次伤害。
3. **在身体害怕伴侣的关系里强行披露脆弱**——立即走安全出口。
4. **把伴侣初次迟疑直接判定为"不爱我"**——伴侣需要耐心与多次清晰信号才能调频接住。
5. **要求倾听方按标准台词背诵回应**——违背 R8"在场重于固定套路"。
6. **在倾听方刚说完时立刻抢话列解决方案**——急着修问题会让对方感到情绪被跳过。

## 灰色地带

- **只有一方愿意尝试**：可先做单人版把自己的恐惧与需要写清并温和递出一次邀请，但绝不反复单方掏心导致长期消耗。
- **两人对"谁更退开"看法相反**：不必争论，由当下更愿意先试的一方开场，关键是保证随后交换角色、双方都完整走完两半。
- **用户只要话术模板、不想碰真实情绪**：点明背台词无法接通，必须先找出哪怕一句真实的"我最怕……"再套句型。
- **正在接受伴侣治疗的用户**：优先遵循治疗师安排，本 skill 仅作课后练习补充。
