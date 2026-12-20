---
name: eft-forgiving-injuries
description: 处理"最需要对方时被丢下、被否定、被背叛"留下的关系创伤，用六步宽恕对话帮受伤方把伤说清楚、帮施伤方真正在场并给出五要素道歉，最终走向重新信任（而非道德施压式原谅）。当用户说"我这辈子都忘不了那天他怎么对我""平时再好，一到关键时刻他就不在""我一想起那件事就说不下去""我告诉他他伤到我了，他却轻描淡写"时使用。不适用于正在进行中的伤害、暴力、严重成瘾或长期婚外情关系。
input_schema:
  required: [injury_incident, what_was_needed, injuring_partner_response]
  optional: [never_again_decision, after_effects, prior_cycle_work]
output_schema:
  primary:
    never_again_moment: string
    essence_of_hurt: string
    six_step_dialogue: string
  secondary: [new_story_framing, reassurance_rituals, repair_reassurance]
---

# 宽恕伤害：把"那一刻你不在"说清楚，让对方真正在场

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》PART TWO · Conversation 5: Forgiving Injuries）｜证据等级：firsthand｜速查与工作纸：[references/eft-forgiving-injuries.md](references/eft-forgiving-injuries.md)

## 触发条件

**应该触发**：
- 用户描述一次"在最需要对方的时刻，对方没接住我"，多年后仍隐隐作痛
- 用户说"平时挺好，但一到关键时刻他就退缩／讲道理／走开"
- 用户卡在"Never Again（再也不）"——此后不再把自己交给对方
- 用户希望对方道歉，但收到的道歉总像敷衍、像被逼出来的
- 前面几次对话（循环、雷区）都做过了，但一碰到某个旧伤就过不去

**不应触发**：
- 日常小摩擦或一般雷区被磨到 → 走 `eft-raw-spot-deescalation`
- 还在反复循环、基本安全尚未建立 → 先走 `eft-demon-dialogues` / `eft-raw-spot-deescalation`
- 持续进行中的伤害（当下仍在被背叛、被施暴）→ 先处理安全，不谈宽恕
- 来自伴侣之外的大创伤（童年虐待、战争、事故、丧亲）→ 走 `eft-healing-trauma-with-love`
- 单纯的道德问题请教（"我该不该原谅"）而没有具体关系互动

## R：原文锚点

1. "Over the decades of research and therapy, I’ve discovered that certain incidents do more than just touch our raw spots or “hurt our feelings.” They injure us so deeply that they overturn our world."（《Hold Me Tight》· PART TWO · Conversation 5）
2. "Indeed, there is no greater trauma than to be wounded by the very people we count on to support and protect us."（《Hold Me Tight》· PART TWO · Conversation 5）
3. "I call this the “Never Again” moment."（《Hold Me Tight》· PART TWO · Conversation 5）
4. "I’ve come to see that although wounded partners often do feel betrayed, they primarily feel abandoned by their mate."（《Hold Me Tight》· PART TWO · Conversation 5）
5. "The only way out of these attachment injuries is to confront them and heal them together."（《Hold Me Tight》· PART TWO · Conversation 5）
6. "What partners need is a special type of healing conversation that fosters not just forgiveness but the willingness to trust again."（《Hold Me Tight》· PART TWO · Conversation 5）
7. "Renewed trust is the ultimate goal."（《Hold Me Tight》· PART TWO · Conversation 5）
8. "The overriding lesson is you have to take your partner’s hurt seriously and hang in and ask questions until the meaning of an incident becomes clear, even if to you the event seems trivial or the hurt exaggerated."（《Hold Me Tight》· PART TWO · Conversation 5）
9. "If you do not see how you have hurt me, how can I depend on you or feel safe with you?"（《Hold Me Tight》· PART TWO · Conversation 5）
10. "Injuries may be forgiven, but they never disappear."（《Hold Me Tight》· PART TWO · Conversation 5）

## I：核心解释

1. **关系创伤不是普通雷区**：它把世界的可预测性掀翻（R1），因为施伤者正是你最指望保护你的人（R2）。核心感受往往不是单纯的背叛，而是生死关头被抛弃（R4）。
2. **凝固成 "Never Again" 时刻**：受伤方在心里立誓"再也不把自己交给你"，此后所有亲密尝试都会撞墙（R3）。未处理的依恋创伤不会自愈，必须两人一起直面并疗愈（R5）。
3. **最终目标是重建信任，不是道德宣判**：单靠"决定原谅"无法恢复安全，必须通过专门的疗愈对话重建再度信任的意愿（R6、R7）。
4. **被认真看见是松动的前提**：即便施伤方觉得事情不大，也必须留在场内问清事件对伴侣的意义（R8），因为不被看见就无法重新依靠（R9）。
5. **伤不会消失，但可被整合**：伤害可被宽恕却不会抹除（R10），最终要编进"我们一起面对并愈合"的新故事。

## A1：来源应用

- **六步宽恕对话（Six Steps to Forgiveness）**：① 受伤方开放简单讲痛（四问找内核：被剥夺/被丢下/被贬低/避风港变危险源）；② 施伤方保持在场并承认痛；③ 受伤方反转 "Never Again" 誓言；④ 施伤方给出**五要素道歉**（在乎痛、认伤正当、具体认账、表达羞愧、承诺陪愈合）；⑤ 围绕这道伤做一次"抱紧我"对话；⑥ 共写"新故事"并约定安慰仪式（全表见 [references/eft-forgiving-injuries.md](references/eft-forgiving-injuries.md)）。
- **九问热身**：先拿一件与伴侣无关的旧伤练"讲痛不指控"，再回到当下这道伤。

## A2：典型触发场景

- 流产、重病、亲人去世或失业时，伴侣不在场、躲进事务或讲道理
- 在最崩溃时求救，对方回一句"别想太多、你要冷静"
- 对方能安慰外人，却安慰不了你
- 多年后对方仍轻描淡写，觉得"都过去了怎么还提"
- 平时相处尚可，但一到深层信任就卡在"再也不"

## E：执行步骤

1. **确认伤的级别、安全前提与前置条件**　输入：用户想处理的旧伤事件与当前关系状态 → 输出：关系创伤定性（R1、R2）+ 安全核查结论。
   - 核对是否已能处理循环与雷区（否则先退回 `eft-demon-dialogues` / `eft-raw-spot-deescalation`）；核对核心是否属于"关键时刻你不在"（R4）。
   - 🛑 **CHECKPOINT（安全闸）**：若伤害仍在进行中（当下仍在被施暴、控制、背叛）或存在严重成瘾、长期婚外情、自伤危机 → 立即中止宽恕脚本，转 B 节安全出口与专业治疗师。
2. **定位伤的内核与 "Never Again" 誓言**　输入：步骤 1 的事件 → 输出：四问内核定位 + "那一刻我最需要……而你……" + Never Again 陈述（R3）。
   - 用 [references/eft-forgiving-injuries.md](references/eft-forgiving-injuries.md) 四问（被剥夺/被丢下/被贬低/避风港变危险源）精准拎出凝固的那一刻。
   - 🔴 **CHECKPOINT**：若双方卡在时间线和细节真假上争吵 → 按 R8 把焦点从事实拉回意义："这件事发生在那个时候，对你为什么如此要命？"
3. **受伤方开放讲痛，施伤方在场认账并给五要素道歉（第①②④步）**　输入：步骤 2 的伤之内核 → 输出：不指控的痛感陈述 + 施伤方在场确认（R9）+ 五要素道歉。
   - 受伤方只讲那一件事里的痛与对信任的影响；施伤方先不辩解、不用"但是/你也有错"交换，逐条落实五要素道歉。
   - 🔴 **CHECKPOINT**：若施伤方陷入剧烈羞耻自责（"我不是人"）而瘫痪离场 → 先稳住羞耻，说明自责不是在场，带其重新看向伴侣的痛（R8、R9）。
4. **反转 "Never Again" 并完成疗愈性"抱紧我"（第③⑤步）**　输入：步骤 3 的认账与道歉 → 输出：受伤方此刻收口所需的具体请求 + 施伤方以不同于当年的方式回应（R6、R7）。
   - 受伤方走出保护墙说出孤独与悲伤，直接请求此刻的安抚；若反复索要保证仍无法被安慰，多半是步骤 3 的"被看见"未到位，退回重做。
5. **共写"新故事"并约定安慰仪式（第⑥步）**　输入：前四步成果 → 输出：包含"如何受伤—如何面对—如何一起愈合"的新故事（R5、R10）+ 1–2 条具体安慰仪式。
   - 若存在多重创伤，先锁定**一道主伤**分次完成，主伤松动后再处理其余。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 用"但是／你也有错"掺水道歉 | "行了对不起，但你当时也有问题" | 🛑 明确这不算道歉；去掉反诉，逐条补齐五要素道歉 |
| 逼供式审判与道德施压 | "你必须发誓认罪"或"大度一点该原谅了" | 🛑 回到 R6、R7：目标是被看见与重建信任，不是审判或道德绑架 |
| 施伤方陷入自责离场 | "我太糟了，别说了"转身崩溃 | 🛑 先稳羞耻再拉回在场：自责是逃避看向伴侣的痛（R8） |
| 受伤方反复索保却拒受安慰 | 每次安慰都不作数，继续要保证 | 🛑 回查步骤 3 的"被看见"（R9）是否到位，并将需要写纸分次确认 |
| 在持续伤害中硬推宽恕 | 当下仍在出轨、施暴或羞辱却谈原谅 | 🛑 立即走安全出口：宽恕只针对已停止且安全的过去事件，先保安全 |
| 把关系外大创伤混进来审伴侣 | 把童年虐待或外部灾难当伴侣旧账审 | 🛑 分流至 `eft-healing-trauma-with-love`，两类伤分开处理 |

**如果 X 失败 → Y**：
- 如果双方连日常循环都停不下来 → 暂停六步宽恕，先退回 `eft-demon-dialogues` 与 `eft-raw-spot-deescalation` 建立基本安全。
- 如果用户逼问"我到底该不该原谅／该不该离婚" → 停在伤情梳理层，不代做去留决定；只帮其说清伤与需要，交由本人基于安全与价值判断。
- 如果出现持续暴力、控制、严重成瘾、长期婚外情或自伤危机 → 立即中止宽恕对话，转安全出口与专业治疗师。
- 如果用户引用的原书条目不在 R1–R10 → 回查 `sources/hold-me-tight.txt` Conversation 5 核验；未见则明说，不编造出处。

**边界规则**：
1. **必须先有基本安全**：先能驾驭 Conversation 1–3，再进入宽恕伤害。
2. **目标为重建信任（R7）**：不把宽恕简化成口头原谅或道德施压。
3. **严守五要素道歉**：带条件、带反诉、敷衍了事的道歉均无效。
4. **安全永远优先**：进行中的伤害、暴力、成瘾、长期出轨一律转专业帮助。

**自查清单**：
- [ ] 我说清了那一刻最需要什么、伴侣做了什么，以及我的 Never Again 誓言
- [ ] 我把痛讲成那一件事对信任的意义，而非对伴侣整个人格的判决
- [ ] 施伤方做到了在场认账，并对照落实了五要素道歉
- [ ] 我们完成了围绕这道伤的"抱紧我"请求与新的回应
- [ ] 我们写出了包含"一起愈合"的新故事，并定了至少一条安慰仪式

## 📖 练习手册

1. **旧伤热身**：先拿一件与伴侣无关的旧伤，练习用 3 句话讲清痛而不指控。
2. **四问找内核**：在 [references/eft-forgiving-injuries.md](references/eft-forgiving-injuries.md) 勾选核心落点，并写下凝固的那一刻。
3. **五要素道歉草稿**：对照工作纸 5 条要素写下真诚道歉，删掉所有"但是"。
4. **理想回应卡片**：作为受伤方，写出当年最想听到的 2 句话与此刻最需要的安抚动作。
5. **新故事与仪式**：两人各写一段"我们如何一起面对这道伤"，合并并附 1 条具体安慰仪式。

## 🚫 反例黑名单（不要做的事）

1. **用"好人就该原谅"进行道德施压**——违背 R6、R7 重建信任的核心目标。
2. **把六步对话变成反复审判与逼供认罪**——只会制造新的恶魔对话。
3. **在持续进行的暴力、控制、成瘾或出轨中谈宽恕**——先谈安全，走安全出口。
4. **在受伤方讲痛时插入施伤方自己的委屈**——施伤方的伤另找时间处理，绝不插队抢镜。
5. **期待一次谈完伤就彻底消失**——违背 R10（伤会被整合但不会抹除），主伤常需多轮。

## 灰色地带

- **用户追问"一句我原谅你够不够"**：按 R6、R7 说明口头决定无法自动恢复信任，仍需真正被看见的对话与后续可见行动。
- **施伤方也有自己的旧伤想被疗愈**：承认其痛感，但明确不在受伤方的六步中插队，另约单独时段处理。
- **存在多道旧伤不知从哪件下手**：挑出最核心的那一道"主伤"先做，主伤松动后其余往往随之缓解。
- **正在接受伴侣治疗的用户**：优先遵循治疗师节奏，本 skill 仅作课后理解与练习补充。
