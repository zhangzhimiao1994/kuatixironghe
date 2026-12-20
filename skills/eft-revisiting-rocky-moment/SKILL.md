---
name: eft-revisiting-rocky-moment
description: 把一次已经冷下来的冲突按书里"重温低谷"七步慢放重演（停战→认自己的步→认自己的感受→认自己对对方的影响→对对方软情绪好奇→说出自己更软的情绪→站到同一边），让越滚越大的架变成能一起复盘的"共同因"。当用户说"我们想重演上次那场架""我想拉他回去把刚才那段重来一遍""can we just go back and do that again""怎么才能不每次都滚到最后"时使用。只适用于已冷却的冲突；不适用于暴力、身体害怕伴侣、严重成瘾或长期婚外情关系。
input_schema:
  required: [incident_to_replay, both_partners_moves, cooling_status]
  optional: [surface_emotions_each, deeper_fears_each, raw_spots_known]
output_schema:
  primary:
    seven_step_replay: string
    deescalation_summary: string
    standing_together_statement: string
  secondary: [moves_summary, impact_owned, rewind_signal]
---

# 重温低谷：把一次已经冷下来的冲突按七步重演一遍

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》PART TWO · Conversation 3: Revisiting a Rocky Moment）｜证据等级：firsthand｜速查与工作纸：[references/eft-revisiting-rocky-moment.md](references/eft-revisiting-rocky-moment.md)

## 触发条件

**应该触发**：
- 一次已经冷下来的冲突想"重演一遍"、"回去把刚才那段重来"
- 用户说"我知道我们怎么越滚越大的，但想一步步看清是第几句开始拐弯的"
- 两人想练"在一场架的中途把它停下来"，而不是事后才后悔
- 已经能认出循环、能叫出雷区名字，想练到"一踏错地就能马上察觉"
- 用户引用书里那句"can we just go back and do that again?"

**不应触发**：
- 雷区本身还没拆清（还说不出表层 vs 底层情绪）→ 先走 `eft-raw-spot-deescalation`
- 连冲突循环都还没看清 → 先走 `eft-demon-dialogues`
- 未愈合的关系创伤（在最需要对方时被丢下、被背叛）挡在前面 → 走 `eft-forgiving-injuries`
- 想把"重演"当审判、逼对方当场认错
- 有暴力、害怕对方、严重成瘾或长期婚外情 → 走 B 节安全出口

## R：原文锚点

1. "In this conversation, you’ll see how to take charge of moments of emotional disconnection, or mis-attunements, as attachment theorists call them, and tip them away from dangerous escalation and toward safety and security."（《Hold Me Tight》· PART TWO · Conversation 3）
2. "In short, they can hold on to their emotional balance a lot more often and a lot more easily."（《Hold Me Tight》· PART TWO · Conversation 3）
3. "With your partner, pick a brief, unsettling (but not really difficult) incident from your relationship, one that happened in the past two or three weeks, and write down a simple description of what happened as seen by a fly on the wall."（《Hold Me Tight》· PART TWO · Conversation 3 · Play and Practice）
4. "Although voicing your deepest emotions, sometimes sadness and shame, but most often attachment fears, may be the most difficult step for you, it is also the most rewarding."（《Hold Me Tight》· PART TWO · Conversation 3 · Step 6）
5. "They no longer see each other as adversaries, but as allies."（《Hold Me Tight》· PART TWO · Conversation 3 · Step 7）
6. "But it does mean that they know how to stop a rift before it widens into an unbridgeable abyss."（《Hold Me Tight》· PART TWO · Conversation 3）
7. "It takes practice, going over an unsettling past encounter again and again until it makes coherent sense and, unlike the original event, can draw a possible supportive response from the other partner."（《Hold Me Tight》· PART TWO · Conversation 3）
8. "“Hmm, can we just go back and do that again?” I ask. Then we press the mental rewind button and replay the incident."（《Hold Me Tight》· PART TWO · Conversation 3）
9. "They feel the ground shaking sooner, and they are able to escape it faster."（《Hold Me Tight》· PART TWO · Conversation 3）

## I：核心解释

1. **第 3 号对话定位**：承接认清循环（Conversation 1）与拆清雷区（Conversation 2），把一次真实冲突慢放重演，学会在失衡初期把走势拐向安全（R1）。
2. **只重演"已冷下来"的近期小事**：优先挑 2–3 周内、不算极难的一件具体摩擦来练（R3）；正在燃烧的架只喊停不重演。
3. **目标是降级与稳住平衡，不是立刻解决或亲密**：帮两人更常、更轻松地守住情绪平衡（R2），在裂痕变成不可跨越的深渊前及时刹住（R6）。
4. **七步固定路径不可偷工减料**：① Stopping the Game → ② Claiming Your Own Moves → ③ Claiming Your Own Feelings → ④ Owning How You Shape Your Partner’s Feelings → ⑤ Asking About Your Partner’s Deeper Emotions → ⑥ Sharing Your Own Deeper, Softer Emotions → ⑦ Standing Together（全表见 [references/eft-revisiting-rocky-moment.md](references/eft-revisiting-rocky-moment.md)）。其中第 ④ 步（认影响）与第 ⑥ 步（说软情绪）最关键，第 ⑥ 步虽最难却回报最大（R4）。
5. **靠反复练习变成肌肉记忆**：像按下心里倒带键一样一遍遍重播直到逻辑连贯（R7、R8），最终从对手变成盟友（R5），更早察觉地面晃动并更快脱身（R9）。

## A1：来源应用

- **原书七步范本（Claire & Peter）**：① 把 I/you 换成 we（"Can we stop this? Aren't we both defeated in this spiral?"）；② 各自只认动作并合成一句摘要；③ 用 "part of me..." 说表层情绪；④ 认账"我一关机就把你吓坏了"；⑤ 问对方怒火底下是不是受伤；⑥ 说出喉咙发紧的恐惧；⑦ 确认"从对手变成盟友"。
- **倒带口令**：情绪平复后再开口："Hmm, can we just go back and do that again?"（R8）。
- **七步逐栏工作纸**：直接对照 [references/eft-revisiting-rocky-moment.md](references/eft-revisiting-rocky-moment.md) 逐栏填完再对话。

## A2：典型触发场景

- 吵完冷静下来，一方想说"我们能不能把刚才那段倒带重来一遍"
- 事情过去几天，两人想慢放看清从第几句开始拐弯
- 认得出循环但一进去就停不住，想练"早点察觉地面晃动"（R9）
- 刚给雷区起了名字，想拿最近一次摩擦来实战回放
- 一方说"我想把话说清楚"，实际想要的是站到同一边的复盘

## E：执行步骤

1. **停战选材与切换"我们"（第①步）**　输入：一件近期冲突与当前冷却状态 → 输出：冷却确认 + 苍蝇视角简述（R3）+ 一句用"我们"开头的停战句（R8）。
   - 确认事件已冷、属于近 2–3 周不太难的摩擦，把代词从"我/你"换成"我们"。
   - 🔴 **CHECKPOINT**：若话题仍然发烫、一提就吵 → 立刻停在第①步，只喊停并各自降温，改天再倒带，绝不硬推七步。
2. **各自只认自己的步子与表层感受（第②③步）**　输入：步骤 1 的事件简述 → 输出：双方动词步数摘要 + 各自一句表层情绪（可用"我有一部分感到……"）。
   - 只描述自己做了什么、表面感到什么（麻木/慌乱/发火），不替对方写动机。
   - 🔴 **CHECKPOINT**：若用户借"我的步"数落对方（"我是被你逼的"）→ 立即收回，只留纯动词；滑回互骂则退回 `eft-demon-dialogues`。
3. **承认自己那一步如何推对方失衡（第④步）**　输入：步骤 2 的步数摘要与表层感受 → 输出：一句明确认账句（"我刚才那一招把你推向了……让你觉得……"）。
   - 此步不可省：说清自己的动作怎样触发对方的依恋警报（对照 [references/eft-revisiting-rocky-moment.md](references/eft-revisiting-rocky-moment.md) 句型）。
   - 🔴 **CHECKPOINT**：若用户用"我其实很脆弱／受伤"回避第④步 → 明确指出脆弱不能免责，必须先把"我这步怎么推了你"补完。
4. **对对方软情绪好奇并说出自己更软的情绪（第⑤⑥步）**　输入：步骤 3 的认账句 → 输出：对对方底层感受的好奇询问 + 自己的一句核心恐惧/悲伤/羞耻陈述（R4）。
   - 先问对方怒火或冷漠底下是否在痛或害怕，再说出自己最软的恐惧（R4）。
   - 🛑 **CHECKPOINT（安全闸）**：若一方说出脆弱后立刻被反击羞辱，或用户表达身体害怕伴侣、存在暴力/成瘾/长期出轨 → 立即中止重演与披露，转 B 节安全出口。
5. **站到同一边，约定下次预警（第⑦步）**　输入：步骤 4 的双向软情绪披露 → 输出：一句"盟友总结"（R5）+ 下次地面一晃就用的预警口令（R9）。
   - 强调重演是反复练出的技能（R7），只代表能及时止损裂痕（R6），不等于一次性修完所有问题。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 重演变成重炒旧账 | 一进第①②步又开始互指谁先错 | 🛑 退回第①步只做停战与换"我们"，热度未降则改天再倒带（R8） |
| 拿"我很脆弱"跳过第④步 | 只讲自己委屈，拒绝承认自己那招怎么推对方 | 🛑 补做第④步：脆弱不是免责，必须说出自己动作对对方的影响 |
| 审问式"好奇" | 第⑤步变成逼供："你到底怕什么，说！" | 🛑 放慢语气，改为先给一个温和猜测请对方纠正，不逼答案 |
| 把重演当一次性手术 | 练一次没立刻亲密就判"没用" | 🛑 用 R6、R7 校准：重演是反复练习的止损技能，不是一次到位的手术 |
| 跳过循环与雷区硬练七步 | 还没分清表层与底层就上台重演，越演越乱 | 🛑 先退回 `eft-raw-spot-deescalation` 或 `eft-demon-dialogues` 打底 |
| 暴力／害怕伴侣／成瘾／长期出轨 | 披露后遭报复、恐吓控制或长期背叛 | 🛑 立即走安全出口：停止双人重演与脆弱披露，转专业治疗师或安全支援 |

**如果 X 失败 → Y**：
- 如果事件还在发烫或属于重大未愈合背叛创伤 → 暂停普通重演；发烫则先降温，重大背叛则转 `eft-forgiving-injuries`。
- 如果用户缺具体步数或说不出底层情绪 → 退回 `eft-demon-dialogues` 或 `eft-raw-spot-deescalation` 补齐，不强推七步。
- 如果出现暴力、害怕伴侣、严重成瘾、长期婚外情或自伤危机 → 立即中止重演，转安全出口与专业求助，不做诊断。
- 如果用户引用的原书条目不在 R1–R9 → 回查 `sources/hold-me-tight.txt` Conversation 3 核验；未见则明说，不编造出处。

**边界规则**：
1. **只重演已冷却的近期事件**：正在燃烧的架先停战不重演（R3）。
2. **目标止于降级与盟友感**：守住平衡、止住裂痕扩大（R2、R5、R6），不强求当场亲密。
3. **第④与第⑥步不可省略**：认影响与说软情绪是重演生效的核心（R4）。
4. **安全红线不可妥协**：对伴侣善意有实质怀疑或身体害怕对方时，严禁做脆弱披露。

**自查清单**：
- [ ] 我挑的是一件近 2–3 周、已冷却的具体小事
- [ ] 我们把"我/你"换成了"我们"（第①步）
- [ ] 我只用动词认了自己的步子与表层感受（第②③步）
- [ ] 我明确说出了自己那一步如何把对方推失衡（第④步）
- [ ] 我对对方的软情绪表达了好奇，并说出了自己更软的恐惧或伤痛（第⑤⑥步）
- [ ] 我们定下了下次一察觉晃动就用的预警口令（第⑦步）

## 📖 练习手册

1. **选一件小事**：挑 2–3 周内不太难的一次摩擦，用苍蝇视角写 3 句经过（R3）。
2. **代词改写**：把原话里的"你总是/我只是"改成"我们又掉进了……"。
3. **单练第④步**：在 [references/eft-revisiting-rocky-moment.md](references/eft-revisiting-rocky-moment.md) 写一句"我当时____这一招，让你觉得____"。
4. **单练第⑥步**：写下你当时最怕失去什么，以及一句最软的大实话（R4）。
5. **约定倒带口令**：商定下次冷静后怎么说"我们能不能把刚才那段倒带重来一遍"（R8）。

## 🚫 反例黑名单（不要做的事）

1. **把重演变成法庭审判**（"现在你总该承认是你错了吧"）——违背从对手变盟友的目标（R5）。
2. **在害怕伴侣的关系里强做第⑥步脆弱披露**——立即走安全出口。
3. **跳过雷区拆解直接重演高烈度旧账**——先拆雷区（`eft-raw-spot-deescalation`）再挑小事练手。
4. **拿"我受伤/我很脆弱"当跳过第④步的免责牌**——只讲委屈不认影响无法降级。
5. **用重演替代重大创伤修复或专业心理治疗**——创伤级事件转 `eft-forgiving-injuries` 或专业治疗师。

## 灰色地带

- **只有一方愿意重演、另一方缺席**：先做单人版（走完第②③④⑥步中属于自己的部分），重建安全感后再邀请双人倒带。
- **重演中途发现底下藏着一道未愈合旧伤**：立刻停下普通重演，转 `eft-forgiving-injuries` 单独处理那道伤。
- **两人只想背台词、不想碰真实情绪**：点明真正接通的是第⑥步带着的真实感受，先从找出一句最软的大实话开始。
- **正在接受伴侣治疗的用户**：优先遵循治疗师安排，本 skill 仅作课后复盘练习补充。
