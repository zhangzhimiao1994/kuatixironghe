---
name: eft-demon-dialogues
description: 识别伴侣间反复出现的三种冲突循环（Find the Bad Guy 互相指责／Protest Polka 一追一退／Freeze and Flee 双方都退开）。当用户说"我们又为同一件事吵起来""每次都是这个套路""他先挑刺我就反击""一追一逃谁都不肯低头""我们现在连吵都懒得吵、同屋如室友"时使用。把"谁的错"改写成"我们被同一个循环套住"，让循环本身成为共同的敌人。不适用于存在暴力、恐吓、严重成瘾或长期婚外情的关系。
input_schema:
  required: [recent_fight_description, both_partners_moves, fight_recurrence]
  optional: [surface_emotions, who_pursues_who_withdraws, relationship_duration]
output_schema:
  primary:
    named_cycle: string
    cycle_loop: string
    common_enemy_reframe: string
  secondary: [partner_moves_map, early_warning_signal, co_created_cycle_name]
---

# 冲突循环：把"谁的错"改写成"我们被同一个循环套住"

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》PART TWO · Conversation 1: Recognizing the Demon Dialogues）｜证据等级：firsthand｜速查与工作纸：[references/eft-demon-dialogues.md](references/eft-demon-dialogues.md)

## 触发条件

**应该触发**：
- 用户描述"同一个架反复吵"，每次换不同主题（钱、家务、孩子、性）但走向完全一样
- 用户说"我们一开口就是这个套路""我知道会怎样，但停不下来"
- 一方持续追问／指责，另一方沉默／躲开，角色固定
- 用户把问题归结为对方的性格缺陷（"他就是自私""她太敏感"）
- 两人已经不吵了，但"同屋如室友""礼貌得像客气人"，谁都不再提需求

**不应触发**：
- 需要判断是否留下／离开一段有暴力、控制的关系（走安全出口，见 B 节）
- 单次、情境性的偶发不快（未形成反复循环）
- 纯外部压力事件（失业、丧亲）本身，而非它引发的互动循环
- 用户只想学"怎么赢这场争论"或"怎么让他闭嘴"

## R：原文锚点

1. "Change starts with seeing the pattern, with focusing on the game rather than the ball."（《Hold Me Tight》· PART TWO · Conversation 1）
2. "We get stuck in three basic patterns — I call them the Demon Dialogues — when we cannot connect safely with our partner."（《Hold Me Tight》· PART TWO · Conversation 1）
3. "Find the Bad Guy is a dead-end pattern of mutual blame that effectively keeps a couple miles apart, blocking reengagement and the creation of a safe haven."（《Hold Me Tight》· PART TWO · Conversation 1）
4. "The accuse/ accuse pattern itself is the villain here, and the partners are the victims."（《Hold Me Tight》· PART TWO · Conversation 1 · Demon Dialogue 1）
5. "There is no true “start” to a circle."（《Hold Me Tight》· PART TWO · Conversation 1 · Demon Dialogue 1）
6. "I call it the Protest Polka because I see it as a reaction to or, more accurately, a protest against the loss of the sense of secure attachment that we all need in a relationship."（《Hold Me Tight》· PART TWO · Conversation 1）
7. "The third dance is Freeze and Flee , or as we sometimes call it in EFT, Withdraw-Withdraw. This usually happens after the Protest Polka has been going on for a while in a relationship, when dancers feel so hopeless that they begin to give up and put their own emotions and needs in the deep freeze, leaving only numbness and distance."（《Hold Me Tight》· PART TWO · Conversation 1）
8. "Moreover, because we learn with every new relationship, our strategy is not fixed."（《Hold Me Tight》· PART TWO · Conversation 1）
9. "The more I _________, the more you _________ and then the more I _________, and round and round we go."（《Hold Me Tight》· PART TWO · Conversation 1 · Play and Practice）

## I：核心解释

1. **三种基本恶魔对话（Demon Dialogues）**：无法安全连接时，伴侣会落入三种模式（R2）：① **Find the Bad Guy（找坏人）**——互相指责、互推过错（R3）；② **Protest Polka（抗议波尔卡）**——一追一退，最常见也最黏，本质是抗议安全依恋流失（R6）；③ **Freeze and Flee（冻住与逃开）**——双方都退开、情感冰封，是最危险的舞步（R7）。
2. **圆圈没有起点，角色不是固定性格**：争论"谁先开始的"没有出口，因为圆圈本无起点（R5）；追或退只是应对断联的习惯策略，并非写死的人格（R8）。
3. **敌人是循环，不是伴侣**：改变始于看见整体舞步而非盯着某一球（R1）；互相指责的循环本身才是坏人，两个伴侣都是受害者（R4）。
4. **别掉进"内容隧道"**：反复举细节证明"你错了"只会把圈越绕越紧，必须把注意力转到"我的这一步怎么勾出你的下一步"（R9）。

## A1：来源应用

- **苍蝇视角（Fly on the wall）**：像旁观记者只写可观察的动作（说了什么、转身、提高音量、沉默），不写动机审判。
- **动词盘点与闭环填空**：用原书追逼/退开动词表（见 [references/eft-demon-dialogues.md](references/eft-demon-dialogues.md)）只描自己的步子，再填入 R9 闭环句："The more I ______, the more you ______, and then the more I ______, and round and round we go."
- **给循环起专属名字与警报语**：像书里夫妻一样给循环取名（如"漩涡""找坏人环"），并约定共同喊停语，把两个人都拉到循环的对立面。

## A2：典型触发场景

- 为"到底谁先挑事"复盘整晚、互相指责（Find the Bad Guy）
- 一方越追问越激动，另一方越沉默越躲开（Protest Polka）
- 两人各自沉迷工作、手机或孩子，礼貌客气却零情感连接（Freeze and Flee）
- 吵架主题从钱换到家务再到孩子，但情绪走向完全一模一样
- 用户把问题归结为"他天生自私冷漠"或"她天生敏感难搞"

## E：执行步骤

1. **锁定最近一次具体冲突现场**　输入：用户对"又吵了"的口述 → 输出：一段不含评价词、只写可观察动作的事件简述（对应 R1）。
   - 明确时间、地点、第一句话与双方外显动作，只看当下不翻旧账。
   - 🔴 **CHECKPOINT**：若用户只给泛化评价（"他一直很过分""我们总是吵"）→ 追问最近一次具体画面，把评价翻译为可观察动词；仍无具体事件则暂不向下推进。
2. **只认自己的步子，填出双人闭环**　输入：步骤 1 的具体现场 → 输出：双方动词步数图 + R9 闭环句（对照 [references/eft-demon-dialogues.md](references/eft-demon-dialogues.md) 动词表）。
   - 先把矛头从对方收回，填完 "The more I ______, the more you ______, and then the more I ______"（R9）。
   - 🔴 **CHECKPOINT**：若用户坚持"全是他先开始的" → 引用 R5（"圆圈没有真正的起点"）与 R4（"循环才是坏人"），把问题转成"他那一步之后，你出了哪一步？"；若持续拒认自己步子，转 B 节单人版处理。
3. **归类三种循环并执行安全核查**　输入：步骤 2 的双人闭环 → 输出：循环定性（Find the Bad Guy R3 / Protest Polka R6 / Freeze and Flee R7 / 混合过渡）+ 安全核查结论。
   - 若已滑入礼貌冰封，重点用 R7 提示 Freeze and Flee 的高危性。
   - 🛑 **CHECKPOINT（安全闸）**：若描述中出现推搡、砸物、恐吓、控制、性强迫、害怕对方、严重成瘾或长期婚外情 → 立即停止"双方共同循环"分析，绝不把暴力归为循环一步，转 B 节安全出口。
4. **给循环命名并定共同喊停语**　输入：步骤 3 的循环定性 → 输出：专属循环名字 + 一句共同警报语 + "循环拿走了什么"清单。
   - 把矛头统一转向循环（R4），若一方拒绝参与，明确单人先看见并停止加火同样能打断闭环。
   - 🔴 **CHECKPOINT**：若用户以为"起了名字问题就解决了" → 立即校准：命名只负责喊停（第一步），拆开底下恐惧与雷区需进入 `eft-raw-spot-deescalation`。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把循环术语当新武器 | "你看书里说了，你这就是退避冷暴力" | 🛑 立即收回矛头：名字只贴给循环，不贴给伴侣（R4、R8），改回只描述动作 |
| 死咬"谁先开始的" | 反复翻旧账证明是对方先挑衅 | 🛑 用 R5 纠偏：圆圈没有真正起点；只问"对方那步之后你做了什么" |
| 把暴力当成"循环的一步" | 存在推搡、威胁、控制却在画双方闭环 | 🛑 立即中止循环分析，走安全出口：暴力是单方责任，转专业安全资源 |
| 严重成瘾／长期出轨仍练喊停 | 成瘾或长期隐瞒主导关系却只练警报语 | 🛑 走安全出口：《Hold Me Tight》Introduction 写明不适用此类情形，转专业治疗师 |
| 一方长期拒绝任何复盘 | 拒绝沟通、拒绝看图 | 🛑 停止拉扯双人练习，转为单人版"只看清并停住我自己的那一步" |
| 以为命名等于修好 | 取完名字就期待立刻恢复亲密 | 🛑 明确命名只是停战第一步，后续需按序进入 `eft-raw-spot-deescalation` |

**如果 X 失败 → Y**：
- 如果用户只给抽象指控而缺具体冲突经过 → 退回步骤 1，要求用"苍蝇视角"复述最近一次吵架的前三句话与动作。
- 如果用户要求用本 skill 证明"伴侣是某种固定坏性格" → 拒绝贴标签，引用 R8 说明策略非固定性格，只分析互动闭环。
- 如果出现暴力、害怕对方、严重成瘾、长期婚外情或自伤危机 → 立即中止循环分析，转安全出口与专业求助，不给对等沟通话术。
- 如果用户追问的内容超出 R1–R9 锚点 → 回查 `sources/hold-me-tight.txt` Conversation 1 核验；原书未载则明说，不编造出处。

**边界规则**：
1. **对事不对人**：循环是共同敌人，两个伴侣都是受害者（R4）。
2. **动作表只描步子不定罪**：动词用于看清节奏，不用于控诉。
3. **暴力绝不纳入循环**：任何恐吓、控制与身体暴力必须立刻走安全出口。
4. **命名不等于修复**：喊停只是第一步，不替代深层情绪拆解与专业治疗。

**自查清单**：
- [ ] 我用可观察动作写出了双方各自的步子，而不是只写对方的错
- [ ] 我填完了 "The more I ..., the more you ..." 闭环句
- [ ] 我判断出了属于三种恶魔对话中的哪一种（或混合过渡）
- [ ] 我给循环起了名字，并定好了一句随时可说的喊停语
- [ ] 我已核对不存在暴力、害怕对方、成瘾或长期出轨等安全红线

## 📖 练习手册

1. **苍蝇日报**：用旁观记者口吻写下最近一次冲突的 5 句纯动作记录（不带"故意/自私"等判断词）。
2. **动词圈选**：在 [references/eft-demon-dialogues.md](references/eft-demon-dialogues.md) 中圈出你最常用的 3 个动作词。
3. **闭环填空**：完成 R9 填空句并读出声，感受循环如何自己转起来。
4. **命名与喊停**：为循环取一个双方能接受的名字，写下一句"我们又进圈了，先停一下"的暗号。
5. **损失清单**：写下 3 件这个循环已经从你们关系里拿走的东西（安全感、轻松感、亲密时间等）。

## 🚫 反例黑名单（不要做的事）

1. **用"循环"替暴力、出轨等伤害行为开脱**——循环只解释互动模式，绝不为越界伤害免责。
2. **拿"你在搞抗议波尔卡／冷暴力"当新罪名指责伴侣**——等于换个术语继续打 Find the Bad Guy。
3. **强迫正处在恐惧或被控制中的一方"一起喊停"**——平等对话前提不存在，必须走安全出口。
4. **掉进"内容隧道"反复考证细节真假**——争清每一句谁对谁错只会让圆圈转得更快（R1、R5）。
5. **把双人伴侣脚本原样硬套到三人以上家庭或亲子冲突**——多方关系需另行拆解。
6. **在急性危机或严重精神症状期做模式复盘**——先转专业评估与危机支持。

## 灰色地带

- **把"这是我的模式"当挡箭牌逃避对话**：若反复说"这是我的循环招数，我改不了"而不愿推进，应提醒看清循环是为了通向连接，转 `eft-hold-me-tight-talk`。
- **两人对"我们属于哪种循环"意见不一致**：不必争论分类名，只要双方都承认"这个圈一转起来就把我们越推越远"即可先定喊停语。
- **用户想鉴定伴侣属于"追击型"还是"回避型"人格**：引用 R8 说明策略会随关系变化，只看此刻在这个圈里各自出了哪一步，不给人贴终身标签。
- **正在接受伴侣治疗的用户**：优先遵循治疗师节奏，本 skill 仅作日常识别与喊停练习补充。
