---
name: eft-bonding-sex-touch
description: 用依恋视角看性与触碰——安全连结与完满性爱互相喂养，性困扰常是关系危机的"矿井里的金丝雀"。分清三种性：Sealed-Off（隔离／表演式）、Solace（安抚／抗焦虑式）、Synchrony（同步式），识别 touch hunger（触碰饥渴），并用 non-demand pleasuring（非要求式给愉悦）与暂缓性交重建安全。当用户说"他总想要我不想要""我们没性生活了""他碰都不碰我了""被拒绝我就崩溃""除了上床他从不抱我"时使用。不替代医学诊断，也不适用于性胁迫、暴力、严重成瘾或长期婚外情关系。
input_schema:
  required: [sexual_complaint, emotional_safety_read, touch_pattern]
  optional: [who_initiates, recent_rejection_event, couples_history]
output_schema:
  primary:
    sex_type_read: string
    bond_first_step: string
    touch_or_pleasuring_plan: string
  secondary: [are_conversation_prompt, expectations_list, safety_check]
---

# 性、触碰与连结：把"性的问题"放回"我们安不安全"

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》PART TWO · Conversation 6: Bonding Through Sex and Touch）｜证据等级：firsthand｜速查与工作纸：[references/eft-bonding-sex-touch.md](references/eft-bonding-sex-touch.md)

## 触发条件

**应该触发**：
- 一方想要、一方不想要，为频率或"谁主动"反复受伤
- 用户说"我们很久没有性生活了""我们已经不碰彼此了"
- 用户发现"除了要上床，他从不抱我、不牵我"
- 一方被拒绝（哪怕只是"今晚太累"）就崩溃、觉得整个自己不被要
- 用户想弄明白"性是不是关系的晴雨表、无性到底说明什么"
- 用户把性当成检验"他还爱不爱我"的测试

**不应触发**：
- 用户要处理反复争吵循环、冻结—逃离 → `eft-demon-dialogues`
- 用户要准备一次把心里话讲透的对话 → `eft-hold-me-tight-talk`
- 用户想理解"爱为什么本质上是依恋" → `eft-attachment-love-theory`
- 用户想给关系逐条做"安不安全"体检 → `eft-are-emotional-responsiveness`
- 用户询问性功能障碍、性交疼痛等医学问题 → 转介就医（本 skill 不诊断）

## R：原文锚点

1. "In fact, secure bonding and fully satisfying sexuality go hand in hand; they cue off and enhance each other. Emotional connection creates great sex, and great sex creates deeper emotional connection."（《Hold Me Tight》· PART TWO · Conversation 6）
2. "In shorthand: no safe bond, no sex; no sex, no bond."（《Hold Me Tight》· PART TWO · Conversation 6）
3. "Think of sexual distress as the relationship version of the “canary in the mine.”"（《Hold Me Tight》· PART TWO · Conversation 6）
4. "The safety of our emotional connection defines our relationship in bed as well as out."（《Hold Me Tight》· PART TWO · Conversation 6）
5. "I call these three kinds of sex Sealed-Off Sex, Solace Sex, and Synchrony Sex."（《Hold Me Tight》· PART TWO · Conversation 6）
6. "In Sealed-Off Sex, the goal is to reduce sexual tension, achieve orgasm, and feel good about our sexual prowess."（《Hold Me Tight》· PART TWO · Conversation 6 · Sealed-Off Sex）
7. "Solace Sex occurs when we are seeking reassurance that we are valued and desired; the sex act is just a tagalong. The goal is to alleviate our attachment fears."（《Hold Me Tight》· PART TWO · Conversation 6 · Solace Sex）
8. "Synchrony Sex is when emotional openness and responsiveness, tender touch, and erotic exploration all come together. This is the way sex is supposed to be."（《Hold Me Tight》· PART TWO · Conversation 6 · Synchrony Sex）
9. "Even sex therapists concur that the essential building block of a healthy sexual relationship is “non- demand pleasuring.”"（《Hold Me Tight》· PART TWO · Conversation 6）
10. "North Americans are among the world’s least tactile people and suffer from “touch hunger.”"（《Hold Me Tight》· PART TWO · Conversation 6）

## I：核心解释

1. **性与安全互相喂养**：情感连结造就好性，好性又加深情感连结（R1）；反过来没有安全纽带就没有好性，没有性又削弱纽带（R2），床上的安全感与床下的安全感是一体的（R4）。
2. **性困扰是"矿井里的金丝雀"**：性上出问题往往是关系正在失去连接的第一道警报，不是孤立的技巧问题（R3）。
3. **三种性揭示安全感状态**（R5）：
   - **Sealed-Off Sex（隔离式）**：目标只是泄压、高潮与表现，伴侣退居次位，易让对方感到被物化（R6）。
   - **Solace Sex（安抚式）**：把性当抗焦虑药来确认"我仍被需要"，一旦对方不够热情立刻受伤（R7）。
   - **Synchrony Sex（同步式）**：情感开放回应、温柔触碰与情欲探索合一，是性本该有的样子（R8）。
4. **触碰饥渴（Touch Hunger）**：触碰既是性的语言，也是依恋的语言；当两人连非性触碰都消失时，才是关系真正亮红灯的信号（R10）。
5. **用 Non-demand Pleasuring 重建安全**：健康性关系的基石是非要求式给愉悦（R9）——通过短期暂缓性交、卸下高潮压力，重新让触碰变得安全可期。

## A1：来源应用

- **日常三种性自评与触碰清点**：判断习惯滑入哪一档，并统计每天非性触碰次数（详见 [references/eft-bonding-sex-touch.md](references/eft-bonding-sex-touch.md)）。
- **Non-demand Pleasuring 实验**：双方同意几周内暂缓性交，专心练习不带要求的温柔触碰，重点在过程而非结果（R9）。
- **A.R.E. 式性对话与工具**：用"给___的爱人指南""床上最重要的四个期待"（常包括事后被温柔抱住）与 "Perfect Game" 填空句把真实需要说清。

## A2：典型触发场景

- 一方控诉"你只想上床"，另一方回"我只有这时候才能被你碰到"
- 长期无性，两人分被而睡，连牵手拥抱都消失了
- 一方渴望"事后被抱住"，却从未说出口，每次做完只剩失落
- 一方把性当成检验"还爱不爱我"的考题，被拒立刻崩溃
- 所有亲密需求都塞进卧室，导致另一方压力巨大、欲望更低

## E：执行步骤

1. **把"性的问题"退回"关系安全"层**　输入：用户对性频率、主动权或被拒痛感的困扰 → 输出：将性困扰定位为"矿井里的金丝雀"（R3、R4）的安全层重述。
   - 先不谈技巧或算次数，把焦点从"谁性欲异常"转向"被拒或退开时心里发生了什么"。
   - 🔴 **CHECKPOINT**：若用户在气头上只要求评判"他性欲太强／她就是不给" → 停住不判对错，用 R1、R2 说明性是安全感的镜子，确认转向感受后再进第 2 步。
2. **判别三种性与做日常触碰清点**　输入：步骤 1 的安全层重述与近期亲密日常 → 输出：习惯档位判定（Sealed-Off R6 / Solace R7 / Synchrony R8）+ 每日非性触碰清点（R10）。
   - 对照 [references/eft-bonding-sex-touch.md](references/eft-bonding-sex-touch.md) 三种性速查表，尤其核查是否存在"把性当抗焦虑药"（R7）或日常零触碰。
   - 🔴 **CHECKPOINT**：若一方承认"要性其实是为了确认你没离开" → 温和命名这是 Solace Sex（R7），不羞辱也不评判，点明靠性抗焦虑反而会压垮情欲。
3. **设计 Non-demand Pleasuring 与减压触碰计划**　输入：步骤 2 的档位与触碰清点 → 输出：双方同意的非要求式给愉悦练习方案（R9）+ 每日非性触碰约定。
   - 约定 1–2 周暂缓性交、卸下表现压力，专心练习"要"与"给"不带目标的温柔触碰。
   - 🔴 **CHECKPOINT**：若任一方把"暂缓性交"听成惩罚或拒绝 → 立即拆误会，明确这是双方共同减压实验，写清起止时间与收尾方式，双方同意才执行。
4. **开展 A.R.E. 性对话并执行安全/医学核查**　输入：步骤 3 的安全触碰基础 → 输出：A.R.E. 式需要陈述 + "爱人指南/四个期待"关键句 + 安全与就医核查结论。
   - 🛑 **CHECKPOINT（安全闸）**：若出现性胁迫、强迫、暴力、害怕对方、严重成瘾、长期婚外情或自伤念头 → 立即停止亲密练习，转 B 节安全出口；若涉及持续勃起困难、性交疼痛等躯体问题 → 明确指引就医评估，本 skill 不诊断。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 只修技巧、不碰情感安全 | 追问"换什么姿势/玩具能提欲" | 🛑 用 R1、R3 拉回：技巧救不了不安全的关系，先做触碰清点与 A.R.E. 对话 |
| 把性当抗焦虑药反复测试 | 被拒一次就整夜崩溃认定"他不爱我" | 🛑 命名 Solace Sex（R7），把依恋安慰需求从卧室里分一部分回日常非性触碰 |
| 把"暂缓性交"用成冷战惩罚 | 单方宣布停性、制造剥夺感 | 🛑 立即拆误会并重写实验规则：减压需双方共识，绝非惩罚（R9） |
| 逼迫对方配合频率或花样 | 施压、道德绑架要求满足 | 🛑 点明施压只会让欲望更低，退回步骤 3 重建无压力触碰 |
| 涉医学功能或疼痛问题硬解 | 持续性交疼痛、勃起障碍却只谈情绪 | 🛑 明确不与医学抢活，指引前往医院做专业躯体评估 |
| 存在性胁迫／暴力／成瘾／长期出轨 | 强迫、要挟、恐惧伴侣或长期隐瞒 | 🛑 立即走安全出口：《Hold Me Tight》Introduction 写明不适用，转专业治疗师或安全支援 |

**如果 X 失败 → Y**：
- 如果用户只报频率差异而缺日常非性触碰与情绪背景 → 追问近三天非性触碰次数及被拒时的内心感受，再判三种性（R5、R10）。
- 如果伴侣连基本循环都停不下来、一谈性就大吵 → 暂停性议题，先退回 `eft-demon-dialogues` 或 `eft-raw-spot-deescalation`。
- 如果出现性胁迫、暴力、害怕对方、严重成瘾、长期婚外情或持续性功能疼痛 → 安全红线立刻转安全出口与专业治疗师，医学症状明确指引就医。
- 如果用户引用的原书说法不在 R1–R10 → 回查 `sources/hold-me-tight.txt` Conversation 6 核验；未见则明说，不编造出处。

**边界规则**：
1. **先问安全不问表现**：性不是被审问的业绩，先看情感安全与触碰质量（R4）。
2. **不给任何一方贴标签**：回避性或索求性都是依恋警报的表达，不是"性冷淡/性瘾"罪名。
3. **暂缓性交须双方共识**：目标是减压重建安全（R9），不是单方惩罚。
4. **不越界医疗诊断**：任何躯体疼痛、激素或性功能问题一律指引就医。

**自查清单**：
- [ ] 我把性困扰放回了"关系安全感警报"而非指责对方异常
- [ ] 我判断出了我们习惯落在 Sealed-Off / Solace / Synchrony 哪一档
- [ ] 我统计了每天非性触碰的次数，看见了触碰饥渴
- [ ] 我理解 Non-demand Pleasuring 与暂缓性交是共同减压实验而非惩罚
- [ ] 我已核对不存在性胁迫、暴力、成瘾、长期出轨或需就医的躯体问题

## 📖 练习手册

1. **金丝雀日志**：记录一周内每次因性/亲近波动情绪时，底下真正想被安慰的是什么（R3）。
2. **三天触碰清点**：连续 3 天记录每一次非性触碰（牵手、拥抱、拍背），不评价只统计（R10）。
3. **非要求式实验**：双方约定 1–2 周暂缓性交，每天安排一段只给愉悦不要结果的触碰（R9）。
4. **爱人指南与四个期待**：用 [references/eft-bonding-sex-touch.md](references/eft-bonding-sex-touch.md) 写下让你打开的方式与床上最重要的 4 个期待。
5. **Perfect Game**：各自说出"如果我在床上是完美的，我会……"，并夸一条对方已让你觉得很棒的细节。

## 🚫 反例黑名单（不要做的事）

1. **把性当成检验伴侣爱不爱你的唯一考卷**——会滑向 Solace Sex（R7），越测越慌。
2. **用"性冷淡／性瘾"给伴侣定性贴标签**——贴标签只会关闭安全对话。
3. **施压逼迫对方配合频率或花样**——把人逼进性里只会让欲望进一步枯竭。
4. **把"暂缓性交"当成冷战惩罚工具**——剥夺不是减压实验。
5. **在性胁迫、暴力、成瘾或长期出轨关系里继续做亲密练习**——立即走安全出口。
6. **自行诊断激素或性功能疾病、指导用药**——躯体问题必须就医。

## 灰色地带

- **两人对"性有多重要"认知悬殊**：不必争谁正常；原书指出满意伴侣只把 15–20% 快乐归于性，不满意伴侣却把 50–70% 痛苦归于性，先看各自安全感读数。
- **一方长期迁就只为安抚伴侣**：Solace Sex 短期可缓焦虑但长期推远两人，把话题转为"如何少一点索求、多一点日常安全"。
- **偶发性功能波动**：正常化身体起伏，拿事实一起应对；若持续出现则指引就医评估。
- **正在接受伴侣或性治疗的用户**：优先遵循治疗师安排，本 skill 仅作日常理解与练习补充。
