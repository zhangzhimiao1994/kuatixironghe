---
name: jung-mother-anima
description: 荣格「母亲→阿尼玛/阿尼姆斯」轴线。当用户反复陷入同类型亲密关系困境、对伴侣或异性产生极端理想化与瞬间失望的翻转、或说「我每次恋爱的感觉都一样」「为什么总被同一类人吸引」「一进关系就重演老结局」时使用；按母亲模板绘制、投射清单盘点、阿尼玛/阿尼姆斯阶段定位、安全内在对话与投射回收五步工作。不用于单纯沟通技巧、一次性不合适或家暴/虐待安全干预。
input_schema:
  required: [relationship_pattern, gender, key_complaint]
  optional: [mother_father_history, love_history, recent_dreams_of_opposite_sex]
output_schema:
  primary:
    mother_template: string
    anima_animus_stage: string
    projection_pattern: string
  secondary: [inner_dialogue_record, projection_reclamation_exercise, follow_up_prompts]
---

# 母亲→阿尼玛：你爱的是面前的人还是心里的影子

**来源**：`sources/jung-collected-works.txt`（荣格全集 CW 7, 8, 9.1, 9.2, 12, 16, 17）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜**配套参考**：[references/jung-mother-anima.md](references/jung-mother-anima.md)（R 引文源图、阿尼玛/阿尼姆斯四阶段速查、母亲模板与投射回收工作纸）

## 触发条件

**应该触发**：
- 用户描述重复的亲密关系困境（「每次都找同一类人」「每次闹到同样结局」）。
- 对伴侣或异性出现强烈、不成比例的情绪翻转（一开始奉为女神/英雄，后来视为恶魔）。
- 与母亲或父亲的关系模式明显渗透进当前亲密关系。
- 反复因「对方为什么不按我想的那样回应」陷入迷恋、控制或失望循环。

**不应触发**：
- 单纯的日常沟通技巧问题（无重复关系模式）。
- 一次性的性格不合或现实条件冲突。
- 涉及家暴、跟踪或虐待的现实安全危险 → 先确保人身安全与报警/求助，不进入投射分析。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/jung-collected-works.txt`（荣格全集 CW）；出处标明卷号、段落号与源文件行号；中文为工作译文。

1. "Every man carries within him the eternal image of woman, not the image of this or that particular woman, but a definite feminine image. This image is fundamentally unconscious, an hereditary factor of primordial origin engraved in the living organic system of the man" — CW 17, ¶338（源文件 L24053）
   中译：每个男人心中都携带着女性的永恒形象——不是这一个或那一个特定女人的形象，而是一个确定的女性形象。这一形象根本上是无意识的，是原初起源的遗传因素，镌刻在男性活生生的有机系统中。
2. "The mother is the first feminine being with whom the man-to-be comes in contact, and … she cannot help playing, overtly or covertly, consciously or unconsciously, upon the son’s masculinity" — CW 9.1, ¶162（源文件 L10595）
   中译：母亲是未来的男人所接触到的第一个女性存在，她不可避免地会以公开或隐蔽、有意识或无意识的方式作用于儿子的男性气质。
3. "the archetype of the anima, which in a man’s psychology invariably appears, at first, mingled with the mother-image." — CW 9.1, ¶158（源文件 L10589）
   中译：阿尼玛这一原型在男性心理中总是最初与母亲形象交混着出现。
4. "The qualities associated with it are maternal solicitude and sympathy; the magic authority of the female; the wisdom and spiritual exaltation that transcend reason" — CW 9.1, ¶158（源文件 L10587）
   中译：与母亲原型相连的品质包括母性的关怀与同情、女性的魔力权威，以及超越理性的智慧与精神升华。
5. "Four stages of eroticism were known in the late classical period: Hawwah (Eve), Helen (of Troy), the Virgin Mary, and Sophia." — CW 16, ¶361（源文件 L22899）
   中译：晚古典时期已知爱欲的四个阶段：夏娃（Hawwah）、（特洛伊的）海伦、童贞女马利亚、索菲亚。
6. "The projection-making factor is the anima, or rather the unconscious as represented by the anima. Whenever she appears, in dreams, visions, and fantasies, she takes on personified form" — CW 9.2, ¶26（源文件 L11879）
   中译：制造投射的因素就是阿尼玛，或者说是由阿尼玛所代表的无意识。每当她在梦、幻象与幻想中显现时，她都采取人格化的形式。
7. "The animus corresponds to the paternal Logos just as the anima corresponds to the maternal Eros." — CW 9.2, ¶29（源文件 L11881）
   中译：阿尼姆斯对应于父性的逻各斯，正如阿尼玛对应于母性的爱欲。
8. "as the anima produces moods, so the animus produces opinions; and as the … moods of a man issue from a shadowy background, so the opinions of a woman rest on equally unconscious prior assumptions." — CW 7, ¶331（源文件 L8197）
   中译：正如阿尼玛产生情绪波动，阿尼姆斯产生固执的成见；正如男人的情绪出自幽暗的背景，女人的成见也建立在同样无意识的预设之上。
9. "Strictly speaking, projection is never made; it happens, it is simply there." — CW 12, ¶346（源文件 L17089）
   中译：严格说来，投射从来不是人主动制造的；它自行发生，就在那里。
10. "all projections provoke counter-projections when the object is unconscious of the quality projected upon it by the subject" — CW 8, ¶519（源文件 L9429）
    中译：当客体未意识到主体投射在自己身上的特质时，一切投射都会激起反投射。

## I：核心解释

1. **母亲模板与内在异性意象（R1–R4）**：早年与照料者（尤其是母亲/父亲）的互动体验，会叠加在集体原型之上，形成「亲密对象应当是什么样」的隐形底图。
2. **阿尼玛与阿尼姆斯的运作特征（R6–R8）**：阿尼玛常以弥漫的情绪与情感引力显现，阿尼姆斯常以不容置疑的评判和成见显现；二者均属于每个人内在的心理结构，而非性别刻板标签。
3. **投射的自动性与反投射（R9–R10）**：投射不是故意编造，而是自动发生（R9），且会勾起伴侣的反投射（R10）。关系痛苦的常见根源是「要求真实伴侣按自己心里的剧本演出」。
4. **四阶段演化与回收（R5）**：从依赖照顾（夏娃/身体力量）→ 浪漫理想化（海伦/行动者）→ 精神投射（马利亚/教授）→ 能爱有缺陷的真实之人（索菲亚/智慧传递者），核心在于把投射收回来，看见面前真实的人。

## A1：来源应用 — 从补偿性吸引到投射回收

在荣格自身的经验与临床观察中，当某人在成长环境里长期压抑了某种特质（如被严格控制的男性压抑了自发性），其内在异性意象往往会通过强烈吸引走向另一极（被自由奔放的对象迷住）。若未回收投射（R6, R9），关系就会按「迷恋 → 试图控制 → 失望 → 互相指责」循环；回收投射后，才能把「渴望对方替我活出来的特质」收归自己发展。

## A2：典型触发场景

1. **一见钟情的过度理想化**：「刚认识一周就觉得终于遇到灵魂伴侣，可稍微有点分歧就觉得被背叛。」→ 排查投射自动发生与海伦阶段理想化（R5, R9）。
2. **每段恋情同一结局**：「谈了四任，开头都爱对方洒脱，最后都嫌对方不可控而分手。」→ 走母亲模板与投射清单对照（R2–R3）。
3. **莫名情绪/成见接管**：「伴侣一句话没顺着我，我就瞬间陷入低落或立刻上纲上线。」→ 对照 R8 识别情绪/成见触发点。
4. **对特定同事/上级产生强烈非理性好恶** → 排查内在意象投射与反投射（R6, R10）。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 现实安全筛查与母亲模板绘制 | 关系投诉 + 与父母早期互动记忆 | 安全确认 + `mother_template`（3–5 条核心特征，R2–R4） |
| 2 恋爱/关系投射清单考古 | 重要关系史（含暗恋） | `projection_pattern`（吸引→冲突→结束循环链，R6, R9–R10） |
| 3 定位阿尼玛/阿尼姆斯阶段 | 投射循环链 + 关系核心渴望 | `anima_animus_stage`（四阶段参考位置，R5, R7–R8） |
| 4 安全内在对话或书写 | 阶段定位与核心困扰特质 | `inner_dialogue_record`（意象三问或书信记录） |
| 5 从投影仪到镜子的日常回收 | 对话记录 + 近期触发对象 | `projection_reclamation_exercise` + 暂停三问打卡动作 |

1. **现实安全筛查与母亲模板绘制**　输入：`key_complaint` + `mother_father_history` → 输出：现实安全确认 + `mother_template`（3–5 条特征，对照 [references/jung-mother-anima.md](references/jung-mother-anima.md) §B，依据 R2–R4）。
   - 🛑 **STOP**：如存在家暴、暴力威胁、跟踪或虐待 → **立即停止投射分析**，转现实安全计划与报警/求助（**110** / 妇联 **12338**）。
   - 用五个第一反应问题勾画照料者底图（最常说的话、何时感到被爱/被伤、三个形容词、父母相处模式）。
   - 🔴 **CHECKPOINT**：用户若说「我妈很好没什么可说的」或拒绝回忆 → 不强迫深挖，改为只问「记忆里最温暖和最不舒服的各一个瞬间」；仍回避则直接跳第 2 步从关系史反推。
2. **恋爱/关系投射清单考古**　输入：`love_history`（含暗恋对象）→ 输出：`projection_pattern`（重复吸引特质 → 冲突转折点 → 结束原因链条，依据 R6, R9–R10）。
   - 🔴 **CHECKPOINT**：用户若刚经历剧烈分手/离婚且处于急性崩溃期 → 暂停深层模式考古，先安抚当下伤痛并给低强度稳态动作，避免在新鲜伤口上造成二次伤害。
   - 对照每段关系里「最吸引的特质」与「最无法忍受的缺点」，标出与父母底图相同或完全相反的补偿极。
3. **定位阿尼玛/阿尼姆斯阶段**　输入：`projection_pattern` + `gender`（同性关系同样适用内在另一极特质）→ 输出：`anima_animus_stage`（对照 [references/jung-mother-anima.md](references/jung-mother-anima.md) §C 四阶段表，依据 R5, R7–R8）。
   - 明确四阶段是理解渴望的坐标系，不是高低贵贱的打分梯子。
   - 🔴 **CHECKPOINT**：若用户觉得「几个阶段都有」或定位模糊 → 不强行归类，直接选当下最揪心的那一个特征进入第 4 步。
4. **安全内在对话或书写**　输入：`anima_animus_stage` 或核心困扰意象 → 输出：`inner_dialogue_record`。
   - 🛑 **STOP**：用户有任何精神病性症状史（幻听、妄想或现实检验薄弱）→ **禁止闭眼主动想象**，一律改为清醒状态下的纸笔书信练习（「亲爱的你……」）。
   - 对意象提出三问：「你想要什么？你在保护我什么？你想提醒我什么？」如对话中出现明显恐惧，立即睁眼做三次慢呼吸并接地，改为文字记录。
5. **从投影仪到镜子的日常回收**　输入：`inner_dialogue_record` + 近期强烈迷恋或厌恶的具体对象 → 输出：`projection_reclamation_exercise`（暂停三问法）+ 今天可打勾动作（对照 [references/jung-mother-anima.md](references/jung-mother-anima.md) §D–§E）。
   - 下次被某人强烈点燃（迷恋或反感）时暂停，写下三句：①对方身上哪一个具体特质最触动我？②若这个特质长在我自己身上，我排斥还是渴望？③我要求对方替我承担哪一部分本该由我自己发展的能力？

> **输出纪律**：先给 2–3 句结论速览（复述用户的重复关系链条 + 点明当前投射焦点），再给「依据/条件对照（母亲底图与历任模式对照）→ 原书依据（R 编号）→ 边界 → 可打勾行动（暂停三问或今日一封短书写）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 投射清单引发宿命恐慌 | 发现每段都是同一模板后绝望：「我这辈子逃不掉了」 | 正常化并拉回主动权：投射自动发生（R9），看见模板恰恰是改写选择的起点 |
| 内在对话引发恐惧或失真 | 用户说「意象很可怕」「我是不是出现幻听」 | 🛑 立即睁眼接地（三次慢呼吸+摸桌面），明确这不是幻听，一律改为纸笔书写 |
| 用「先整合完」逃避亲密关系 | 以「等我整合好阿尼玛再恋爱」为由多年回避一切关系 | 纠正观念：投射回收只能在真实互动中完成（R10），设定现实行动窗口（如 30 天内一次低压力社交） |
| 把母亲模板当成甩锅工具 | 一切关系问题都归咎「都是我妈害的」，拒绝看当下选择 | 拉回当下责任：底图来自过去（R2），但今天选谁、怎么回应的选择权在自己手上 |
| 用理论进行性别刻板攻击 | 说「女人都情绪化」「男人都低阶」 | 🛑 立即停止：R7–R8 描述的是每个人内在的 Eros/Logos 结构，严禁用于贬低任何性别 |

**如果 X 失败 → Y**：
- 如果 **缺少父母回忆或恋爱史过少** → 改用近期让你产生强烈好恶的 1–2 个现实对象（同事/朋友/暗恋对象）或梦境线索做单点投射三问。
- 如果 **越界请求**（家暴/虐待安全危机、严重抑郁/创伤治疗、或要求给对方贴「低阶阿尼玛/阿尼姆斯」标签）→ 家暴先转 **110** / 安全计划；不替第三方贴标签；深度创伤转专业治疗。
- 如果 **偏题**（纯沟通话术教学、一次性三观不合）→ 不激活原型框架，回到具体沟通或现实匹配讨论。
- 如果 **引文未命中** → 仅引用本篇 R1–R10 及 [references/jung-mother-anima.md](references/jung-mother-anima.md) 已核原句，不凭记忆混淆卷号与出处。
- 如果 **触发安全红线**（家暴、自伤/自杀意念、幻听妄想史）→ 🛑 STOP，停止想象与深挖，提供 **12356** / **110** / **120** 与专业转介。

**边界规则**：
1. 本框架不是性别刻板印象，任何性别都可发展内在的 Eros（联结/情感）与 Logos（清晰/决断），同性关系同样适用。
2. 整合在真实关系中进行，不用「尚未整合完毕」合理化长期回避。
3. 严重童年虐待、遗弃创伤或急性分手危机，以专业治疗与安全稳定优先。

**用户自查清单**：
- [ ] 我已排除现实家暴/安全威胁，并用 3–5 个词写下了自己的早期照料者底图
- [ ] 我从过往关系里找出了至少 1 条「吸引 → 冲突 → 结束」重复链条
- [ ] 我完成了一次安全的纸笔书写或内在三问记录
- [ ] 我掌握了「强烈迷恋/反感时的暂停三问」，并已落地记录 1 次
- [ ] 我没有用理论指责父母或贬低某一性别

## 📖 练习手册

配套 7 天实操（每天 1 条，留文字记录）：
1. **Day 1 底图速写**：用 5 分钟回答步骤 1 的五个第一反应问题。
2. **Day 2 关系考古**：列出 2–3 段重要关系（含暗恋）的「最初吸引 vs 最终卡点」。
3. **Day 3 阶段自查**：对照 references §C，标出当下最牵动你的 1 个核心渴望。
4. **Day 4 写一封信**：给「心里期待的理想伴侣/那个让我又爱又怕的形象」写 10 行信。
5. **Day 5 投射暂停**：记录本周 1 次对某人瞬间上头或瞬间反感时的「暂停三问」。
6. **Day 6 收回一项特质**：挑出 1 个你总想在伴侣身上找到的特质，今天自己先做 5 分钟。
7. **Day 7 复盘核对**：检查自查清单，确认下周在真实关系中的 1 个微小新回应。

## 🚫 反例黑名单（不要做的事）

1. **在家暴或虐待处境下大谈「投射回收」** → 🛑 禁止，先保人身安全与求助渠道。
2. **把单纯沟通技巧或一次性不合适强套原型** → 无重复模式不走本 skill。
3. **用阿尼玛/阿尼姆斯概念妖魔化任何性别** → 🛑 停止，这是性别偏见而非荣格心理学。
4. **给有幻听/妄想史的用户布置闭眼主动想象** → 🛑 禁止，一律改清醒书写或转专业评估。
5. **强迫性地监控自己对每个人的好感并贴「投射」标签** → 过度监控会制造关系僵硬与强迫焦虑，降低自检频率。

## 灰色地带

- **在「渴望关系却总搞砸」与「彻底不敢进入关系」之间摇摆**：先处理不敢进入关系的恐惧（可参考 `jung-persona-self` 或 `freud-anxiety-defense`），再做关系投射分析。
- **父母已故且关系留有遗憾**：绘制母亲模板可能触发未完成的哀悼；如悲伤显著升级，暂停投射分析并转 `freud-mourning-melancholia` 方向。
- **频繁短择约会却坚称「只是没遇到对的人、没有模式」**：「永远在找下一个、无法深入」本身就是一种循环模式，先从「通常在第几周/哪件事后开始下头」切入。
- **同性恋或非二元性别用户的咨询**：直接以「内在另一极特质（联结感与决断力、照顾与独立）」替代传统性别词汇，核心投射机制完全相同。
